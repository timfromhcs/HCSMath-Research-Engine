"""Q-V20-12 residual translator fixes (from lead-hunt26-fh31 inspection).

1. LaTeX exponent braces: `to_latex` must emit `x^{10}` (unbraced `x^10`
   renders as x-superscript-1 then 0) and `parse_latex` must accept the
   braced form so the round-trip stays closed.
2. Bracket-free deep chains: `not not ... n = n` bypasses the bracket
   pre-scan; a RecursionError in the parser must surface as the same
   clean ValueError as the post-parse depth cap.
"""
from __future__ import annotations

import unittest

from hcsmath.translator import (
    parse_latex,
    parse_lean,
    parse_natural_language,
    to_latex,
)


class TestLatexExponentBraces(unittest.TestCase):
    def test_multi_digit_exponent_is_braced(self):
        ast = parse_lean("forall n : Nat, n ^ 10 = n ^ 10")
        self.assertEqual(to_latex(ast), r"\forall n \in \mathbb{N}, n^{10} = n^{10}")

    def test_braced_exponent_roundtrips(self):
        for text in ("forall n : Nat, n ^ 10 = n ^ 10",
                     "forall n : Nat, (n ^ 2) ^ 10 = n ^ 20",
                     "x ^ 2 = x * x"):
            ast = parse_lean(text)
            latex = to_latex(ast)
            self.assertEqual(to_latex(parse_latex(latex)), latex, text)

    def test_parse_latex_accepts_braced_superscript(self):
        self.assertEqual(to_latex(parse_latex(r"x^{10} = x^{10}")),
                         r"x^{10} = x^{10}")


class TestBracketFreeDeepChain(unittest.TestCase):
    def test_natural_language_deep_not_chain_is_clean_and_tagged(self):
        # ValueError for API/MCP boundaries AND RecursionError for the
        # hunt.py F-H16 exit-3 resource-limit contract.
        with self.assertRaises(ValueError) as ctx:
            parse_natural_language("not " * 1000 + "n = n")
        self.assertIsInstance(ctx.exception, RecursionError)
        self.assertIn("statement nesting too deep", str(ctx.exception))

    def test_lean_deep_not_chain_is_clean_and_tagged(self):
        with self.assertRaises(ValueError) as ctx:
            parse_lean("¬ " * 1000 + "n = n")
        self.assertIsInstance(ctx.exception, RecursionError)

    def test_reasonable_chain_still_parses(self):
        ast = parse_natural_language("not not n = n")
        self.assertIsNotNone(ast)


if __name__ == "__main__":
    unittest.main()
