import json
import os
import subprocess
import sys
import unittest
from pathlib import Path

from hcsmath.db import TheoremDB
from hcsmath.mcp_server import handle_message
from hcsmath.translator import parse_natural_language

ROOT = Path(__file__).resolve().parent.parent


def _msg(method, params=None, rid=1):
    m = {"jsonrpc": "2.0", "method": method}
    if rid is not None:
        m["id"] = rid
    if params is not None:
        m["params"] = params
    return m


class TestMCPInProcess(unittest.TestCase):
    def setUp(self):
        self.db = TheoremDB()
        self.addCleanup(self.db.close)
        self.db.add("add_zero", parse_natural_language("for all natural n, n + 0 = n"))

    def test_initialize(self):
        r = handle_message(_msg("initialize", {"protocolVersion": "2025-11-25"}), self.db)
        self.assertEqual(r["result"]["protocolVersion"], "2025-11-25")
        self.assertEqual(r["result"]["serverInfo"]["name"], "hcsmath")
        self.assertIn("tools", r["result"]["capabilities"])

    def test_initialize_negotiates_2026_07_28(self):
        # Q-V17-39: dual protocol version support.
        r = handle_message(_msg("initialize", {"protocolVersion": "2026-07-28"}), self.db)
        self.assertEqual(r["result"]["protocolVersion"], "2026-07-28")

    def test_initialize_unknown_version_falls_back(self):
        # Unknown protocol versions fall back to the default (2025-11-25).
        r = handle_message(_msg("initialize", {"protocolVersion": "1999-01-01"}), self.db)
        self.assertEqual(r["result"]["protocolVersion"], "2025-11-25")

    def test_initialize_no_version_defaults(self):
        r = handle_message(_msg("initialize", {}), self.db)
        self.assertEqual(r["result"]["protocolVersion"], "2025-11-25")

    def test_tools_call_with_meta_field_accepted(self):
        # Q-V17-39: 2026-07-28 stateless _meta field must be accepted
        # without error on both protocol versions.
        for _version in ("2025-11-25", "2026-07-28"):
            r = handle_message(_msg("tools/call", {
                "name": "search_problems",
                "arguments": {"query": "add"},
                "_meta": {"progressToken": "abc123"},
            }), self.db)
            self.assertNotIn("error", r)
            self.assertFalse(r["result"]["isError"])

    def test_notification_no_reply(self):
        self.assertIsNone(handle_message(
            _msg("notifications/initialized", rid=None), self.db))

    def test_tools_list_matches_registry(self):
        r = handle_message(_msg("tools/list"), self.db)
        names = {t["name"] for t in r["result"]["tools"]}
        self.assertEqual(names, {"list_theorems", "verify_statement", "audit_lean",
                                 "search_problems", "counterexample_search",
                                 "counterexample_search_z3",
                                 "kernel_check", "axiom_audit",
                                 "repl_probe", "llm_propose", "repl_search",
                                 "ingest_conjecture", "symbolic_diff",
                                 "numeric_eval", "plot_samples",
                                 "symbolic_simplify", "symbolic_integrate",
                                 "taylor_series", "polynomial_info",
                                 "numeric_solve", "expression_equiv",
                                 "matrix_ops", "number_theory", "so_rsi_report"})
        for t in r["result"]["tools"]:
            self.assertEqual(t["inputSchema"]["type"], "object")

    def test_tools_call_structured_and_text(self):
        r = handle_message(_msg("tools/call", {
            "name": "search_problems", "arguments": {"query": "add"}}), self.db)
        res = r["result"]
        self.assertFalse(res["isError"])
        self.assertEqual(len(res["structuredContent"]["theorems"]), 1)
        self.assertEqual(res["content"][0]["type"], "text")
        # text payload mirrors structured result, never upgrades it
        self.assertEqual(json.loads(res["content"][0]["text"]),
                         res["structuredContent"])

    def test_verify_statement_never_verified_over_mcp(self):
        r = handle_message(_msg("tools/call", {
            "name": "verify_statement",
            "arguments": {"statement": "for all natural n, n + 0 = n"}}), self.db)
        self.assertFalse(r["result"]["structuredContent"]["formally_verified"])

    def test_unknown_tool_is_error(self):
        r = handle_message(_msg("tools/call", {
            "name": "prove_everything", "arguments": {}}), self.db)
        self.assertTrue(r["result"]["isError"])

    def test_unknown_method(self):
        r = handle_message(_msg("frobnicate"), self.db)
        self.assertEqual(r["error"]["code"], -32601)


class TestMCPStdio(unittest.TestCase):
    def test_stdio_handshake_and_tools(self):
        env = dict(os.environ)
        env["PYTHONPATH"] = str(ROOT / "src")
        requests = [
            {"jsonrpc": "2.0", "id": 1, "method": "initialize",
             "params": {"protocolVersion": "2025-11-25"}},
            {"jsonrpc": "2.0", "method": "notifications/initialized"},
            {"jsonrpc": "2.0", "id": 2, "method": "tools/list"},
            {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {
                "name": "audit_lean",
                "arguments": {"source": "theorem t : True := by sorry"}}},
        ]
        payload = "".join(json.dumps(m) + "\n" for m in requests)
        proc = subprocess.run(
            [sys.executable, "-m", "hcsmath.mcp_server"],
            input=payload, capture_output=True, text=True, timeout=30,
            cwd=str(ROOT), env=env)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        lines = [l for l in proc.stdout.splitlines() if l.strip()]
        self.assertEqual(len(lines), 3)  # notification gets no reply
        replies = [json.loads(l) for l in lines]
        self.assertEqual(replies[0]["result"]["serverInfo"]["name"], "hcsmath")
        names = {t["name"] for t in replies[1]["result"]["tools"]}
        self.assertIn("kernel_check", names)
        self.assertFalse(replies[2]["result"]["structuredContent"]["ok"])

    def test_unterminated_oversized_line_is_bounded(self):
        import io

        from hcsmath.mcp_server import MAX_DISCARD_CHUNKS, serve_stdio
        from hcsmath.transport import MAX_REQUEST_BYTES

        class EndlessNoNewline:
            def __init__(self):
                self.reads = 0

            def readline(self, size=-1):
                self.reads += 1
                return b"a" * min(size, MAX_REQUEST_BYTES + 1)

        src = EndlessNoNewline()
        out = io.StringIO()
        with TheoremDB() as db:
            serve_stdio(db, stdin=src, stdout=out)
        self.assertLessEqual(src.reads, MAX_DISCARD_CHUNKS + 2)
        reply = json.loads(out.getvalue().strip())
        self.assertEqual(reply["error"]["code"], -32600)


if __name__ == "__main__":
    unittest.main()
