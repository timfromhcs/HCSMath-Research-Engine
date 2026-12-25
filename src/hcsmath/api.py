"""API foundation/stub (honestly labelled): stdlib ``http.server`` routes
plus a pure JSON-RPC/MCP-style ``handle_request(dict) -> dict`` that is
testable without network. This is a foundation stub, not a production
service: no auth, no TLS, in-memory DB by default. ``verify_statement``
checks statement fidelity/parseability only -- it never proves anything
and never marks a statement formally verified."""
from __future__ import annotations
import hmac
import ipaddress
import json
import math
import os
import socket
import threading
import time
from dataclasses import asdict
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, unquote, urlparse
from .audit import audit_lean_source, trust_boundary_report
from .ast_nodes import proposition_hash
from .counterexample import search_counterexample
from .db import TheoremDB
from .fidelity import check_fidelity
from .kernel import axiom_audit, kernel_check
from .translator import parse_lean, parse_natural_language, to_lean
from .transport import MAX_REQUEST_BYTES, MAX_RESPONSE_BYTES
from .tool_schema import validate_arguments
from .ui import render_index_html

TOOLS = ("list_theorems", "verify_statement", "audit_lean", "search_problems",
         "counterexample_search", "counterexample_search_z3",
         "kernel_check", "axiom_audit", "repl_probe", "llm_propose",
         "repl_search", "ingest_conjecture")

# Bounds for the adversarial counterexample tool: keep calls finite and
# honestly labelled (absence within bound is never a proof).
MAX_COUNTEREXAMPLE_BOUND = 200


def _attempts_log_path() -> str:
    """Server-configured attempt-log path (never browser-supplied, spec §2.5)."""
    return os.environ.get("HCSMATH_ATTEMPTS_LOG", "attempts.jsonl")


def _page(params: dict, *, default_limit: int = 100,
          max_limit: int = 500) -> tuple[int, int]:
    """Clamp limit/offset query params (Q-V17-29).

    Invalid or non-numeric values fall back to the defaults, matching
    the attempts clamp behavior; limit is capped, offset floored at 0.
    """
    try:
        limit = int(params.get("limit", default_limit))
    except (TypeError, ValueError):
        limit = default_limit
    try:
        offset = int(params.get("offset", 0))
    except (TypeError, ValueError):
        offset = 0
    return max(1, min(max_limit, limit)), max(0, offset)


def attempts_summary(params: dict, db: TheoremDB) -> dict:
    from .attempts import summarize_campaign
    return summarize_campaign(_attempts_log_path())


def attempts_statements(params: dict, db: TheoremDB) -> dict:
    from .attempts import statement_rows
    return statement_rows(_attempts_log_path(), limit=params.get("limit", 50),
                          offset=params.get("offset", 0))


def attempts_tracker(params: dict, db: TheoremDB) -> dict:
    from .attempts import summarize_tracker
    return summarize_tracker(_attempts_log_path())


def attempts_records(params: dict, db: TheoremDB) -> dict:
    from .attempts import records_for
    return records_for(_attempts_log_path(),
                       str(params.get("statement_hash", "")),
                       limit=params.get("limit", 100),
                       offset=params.get("offset", 0))


def evidence_summary(limit: int | None = None, offset: int = 0) -> dict:
    """Read-only corpus provenance summary for the local cockpit (Q-V17-25).

    Reads only the fixed repository-relative ``web/data.json`` snapshot —
    never accepts user-supplied paths. Metadata only, never a proof verdict.
    """
    from pathlib import Path
    root = Path(__file__).resolve().parents[2]
    data_path = root / "web" / "data.json"
    if not data_path.is_file():
        return {"available": False, "modules": [], "theorems_total": 0,
                "note": "Corpus snapshot (web/data.json) not found in this runtime."}
    try:
        data = json.loads(data_path.read_text(encoding="utf-8"))
        by_file = data.get("theorems_by_file") or {}
        modules = [{"module": str(k), "declarations": int(v)}
                   for k, v in sorted(by_file.items())]
        total_modules = len(modules)
        if limit is not None:
            modules = modules[offset:offset + limit]
        return {
            "available": True,
            "version": str(data.get("version", "")),
            "theorems_total": int(data.get("theorems_total", 0)),
            "test_methods": int(data.get("test_methods", 0)),
            "modules": modules,
            "modules_total": total_modules,
            "note": "Snapshot metadata only; kernel verification requires lake build + axiom_sweep.",
        }
    except (OSError, ValueError, TypeError):
        return {"available": False, "modules": [], "theorems_total": 0,
                "note": "Corpus snapshot could not be read."}


def _parse_statement(params: dict):
    text = params.get("statement", "")
    fmt = params.get("format", "natural_language")
    parser = {"natural_language": parse_natural_language, "lean": parse_lean}.get(fmt)
    if parser is None:
        raise ValueError(f"unsupported format {fmt!r}")
    return parser(text)


def _counterexample_search(params: dict, db: TheoremDB) -> dict:
    bound = int(params.get("bound", 10))
    if not 0 <= bound <= MAX_COUNTEREXAMPLE_BOUND:
        raise ValueError(f"bound must be 0..{MAX_COUNTEREXAMPLE_BOUND}")
    result = search_counterexample(_parse_statement(params), bound=bound)
    return {**asdict(result),
            "note": "Bounded search only; none_within_bound is NOT a proof."}


def _counterexample_search_z3(params: dict, db: TheoremDB) -> dict:
    from .z3backend import MAX_BOUND, z3_counterexample_search
    bound = int(params.get("bound", 50))
    if not 0 <= bound <= MAX_BOUND:
        raise ValueError(f"bound must be 0..{MAX_BOUND}")
    try:
        result = z3_counterexample_search(
            _parse_statement(params), bound=bound,
            seed=int(params.get("seed", 0)),
            timeout_ms=params.get("timeout_ms", 10000))
    except ImportError as e:
        raise ValueError(str(e)) from e
    return {**asdict(result),
            "note": "Z3 proposer backend; models re-verified by the Python "
                    "evaluator. none_within_bound is NOT a proof."}


def _repl_probe(params: dict, db: TheoremDB) -> dict:
    from .repl_adapter import ReplError, repl_probe
    commands = params.get("commands") or []
    if not isinstance(commands, list) or not all(
            isinstance(c, str) for c in commands):
        raise ValueError("commands must be a list of strings")
    try:
        return repl_probe(commands,
                          timeout_s=float(params.get("timeout_s", 60)))
    except ReplError as e:
        raise ValueError(str(e)) from e


def _llm_propose(params: dict, db: TheoremDB) -> dict:
    from .proposer import propose
    return propose(params.get("statement", ""),
                   mode=params.get("mode", "tactics"),
                   timeout_s=float(params.get("timeout_s", 30)))


def _repl_search(params: dict, db: TheoremDB) -> dict:
    from .search import DEFAULT_LADDER, tactic_search
    ladder = params.get("ladder") or list(DEFAULT_LADDER)
    if not isinstance(ladder, list) or not all(
            isinstance(t, str) for t in ladder):
        raise ValueError("ladder must be a list of tactic strings")
    return tactic_search(params.get("theorem", ""),
                         ladder=tuple(ladder),
                         max_depth=int(params.get("max_depth", 2)),
                         budget=int(params.get("budget", 32)),
                         timeout_s=float(params.get("timeout_s", 120)))


def _kernel_check(params: dict, db: TheoremDB) -> dict:
    return kernel_check(params.get("source", ""),
                        timeout_s=float(params.get("timeout_s", 60)))


def _axiom_audit(params: dict, db: TheoremDB) -> dict:
    return axiom_audit(params.get("source", ""),
                       params.get("theorem_name", ""),
                       timeout_s=float(params.get("timeout_s", 60)))


def _list_theorems(params: dict, db: TheoremDB) -> dict:
    return {"theorems": [r.to_dict() for r in db.list()]}


def _search_problems(params: dict, db: TheoremDB) -> dict:
    return {"theorems": [r.to_dict() for r in db.search(params.get("query", ""))]}


def _audit_lean(params: dict, db: TheoremDB) -> dict:
    report = audit_lean_source(params.get("source", ""))
    return {"ok": report.ok, "summary": report.summary(),
            "trust_boundary": trust_boundary_report([report])}


def _verify_tool(params: dict, db: TheoremDB) -> dict:
    return _verify_statement(params)


def _schema(properties: dict, required: tuple = ()) -> dict:
    return {"type": "object", "properties": properties,
            "required": list(required), "additionalProperties": False}


_STR = {"type": "string", "maxLength": 65536}
_SOURCE = {"type": "string", "maxLength": 262144}
_SHORT = {"type": "string", "maxLength": 256}
_QUERY = {"type": "string", "maxLength": 512, "default": ""}
_URL = {"type": "string", "maxLength": 2048}
_DATE = {"type": "string", "maxLength": 32}
_TACTIC = {"type": "string", "maxLength": 1024}
_MAX_ITEMS = 64
def _timeout(default):
    return {"type": "number", "minimum": 0.001, "maximum": 600, "default": default}
def _ingest_conjecture_tool(params: dict, db: TheoremDB) -> dict:
    from .ingest import ingest_lean_conjecture, store_in_db
    target = ingest_lean_conjecture(
        title=params.get("title", ""),
        lean_source=params.get("lean_source", ""),
        source_url=params.get("source_url", ""),
        date_checked=params.get("date_checked", ""),
        origin=params.get("origin", "formal_conjectures"),
        proposition_text=params.get("proposition_text"),
    )
    rec = store_in_db(db, target) if params.get("store", True) else None
    out = target.to_dict()
    out["stored_id"] = None if rec is None else rec.id
    return out


# Single registry shared by HTTP JSON-RPC, CLI and the MCP stdio server
# (src/hcsmath/mcp_server.py). read_only=False tools spawn subprocesses.
TOOL_REGISTRY = {
    "list_theorems": {
        "handler": _list_theorems, "read_only": True,
        "description": "List theorem records (statuses are evidence-derived).",
        "inputSchema": _schema({})},
    "verify_statement": {
        "handler": _verify_tool, "read_only": True,
        "description": "Parse a statement and check fidelity hash. Never proves anything.",
        "inputSchema": _schema({"statement": _STR,
                                "format": {"type": "string", "enum": ["natural_language", "lean"], "default": "natural_language"}},
                               ("statement",))},
    "audit_lean": {
        "handler": _audit_lean, "read_only": True,
        "description": "Textual trust-boundary audit of Lean source (sorry/admit/axiom/unsafe/native_decide).",
        "inputSchema": _schema({"source": _SOURCE}, ("source",))},
    "search_problems": {
        "handler": _search_problems, "read_only": True,
        "description": "Search theorem records by title substring.",
        "inputSchema": _schema({"query": _QUERY})},
    "counterexample_search": {
        "handler": _counterexample_search, "read_only": True,
        "description": "Bounded brute-force counterexample search over Nat ranges. Absence within bound is not a proof.",
        "inputSchema": _schema({"statement": _STR,
                                "format": {"type": "string", "enum": ["natural_language", "lean"], "default": "natural_language"},
                                "bound": {"type": "integer", "minimum": 0,
                                          "maximum": MAX_COUNTEREXAMPLE_BOUND, "default": 10}},
                               ("statement",))},
    "counterexample_search_z3": {
        "handler": _counterexample_search_z3, "read_only": True,
        "description": "Optional Z3 backend counterexample search (bounded, seeded). Models re-verified by Python evaluator; absence within bound is not a proof.",
        "inputSchema": _schema({"statement": _STR,
                                "format": {"type": "string", "enum": ["natural_language", "lean"], "default": "natural_language"},
                                "bound": {"type": "integer", "minimum": 0,
                                          "maximum": 1000, "default": 50},
                                "seed": {"type": "integer", "minimum": 0,
                                         "maximum": 4294967295, "default": 0},
                                "timeout_ms": {"type": "integer", "minimum": 1,
                                               "maximum": 60000, "default": 10000}},
                               ("statement",))},
    "kernel_check": {
        "handler": _kernel_check, "read_only": False,
        "description": "Run the Lean kernel on candidate source; returns evidence only, never formally_verified.",
        "inputSchema": _schema({"source": _SOURCE,
                                "timeout_s": _timeout(60)},
                               ("source",))},
    "repl_probe": {
        "handler": _repl_probe, "read_only": False,
        "description": "Exploratory Lean REPL command-mode probe (evidence only; never formally_verified). Requires a REPL built against this toolchain.",
        "inputSchema": _schema({"commands": {"type": "array",
                                              "maxItems": _MAX_ITEMS,
                                              "items": _TACTIC},
                                "timeout_s": _timeout(60)},
                               ("commands",))},
    "llm_propose": {
        "handler": _llm_propose, "read_only": False, "open_world": True,
        "description": "Ask a LOCAL loopback LLM endpoint for tactic/counterexample proposals. Untrusted: returned as proposal_unverified, never a proof.",
        "inputSchema": _schema({"statement": _STR,
                                "mode": {"type": "string", "enum": ["tactics", "counterexample"], "default": "tactics"},
                                "timeout_s": _timeout(30)},
                               ("statement",))},
    "repl_search": {
        "handler": _repl_search, "read_only": False,
        "description": "Budgeted tactic-ladder search over a live Lean REPL (depth 1-2). Returns candidate tactics + attempt log; never formally_verified.",
        "inputSchema": _schema({"theorem": _STR,
                                "ladder": {"type": "array",
                                           "maxItems": _MAX_ITEMS,
                                           "items": _TACTIC},
                                "max_depth": {"type": "integer", "minimum": 1, "maximum": 2, "default": 2},
                                "budget": {"type": "integer", "minimum": 1, "maximum": 256, "default": 32},
                                "timeout_s": _timeout(120)},
                               ("theorem",))},
    "axiom_audit": {
        "handler": _axiom_audit, "read_only": False,
        "description": "Kernel-check plus #print axioms parse for one theorem; evidence only.",
        "inputSchema": _schema({"source": _SOURCE, "theorem_name": _SHORT,
                                "timeout_s": _timeout(60)},
                               ("source", "theorem_name"))},
    "ingest_conjecture": {
        "handler": _ingest_conjecture_tool, "read_only": False, "open_world": True,
        "description": "Ingest an external Lean 4 conjecture with provenance (source_url, date_checked) as conjecture; never marks formally_verified.",
        "inputSchema": _schema({"title": _SHORT, "lean_source": _SOURCE,
                                "source_url": _URL, "date_checked": _DATE,
                                "origin": {"type": "string", "enum": ["formal_conjectures", "sorrydb", "compfiles", "manual"], "default": "formal_conjectures"},
                                "proposition_text": _STR, "store": {"type": "boolean", "default": True}},
                               ("title", "lean_source", "source_url", "date_checked"))},
}


def tool_definitions() -> list[dict]:
    """MCP/JSON-RPC tool definitions derived from the single registry."""
    return [{"name": name, "description": meta["description"],
             "inputSchema": meta["inputSchema"],
             "annotations": {"readOnlyHint": meta["read_only"],
                             "destructiveHint": False,
                             "openWorldHint": bool(meta.get("open_world", False))}}
            for name, meta in TOOL_REGISTRY.items()]


def call_tool(name: str, params: dict, db: TheoremDB) -> dict:
    """Dispatch one tool by name; raises ValueError on unknown/bad input."""
    meta = TOOL_REGISTRY.get(name) or (_ for _ in ()).throw(
        ValueError(f"unknown tool {name!r}"))
    try:
        validate_arguments(params, meta["inputSchema"])
        return meta["handler"](params, db)
    except RecursionError as e:
        # F-H27: deep untrusted input must not surface an uncaught
        # RecursionError through the JSON-RPC/MCP boundary.
        raise ValueError("input too deep (RecursionError)") from e

def _verify_statement(params: dict) -> dict:
    text = params.get("statement", "")
    fmt = params.get("format", "natural_language")
    parser = {"natural_language": parse_natural_language, "lean": parse_lean}.get(fmt)
    if parser is None:
        raise ValueError(f"unsupported format {fmt!r}")
    ast = parser(text)
    lean = to_lean(ast)
    fid = check_fidelity(ast, lean)
    return {"parsed": True, "lean_statement": lean,
            "proposition_hash": proposition_hash(ast),
            "fidelity_ok": fid.ok, "formally_verified": False,
            "note": "Parse/fidelity check only; not a proof, not kernel-checked."}

def handle_request(request: dict, db: TheoremDB | None = None) -> dict:
    """JSON-RPC 2.0 style dispatch. Methods: the tool names in TOOLS,
    ``tools/list``, and ``tools/call`` with params {name, arguments}."""
    if not isinstance(request, dict):
        return {"jsonrpc": "2.0", "id": None,
                "error": {"code": -32600, "message": "request must be an object"}}
    owns_db = db is None
    db = TheoremDB() if owns_db else db
    rid = request.get("id")
    try:
        method, params = request.get("method", ""), request.get("params", {})
        if not isinstance(params, dict):
            raise ValueError("params must be an object")
        if method == "tools/list":
            result = {"tools": tool_definitions()}
        else:
            if method == "tools/call":
                method, params = params.get("name", ""), params.get("arguments", {})
            if method not in TOOL_REGISTRY:
                return {"jsonrpc": "2.0", "id": rid,
                        "error": {"code": -32601, "message": f"unknown method {method!r}"}}
            result = call_tool(method, params, db)
        return {"jsonrpc": "2.0", "id": rid, "result": result}
    except (ValueError, KeyError, TypeError, RecursionError, OverflowError) as e:
        return {"jsonrpc": "2.0", "id": rid,
                "error": {"code": -32602, "message": str(e)}}
    except Exception:
        return {"jsonrpc": "2.0", "id": rid,
                "error": {"code": -32603, "message": "Tool execution failed"}}
    finally:
        if owns_db:
            db.close()

def _reject_json_constant(value: str):
    raise ValueError(f"non-standard JSON constant: {value}")


def _finite_json_float(value: str) -> float:
    # parse_float guard (V16-A11 recheck): 1e999 parses to inf via
    # float() and bypasses parse_constant; reject non-finite on input.
    result = float(value)
    if not math.isfinite(result):
        raise ValueError(f"non-finite JSON number: {value}")
    return result


#: Q-V17-30 defaults: total per-request deadline (seconds) and the
#: maximum number of concurrently serviced connections.
DEFAULT_REQUEST_TIMEOUT_S = 30.0
DEFAULT_MAX_WORKERS = 32


class BoundedHTTPServer(ThreadingHTTPServer):
    """ThreadingHTTPServer with a worker cap (Q-V17-30).

    At most ``max_workers`` connections are serviced concurrently;
    excess connections are closed immediately instead of spawning
    unbounded threads. Threads are daemons so shutdown never hangs
    on a slow client.
    """

    daemon_threads = True

    def __init__(self, server_address, handler_class, max_workers: int = DEFAULT_MAX_WORKERS):
        if max_workers < 1:
            raise ValueError("max_workers must be >= 1")
        self.max_workers = max_workers
        self._worker_slots = threading.Semaphore(max_workers)
        super().__init__(server_address, handler_class)

    def process_request(self, request, client_address):
        if not self._worker_slots.acquire(blocking=False):
            try:
                request.shutdown(socket.SHUT_RDWR)
            except OSError:
                pass
            request.close()
            return
        try:
            super().process_request(request, client_address)
        except Exception:
            self._worker_slots.release()
            raise

    def process_request_thread(self, request, client_address):
        try:
            super().process_request_thread(request, client_address)
        finally:
            self._worker_slots.release()


def make_server(host: str = "127.0.0.1", port: int = 8765,
                db: TheoremDB | None = None, *,
                max_workers: int = DEFAULT_MAX_WORKERS,
                request_timeout_s: float = DEFAULT_REQUEST_TIMEOUT_S,
                gui_token: str | None = None) -> BoundedHTTPServer:
    """Bounded local HTTP server (worker cap + request deadline)."""
    handler = make_handler(db, request_timeout_s=request_timeout_s,
                           gui_token=gui_token)
    return BoundedHTTPServer((host, port), handler, max_workers=max_workers)


def make_handler(db: TheoremDB | None = None,
                 request_timeout_s: float = DEFAULT_REQUEST_TIMEOUT_S,
                 gui_token: str | None = None):
    if not (request_timeout_s > 0) or not math.isfinite(request_timeout_s):
        raise ValueError("request_timeout_s must be a positive finite number")
    db = db or TheoremDB()
    class Handler(BaseHTTPRequestHandler):
        def setup(self):
            super().setup()
            self.connection.settimeout(10)
            self._request_started = time.monotonic()

        def _read_body(self, length: int) -> bytes:
            """Read exactly ``length`` bytes under the total deadline.

            The socket timeout is re-armed to the remaining budget
            before each chunk, so a slow-drip client cannot reset the
            clock byte by byte (Q-V17-30). Raises TimeoutError when
            the budget is exhausted.
            """
            deadline = self._request_started + request_timeout_s
            chunks: list[bytes] = []
            remaining = length
            while remaining > 0:
                left = deadline - time.monotonic()
                if left <= 0:
                    raise TimeoutError("request deadline exceeded")
                self.connection.settimeout(min(10.0, left))
                chunk = self.rfile.read(min(65536, remaining))
                if not chunk:
                    break
                chunks.append(chunk)
                remaining -= len(chunk)
            return b"".join(chunks)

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
            if not super().parse_request():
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

        def _send(self, code: int, obj: dict):
            try:
                body = json.dumps(obj, allow_nan=False).encode()
            except ValueError:
                # Non-finite floats must never emit invalid JSON tokens
                # (V16-A11 recheck); degrade to one masked 500 body.
                if code == 500:
                    raise
                return self._send(500, {"error": "internal error"})
            if len(body) > MAX_RESPONSE_BYTES and code != 413:
                # Q-V17-29: never emit an unbounded body; the 413
                # envelope itself is far below the cap.
                return self._send(413, {
                    "error": "response too large",
                    "error_code": "limit_exceeded",
                    "max_response_bytes": MAX_RESPONSE_BYTES})
            self.send_response(code)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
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
                self._send_html(200, render_index_html(gui_token or ""))
            elif parsed.path == "/health":
                self._send(200, {"status": "ok", "service": "hcsmath-api-stub"})
            elif parsed.path == "/capabilities":
                self._send(200, {"tools": tool_definitions(),
                                 "max_request_bytes": MAX_REQUEST_BYTES,
                                 "max_response_bytes": MAX_RESPONSE_BYTES,
                                 "request_timeout_s": request_timeout_s,
                                 "max_workers": getattr(self.server, "max_workers",
                                                        DEFAULT_MAX_WORKERS)})
            elif parsed.path == "/theorems":
                limit, offset = _page(qs)
                rows = db.list()
                self._send(200, {"theorems": [r.to_dict()
                                              for r in rows[offset:offset + limit]],
                                 "total": len(rows), "limit": limit,
                                 "offset": offset})
            elif parsed.path == "/attempts/summary":
                self._send(200, attempts_summary(qs, db))
            elif parsed.path == "/attempts/statements":
                self._send(200, attempts_statements(qs, db))
            elif parsed.path == "/attempts/records":
                self._send(200, attempts_records(qs, db))
            elif parsed.path == "/attempts/tracker":
                self._send(200, attempts_tracker(qs, db))
            elif parsed.path == "/evidence":
                limit, offset = _page(qs, default_limit=500, max_limit=500)
                self._send(200, evidence_summary(limit=limit, offset=offset))
            else:
                self._send(404, {"error": "not found"})
        def do_POST(self):
            if gui_token is not None:
                # Q-V17-31: GUI-launched servers require the ephemeral
                # per-process token on every POST (fail closed).
                provided = self.headers.get("X-HCSMath-Token", "")
                if not hmac.compare_digest(provided, gui_token):
                    return self._send(403, {"error": "invalid or missing GUI token"})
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
                body = self._read_body(length)
                if len(body) != length:
                    return self._send(400, {"error": "incomplete request body"})
                payload = json.loads(body.decode("utf-8"),
                                     parse_constant=_reject_json_constant,
                                     parse_float=_finite_json_float)
            except TimeoutError:
                try:
                    return self._send(408, {
                        "error": "request deadline exceeded",
                        "error_code": "limit_exceeded",
                        "request_timeout_s": request_timeout_s})
                except OSError:
                    return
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

def run_server(host: str = "127.0.0.1", port: int = 8765) -> None:  # pragma: no cover
    # Explicit DB lifetime + clean shutdown (V16-A06 note 4): the
    # handler closure used to own a DB nobody could close.
    db = TheoremDB()
    server = make_server(host, port, db)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
        db.close()
