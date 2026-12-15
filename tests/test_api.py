import unittest
from hcsmath.api import handle_request
from hcsmath.db import TheoremDB
from hcsmath.translator import parse_natural_language

class TestAPI(unittest.TestCase):
    def setUp(self):
        self.db = TheoremDB()
        self.db.add("add_zero", parse_natural_language("for all natural n, n + 0 = n"))

    def test_tools_list(self):
        r = handle_request({"id": 1, "method": "tools/list"}, self.db)
        names = {t["name"] for t in r["result"]["tools"]}
        self.assertEqual(names, {"list_theorems", "verify_statement",
                                 "audit_lean", "search_problems"})

    def test_list_and_search(self):
        r = handle_request({"method": "list_theorems"}, self.db)
        self.assertEqual(len(r["result"]["theorems"]), 1)
        r = handle_request({"method": "tools/call", "params":
                            {"name": "search_problems",
                             "arguments": {"query": "add"}}}, self.db)
        self.assertEqual(len(r["result"]["theorems"]), 1)

    def test_verify_statement_never_claims_proof(self):
        r = handle_request({"method": "verify_statement", "params":
                            {"statement": "for all natural n, n + 0 = n"}}, self.db)
        self.assertTrue(r["result"]["fidelity_ok"])
        self.assertFalse(r["result"]["formally_verified"])

    def test_audit_lean(self):
        r = handle_request({"method": "audit_lean", "params":
                            {"source": "theorem t : True := by sorry"}}, self.db)
        self.assertFalse(r["result"]["ok"])

    def test_unknown_and_bad_input(self):
        self.assertIn("error", handle_request({"method": "nope"}, self.db))
        r = handle_request({"method": "verify_statement",
                            "params": {"statement": "something vague"}}, self.db)
        self.assertIn("error", r)

if __name__ == "__main__":
    unittest.main()
