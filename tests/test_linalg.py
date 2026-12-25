"""Tests for exact rational linear algebra engine (src/hcsmath/linalg.py)."""
from __future__ import annotations

import json
import sys
import unittest
from fractions import Fraction
from pathlib import Path

from hcsmath.api import call_tool, handle_request
from hcsmath.db import TheoremDB
from hcsmath.linalg import (
    determinant,
    inverse,
    mul_matrices,
    parse_matrix,
    rref,
    run_matrix_operation,
    solve_linear_system,
)
from hcsmath.mcp_server import handle_message

_WEB_DIR = Path(__file__).resolve().parents[1] / "web"


class TestLinalgExact(unittest.TestCase):
    def test_determinant_and_inverse_exact(self):
        a = parse_matrix([["1", "2"], ["3", "4"]])
        self.assertEqual(determinant(a), Fraction(-2))
        inv = inverse(a)
        prod = mul_matrices(a, inv)
        self.assertEqual(prod, [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)]])

    def test_singular_inverse_rejected(self):
        with self.assertRaises(ValueError):
            run_matrix_operation("inverse", [[1, 2], [2, 4]])

    def test_rref_and_rank(self):
        mat = parse_matrix([[1, 2, 3], [2, 4, 6], [1, 1, 1]])
        red, pivots = rref(mat)
        self.assertEqual(pivots, [0, 1])
        self.assertEqual(red[2], [Fraction(0), Fraction(0), Fraction(0)])

    def test_solve_unique_inconsistent_underdetermined(self):
        u = solve_linear_system(parse_matrix([[2, 1], [1, 3]]), [Fraction(5), Fraction(5)])
        self.assertEqual(u["status"], "unique")
        self.assertEqual(u["solution"], ["2", "1"])

        inc = solve_linear_system(parse_matrix([[1, 1], [1, 1]]), [Fraction(1), Fraction(2)])
        self.assertEqual(inc["status"], "inconsistent")
        self.assertIsNone(inc["solution"])

        und = solve_linear_system(parse_matrix([[1, 2]]), [Fraction(3)])
        self.assertEqual(und["status"], "underdetermined")
        self.assertEqual(und["free_variables"], [1])

    def test_analyze_operation(self):
        res = run_matrix_operation("analyze", [[2, 1], [1, 2]])
        self.assertTrue(res["square"])
        self.assertTrue(res["symmetric"])
        self.assertTrue(res["invertible"])
        self.assertEqual(res["trace"], "4")
        self.assertEqual(res["determinant"], "3")
        self.assertEqual(res["rank"], 2)

    def test_add_sub_mul_transpose(self):
        self.assertEqual(
            run_matrix_operation("add", [[1, 2]], matrix_b_raw=[[3, 4]])["result"],
            [["4", "6"]],
        )
        self.assertEqual(
            run_matrix_operation("sub", [[5, 6]], matrix_b_raw=[[1, 2]])["result"],
            [["4", "4"]],
        )
        self.assertEqual(
            run_matrix_operation("mul", [[1, 2], [3, 4]], matrix_b_raw=[[2], [1]])["result"],
            [["4"], ["10"]],
        )
        self.assertEqual(
            run_matrix_operation("transpose", [[1, 2, 3], [4, 5, 6]])["result"],
            [["1", "4"], ["2", "5"], ["3", "6"]],
        )

    def test_rejects_bad_inputs(self):
        for bad in ([], [[]], [[1], [1, 2]], [[True]], [[float("nan")]], [["1/0"]]):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                parse_matrix(bad)
        with self.assertRaises(ValueError):
            parse_matrix([[0]] * 17)
        with self.assertRaises(ValueError):
            run_matrix_operation("add", [[1, 2]])
        with self.assertRaises(ValueError):
            run_matrix_operation("solve", [[1, 2]])
        with self.assertRaises(ValueError):
            run_matrix_operation("bogus", [[1]])


class TestMatrixOpsTransportParity(unittest.TestCase):
    def setUp(self):
        self.db = TheoremDB()

    def tearDown(self):
        self.db.close()

    def test_cli_rpc_mcp_and_web_parity(self):
        args = {"operation": "solve", "matrix_a": [["2", "1"], ["1", "3"]], "vector": ["5", "5"]}
        direct = call_tool("matrix_ops", args, self.db)
        self.assertEqual(direct["solution"], ["2", "1"])
        self.assertIs(direct["formally_verified"], False)
        self.assertIn("NOT a proof", direct["note"])

        rpc = handle_request(
            {"jsonrpc": "2.0", "id": 1, "method": "tools/call",
             "params": {"name": "matrix_ops", "arguments": args}},
            self.db,
        )
        self.assertNotIn("error", rpc)
        self.assertEqual(rpc["result"]["solution"], ["2", "1"])

        mcp = handle_message(
            {"jsonrpc": "2.0", "id": 2, "method": "tools/call",
             "params": {"name": "matrix_ops", "arguments": args}},
            self.db,
        )
        self.assertFalse(mcp["result"]["isError"])
        payload = json.loads(mcp["result"]["content"][0]["text"])
        self.assertEqual(payload["solution"], ["2", "1"])

        sys.path.insert(0, str(_WEB_DIR))
        try:
            import readonly_tools
        finally:
            sys.path.remove(str(_WEB_DIR))
        web_res = readonly_tools.run_readonly_tool("matrix_ops", json.dumps(args))
        self.assertEqual(web_res["tool"], "matrix_ops")
        self.assertEqual(web_res["solution"], ["2", "1"])
        self.assertIs(web_res["formally_verified"], False)
