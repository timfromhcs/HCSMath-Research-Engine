import unittest
from hcsmath.ast_nodes import (BinOp, Eq, ForAll, NatLit, Prime, Var,
                               canonical_string, from_json, proposition_hash, to_json)
from hcsmath.translator import (parse_latex, parse_lean, parse_natural_language,
                                to_latex, to_lean, to_natural_language)

class TestTranslator(unittest.TestCase):
    def test_nl_forall(self):
        ast = parse_natural_language("for all natural n, n + 0 = n")
        self.assertEqual(ast, ForAll("n", Eq(BinOp("+", Var("n"), NatLit(0)), Var("n"))))
        self.assertEqual(to_lean(ast), "∀ n : Nat, n + 0 = n")

    def test_roundtrips(self):
        for text in ["for all natural n, n + 0 = n",
                     "there exists a natural n such that n * n = 4",
                     "for all natural n, 2 divides n * 2",
                     "for all natural n, n is prime",
                     "for all natural n, n <= n + 1"]:
            ast = parse_natural_language(text)
            self.assertEqual(parse_lean(to_lean(ast)), ast, text)
            self.assertEqual(parse_latex(to_latex(ast)), ast, text)

    def test_latex(self):
        ast = parse_latex(r"\forall n \in \mathbb{N}, n \le n + 1")
        self.assertEqual(to_lean(ast), "∀ n : Nat, n ≤ n + 1")
        ast2 = parse_latex(r"\exists n \in \mathbb{N}, 2 \mid n")
        self.assertIn("∣", to_lean(ast2))

    def test_prime_lean(self):
        self.assertEqual(parse_lean("∀ n : Nat, Nat.Prime (n)"),
                         ForAll("n", Prime(Var("n"))))

    def test_json_and_hash(self):
        ast = parse_natural_language("for all natural n, n ^ 2 = n * n")
        self.assertEqual(from_json(to_json(ast)), ast)
        self.assertEqual(len(proposition_hash(ast)), 64)
        self.assertIn("forall n:Nat", canonical_string(ast))

    def test_nl_generation(self):
        ast = parse_natural_language("for all natural n, n + 0 = n")
        self.assertEqual(parse_natural_language(to_natural_language(ast)), ast)

    def test_multibinder_and_not_equal_roundtrip(self):
        # F-H2 (helper hunt round 1): multi-binder quantifiers.
        ast = parse_lean("∀ n i j : Nat, 2 ≤ i → i < j → 2 ^ i ≤ n")
        self.assertEqual(parse_lean(to_lean(ast)), ast)
        ast2 = parse_lean("∀ d : Nat, d ≠ 2 → d ≤ d + 1")
        self.assertEqual(parse_lean(to_lean(ast2)), ast2)

    def test_hunt30_fh36_fh37(self):
        # Auditor F-H36/F-H37 (hunt30): Powerful round-trips in
        # LaTeX/NL, LaTeX exponents braced, And/Or NL refused,
        # bracket-free deep chains are clean ValueErrors.
        ast = parse_lean("Nat.Powerful (n + 1)")
        self.assertEqual(parse_latex(to_latex(ast)), ast)
        self.assertEqual(parse_natural_language(to_natural_language(ast)), ast)
        ast2 = parse_lean("n ^ 10 = 1")
        self.assertIn("^{10}", to_latex(ast2))
        self.assertEqual(parse_latex(to_latex(ast2)), ast2)
        ast3 = parse_lean("n ^ (b + c) = 1")
        self.assertEqual(parse_latex(to_latex(ast3)), ast3)
        with self.assertRaises(ValueError):
            to_natural_language(parse_lean("(n = 1) ∧ (m = 2)"))
        with self.assertRaises(ValueError):
            parse_lean("not " * 2000 + "(x = 1)")
        with self.assertRaises(ValueError):
            parse_lean("forall n : Nat, " * 300 + "n = n")

    def test_powerful_predicate_registry(self):
        # F-H3 registry entry: Powerful n parses, round-trips, evaluates.
        from hcsmath.counterexample import evaluate, search_counterexample
        from hcsmath.ast_nodes import Powerful, NatLit
        ast = parse_lean("∀ n : Nat, Powerful n")
        self.assertEqual(parse_lean(to_lean(ast)), ast)
        ast2 = parse_lean("¬ ∃ n : Nat, Powerful n ∧ Powerful (n + 1) ∧ Powerful (n + 2)")
        self.assertEqual(parse_lean(to_lean(ast2)), ast2)
        self.assertTrue(evaluate(Powerful(NatLit(36)), {}))
        self.assertFalse(evaluate(Powerful(NatLit(12)), {}))
        self.assertTrue(evaluate(Powerful(NatLit(1)), {}))
        res = search_counterexample(ast2, bound=30)
        self.assertIn(res.status, ("none_within_bound", "counterexample_found"))

    def test_unknown_predicate_error_is_clear(self):
        # F-H3: defined predicates must not yield misleading relation errors.
        with self.assertRaises(ValueError) as ctx:
            parse_lean("∀ n : Nat, Nat.Prime n ∧ Blah n")
        self.assertIn("unsupported predicate", str(ctx.exception))

    def test_unsupported_raises(self):
        for bad in ["the Riemann hypothesis is true", "for all real x, x = x",
                    "n + = n", "", "for all natural n, n = n and n = n"]:
            with self.assertRaises(ValueError, msg=bad):
                parse_natural_language(bad)
        with self.assertRaises(ValueError):
            parse_latex(r"\forall n, \sqrt{n} = n")
        with self.assertRaises(ValueError):
            parse_lean("∀ n : Int, n = n")

if __name__ == "__main__":
    unittest.main()
