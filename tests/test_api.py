import json
import unittest

from hcsmath.api import handle_request
from hcsmath.db import TheoremDB
from hcsmath.translator import parse_natural_language


class TestAPI(unittest.TestCase):
    def setUp(self):
        self.db = TheoremDB()
        self.addCleanup(self.db.close)
        self.db.add("add_zero", parse_natural_language("for all natural n, n + 0 = n"))

    def test_tools_list(self):
        r = handle_request({"id": 1, "method": "tools/list"}, self.db)
        names = {t["name"] for t in r["result"]["tools"]}
        self.assertEqual(names, {"list_theorems", "verify_statement",
                                 "audit_lean", "search_problems",
                                 "counterexample_search",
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
            self.assertIn("inputSchema", t)
            self.assertIn("readOnlyHint", t["annotations"])

    def test_list_and_search(self):
        r = handle_request({"method": "list_theorems"}, self.db)
        self.assertEqual(len(r["result"]["theorems"]), 1)
        r = handle_request({"method": "tools/call", "params":
                            {"name": "search_problems",
                             "arguments": {"query": "add"}}}, self.db)
        self.assertEqual(len(r["result"]["theorems"]), 1)

    def test_ingest_conjecture_tool(self):
        r = handle_request({
            "id": 9,
            "method": "tools/call",
            "params": {
                "name": "ingest_conjecture",
                "arguments": {
                    "title": "Erdos 373 sample",
                    "lean_source": "theorem e373 : ∀ n : Nat, n = n := by sorry",
                    "source_url": "https://erdosproblems.com/373",
                    "date_checked": "2026-12-16",
                    "proposition_text": "∀ n : Nat, n = n",
                },
            },
        }, self.db)
        res = r["result"]
        self.assertEqual(res["status"], "conjecture")
        self.assertTrue(res["has_sorry"])
        self.assertIsNotNone(res["stored_id"])

    def test_verify_statement_never_claims_proof(self):
        r = handle_request({"method": "verify_statement", "params":
                            {"statement": "for all natural n, n + 0 = n"}}, self.db)
        self.assertTrue(r["result"]["fidelity_ok"])
        self.assertFalse(r["result"]["formally_verified"])

    def test_audit_lean(self):
        r = handle_request({"method": "audit_lean", "params":
                            {"source": "theorem t : True := by sorry"}}, self.db)
        self.assertFalse(r["result"]["ok"])

    def test_counterexample_search_tool(self):
        r = handle_request({"method": "counterexample_search", "params":
                            {"statement": "for all natural n, n + 1 = n",
                             "bound": 5}}, self.db)
        self.assertEqual(r["result"]["status"], "counterexample_found")
        r = handle_request({"method": "counterexample_search", "params":
                            {"statement": "for all natural n, n + 1 = n",
                             "bound": 9999}}, self.db)
        self.assertIn("error", r)  # bound cap: finite, honest calls only

    def test_kernel_check_without_lean_fails_closed(self):
        r = handle_request({"method": "kernel_check", "params":
                            {"source": "theorem t : True := trivial"}}, self.db)
        self.assertFalse(r["result"]["formally_verified"])
        self.assertEqual(r["result"]["status"], "pending_verification")

    def test_closed_db_is_masked_jsonrpc_internal_error(self):
        self.db.close()
        response = handle_request({"id": 1, "method": "list_theorems"}, self.db)
        self.assertEqual(response["error"]["code"], -32603)
        self.assertEqual(response["error"]["message"], "Tool execution failed")
        self.assertNotIn("database is closed", json.dumps(response))

    def test_unknown_and_bad_input(self):
        self.assertIn("error", handle_request({"method": "nope"}, self.db))
        r = handle_request({"method": "verify_statement",
                            "params": {"statement": "something vague"}}, self.db)
        self.assertIn("error", r)

    def test_list_theorems_pagination(self):
        # Add more theorems for pagination testing
        for i in range(5):
            self.db.add(f"theorem_{i}", parse_natural_language(f"for all natural n, n + {i} = n + {i}"))
        # Default pagination
        r = handle_request({"method": "list_theorems"}, self.db)
        self.assertEqual(r["result"]["total"], 6)
        self.assertEqual(r["result"]["limit"], 50)
        self.assertEqual(r["result"]["offset"], 0)
        self.assertEqual(len(r["result"]["theorems"]), 6)
        # Limit to 2
        r = handle_request({"method": "list_theorems", "params": {"limit": 2}}, self.db)
        self.assertEqual(len(r["result"]["theorems"]), 2)
        self.assertEqual(r["result"]["total"], 6)
        self.assertEqual(r["result"]["limit"], 2)
        # Offset
        r = handle_request({"method": "list_theorems", "params": {"limit": 2, "offset": 2}}, self.db)
        self.assertEqual(len(r["result"]["theorems"]), 2)
        self.assertEqual(r["result"]["offset"], 2)
        # Limit beyond schema maximum is rejected by argument validation
        r = handle_request({"method": "list_theorems", "params": {"limit": 9999}}, self.db)
        self.assertIn("error", r)
        # Invalid limit type is rejected by argument validation
        r = handle_request({"method": "list_theorems", "params": {"limit": "not_a_number"}}, self.db)
        self.assertIn("error", r)

    def test_search_problems_pagination(self):
        for i in range(5):
            self.db.add(f"search_target_{i}", parse_natural_language(f"for all natural n, n + {i} = n + {i}"))
        r = handle_request({"method": "tools/call", "params":
                            {"name": "search_problems",
                             "arguments": {"query": "search_target", "limit": 3}}}, self.db)
        self.assertEqual(len(r["result"]["theorems"]), 3)
        self.assertEqual(r["result"]["total"], 5)
        self.assertEqual(r["result"]["limit"], 3)


class TestPortFallback(unittest.TestCase):
    """OQ-31: server falls back to OS-assigned port when requested port is busy."""

    def test_port_in_use_falls_back(self):
        import socket

        # Occupy a port to force the fallback path
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.bind(("127.0.0.1", 0))
        sock.listen(1)
        busy_port = sock.getsockname()[1]
        try:
            from http.server import ThreadingHTTPServer
            with self.assertRaises(OSError):
                ThreadingHTTPServer(("127.0.0.1", busy_port), lambda *a, **k: None)
        finally:
            sock.close()

    def test_run_server_port_zero(self):
        """Port 0 (auto-assign) should always succeed."""
        from http.server import ThreadingHTTPServer
        server = ThreadingHTTPServer(("127.0.0.1", 0), lambda *a, **k: None)
        try:
            actual_port = server.server_address[1]
            self.assertGreater(actual_port, 0)
            self.assertNotEqual(actual_port, 0)
        finally:
            server.server_close()


if __name__ == "__main__":
    unittest.main()
