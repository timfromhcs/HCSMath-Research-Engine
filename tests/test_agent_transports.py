import http.client
import io
import json
import os
import socket
import subprocess
import sys
import threading
import time
import unittest
from concurrent.futures import ThreadPoolExecutor
from http.server import HTTPServer
from pathlib import Path
from unittest.mock import patch

from hcsmath.api import make_handler, make_server
from hcsmath.db import TheoremDB
from hcsmath.mcp_server import handle_message, serve_stdio
from hcsmath.transport import MAX_REQUEST_BYTES
from hcsmath.translator import parse_natural_language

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

    def get(self, path):
        connection = http.client.HTTPConnection("127.0.0.1", self.port, timeout=10)
        try:
            connection.request("GET", path)
            response = connection.getresponse()
            return response.status, json.loads(response.read())
        finally:
            connection.close()

    def request(self, body, headers, path="/audit_lean"):
        connection = http.client.HTTPConnection("127.0.0.1", self.port, timeout=5)
        try:
            connection.request("POST", path, body, headers)
            response = connection.getresponse()
            return response.status, json.loads(response.read())
        finally:
            connection.close()

    def test_theorems_pagination_and_clamping(self):
        # Q-V17-29: /theorems paginates; limit clamps to 500, junk -> default.
        for i in range(3):
            self.db.add(f"t{i}", parse_natural_language(
                "for all natural n, n + 0 = n"))
        status, body = self.get("/theorems?limit=2&offset=0")
        self.assertEqual(status, 200)
        self.assertEqual(len(body["theorems"]), 2)
        self.assertEqual(body["total"], 3)
        status, body = self.get("/theorems?limit=99999&offset=-5")
        self.assertEqual(body["limit"], 500)
        self.assertEqual(body["offset"], 0)
        status, body = self.get("/theorems?limit=abc")
        self.assertEqual(body["limit"], 100)

    def test_evidence_pagination(self):
        status, body = self.get("/evidence?limit=2&offset=1")
        self.assertEqual(status, 200)
        if not body.get("available"):
            self.skipTest("web/data.json snapshot not present in this layout")
        self.assertEqual(len(body["modules"]), 2)
        self.assertGreaterEqual(body["modules_total"], 3)

    def test_oversized_response_degrades_to_413(self):
        # Q-V17-29: a page whose serialized body exceeds
        # MAX_RESPONSE_BYTES returns the small 413 envelope, not the body.
        for i in range(600):
            self.db.add(f"t{i}-" + "x" * 3000, parse_natural_language(
                "for all natural n, n + 0 = n"))
        status, body = self.get("/theorems?limit=500")
        self.assertEqual(status, 413)
        self.assertEqual(body["error_code"], "limit_exceeded")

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


class TestBoundedServer(unittest.TestCase):
    """Q-V17-30: total request deadline + worker-pool cap."""

    def setUp(self):
        self.db = TheoremDB()
        self.server = make_server("127.0.0.1", 0, self.db,
                                  max_workers=1, request_timeout_s=0.3)
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()
        self.port = self.server.server_address[1]

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()
        self.thread.join(timeout=5)
        self.db.close()

    def test_slow_drip_body_hits_total_deadline(self):
        with socket.create_connection(("127.0.0.1", self.port), timeout=5) as sock:
            sock.sendall(
                b"POST /audit_lean HTTP/1.0\r\nHost: 127.0.0.1\r\n"
                b"Content-Type: application/json\r\nContent-Length: 1000\r\n\r\n{}")
            received = b""
            deadline = time.monotonic() + 3.0
            while time.monotonic() < deadline:
                try:
                    sock.sendall(b"x")
                except OSError:
                    break
                sock.settimeout(0.2)
                try:
                    chunk = sock.recv(4096)
                except (socket.timeout, TimeoutError):
                    continue
                except OSError:
                    break
                if not chunk:
                    break
                received += chunk
                if b"408" in received:
                    break
                time.sleep(0.02)
        self.assertTrue(b"408" in received or not received,
                        f"expected 408 or server-side close, got {received[:200]!r}")
        if received:
            self.assertIn(b"408", received)

    def test_worker_cap_closes_excess_connections(self):
        self.assertTrue(self.server._worker_slots.acquire(blocking=False))
        try:
            with socket.create_connection(("127.0.0.1", self.port), timeout=5) as sock:
                sock.settimeout(3)
                try:
                    received = sock.recv(1)
                except (ConnectionResetError, BrokenPipeError):
                    received = b""
            # excess connection closed immediately, no HTTP response
            self.assertEqual(received, b"")
        finally:
            self.server._worker_slots.release()


class TestGuiToken(unittest.TestCase):
    """Q-V17-31: ephemeral GUI token fails closed on POST."""

    TOKEN = "test-token-123"

    def setUp(self):
        self.db = TheoremDB()
        self.server = make_server("127.0.0.1", 0, self.db, gui_token=self.TOKEN)
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()
        self.port = self.server.server_address[1]

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()
        self.thread.join(timeout=5)
        self.db.close()

    def _post(self, headers):
        connection = http.client.HTTPConnection("127.0.0.1", self.port, timeout=5)
        try:
            connection.request("POST", "/audit_lean",
                               '{"source":"theorem t : True := by trivial"}',
                               headers)
            response = connection.getresponse()
            return response.status, json.loads(response.read())
        finally:
            connection.close()

    def test_post_without_token_fails_closed(self):
        status, _ = self._post({"Content-Type": "application/json"})
        self.assertEqual(status, 403)
        status, _ = self._post({"Content-Type": "application/json",
                                "X-HCSMath-Token": "wrong"})
        self.assertEqual(status, 403)

    def test_post_with_token_succeeds(self):
        status, _ = self._post({"Content-Type": "application/json",
                                "X-HCSMath-Token": self.TOKEN})
        self.assertEqual(status, 200)

    def test_index_page_embeds_token(self):
        connection = http.client.HTTPConnection("127.0.0.1", self.port, timeout=5)
        try:
            connection.request("GET", "/")
            response = connection.getresponse()
            page = response.read().decode("utf-8")
        finally:
            connection.close()
        self.assertEqual(response.status, 200)
        self.assertIn(self.TOKEN, page)
        self.assertIn("X-HCSMath-Token", page)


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
        self.assertIn("version_match", doctor)
        self.assertIn("max_request_bytes", doctor)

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
