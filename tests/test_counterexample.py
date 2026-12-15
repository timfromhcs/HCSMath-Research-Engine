import unittest
from hcsmath.counterexample import evaluate, search_counterexample
from hcsmath.translator import parse_natural_language

class TestCounterexample(unittest.TestCase):
    def test_counterexample_found(self):
        ast = parse_natural_language("for all natural n, n + 1 = n")
        r = search_counterexample(ast, bound=10)
        self.assertEqual(r.status, "counterexample_found")
        self.assertEqual(r.counterexample, {"n": 0})

    def test_none_within_bound_is_not_proof(self):
        ast = parse_natural_language("for all natural n, n + 0 = n")
        r = search_counterexample(ast, bound=20)
        self.assertEqual(r.status, "none_within_bound")
        self.assertIn("not a proof", r.note)
        self.assertEqual(r.checked, 21)

    def test_free_vars_and_prime(self):
        ast = parse_natural_language("n is prime")
        r = search_counterexample(ast, bound=5)
        self.assertEqual(r.counterexample, {"n": 0})

    def test_nat_truncated_subtraction(self):
        ast = parse_natural_language("for all natural n, n - 1 <= n")
        self.assertEqual(search_counterexample(ast, 10).status, "none_within_bound")

    def test_evaluate_divides_zero(self):
        from hcsmath.ast_nodes import Divides, NatLit
        self.assertTrue(evaluate(Divides(NatLit(0), NatLit(0)), {}))
        self.assertFalse(evaluate(Divides(NatLit(0), NatLit(3)), {}))

if __name__ == "__main__":
    unittest.main()
