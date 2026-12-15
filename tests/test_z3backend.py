import importlib.util
import unittest

from hcsmath.api import handle_request
from hcsmath.counterexample import evaluate
from hcsmath.db import TheoremDB
from hcsmath.translator import parse_natural_language

HAS_Z3 = importlib.util.find_spec("z3") is not None


@unittest.skipUnless(HAS_Z3, "optional z3-solver not installed")
class TestZ3Backend(unittest.TestCase):
    def search(self, text, bound=20, **kw):
        from hcsmath.z3backend import z3_counterexample_search
        return z3_counterexample_search(parse_natural_language(text),
                                        bound=bound, **kw)

    def test_false_statement_model_reverified(self):
        stmt = parse_natural_language("for all natural n, n + 1 = n")
        from hcsmath.z3backend import z3_counterexample_search
        r = z3_counterexample_search(stmt, bound=20)
        self.assertEqual(r.status, "counterexample_found")
        self.assertFalse(evaluate(stmt.body, r.counterexample, 20))

    def test_true_statement_none_within_bound(self):
        r = self.search("for all natural n, n + 0 = n")
        self.assertEqual(r.status, "none_within_bound")

    def test_truncated_subtraction_semantics(self):
        # Lean Nat: 4 - 5 = 0 (truncated), so this forall holds within bound
        r = self.search("for all natural n, 4 - 5 = 0")
        self.assertEqual(r.status, "none_within_bound")
        # ...while 4 - 5 = 1 is false everywhere
        r2 = self.search("for all natural n, 4 - 5 = 1")
        self.assertEqual(r2.status, "counterexample_found")

    def test_divides_semantics(self):
        r = self.search("for all natural n, 2 divides n * 2")
        self.assertEqual(r.status, "none_within_bound")

    def test_prime_unsupported_fails_closed(self):
        with self.assertRaises(ValueError):
            self.search("for all natural n, n is prime")

    def test_bound_cap(self):
        with self.assertRaises(ValueError):
            self.search("for all natural n, n = n", bound=5000)

    def test_via_api_tool(self):
        db = TheoremDB()
        r = handle_request({"method": "counterexample_search_z3", "params": {
            "statement": "for all natural n, n + 1 = n", "bound": 10}}, db)
        self.assertEqual(r["result"]["status"], "counterexample_found")


@unittest.skipIf(HAS_Z3, "z3 installed")
class TestZ3Missing(unittest.TestCase):
    def test_api_tool_reports_missing_dependency_as_error(self):
        db = TheoremDB()
        r = handle_request({"method": "counterexample_search_z3", "params": {
            "statement": "for all natural n, n = n"}}, db)
        self.assertIn("error", r)


if __name__ == "__main__":
    unittest.main()
