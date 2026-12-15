"""Wave 7: >= / > relations, canonicalised by swapping sides.

``a >= b`` parses to the same AST as ``b <= a`` (and ``a > b`` as
``b < a``), so proposition hashes and fidelity checks treat the two
spellings as the identical proposition -- which they are.
"""
import unittest

from hcsmath.ast_nodes import Le, Lt, Var, proposition_hash
from hcsmath.translator import (parse_latex, parse_lean,
                                parse_natural_language, to_lean)


class TestGreaterEqualWave7(unittest.TestCase):
    def test_symbolic_forms_canonicalise(self):
        expected = Le(Var("b"), Var("a"))
        self.assertEqual(parse_lean("a >= b"), expected)
        self.assertEqual(parse_lean("a ≥ b"), expected)
        self.assertEqual(parse_lean("b <= a"), expected)
        self.assertEqual(parse_lean("a > b"), Lt(Var("b"), Var("a")))
        self.assertEqual(parse_lean("b < a"), Lt(Var("b"), Var("a")))

    def test_hash_identical_for_swapped_spelling(self):
        self.assertEqual(proposition_hash(parse_lean("a >= b")),
                         proposition_hash(parse_lean("b ≤ a")))
        self.assertNotEqual(proposition_hash(parse_lean("a >= b")),
                            proposition_hash(parse_lean("a <= b")))

    def test_latex_and_nl(self):
        self.assertEqual(parse_latex(r"a \ge b"), Le(Var("b"), Var("a")))
        self.assertEqual(parse_latex(r"a \geq b"), Le(Var("b"), Var("a")))
        self.assertEqual(parse_latex(r"a \gt b"), Lt(Var("b"), Var("a")))
        self.assertEqual(
            parse_natural_language("n is greater than or equal to m"),
            Le(Var("m"), Var("n")))
        self.assertEqual(parse_natural_language("n is greater than m"),
                         Lt(Var("m"), Var("n")))

    def test_generation_is_canonical(self):
        self.assertEqual(to_lean(parse_lean("a >= b")), "b ≤ a")
        self.assertEqual(to_lean(parse_lean("a > b")), "b < a")

    def test_quantified(self):
        ast = parse_lean("∀ n : Nat, n + 1 > n")
        self.assertEqual(to_lean(ast), "∀ n : Nat, n < n + 1")


if __name__ == "__main__":
    unittest.main()
