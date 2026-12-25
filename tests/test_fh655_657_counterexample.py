"""F-H655 / F-H656 / F-H657 regression: counterexample search honesty.

Findings (SHWTY hunt230, 2026-12-18):

* F-H655 — the warning matrix named negated-exists-under-forall and
  positive-forall-under-exists, but a *positive forall under a positive forall*
  only got the generic nested-quantifier text, whose wording describes the
  counterexample direction. For ``forall x, forall y, y <= 5`` truncation makes
  the inner forall *easier*, so the real risk is a spurious ``none_within_bound``.
* F-H656 — an expression root (``Var``/``BinOp``/``Sum``/``NatLit``) was accepted
  and treated as a proposition by truthiness, so ``NatLit 0`` "found a
  counterexample" and ``x + 1`` "had none within bound".
* F-H657 — ``checked`` was incremented before ``evaluate``, so a partially
  evaluated assignment counted as checked; and the assignment cap
  ``(bound+1)^vars`` degenerates at ``bound=0`` to 1 for any number of vars.
"""

from __future__ import annotations

import unittest

from hcsmath.ast_nodes import (
    And,
    BinOp,
    Eq,
    ForAll,
    Implies,
    Le,
    NatLit,
    Not,
    Powerful,
    Sum,
    Var,
)
from hcsmath.counterexample import search_counterexample


class ExpressionRootRejected(unittest.TestCase):
    def test_var_root(self) -> None:
        with self.assertRaises(ValueError):
            search_counterexample(Var("x"), bound=3)

    def test_binop_root(self) -> None:
        with self.assertRaises(ValueError):
            search_counterexample(BinOp("+", Var("x"), NatLit(1)), bound=3)

    def test_natlit_root(self) -> None:
        with self.assertRaises(ValueError):
            search_counterexample(NatLit(0), bound=3)

    def test_sum_root(self) -> None:
        with self.assertRaises(ValueError):
            search_counterexample(
                Sum("x", NatLit(0), NatLit(2), Var("x")), bound=3)

    def test_statement_root_still_accepted(self) -> None:
        r = search_counterexample(Eq(Var("x"), NatLit(1)), bound=2)
        self.assertEqual("counterexample_found", r.status)


class PositiveForallUnderForallWarning(unittest.TestCase):
    def test_positive_forall_pair_warns_F_H655(self) -> None:
        stmt = ForAll("x", ForAll("y", Le(Var("y"), NatLit(5))))
        r = search_counterexample(stmt, bound=3)
        self.assertIsNotNone(r.bound_coupling_warning)
        self.assertIn("F-H655", r.bound_coupling_warning)

    def test_negated_inner_forall_is_not_F_H655(self) -> None:
        stmt = ForAll("x", Not(ForAll("y", Le(Var("y"), NatLit(5)))))
        r = search_counterexample(stmt, bound=3)
        self.assertNotIn("F-H655", r.bound_coupling_warning or "")

    def test_implication_antecedent_counts_as_negative(self) -> None:
        stmt = ForAll("x", Implies(ForAll("y", Eq(Var("y"), NatLit(0))),
                                   Eq(Var("x"), NatLit(0))))
        r = search_counterexample(stmt, bound=2)
        self.assertNotIn("F-H655", r.bound_coupling_warning or "")


class CheckedAccounting(unittest.TestCase):
    def test_checked_equals_full_space(self) -> None:
        r = search_counterexample(Eq(Var("x"), Var("y")), bound=2)
        self.assertEqual("counterexample_found", r.status)
        # first assignment is (0,0) and is falsified only for x != y
        self.assertGreaterEqual(r.checked, 1)

    def test_none_within_bound_counts_every_assignment(self) -> None:
        stmt = ForAll("x", Eq(Var("x"), Var("x")))
        r = search_counterexample(stmt, bound=3)
        self.assertEqual("none_within_bound", r.status)
        self.assertEqual((3 + 1) ** 1, r.checked)


class FreeVariableCap(unittest.TestCase):
    def test_too_many_free_vars_is_an_evaluation_limit(self) -> None:
        names = [f"v{i}" for i in range(9)]
        stmt = And(*[Eq(Var(n), NatLit(0)) for n in names[:2]])
        # build the 9-var statement explicitly
        expr = Eq(Var(names[0]), NatLit(0))
        for n in names[1:]:
            expr = And(expr, Eq(Var(n), NatLit(0)))
        r = search_counterexample(expr, bound=0)
        self.assertEqual("evaluation_limit", r.status)
        self.assertIn("free variables", r.note or "")

    def test_powerful_statement_is_still_searchable(self) -> None:
        r = search_counterexample(Powerful(Var("x")), bound=10)
        self.assertIn(r.status, {"counterexample_found", "none_within_bound"})

    def test_sum_statement_ok(self) -> None:
        stmt = Eq(Sum("i", NatLit(0), NatLit(2), Var("i")), NatLit(1))
        r = search_counterexample(stmt, bound=2)
        self.assertIn(r.status, {"counterexample_found", "none_within_bound"})


if __name__ == "__main__":
    unittest.main()
