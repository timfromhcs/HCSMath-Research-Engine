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
                                 "ingest_conjecture"})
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

    def test_unknown_and_bad_input(self):
        self.assertIn("error", handle_request({"method": "nope"}, self.db))
        r = handle_request({"method": "verify_statement",
                            "params": {"statement": "something vague"}}, self.db)
        self.assertIn("error", r)

if __name__ == "__main__":
    unittest.main()
