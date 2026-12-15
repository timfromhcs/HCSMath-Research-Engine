"""Wave 5: implication / exists / divides (already present, pinned here)
plus sum notation (new: AST ``Sum``, translator, fidelity hash)."""
import unittest

from hcsmath.ast_nodes import (BinOp, Divides, Eq, Exists, ForAll, Implies,
                               NatLit, Sum, Var, canonical_string,
                               free_variables, from_json, proposition_hash,
                               to_json)
from hcsmath.counterexample import evaluate
from hcsmath.fidelity import check_fidelity
from hcsmath.translator import (parse_latex, parse_lean,
                                parse_natural_language, to_latex, to_lean,
                                to_natural_language)

SUM_N = Sum("i", NatLit(1), Var("n"), Var("i"))


class TestImplicationWave5(unittest.TestCase):
    def test_arrow_forms(self):
        expected = Implies(Eq(Var("n"), Var("n")), Eq(Var("n"), NatLit(0)))
        self.assertEqual(parse_lean("n = n → n = 0"), expected)
        self.assertEqual(parse_lean("n = n -> n = 0"), expected)
        self.assertEqual(parse_lean("n = n implies n = 0"), expected)
        self.assertEqual(parse_natural_language("n equals n implies n equals 0"),
                         expected)
        self.assertEqual(parse_latex(r"n = n \implies n = 0"), expected)
        self.assertEqual(parse_latex(r"n = n \Rightarrow n = 0"), expected)

    def test_right_associative_and_roundtrips(self):
        ast = parse_lean("n = 0 → n = 1 → n = 2")
        self.assertIsInstance(ast.right, Implies)
        self.assertEqual(parse_lean(to_lean(ast)), ast)
        self.assertEqual(parse_latex(to_latex(ast)), ast)
        self.assertEqual(parse_natural_language(to_natural_language(ast)), ast)
        self.assertIn("→", to_lean(ast))
        self.assertIn(r"\implies", to_latex(ast))
        self.assertIn("implies", to_natural_language(ast))


class TestExistsAndDividesWave5(unittest.TestCase):
    def test_exists_forms_and_roundtrips(self):
        expected = Exists("m", Divides(Var("m"), Var("n")))
        self.assertEqual(parse_lean("∃ m : Nat, m ∣ n"), expected)
        self.assertEqual(parse_lean("exists m : Nat, m | n"), expected)
        self.assertEqual(
            parse_natural_language(
                "there exists a natural m such that m divides n"), expected)
        self.assertEqual(parse_latex(r"\exists m \in \mathbb{N}, m \mid n"),
                         expected)
        for gen, parse in ((to_lean, parse_lean), (to_latex, parse_latex),
                           (to_natural_language, parse_natural_language)):
            self.assertEqual(parse(gen(expected)), expected, gen.__name__)

    def test_divides_forms(self):
        expected = Divides(NatLit(2), Var("n"))
        self.assertEqual(parse_lean("2 ∣ n"), expected)
        self.assertEqual(parse_lean("2 | n"), expected)
        self.assertEqual(parse_natural_language("2 divides n"), expected)
        self.assertEqual(parse_latex(r"2 \mid n"), expected)
        self.assertEqual(to_lean(expected), "2 ∣ n")

    def test_fidelity_detects_divisor_and_quantifier_change(self):
        ast = Exists("m", Divides(Var("m"), Var("n")))
        self.assertTrue(check_fidelity(ast, to_lean(ast)).ok)
        self.assertFalse(check_fidelity(ast, "∃ m : Nat, n ∣ m").ok)
        self.assertFalse(check_fidelity(ast, "∀ m : Nat, m ∣ n").ok)


class TestSumWave5(unittest.TestCase):
    def test_ast_canonical_hash_json_free_vars(self):
        self.assertEqual(canonical_string(SUM_N), "(sum i (nat 1) n i)")
        self.assertEqual(from_json(to_json(SUM_N)), SUM_N)
        self.assertEqual(free_variables(Eq(SUM_N, Var("n"))), {"n"})
        other = Sum("i", NatLit(1), Var("m"), Var("i"))
        self.assertNotEqual(proposition_hash(SUM_N), proposition_hash(other))
        with self.assertRaises(ValueError):
            Sum("1bad", NatLit(1), Var("n"), Var("i"))

    def test_parse_lean_and_symbolic_forms(self):
        expected = Eq(SUM_N, Var("n"))
        self.assertEqual(parse_lean("∑ i ∈ Finset.Icc (1) (n), i = n"), expected)
        self.assertEqual(parse_lean("sum i = 1 to n, i = n"), expected)
        self.assertEqual(parse_lean("∑_{i=1}^{n} i = n"), expected)

    def test_generation_and_roundtrips(self):
        ast = Eq(SUM_N, BinOp("*", Var("n"), Var("n")))
        self.assertEqual(to_lean(ast), "∑ i ∈ Finset.Icc (1) (n), i = n * n")
        self.assertEqual(to_latex(ast), r"\sum_{i=1}^{n} i = n \cdot n")
        self.assertEqual(parse_lean(to_lean(ast)), ast)
        self.assertEqual(parse_latex(to_latex(ast)), ast)
        self.assertEqual(parse_natural_language(to_natural_language(ast)), ast)

    def test_parse_latex_and_natural_language(self):
        expected = Eq(SUM_N, Var("n"))
        self.assertEqual(parse_latex(r"\sum_{i=1}^{n} i = n"), expected)
        self.assertEqual(parse_latex(r"\sum_{i = 1}^{n + 1} i = n"),
                         Eq(Sum("i", NatLit(1),
                                BinOp("+", Var("n"), NatLit(1)), Var("i")),
                            Var("n")))
        self.assertEqual(
            parse_natural_language(
                "the sum of i for i from 1 to n equals n"), expected)

    def test_sum_embedded_in_binop_roundtrips(self):
        ast = Eq(BinOp("+", SUM_N, NatLit(1)), Var("n"))
        self.assertEqual(parse_lean(to_lean(ast)), ast)
        self.assertEqual(parse_latex(to_latex(ast)), ast)
        self.assertEqual(parse_natural_language(to_natural_language(ast)), ast)

    def test_fidelity_sum(self):
        ast = Eq(SUM_N, Var("n"))
        report = check_fidelity(ast, to_lean(ast))
        self.assertTrue(report.ok)
        self.assertEqual(report.original_hash, report.lean_hash)
        changed = check_fidelity(ast, "∑ i ∈ Finset.Icc (1) (m), i = n")
        self.assertFalse(changed.ok)
        self.assertTrue(any("upper" in d for d in changed.differences),
                        changed.differences)
        self.assertFalse(
            check_fidelity(ast, "∑ i ∈ Finset.Icc (1) (n), i * i = n").ok)

    def test_evaluate_sum_bounded(self):
        self.assertEqual(evaluate(Sum("i", NatLit(1), NatLit(4), Var("i")), {}), 10)
        self.assertEqual(evaluate(Sum("i", NatLit(5), NatLit(4), Var("i")), {}), 0)
        with self.assertRaises(ValueError):
            evaluate(Sum("i", NatLit(0), NatLit(10 ** 9), Var("i")), {})

    def test_unsupported_sum_forms_raise(self):
        for bad in ("∑ i, i = n", "sum i, i = n",
                    "∑ i ∈ Finset.range n, i = n"):
            with self.assertRaises(ValueError, msg=bad):
                parse_lean(bad)
        with self.assertRaises(ValueError):
            parse_latex(r"\sum_i i = n")

    def test_combined_statement(self):
        ast = parse_lean(
            "∀ n : Nat, (∃ m : Nat, m ∣ n) → "
            "(∑ i ∈ Finset.Icc (1) (n), i) = n")
        self.assertIsInstance(ast, ForAll)
        self.assertIsInstance(ast.body, Implies)
        self.assertTrue(check_fidelity(ast, to_lean(ast)).ok)
        self.assertEqual(parse_latex(to_latex(ast)), ast)


if __name__ == "__main__":
    unittest.main()
