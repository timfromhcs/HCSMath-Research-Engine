"""Regression tests for F-H26/F-H27: deep input must fail closed with a
clean ValueError, never an uncaught RecursionError (CLI exit3, API
JSON-RPC error, from_dict/search guards)."""
import unittest

from hcsmath.api import call_tool, handle_request
from hcsmath.ast_nodes import And, Eq, NatLit, Var, from_dict
from hcsmath.db import TheoremDB
from hcsmath.translator import parse_lean


def _deep_parens(depth: int) -> str:
    return "(" * depth + "1" + ")" * depth


def _deep_and_dict(depth: int) -> dict:
    # Well-typed leaves (F-H30): And children must be statements.
    leaf = {"type": "Eq", "left": {"type": "Var", "name": "x"},
            "right": {"type": "NatLit", "value": 0}}
    node = leaf
    for _ in range(depth):
        node = {"type": "And", "left": node, "right": leaf}
    return node


def _deep_and_node(depth: int) -> And:
    node = Eq(Var("x"), NatLit(0))
    for _ in range(depth):
        node = And(node, Eq(Var("x"), NatLit(0)))
    return node


class DeepInputTests(unittest.TestCase):
    def test_parse_deep_parens_clean_valueerror(self):
        with self.assertRaises(ValueError) as ctx:
            parse_lean(_deep_parens(1000))
        self.assertIn("too deep", str(ctx.exception))

    def test_api_deep_statement_returns_jsonrpc_error(self):
        req = {"jsonrpc": "2.0", "id": 1, "method": "tools/call",
               "params": {"name": "verify_statement",
                          "arguments": {"statement": _deep_parens(1000),
                                       "format": "lean"}}}
        resp = handle_request(req)
        self.assertEqual(resp["error"]["code"], -32602)
        self.assertIn("too deep", resp["error"]["message"])

    def test_call_tool_deep_raises_valueerror_not_recursionerror(self):
        with TheoremDB() as db, self.assertRaises(ValueError) as ctx:
            call_tool("verify_statement",
                      {"statement": _deep_parens(1000), "format": "lean"},
                      db)
        self.assertIn("too deep", str(ctx.exception))

    def test_from_dict_deep_left_deep_and_clean_valueerror(self):
        with self.assertRaises(ValueError) as ctx:
            from_dict(_deep_and_dict(5000))
        self.assertIn("too deep", str(ctx.exception))

    def test_from_dict_depth_300_control_ok(self):
        node = from_dict(_deep_and_dict(300))
        self.assertIsInstance(node, And)

    def test_search_counterexample_deep_ast_clean_valueerror(self):
        with TheoremDB() as db, self.assertRaises(ValueError) as ctx:
            call_tool("counterexample_search",
                      {"statement": _deep_parens(1000), "format": "lean",
                       "bound": 10},
                      db)
        self.assertIn("too deep", str(ctx.exception))

    def test_search_counterexample_deep_node_guard(self):
        # Build a 500-deep AST iteratively (no recursion) and pass it
        # directly: the guard must fire before recursive evaluate().
        from hcsmath.counterexample import search_counterexample
        with self.assertRaises(ValueError) as ctx:
            search_counterexample(_deep_and_node(500), bound=10)
        self.assertIn("too deep", str(ctx.exception))


if __name__ == "__main__":
    unittest.main()
