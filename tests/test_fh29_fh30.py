"""Regression tests for F-H29/F-H28 (node-count cap) and F-H30
(propositional nodes in numeric positions / type confusion)."""
import unittest

import hcsmath.ast_nodes as an
from hcsmath.ast_nodes import (And, Eq, ForAll, Le, NatLit, Var, _count_nodes,
                              from_dict)
from hcsmath.counterexample import search_counterexample
from hcsmath.translator import parse_lean


def balanced_and(depth: int) -> And:
    node = NatLit(0)
    for _ in range(depth):
        node = And(node, node)
    return node


class FH29FH30Tests(unittest.TestCase):
    def test_count_nodes_balanced(self):
        self.assertEqual(_count_nodes(balanced_and(3)), 15)

    def test_node_cap_fails_closed(self):
        old = an.MAX_AST_NODES
        an.MAX_AST_NODES = 100
        try:
            tree = balanced_and(12)  # 4095 nodes
            with self.assertRaises(ValueError) as ctx:
                search_counterexample(tree, bound=3)
            self.assertIn("too large", str(ctx.exception))
        finally:
            an.MAX_AST_NODES = old

    def test_prop_in_numeric_rejected_from_dict(self):
        bad = {
            "type": "Eq",
            "left": {"type": "ForAll", "var": "y", "domain": "Nat",
                     "body": {"type": "Le",
                              "left": {"type": "Var", "name": "y"},
                              "right": {"type": "NatLit", "value": 10}}},
            "right": {"type": "NatLit", "value": 0},
        }
        with self.assertRaises(ValueError) as ctx:
            from_dict(bad)
        self.assertIn("type error", str(ctx.exception))

    def test_valid_numeric_eq_ok(self):
        node = from_dict({
            "type": "Eq",
            "left": {"type": "NatLit", "value": 1},
            "right": {"type": "BinOp", "op": "+",
                      "left": {"type": "NatLit", "value": 1},
                      "right": {"type": "NatLit", "value": 1}},
        })
        self.assertEqual(_count_nodes(node), 5)

    def test_parser_rejects_prop_numeric(self):
        with self.assertRaises(ValueError):
            parse_lean("forall y : Nat, y <= 10 = 0")

    def test_valid_statement_still_works(self):
        stmt = parse_lean("1 + 1 = 2")
        self.assertEqual(_count_nodes(stmt), 5)
        result = search_counterexample(stmt, bound=5)
        self.assertEqual(result.status, "none_within_bound")  # not a proof


if __name__ == "__main__":
    unittest.main()
