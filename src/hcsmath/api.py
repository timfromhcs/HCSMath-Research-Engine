"""HTTP layer for the HCSMath local API server (Q-V17-15 modularization).

The tool registry, handlers and JSON-RPC dispatcher live in
``hcsmath.registry``; this module provides the stdlib ``http.server``
transport: Host/Origin canonicalization, request framing, response caps,
concurrency bounding, CSRF token mode, and the ``run_server`` entry point.

All public names from the previous monolithic ``api.py`` are re-exported here
for backward compatibility (tests, CLI, MCP server, GUI launcher).
"""
from __future__ import annotations

import ipaddress
import json
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, unquote, urlparse

from .db import TheoremDB

# Re-export the tool registry and JSON-RPC dispatcher (backward compat).
from .registry import (  # noqa: F401
    MAX_COUNTEREXAMPLE_BOUND,
    TOOL_REGISTRY,
    TOOLS,
    _clamp_page,
    _finite_json_float,
    _reject_json_constant,
    attempts_records,
    attempts_statements,
    attempts_summary,
    attempts_tracker,
    call_tool,
    evidence_summary,
    handle_request,
    tool_definitions,
)
from .transport import MAX_REQUEST_BYTES, MAX_RESPONSE_BYTES
from .ui import render_index_html

# Q-V17-30 / G20: bounded connection concurrency and per-request deadline
# checks for the local HTTP server. A deadline is checked before a successful
# response; it does not interrupt handler execution.
MAX_CONCURRENT_REQUESTS = 8
REQUEST_DEADLINE_SECONDS = 30.0
SHUTDOWN_TIMEOUT_SECONDS = 5.0
# Each handler class owns its semaphore so separate server instances do not
# share the same concurrency capacity.


class HCSMathThreadingHTTPServer(ThreadingHTTPServer):
    """Threading HTTP server with bounded, database-safe shutdown.

    The server owns ``db``. Handler threads remain daemonic so a stuck client
    cannot keep the process alive. ``server_close()`` waits at most
    ``shutdown_timeout`` seconds for active handlers. If they are still active
    after that bound, it returns without closing the DB; the last handler
    closes it when its request finishes. Thus a timeout can delay cleanup but
    can never close a DB underneath an in-flight request.
    """

    daemon_threads = True
    # Handler threads are tracked by _active_handlers instead of the stdlib
    # _threads list, which ignores daemon threads.
    block_on_close = False
    shutdown_timeout = SHUTDOWN_TIMEOUT_SECONDS

    def __init__(self, server_address, RequestHandlerClass, db: TheoremDB):
        self.theorem_db = db
        self._db_close_enabled = False
        self._db_close_started = False
        self._close_requested = False
        self._active_handlers = 0
        self._lifecycle = threading.Condition()
        # TCPServer.__init__ calls server_close() when binding fails. The
        # caller retains ownership until construction succeeds and can retry
        # with the same DB (the GUI port fallback relies on this).
        super().__init__(server_address, RequestHandlerClass)
        self._db_close_enabled = True

    def process_request(self, request, client_address):
        with self._lifecycle:
            if self._close_requested:
                rejected = True
            else:
                self._active_handlers += 1
                rejected = False
        if rejected:
            self.shutdown_request(request)
            return
        thread = threading.Thread(
            target=self.process_request_thread,
            args=(request, client_address),
        )
        thread.daemon = self.daemon_threads
        try:
            thread.start()
        except BaseException:
            try:
                self.shutdown_request(request)
            finally:
                self._handler_finished()
            raise

    def process_request_thread(self, request, client_address):
        try:
            super().process_request_thread(request, client_address)
        finally:
            self._handler_finished()

    def _handler_finished(self):
        with self._lifecycle:
            self._active_handlers -= 1
            if self._active_handlers == 0:
                self._lifecycle.notify_all()
        self._close_db_if_idle()

    def _close_db_if_idle(self):
        with self._lifecycle:
            if (not self._close_requested or not self._db_close_enabled
                    or self._active_handlers or self._db_close_started):
                return
            self._db_close_started = True
        try:
            self.theorem_db.close()
        except BaseException:
            with self._lifecycle:
                self._db_close_started = False
            raise

    def server_close(self):
        with self._lifecycle:
            # Reject new requests before closing the listening socket. Existing
            # requests are included in _active_handlers and finish safely.
            self._close_requested = True
        try:
            super().server_close()
        finally:
            with self._lifecycle:
                self._lifecycle.wait_for(
                    lambda: self._active_handlers == 0,
                    timeout=self.shutdown_timeout,
                )
            # If the wait timed out, this is a no-op. The final active handler
            # will call it again after finishing and close the DB then.
            self._close_db_if_idle()


def make_handler(db: TheoremDB | None = None, csrf_token: str | None = None):
    """Build the HTTP handler. When ``csrf_token`` is set, all POST requests
    must carry a matching ``X-HCSMath-Token`` header (Q-V17-31 anti-CSRF
    session-token mode for GUI-launched HCSMath.exe). GET endpoints are
    unaffected (read-only, same-origin Host check still applies)."""
    db = db or TheoremDB()
    class Handler(BaseHTTPRequestHandler):
        # Keep-alive makes the per-request deadline reset in parse_request()
        # effective for the default server as well as for explicit test servers.
        protocol_version = "HTTP/1.1"
        _request_slots = threading.Semaphore(MAX_CONCURRENT_REQUESTS)

        def setup(self):
            super().setup()
            self.connection.settimeout(10)
            # Q-V17-30: bound concurrent connections + per-request deadline.
            # Non-blocking acquire: reject excess connections immediately
            # instead of deadlocking a single-threaded server.
            self._slot_acquired = self._request_slots.acquire(blocking=False)
            self._request_start = time.monotonic()
            # An over-capacity connection is answered after request parsing so
            # its declared body can be drained before the connection closes.

        def finish(self):
            try:
                super().finish()
            finally:
                if getattr(self, "_slot_acquired", False):
                    self._request_slots.release()

        def _deadline_exceeded(self) -> bool:
            return (time.monotonic() - self._request_start
                    > REQUEST_DEADLINE_SECONDS)

        @staticmethod
        def _canonical_host(hostname: str | None) -> str | None:
            # Canonicalize for comparison only (SHWTY V16-A01 notes 1-3):
            # expanded IPv6 forms, zone ids and a trailing DNS dot must
            # compare equal to their canonical loopback spelling. The
            # %-zone split and %-decoding apply to IPv6 literals only
            # (V16-A11 note 1): a percent in a DNS/IPv4 name is rejected.
            if not hostname:
                return None
            if ":" in hostname:
                host = unquote(hostname).split("%", 1)[0]
                try:
                    return ipaddress.ip_address(host).compressed
                except ValueError:
                    return None
            if "%" in hostname:
                return None
            host = hostname[:-1] if hostname.endswith(".") else hostname
            try:
                return ipaddress.ip_address(host).compressed
            except ValueError:
                return host.lower() or None

        def _drain_declared_body(self) -> None:
            # Drain one bounded declared body before an early rejection
            # so the close does not RST the response on Windows
            # (V16-A11 note 3; applies to Host and Origin rejections).
            try:
                lengths = self.headers.get_all("Content-Length", [])
                if len(lengths) != 1:
                    return
                declared = lengths[0]
                if not declared.isascii() or not declared.isdigit():
                    return
                digits = declared.lstrip("0") or "0"
                if len(digits) <= 7 and int(digits) <= MAX_REQUEST_BYTES:
                    self.rfile.read(int(digits))
            except Exception:
                pass

        def _authority(self, value: str):
            try:
                parsed = urlparse("//" + value)
                if (parsed.username is not None or parsed.password is not None
                        or parsed.path or parsed.query or parsed.fragment
                        or value.endswith(":")):
                    return None
                host = self._canonical_host(parsed.hostname)
                if host is None:
                    return None
                return host, parsed.port
            except ValueError:
                return None

        @staticmethod
        def _resp_status(resp: dict) -> int:
            # Shared error-code -> HTTP status mapping (V16-A05):
            # internal failures are 500, unknown methods 404, the rest 400.
            err = resp.get("error") if isinstance(resp, dict) else None
            if not isinstance(err, dict):
                return 200
            return {-32603: 500, -32601: 404}.get(err.get("code"), 400)

        def _local_host(self, value: str) -> bool:
            authority = self._authority(value)
            return (authority is not None
                    and authority[0] in {"localhost", "127.0.0.1", "::1"}
                    and (authority[1] is None
                         or authority[1] == self.server.server_port))

        def parse_request(self):
            # handle_one_request() has already read the request line.  Start
            # timing here so idle time between keep-alive requests is excluded;
            # header/body/handler timing is measured before the send-time check
            # (Q-V17-8/F-4).
            self._request_start = time.monotonic()
            if not super().parse_request():
                return False
            if not self._slot_acquired:
                # Use the normal parser and bounded drain before closing; this
                # avoids unread declared-body bytes on the supported single-
                # Content-Length path without attempting an unbounded drain.
                self._drain_declared_body()
                self.close_connection = True
                self._send(503, {"error": "too many concurrent connections"},
                           close=True)
                return False
            hosts = self.headers.get_all("Host", [])
            if len(hosts) != 1 or not self._local_host(hosts[0]):
                self._drain_declared_body()
                self._send(403, {"error": "loopback Host required"})
                return False
            return True

        def _send_headers(self):
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("X-Frame-Options", "DENY")

        def _send(self, code: int, obj: dict, *, close: bool = False):
            # Q-V17-30: check the per-request deadline before a successful response.
            if code == 200 and self._deadline_exceeded():
                return self._send(503, {"error": "request deadline exceeded",
                                        "deadline_seconds": REQUEST_DEADLINE_SECONDS},
                                  close=close)
            try:
                body = json.dumps(obj, allow_nan=False).encode()
            except ValueError:
                # Non-finite floats must never emit invalid JSON tokens
                # (V16-A11 recheck); degrade to one masked 500 body.
                if code == 500:
                    raise
                return self._send(500, {"error": "internal error"}, close=close)
            if len(body) > MAX_RESPONSE_BYTES and code == 200:
                # Q-V17-29: cap response size; degrade to a bounded 413.
                return self._send(413, {"error": "response too large",
                                        "max_response_bytes": MAX_RESPONSE_BYTES},
                                  close=close)
            self.send_response(code)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            if close:
                self.send_header("Connection", "close")
            self._send_headers()
            self.end_headers(); self.wfile.write(body)
        def _send_html(self, code: int, html: str):
            body = html.encode("utf-8")
            self.send_response(code)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self._send_headers()
            self.end_headers(); self.wfile.write(body)
        def do_GET(self):
            try:
                self._do_GET_impl()
            except (BrokenPipeError, ConnectionResetError):
                pass  # client went away; nothing sensible left to send
            except Exception:
                try:
                    self._send(500, {"error": "internal error"})
                except Exception:
                    pass

        def _do_GET_impl(self):
            parsed = urlparse(self.path)
            qs = {k: v[0] for k, v in parse_qs(parsed.query).items()}
            if parsed.path == "/":
                self._send_html(200, render_index_html())
            elif parsed.path == "/health":
                self._send(200, {"status": "ok", "service": "hcsmath-api-stub"})
            elif parsed.path == "/capabilities":
                self._send(200, {"tools": tool_definitions(),
                                 "max_request_bytes": MAX_REQUEST_BYTES,
                                 "max_response_bytes": MAX_RESPONSE_BYTES,
                                 "max_concurrent_requests": MAX_CONCURRENT_REQUESTS,
                                 "request_deadline_seconds": REQUEST_DEADLINE_SECONDS})
            elif parsed.path == "/theorems":
                limit, offset = _clamp_page(qs)
                all_records = db.list()
                total = len(all_records)
                self._send(200, {"theorems": [r.to_dict() for r in all_records[offset:offset + limit]],
                                 "total": total, "limit": limit, "offset": offset})
            elif parsed.path == "/attempts/summary":
                self._send(200, attempts_summary(qs, db))
            elif parsed.path == "/attempts/statements":
                self._send(200, attempts_statements(qs, db))
            elif parsed.path == "/attempts/records":
                self._send(200, attempts_records(qs, db))
            elif parsed.path == "/attempts/tracker":
                self._send(200, attempts_tracker(qs, db))
            elif parsed.path == "/evidence":
                self._send(200, evidence_summary())
            else:
                self._send(404, {"error": "not found"})
        def do_POST(self):
            origins = self.headers.get_all("Origin", [])
            if origins:
                try:
                    origin = urlparse(origins[0])
                    host_authority = self._authority(self.headers["Host"])
                    origin_host = self._canonical_host(origin.hostname)
                    # Canonical (host, port) equality (V16-A01 note 3/4):
                    # an absent Host port means this server's port, an
                    # absent Origin port means the http default (80).
                    valid_origin = (len(origins) == 1 and origin.scheme == "http"
                                    and origin.username is None and origin.password is None
                                    and host_authority is not None
                                    and origin_host == host_authority[0]
                                    and (80 if origin.port is None else origin.port)
                                        == (self.server.server_port
                                            if host_authority[1] is None
                                            else host_authority[1])
                                    and not origin.path and not origin.query
                                    and not origin.fragment)
                except ValueError:
                    valid_origin = False
                if not valid_origin:
                    self._drain_declared_body()
                    return self._send(403, {"error": "cross-origin requests are forbidden"})
            # Q-V17-31: optional anti-CSRF session-token mode. When the server
            # was started with a csrf_token, every POST must carry a matching
            # X-HCSMath-Token header; missing/wrong token fails closed (403).
            if csrf_token is not None:
                tokens = self.headers.get_all("X-HCSMath-Token", [])
                if len(tokens) != 1 or tokens[0] != csrf_token:
                    self._drain_declared_body()
                    return self._send(403, {"error": "missing or invalid X-HCSMath-Token"})
            if self.headers.get("Transfer-Encoding") is not None:
                return self._send(400, {"error": "transfer encoding is unsupported"})
            # Strict framing (SHWTY V16-A02 notes): exactly one
            # Content-Type, strict UTF-8 JSON below, no NaN/Infinity.
            if len(self.headers.get_all("Content-Type", [])) != 1 \
                    or self.headers.get_content_type() != "application/json":
                return self._send(415, {"error": "application/json required"})
            lengths = self.headers.get_all("Content-Length", [])
            try:
                if len(lengths) != 1 or not lengths[0].isascii() or not lengths[0].isdigit():
                    raise ValueError
                digits = lengths[0].lstrip("0") or "0"
                length = int(digits) if len(digits) <= 7 else MAX_REQUEST_BYTES + 1
            except ValueError:
                return self._send(400, {"error": "valid Content-Length required"})
            if length > MAX_REQUEST_BYTES:
                return self._send(413, {"error": "request too large"})
            try:
                body = self.rfile.read(length)
                if len(body) != length:
                    return self._send(400, {"error": "incomplete request body"})
                payload = json.loads(body.decode("utf-8"),
                                     parse_constant=_reject_json_constant,
                                     parse_float=_finite_json_float)
            except (ValueError, RecursionError, OSError):
                return self._send(400, {"error": "invalid JSON"})
            if not isinstance(payload, dict):
                return self._send(400, {"error": "JSON object required"})
            if self.path == "/tools/call":
                name = payload.get("name")
                arguments = payload.get("arguments", {})
                if (not isinstance(name, str) or name not in TOOL_REGISTRY
                        or not TOOL_REGISTRY[name]["read_only"]
                        or not isinstance(arguments, dict)):
                    return self._send(400, {"error": "a read-only tool and object arguments are required"})
                resp = handle_request({"method": "tools/call", "params": payload}, db)
                return self._send(self._resp_status(resp), resp.get("result", resp))
            routes = {"/verify_statement": "verify_statement",
                      "/audit_lean": "audit_lean",
                      "/counterexample_search": "counterexample_search",
                      "/kernel_check": "kernel_check",
                      "/axiom_audit": "axiom_audit"}
            if self.path not in routes:
                return self._send(404, {"error": "not found"})
            resp = handle_request({"method": routes[self.path], "params": payload}, db)
            self._send(self._resp_status(resp), resp.get("result", resp))
        def log_message(self, *args):  # keep stub quiet
            pass
    return Handler


def run_server(host: str = "127.0.0.1", port: int = 8765,
               csrf_token: str | None = None) -> None:  # pragma: no cover
    # Explicit DB lifetime + clean shutdown (V16-A06 note 4): the
    # handler closure used to own a DB nobody could close.
    # Q-V17-30: ThreadingHTTPServer + semaphore-bounded concurrency so a
    # slow client cannot block all other clients (G20 capacity honesty).
    # Q-V17-31: optional anti-CSRF session-token mode for GUI-launched EXE.
    # OQ-31: port fallback — if the requested port is in use, fall back to
    # port 0 (OS-assigned) and report the actual port to stderr.
    db = TheoremDB()
    try:
        try:
            server = HCSMathThreadingHTTPServer(
                (host, port), make_handler(db, csrf_token=csrf_token), db)
        except OSError as exc:
            if port == 0:
                raise  # port 0 should never fail; surface the real error
            import sys as _sys
            print(f"hcsmath: port {port} in use ({exc}); "
                  f"falling back to an OS-assigned port", file=_sys.stderr)
            server = HCSMathThreadingHTTPServer(
                (host, 0), make_handler(db, csrf_token=csrf_token), db)
            actual_port = server.server_address[1]
            print(f"hcsmath: listening on http://{host}:{actual_port}",
                  file=_sys.stderr)
    except Exception:
        db.close()
        raise
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        # The server owns db and closes it only after active handlers finish.
        # Do not close it here: a bounded server_close timeout may leave a
        # daemon handler running temporarily.
        server.server_close()
