"""F-H654 regression: LaTeX commands are handled as whole tokens.

Finding F-H654 (SHWTY hunt229, 2026-12-18): `_LATEX` patterns lacked
word-boundary guards, so a longer command was partially rewritten
(`\\infty` -> `:fty` via the `\\in` rule, `\\middle` via `\\mid`), and the
backslash check afterwards no longer saw the unsupported command. `\\in` was
also folded to the binder colon unconditionally, conflating membership with a
domain annotation, and `$` was stripped anywhere.
"""

from __future__ import annotations

import unittest

from hcsmath.ast_nodes import Eq, ForAll, NatLit, Var
from hcsmath.translator import parse_latex, to_latex


class UnknownCommandsRejected(unittest.TestCase):
    def test_infty(self) -> None:
        with self.assertRaises(ValueError):
            parse_latex(r"n = \infty")

    def test_middle(self) -> None:
        with self.assertRaises(ValueError):
            parse_latex(r"\middle n = 1")

    def test_unknown_command_with_prefix_of_known(self) -> None:
        with self.assertRaises(ValueError):
            parse_latex(r"\forallx n = 1")

    def test_in_without_command_boundary(self) -> None:
        with self.assertRaises(ValueError):
            parse_latex(r"n \infty m")


class MemberShipVsBinder(unittest.TestCase):
    def test_in_outside_quantifier_is_rejected_not_folded(self) -> None:
        # "\in" here is not a binder annotation; it must not become ":".
        with self.assertRaises(ValueError):
            parse_latex(r"n \in 5")

    def test_in_in_quantifier_position_still_works(self) -> None:
        ast = parse_latex(r"\forall n \in \mathbb{N}, n = 1")
        from hcsmath.ast_nodes import canonical_string
        self.assertEqual(canonical_string(ForAll("n", Eq(Var("n"), NatLit(1)))),
                         canonical_string(ast))


class DollarHandling(unittest.TestCase):
    def test_wrapping_dollars_accepted(self) -> None:
        self.assertTrue(parse_latex(r"$n = 1$") is not None)

    def test_stray_dollar_rejected(self) -> None:
        with self.assertRaises(ValueError):
            parse_latex(r"n = $1")

    def test_multiple_dollars_rejected(self) -> None:
        with self.assertRaises(ValueError):
            parse_latex(r"$n = 1$ and $m = 2$")


class GenerationStillRoundTrips(unittest.TestCase):
    def test_quantifier_latex(self) -> None:
        ast = ForAll("n", Eq(Var("n"), NatLit(1)))
        self.assertEqual(to_latex(ast), to_latex(parse_latex(to_latex(ast))))


if __name__ == "__main__":
    unittest.main()
