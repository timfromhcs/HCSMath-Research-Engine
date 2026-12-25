"""F-H658 regression: the Z3 path applies the same AST guards as the engine.

Finding F-H658 (SHWTY hunt231, 2026-12-18): `z3_counterexample_search` never
called the position validation the Python engine applies, and it accepted an
expression root, so a `Var`/`BinOp`/`NatLit` reached `z3.Not(formula)` as an Int
term and could produce a nonsense "counterexample" for something that is not a
statement at all.
"""

from __future__ import annotations

import unittest

try:  # optional dependency
    import z3  # noqa: F401
    HAVE_Z3 = True
except Exception:  # pragma: no cover
    HAVE_Z3 = False

from hcsmath.ast_nodes import (
    And,
    BinOp,
    Eq,
    ForAll,
    Implies,
    Le,
    NatLit,
    Not,
    Sum,
    Var,
)
from hcsmath.z3backend import z3_counterexample_search


@unittest.skipUnless(HAVE_Z3, "z3-solver not installed")
class Z3AstGuards(unittest.TestCase):
    def test_expression_roots_rejected(self) -> None:
        for node in (Var("x"), NatLit(0), BinOp("+", Var("x"), NatLit(1)),
                     Sum("i", NatLit(0), NatLit(2), Var("i"))):
            with self.subTest(node=type(node).__name__):
                with self.assertRaises(ValueError):
                    z3_counterexample_search(node, bound=3)

    def test_statement_root_accepted(self) -> None:
        r = z3_counterexample_search(Eq(Var("x"), NatLit(1)), bound=3)
        self.assertIn(r.status, {"counterexample_found", "none_within_bound",
                                 "unknown"})

    def test_prop_in_expression_position_rejected(self) -> None:
        # A statement used where an arithmetic expression belongs.
        bad = Eq(And(Eq(Var("x"), NatLit(1)), Eq(Var("y"), NatLit(0))),
                 NatLit(0))
        with self.assertRaises(ValueError):
            z3_counterexample_search(bad, bound=2)

    def test_negation_and_implication_still_work(self) -> None:
        for stmt in (Not(Eq(Var("x"), NatLit(0))),
                     Implies(Eq(Var("x"), NatLit(1)), Eq(Var("y"), NatLit(1))),
                     ForAll("x", Le(Var("x"), NatLit(2)))):
            with self.subTest(node=type(stmt).__name__):
                r = z3_counterexample_search(stmt, bound=2)
                self.assertIn(r.status, {"counterexample_found",
                                         "none_within_bound", "unknown"})


if __name__ == "__main__":
    unittest.main()
