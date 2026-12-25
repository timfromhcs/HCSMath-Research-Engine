import http.client
import io
import json
import os
import socket
import subprocess
import sys
import threading
import unittest
from concurrent.futures import ThreadPoolExecutor
from http.server import HTTPServer, ThreadingHTTPServer
from pathlib import Path
from unittest.mock import patch

from hcsmath.api import MAX_CONCURRENT_REQUESTS, make_handler
from hcsmath.db import TheoremDB
from hcsmath.mcp_server import handle_message, serve_stdio
from hcsmath.translator import parse_natural_language
from hcsmath.transport import MAX_REQUEST_BYTES

ROOT = Path(__file__).resolve().parent.parent


class TestMCPTransport(unittest.TestCase):
    def test_handler_failure_does_not_kill_session(self):
        requests = [
            {"jsonrpc": "2.0", "id": 1, "method": "tools/call",
             "params": {"name": "list_theorems", "arguments": {}}},
            {"jsonrpc": "2.0", "id": 2, "method": "ping"},
        ]
        source = io.StringIO("".join(json.dumps(r) + "\n" for r in requests))
        output = io.StringIO()
        with TheoremDB() as db, patch("hcsmath.mcp_server.call_tool", side_effect=OSError("private")):
            serve_stdio(db, source, output)
        replies = [json.loads(line) for line in output.getvalue().splitlines()]
        self.assertTrue(replies[0]["result"]["isError"])
        self.assertNotIn("private", json.dumps(replies[0]))
        self.assertEqual(replies[1]["result"], {})

    def test_closed_db_error_is_masked(self):
        db = TheoremDB()
        db.close()
        reply = handle_message({
            "jsonrpc": "2.0", "id": 9, "method": "tools/call",
            "params": {"name": "list_theorems", "arguments": {}},
        }, db)
        self.assertTrue(reply["result"]["isError"])
        self.assertEqual(reply["result"]["content"][0]["text"],
                         "Tool execution failed")
        self.assertNotIn("database is closed", json.dumps(reply))

    def test_invalid_requests_do_not_crash(self):
        for request in (None, [], 4, {}, {"jsonrpc": "2.0", "method": 1},
                        {"jsonrpc": "2.0", "method": "ping", "id": []}):
            with self.subTest(request=request):
                self.assertEqual(handle_message(request)["error"]["code"], -32600)
        request = {"jsonrpc": "2.0", "id": 2, "method": "tools/call",
                   "params": {"name": "audit_lean", "arguments": []}}
        self.assertEqual(handle_message(request)["error"]["code"], -32602)

    def test_bom_and_notification_silence(self):
        # V16-A03: one leading UTF-8 BOM tolerated; malformed
        # notifications (no id) never get a reply.
        binary = io.BytesIO(b'\xef\xbb\xbf{"jsonrpc":"2.0","id":3,"method":"ping"}\n'
                            b'{"jsonrpc":"1.0","method":"notifications/initialized"}\n'
                            b'{"jsonrpc":"2.0","id":4,"method":"ping"}\n')
        output = io.StringIO()
        with TheoremDB() as db:
            serve_stdio(db, binary, output)
        replies = [json.loads(line) for line in output.getvalue().splitlines()]
        self.assertEqual([r["id"] for r in replies], [3, 4])

    def test_overflow_exponent_is_parse_error(self):
        # 1e999 parses to inf via float(); parse_float guard (parse_constant
        # only sees literal NaN/Infinity tokens) must reject it (A11 note).
        source = io.StringIO('{"jsonrpc":"2.0","id":7,"method":"ping","params":{"x":1e999}}\n'
                             '{"jsonrpc":"2.0","id":8,"method":"ping"}\n')
        output = io.StringIO()
        with TheoremDB() as db:
            serve_stdio(db, source, output)
        replies = [json.loads(line) for line in output.getvalue().splitlines()]
        self.assertEqual(replies[0]["error"]["code"], -32700)
        self.assertEqual(replies[1]["result"], {})

    def test_nan_is_parse_error(self):
        source = io.StringIO('{"jsonrpc":"2.0","id":5,"method":"ping","params":{"x":NaN}}\n'
                             '{"jsonrpc":"2.0","id":6,"method":"ping"}\n')
        output = io.StringIO()
        with TheoremDB() as db:
            serve_stdio(db, source, output)
        replies = [json.loads(line) for line in output.getvalue().splitlines()]
        self.assertEqual(replies[0]["error"]["code"], -32700)
        self.assertEqual(replies[1]["result"], {})

    def test_stdio_recovers_after_oversize_and_invalid_json(self):
        source = io.StringIO("x" * (MAX_REQUEST_BYTES + 20) + "\n{bad\n" +
                             '{"jsonrpc":"2.0","id":9,"method":"ping"}\n')
        output = io.StringIO()
        with TheoremDB() as db:
            serve_stdio(db, source, output)
        replies = [json.loads(line) for line in output.getvalue().splitlines()]
        self.assertEqual([r["error"]["code"] for r in replies[:2]], [-32600, -32700])
        self.assertEqual(replies[2]["result"], {})
        binary = io.BytesIO(b'\xff\n{"jsonrpc":"2.0","id":10,"method":"ping"}\n')
        output = io.StringIO()
        with TheoremDB() as db:
            serve_stdio(db, binary, output)
        replies = [json.loads(line) for line in output.getvalue().splitlines()]
        self.assertEqual(replies[0]["error"]["code"], -32700)
        self.assertEqual(replies[1]["id"], 10)


class TestHTTPTransport(unittest.TestCase):
    def setUp(self):
        self.db = TheoremDB()
        self.server = HTTPServer(("127.0.0.1", 0), make_handler(self.db))
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()
        self.port = self.server.server_address[1]

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()
        self.thread.join()
        self.db.close()

    def request(self, body, headers, path="/audit_lean"):
        connection = http.client.HTTPConnection("127.0.0.1", self.port, timeout=5)
        try:
            connection.request("POST", path, body, headers)
            response = connection.getresponse()
            return response.status, json.loads(response.read())
        finally:
            connection.close()

    def test_rejects_cross_origin_and_rebinding(self):
        for headers in ({"Content-Type": "application/json", "Origin": "https://evil.test"},
                        {"Content-Type": "application/json", "Host": "evil.test"},
                        {"Content-Type": "application/json", "Host": "localhost:"},
                        {"Content-Type": "application/json", "Host": "localhost:1"}):
            with self.subTest(headers=headers):
                self.assertEqual(self.request('{"source":"x"}', headers)[0], 403)

    def test_rejects_invalid_and_oversized_bodies(self):
        headers = {"Content-Type": "application/json"}
        self.assertEqual(self.request("[]", headers)[0], 400)
        self.assertEqual(self.request("{bad", headers)[0], 400)
        self.assertEqual(self.request("{}", {"Content-Type": "text/plain"})[0], 415)
        self.assertEqual(self.request("", {**headers, "Content-Length":
                         str(MAX_REQUEST_BYTES + 1)})[0], 413)

    def test_rapid_4xx_with_bodies_no_connection_abort(self):
        # OQ-9: WinError 10053 / connection-abort flakes on Windows when
        # early 4xx/403 responses close without draining the request body.
        # The _drain_declared_body() fix must prevent RST on rapid requests.
        headers = {"Content-Type": "application/json",
                   "Host": "evil.test"}  # triggers 403 + body drain
        body = '{"source":"' + "x" * 200 + '"}'  # non-trivial body
        errors = []
        for _ in range(50):
            try:
                status, _ = self.request(body, headers)
                if status != 403:
                    errors.append(f"expected 403, got {status}")
            except (ConnectionError, OSError) as exc:
                errors.append(f"connection error: {exc}")
        self.assertEqual(errors, [],
                         f"connection aborts detected: {errors[:5]}")

    def test_accepts_canonical_loopback_forms(self):
        # SHWTY V16-A01 notes 1-4: expanded IPv6, trailing dot, omitted
        # Host port and leading-zero port compare canonically.
        cases = ({"Host": "[0:0:0:0:0:0:0:1]", "Origin": f"http://[::1]:{self.port}"},
                 {"Host": "localhost.", "Origin": f"http://localhost:{self.port}"},
                 {"Host": f"localhost:0{self.port}", "Origin": f"http://localhost:{self.port}"},
                 {"Host": "127.0.0.1", "Origin": f"http://127.0.0.1:{self.port}"})
        for extra in cases:
            with self.subTest(extra=extra):
                headers = {"Content-Type": "application/json", **extra}
                self.assertEqual(
                    self.request('{"source":"theorem t : True := by trivial"}',
                                 headers)[0], 200)

    def test_rejects_percent_suffix_and_port_zero(self):
        # V16-A11 notes 1/2: %-zone suffixes are IPv6-literal-only and
        # Origin port 0 is not the http default port.
        for headers in ({"Content-Type": "application/json",
                         "Host": "localhost%25.evil.com"},
                        {"Content-Type": "application/json", "Host": "localhost",
                         "Origin": "http://localhost:0"},
                        {"Content-Type": "application/json", "Host": "%6cocalhost"}):
            with self.subTest(headers=headers):
                self.assertEqual(self.request('{"source":"x"}', headers)[0], 403)

    def test_rejects_noncanonical_origin_mismatch(self):
        headers = {"Content-Type": "application/json", "Host": "localhost",
                   "Origin": "http://localhost:1"}
        self.assertEqual(self.request('{"source":"x"}', headers)[0], 403)

    def test_rejects_non_utf8_nan_and_duplicate_content_type(self):
        # V16-A02 strictness: UTF-16 bodies and NaN tokens are 400,
        # duplicate Content-Type headers are 415.
        utf16 = json.dumps({"source": "x"}).encode("utf-16")
        self.assertEqual(self.request(utf16, {"Content-Type": "application/json"})[0], 400)
        self.assertEqual(self.request('{"source": NaN}',
                                      {"Content-Type": "application/json"})[0], 400)
        connection = http.client.HTTPConnection("127.0.0.1", self.port, timeout=5)
        try:
            body = b'{"source":"x"}'
            connection.putrequest("POST", "/audit_lean")
            connection.putheader("Content-Type", "application/json")
            connection.putheader("Content-Type", "application/json")
            connection.putheader("Content-Length", str(len(body)))
            connection.endheaders(body)
            self.assertEqual(connection.getresponse().status, 415)
        finally:
            connection.close()

    def test_rejects_overflow_exponent(self):
        self.assertEqual(self.request('{"source": 1e999}',
                                      {"Content-Type": "application/json"})[0], 400)

    def test_accepts_leading_zero_content_length(self):
        body = '{"source":"theorem t : True := by trivial"}'
        headers = {"Content-Type": "application/json",
                   "Content-Length": "0" * 5000 + str(len(body))}
        self.assertEqual(self.request(body, headers)[0], 200)

    def test_accepts_local_json(self):
        status, result = self.request('{"source":"theorem t : True := by trivial"}',
                                      {"Content-Type": "application/json",
                                       "Origin": f"http://127.0.0.1:{self.port}"})
        self.assertEqual(status, 200)
        self.assertTrue(result["ok"])

    def test_explorer_restricts_tool_calls(self):
        headers = {"Content-Type": "application/json"}
        status, result = self.request(json.dumps({"name": "verify_statement", "arguments": {
            "statement": "for all natural n, n + 0 = n"}}), headers, "/tools/call")
        self.assertEqual(status, 200)
        self.assertFalse(result["formally_verified"])
        status, _ = self.request('{"name":"kernel_check","arguments":{}}',
                                 headers, "/tools/call")
        self.assertEqual(status, 400)

    def test_database_shared_across_workers(self):
        statement = parse_natural_language("for all natural n, n + 0 = n")
        def insert(i):
            return self.db.add(f"record-{i}", statement).id
        with ThreadPoolExecutor(max_workers=4) as pool:
            ids = list(pool.map(insert, range(40)))
        self.assertEqual(len(set(ids)), 40)
        self.assertEqual(len(self.db.list()), 40)

    def test_handler_semaphores_are_independent(self):
        # Q-V17-8/F-5: separate handler/server instances must not share a
        # module-global concurrency budget.
        first = make_handler(self.db)
        second = make_handler(self.db)
        self.assertIsNot(first._request_slots, second._request_slots)

    def test_semaphore_exhaustion_returns_503_and_recovers(self):
        """Q-V17-8: over-capacity connections get a bounded HTTP response."""
        handler = make_handler(self.db)
        server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        port = server.server_address[1]
        original_drain = handler._drain_declared_body
        drain_calls = []

        def drain_spy(instance):
            drain_calls.append(instance)
            return original_drain(instance)

        request_body = b'{"source":"x"}'
        try:
            for _ in range(MAX_CONCURRENT_REQUESTS):
                self.assertTrue(handler._request_slots.acquire(blocking=False))
            try:
                with patch.object(handler, "_drain_declared_body", drain_spy):
                    with socket.create_connection(("127.0.0.1", port), timeout=5) as sock:
                        sock.sendall(
                            b"POST /audit_lean HTTP/1.1\r\n"
                            b"Host: 127.0.0.1\r\n"
                            b"Content-Type: application/json\r\n"
                            b"Content-Length: "
                            + str(len(request_body)).encode("ascii")
                            + b"\r\nConnection: close\r\n\r\n"
                            + request_body
                        )
                        chunks = []
                        while True:
                            chunk = sock.recv(4096)
                            if not chunk:
                                break
                            chunks.append(chunk)
            finally:
                for _ in range(MAX_CONCURRENT_REQUESTS):
                    handler._request_slots.release()
            self.assertEqual(len(drain_calls), 1)
            raw_response = b"".join(chunks)
            self.assertTrue(raw_response.startswith(b"HTTP/1.1 503 "), raw_response)
            self.assertIn(b"Connection: close", raw_response)
            body = raw_response.split(b"\r\n\r\n", 1)[1]
            self.assertEqual(json.loads(body),
                             {"error": "too many concurrent connections"})

            # Each new connection must release its slot in finish(); one more
            # request than the capacity proves that recovery does not depend on
            # manually releasing slots after the rejected connection.
            for _ in range(MAX_CONCURRENT_REQUESTS + 1):
                connection = http.client.HTTPConnection(
                    "127.0.0.1", port, timeout=5)
                try:
                    connection.request("GET", "/health")
                    http_response = connection.getresponse()
                    self.assertEqual(http_response.status, 200)
                    http_response.read()
                finally:
                    connection.close()
        finally:
            server.shutdown()
            server.server_close()
            thread.join(timeout=5)
            self.assertFalse(thread.is_alive())

    def test_deadline_is_reset_for_each_keepalive_request(self):
        # Q-V17-8/F-4: a second request on the same connection gets a fresh
        # per-request deadline instead of inheriting connection setup time.
        import time

        handler = make_handler(self.db)
        server = HTTPServer(("127.0.0.1", 0), handler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        connection = None
        try:
            with patch("hcsmath.api.REQUEST_DEADLINE_SECONDS", 1.0):
                connection = http.client.HTTPConnection(
                    "127.0.0.1", server.server_address[1], timeout=5)
                connection.request("GET", "/health")
                response = connection.getresponse()
                self.assertEqual(response.status, 200)
                response.read()
                time.sleep(1.2)
                connection.request("GET", "/health")
                response = connection.getresponse()
                self.assertEqual(response.status, 200)
                response.read()

                def slow_list():
                    time.sleep(1.2)
                    return []

                # The deadline must also fire, not merely be reset.
                with patch.object(self.db, "list", side_effect=slow_list):
                    connection.request("GET", "/theorems")
                    response = connection.getresponse()
                    self.assertEqual(response.status, 503)
                    response.read()
        finally:
            if connection is not None:
                connection.close()
            server.shutdown()
            server.server_close()
            thread.join(timeout=5)

    def test_closed_db_errors_remain_masked_internal_errors(self):
        self.db.close()
        connection = http.client.HTTPConnection("127.0.0.1", self.port, timeout=5)
        try:
            connection.request("GET", "/theorems")
            response = connection.getresponse()
            self.assertEqual(response.status, 500)
            self.assertEqual(json.loads(response.read()), {"error": "internal error"})
        finally:
            connection.close()
        status, result = self.request(
            json.dumps({"name": "list_theorems", "arguments": {}}),
            {"Content-Type": "application/json"}, "/tools/call")
        self.assertEqual(status, 500)
        self.assertEqual(result["error"]["code"], -32603)
        self.assertEqual(result["error"]["message"], "Tool execution failed")
        self.assertNotIn("database is closed", json.dumps(result))

    def test_capabilities_advertises_bounds(self):
        # Q-V17-29/Q-V17-30: capabilities must advertise all limit fields.
        connection = http.client.HTTPConnection("127.0.0.1", self.port, timeout=5)
        try:
            connection.request("GET", "/capabilities")
            response = connection.getresponse()
            data = json.loads(response.read())
            self.assertEqual(response.status, 200)
            self.assertIn("max_request_bytes", data)
            self.assertIn("max_response_bytes", data)
            self.assertIn("max_concurrent_requests", data)
            self.assertIn("request_deadline_seconds", data)
            self.assertEqual(data["max_concurrent_requests"], 8)
            self.assertEqual(data["request_deadline_seconds"], 30.0)
        finally:
            connection.close()


class TestCSRFToken(unittest.TestCase):
    """Q-V17-31: optional anti-CSRF session-token mode for POST requests."""

    TOKEN = "test-secret-token-abc123"

    def setUp(self):
        self.db = TheoremDB()
        self.server = HTTPServer(
            ("127.0.0.1", 0), make_handler(self.db, csrf_token=self.TOKEN))
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()
        self.port = self.server.server_address[1]

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()
        self.thread.join()
        self.db.close()

    def _post(self, headers, path="/audit_lean", body=None):
        connection = http.client.HTTPConnection("127.0.0.1", self.port, timeout=5)
        try:
            body = body or json.dumps({"source": "theorem t : True := trivial"})
            connection.request("POST", path, body, headers)
            response = connection.getresponse()
            return response.status, json.loads(response.read())
        finally:
            connection.close()

    def test_post_without_token_fails_closed(self):
        status, data = self._post({"Content-Type": "application/json"})
        self.assertEqual(status, 403)
        self.assertIn("X-HCSMath-Token", data["error"])

    def test_post_with_wrong_token_fails_closed(self):
        status, data = self._post({"Content-Type": "application/json",
                                   "X-HCSMath-Token": "wrong-token"})
        self.assertEqual(status, 403)

    def test_post_with_correct_token_succeeds(self):
        status, data = self._post({"Content-Type": "application/json",
                                   "X-HCSMath-Token": self.TOKEN})
        self.assertEqual(status, 200)

    def test_get_endpoints_do_not_require_token(self):
        connection = http.client.HTTPConnection("127.0.0.1", self.port, timeout=5)
        try:
            connection.request("GET", "/health")
            response = connection.getresponse()
            self.assertEqual(response.status, 200)
            response.read()
        finally:
            connection.close()

    def test_duplicate_token_headers_rejected(self):
        # The server requires exactly one X-HCSMath-Token header; duplicates
        # are rejected with 403. Uses raw socket to send duplicate headers.
        import socket
        body = json.dumps({"source": "theorem t : True := trivial"}).encode()
        with socket.create_connection(("127.0.0.1", self.port), timeout=5) as sock:
            request = (
                b"POST /audit_lean HTTP/1.1\r\n"
                b"Host: 127.0.0.1:" + str(self.port).encode() + b"\r\n"
                b"Content-Type: application/json\r\n"
                b"X-HCSMath-Token: " + self.TOKEN.encode() + b"\r\n"
                b"X-HCSMath-Token: " + self.TOKEN.encode() + b"\r\n"
                b"Content-Length: " + str(len(body)).encode() + b"\r\n"
                b"\r\n" + body
            )
            sock.sendall(request)
            response = sock.recv(4096)
            self.assertIn(b"403", response)


class TestAgentCLI(unittest.TestCase):
    def run_agent(self, *args, data=""):
        env = dict(os.environ, PYTHONPATH=str(ROOT / "src"))
        proc = subprocess.run([sys.executable, "-m", "hcsmath", "agent", *args],
                              input=data, capture_output=True, text=True, env=env, timeout=15)
        return proc.returncode, json.loads(proc.stdout)

    def test_discovery_and_doctor(self):
        code, result = self.run_agent("capabilities")
        self.assertEqual(code, 0)
        self.assertIn("verify_statement", {t["name"] for t in result["result"]["tools"]})
        code, result = self.run_agent("doctor")
        self.assertEqual(code, 0)
        doctor = result["result"]
        self.assertIn("lean_on_path", doctor)
        self.assertIn("hcsmath_version", doctor)
        self.assertIn("metadata_version", doctor)
        self.assertIn("version_file", doctor)
        self.assertIn("version_file_match", doctor)
        self.assertIn("version_match", doctor)
        self.assertIn("max_request_bytes", doctor)
        from hcsmath import agent_cli
        with (patch.object(agent_cli, "__version__", "1.2.3"),
              patch.object(agent_cli, "_metadata_version", return_value="1.2.3"),
              patch.object(agent_cli, "_repository_version", return_value="9.9.9")):
            mismatched = agent_cli._doctor_result()
        self.assertFalse(mismatched["version_file_match"])
        self.assertFalse(mismatched["version_match"])
        with (patch.object(agent_cli, "__version__", "1.2.3"),
              patch.object(agent_cli, "_metadata_version", return_value="1.2.3"),
              patch.object(agent_cli, "_repository_version", return_value=None)):
            without_file = agent_cli._doctor_result()
        self.assertIsNone(without_file["version_file_match"])
        self.assertTrue(without_file["version_match"])

    def test_rejects_non_standard_json_constants(self):
        # V17 G31: CLI input matches HTTP/MCP strict JSON (no NaN/Infinity).
        for payload in ('{"x": NaN}', '{"x": Infinity}', '{"x": -Infinity}'):
            code, result = self.run_agent("call", "verify_statement", data=payload)
            self.assertEqual(code, 2)
            self.assertFalse(result["ok"])

    def test_rejects_invalid_utf8_stdin(self):
        env = dict(os.environ, PYTHONPATH=str(ROOT / "src"))
        proc = subprocess.run(
            [sys.executable, "-m", "hcsmath", "agent", "call", "verify_statement"],
            input=b"\xff\xfe{invalid}", capture_output=True, env=env, timeout=15)
        self.assertEqual(proc.returncode, 2)
        result = json.loads(proc.stdout.decode("utf-8"))
        self.assertFalse(result["ok"])
        self.assertIn("UTF-8", result["error"])

    def test_shared_rpc_error_code_mapping(self):
        # V17 Q-V17-17: shared machine-readable error_code enum.
        from hcsmath.transport import classify_rpc_code, rpc_error
        for code, expected in ((-32700, "parse_error"),
                               (-32600, "invalid_request"),
                               (-32601, "not_found"),
                               (-32602, "invalid_input"),
                               (-32603, "internal_error"),
                               (-32099, "internal_error")):
            self.assertEqual(classify_rpc_code(code), expected)
            env = rpc_error(1, code, "msg")
            self.assertEqual(env["error"]["data"]["error_code"], expected)

    def test_unexpected_error_is_masked_json_exit3(self):
        # V16-A05: CLI catch-all emits one masked JSON line, exit 3.
        import contextlib

        from hcsmath.agent_cli import main as agent_main
        out = io.StringIO()
        with patch("hcsmath.api.call_tool", side_effect=RuntimeError("secret")):
            with contextlib.redirect_stdout(out):
                code = agent_main(["call", "verify_statement",
                                   "--input", '{"statement":"x"}'])
        result = json.loads(out.getvalue())
        self.assertEqual(code, 3)
        self.assertEqual(result, {"error": "internal error", "ok": False})
        self.assertNotIn("secret", out.getvalue())

    def test_closed_db_error_is_masked_exit3(self):
        import contextlib

        from hcsmath.agent_cli import main as agent_main
        from hcsmath.db import DatabaseClosedError

        out = io.StringIO()
        with patch("hcsmath.api.call_tool",
                   side_effect=DatabaseClosedError("database is closed")):
            with contextlib.redirect_stdout(out):
                code = agent_main(["call", "list_theorems", "--input", "{}"])
        result = json.loads(out.getvalue())
        self.assertEqual(code, 3)
        self.assertEqual(result, {"error": "internal error", "ok": False})
        self.assertNotIn("database is closed", out.getvalue())

    def test_nonfinite_result_is_masked_exit3(self):
        import contextlib

        from hcsmath.agent_cli import main as agent_main
        out = io.StringIO()
        with patch("hcsmath.api.call_tool", return_value={"x": float("inf")}):
            with contextlib.redirect_stdout(out):
                code = agent_main(["call", "verify_statement",
                                   "--input", '{"statement":"x"}'])
        self.assertEqual(code, 3)
        self.assertEqual(json.loads(out.getvalue()),
                         {"error": "internal error", "ok": False})

    def test_call_and_errors(self):
        code, result = self.run_agent("call", "verify_statement", data=json.dumps(
            {"statement": "for all natural n, n + 0 = n"}))
        self.assertEqual(code, 0)
        self.assertFalse(result["result"]["formally_verified"])
        for name, data in (("missing", "{}"), ("verify_statement", "[]"),
                           ("verify_statement", "{bad")):
            code, result = self.run_agent("call", name, data=data)
            self.assertEqual(code, 2)
            self.assertFalse(result["ok"])
