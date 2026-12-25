"""Regression tests for F-H28/F-H29/F-H30 (hunt25, signed queue Q-H4):
node-count cap alongside the depth cap, charged expensive-body scan,
and AST position type-checking (no Prop in expression positions)."""
import unittest

from hcsmath.ast_nodes import (
    And,
    BinOp,
    Eq,
    Exists,
    ForAll,
    Le,
    NatLit,
    Not,
    Or,
    Sum,
    Var,
    count_nodes,
    from_dict,
)
from hcsmath.counterexample import _contains_expensive, search_counterexample


def _balanced_and(depth: int):
    """Balanced And tree of Eq(1,1) leaves (shared immutable subtrees;
    node counting/traversal still sees the full 2**depth leaves)."""
    node = Eq(NatLit(1), NatLit(1))
    for _ in range(depth):
        node = And(node, node)
    return node


def _balanced_and_dict(depth: int) -> dict:
    node = {"type": "Eq", "left": {"type": "NatLit", "value": 1},
            "right": {"type": "NatLit", "value": 1}}
    for _ in range(depth):
        node = {"type": "And", "left": node, "right": node}
    return node


class Fh29Fh30Tests(unittest.TestCase):
    def test_fh29_balanced_and_depth18_19_clean_valueerror(self):
        # ~524k / ~1.05M nodes: depth cap alone allowed these and the
        # uncharged pre-scans took seconds; now a clean, fast reject.
        for depth in (18, 19):
            with self.assertRaises(ValueError) as ctx:
                search_counterexample(_balanced_and(depth), bound=10)
            self.assertIn("too large", str(ctx.exception))

    def test_fh29_from_dict_wide_ast_clean_valueerror(self):
        with self.assertRaises(ValueError) as ctx:
            from_dict(_balanced_and_dict(15))  # ~131k nodes, depth 18
        self.assertIn("too large", str(ctx.exception))
        # Control under the cap still parses.
        self.assertIsInstance(from_dict(_balanced_and_dict(10)), And)

    def test_fh29_under_cap_control_still_searches(self):
        stmt = _balanced_and(12)  # 16383 nodes < 20000 cap
        self.assertLessEqual(count_nodes(stmt), 20_000)
        result = search_counterexample(stmt, bound=10)
        self.assertEqual(result.status, "none_within_bound")

    def test_fh30_prop_in_expression_position_rejected(self):
        # Hunt25 C1/C2: these manufactured unwarned spurious results
        # via bool/int coercion before the position type-check.
        bad = [
            Eq(ForAll("y", Le(Var("y"), NatLit(10))), NatLit(0)),
            Eq(Sum("i", NatLit(0), NatLit(2),
                   Exists("y", Eq(Var("y"), NatLit(100)))), NatLit(0)),
            Eq(BinOp("+", NatLit(1),
                     ForAll("y", Le(Var("y"), NatLit(1)))), NatLit(2)),
        ]
        for stmt in bad:
            with self.assertRaises(ValueError) as ctx:
                search_counterexample(stmt, bound=10)
            self.assertIn("invalid AST position", str(ctx.exception))
        with self.assertRaises(ValueError):
            from_dict({"type": "Eq",
                       "left": {"type": "ForAll", "var": "y",
                                "body": {"type": "Le",
                                         "left": {"type": "Var",
                                                  "name": "y"},
                                         "right": {"type": "NatLit",
                                                   "value": 10}}},
                       "right": {"type": "NatLit", "value": 0}})

    def test_fh28_sum_or_body_rejected_and_scan_charged(self):
        # The hunt25 F-H28 shape (Or in Sum body) is ill-typed and now
        # rejected at search entry instead of repeatedly scanned
        # uncharged under a forall.
        body = Or(Eq(NatLit(0), NatLit(0)), Eq(NatLit(1), NatLit(2)))
        stmt = ForAll("x", Eq(Sum("i", NatLit(0), NatLit(2000), body),
                              NatLit(2001)))
        with self.assertRaises(ValueError) as ctx:
            search_counterexample(stmt, bound=20)
        self.assertIn("invalid AST position", str(ctx.exception))
        # Well-typed expensive-body scans charge the work budget.
        tree = BinOp("+", NatLit(1), NatLit(2))
        for _ in range(10):
            tree = BinOp("+", tree, tree)
        budget = [500_000, 150_000_000]
        self.assertFalse(_contains_expensive(tree, budget))
        self.assertLess(budget[0], 500_000 - 1_000)

    def test_valid_statement_still_works_and_controls_warn(self):
        # CounterexampleResult has .status/.counterexample (the Lead-PC
        # WIP test used a nonexistent .counterexample_found attribute).
        ok = search_counterexample(
            ForAll("n", Le(Var("n"), BinOp("+", Var("n"), NatLit(1)))),
            bound=10)
        self.assertEqual(ok.status, "none_within_bound")
        self.assertIsNone(ok.counterexample)
        false = search_counterexample(
            Eq(Var("n"), BinOp("+", Var("n"), NatLit(1))), bound=10)
        self.assertEqual(false.status, "counterexample_found")
        self.assertEqual(false.counterexample, {"n": 0})
        # F-H8/F-H9 controls still warn (not rejected, not silent).
        neg = search_counterexample(
            Not(ForAll("y", Le(Var("y"), NatLit(10)))), bound=10)
        self.assertIsNotNone(neg.bound_coupling_warning)
        ex = search_counterexample(
            Exists("y", Eq(Var("y"), NatLit(100))), bound=10)
        self.assertIsNotNone(ex.bound_coupling_warning)


if __name__ == "__main__":
    unittest.main()
