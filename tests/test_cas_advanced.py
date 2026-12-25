"""Comprehensive tests for advanced clean-room CAS engines and transport parity."""
from __future__ import annotations

import json
import sys
import unittest
from decimal import Decimal
from pathlib import Path

from hcsmath.api import call_tool, handle_request
from hcsmath.cas import (
    check_expression_equivalence,
    format_polynomial,
    integrate_polynomial,
    polynomial_info,
    render_plot_svg,
    simplify_canonical,
    solve_root_numeric,
    taylor_series,
    to_polynomial,
)
from hcsmath.db import TheoremDB
from hcsmath.mcp_server import handle_message
from hcsmath.translator import parse_expression
from hcsmath.ui import render_index_html

_WEB_DIR = Path(__file__).resolve().parents[1] / "web"


class TestPolynomialAlgebra(unittest.TestCase):
    def test_to_polynomial_and_format(self):
        expr = parse_expression("(x + 1)^3 - x^3")
        poly = to_polynomial(expr, "x")
        self.assertEqual(format_polynomial(poly, "x"), "3*x^2 + 3*x + 1")

    def test_zero_polynomial(self):
        expr = parse_expression("x^2 - x*x")
        info = polynomial_info(expr, "x")
        self.assertTrue(info["is_zero"])
        self.assertIsNone(info["degree"])
        self.assertEqual(info["canonical"], "0")
        self.assertEqual(info["rational_roots"], [])

    def test_rational_roots_fractional(self):
        expr = parse_expression("2*x^2 - 3*x + 1")
        info = polynomial_info(expr, "x")
        self.assertEqual(info["degree"], 2)
        self.assertEqual(info["leading_coefficient"], "2")
        self.assertEqual(info["rational_roots"], ["1/2", "1"])
        self.assertEqual(info["quadratic_discriminant"], "1")
        self.assertEqual(info["quadratic_roots_decimal"], ["0.5", "1"])

    def test_complex_quadratic_has_no_real_roots(self):
        expr = parse_expression("x^2 + 1")
        info = polynomial_info(expr, "x")
        self.assertEqual(info["quadratic_discriminant"], "-4")
        self.assertEqual(info["quadratic_roots_decimal"], [])
        self.assertEqual(info["rational_roots"], [])

    def test_polynomial_rejects_extra_variable(self):
        expr = parse_expression("x + y")
        with self.assertRaises(ValueError):
            to_polynomial(expr, "x")

    def test_simplify_canonical_infers_variable(self):
        expr = parse_expression("(x - 2)*(x + 2)")
        res = simplify_canonical(expr)
        self.assertTrue(res["is_polynomial"])
        self.assertEqual(res["variable"], "x")
        self.assertEqual(res["canonical_polynomial"], "x^2 - 4")
        self.assertEqual(res["degree"], 2)

    def test_polynomial_with_bounded_sum(self):
        expr = parse_expression("sum i = 1 to 3, (i * x)")
        poly = to_polynomial(expr, "x")
        self.assertEqual(format_polynomial(poly, "x"), "6*x")


class TestIntegrationAndTaylor(unittest.TestCase):
    def test_indefinite_and_definite_exact(self):
        expr = parse_expression("x^2 + 2*x")
        res = integrate_polynomial(expr, "x", lower=0, upper=3, precision=28)
        self.assertEqual(res["antiderivative"], "1/3*x^3 + x^2")
        self.assertEqual(res["indefinite"], "1/3*x^3 + x^2 + C")
        self.assertEqual(res["definite_exact"], "18")

    def test_definite_exact_fraction(self):
        expr = parse_expression("x^2")
        res = integrate_polynomial(expr, "x", lower=0, upper=1, precision=28)
        self.assertEqual(res["definite_exact"], "1/3")
        self.assertTrue(res["definite_decimal"].startswith("0.3333333333"))

    def test_requires_both_bounds(self):
        expr = parse_expression("x")
        with self.assertRaises(ValueError):
            integrate_polynomial(expr, "x", lower=0)
        with self.assertRaises(ValueError):
            integrate_polynomial(expr, "x", upper=1)

    def test_taylor_maclaurin_and_shifted(self):
        expr = parse_expression("x^3 + 2*x + 1")
        mac = taylor_series(expr, "x", center=0, order=4)
        self.assertEqual(mac["series"], "1 + 2*x + x^3")
        shifted = taylor_series(expr, "x", center=1, order=3)
        self.assertEqual(shifted["terms"][0]["coefficient"], "4")
        self.assertEqual(shifted["terms"][1]["coefficient"], "5")
        self.assertEqual(shifted["terms"][2]["coefficient"], "3")
        self.assertEqual(shifted["terms"][3]["coefficient"], "1")

    def test_taylor_order_bounds(self):
        expr = parse_expression("x^2")
        with self.assertRaises(ValueError):
            taylor_series(expr, "x", order=13)
        with self.assertRaises(ValueError):
            taylor_series(expr, "x", order=-1)


class TestRootSolverAndEquivalence(unittest.TestCase):
    def test_newton_safeguarded_cubic(self):
        expr = parse_expression("x^3 - 2*x - 5")
        res = solve_root_numeric(expr, "x", 2, 3, tolerance="1e-18", precision=32)
        self.assertTrue(res["found"])
        root = Decimal(res["root"])
        self.assertAlmostEqual(float(root), 2.0945514815, places=8)
        self.assertLessEqual(Decimal(res["residual"]), Decimal("1e-18"))

    def test_endpoint_root_hit(self):
        expr = parse_expression("x - 2")
        res = solve_root_numeric(expr, "x", 2, 5)
        self.assertTrue(res["found"])
        self.assertEqual(res["method"], "endpoint")
        self.assertEqual(Decimal(res["root"]), Decimal(2))

    def test_no_sign_change_honest(self):
        expr = parse_expression("x^2 + 1")
        res = solve_root_numeric(expr, "x", -2, 2)
        self.assertFalse(res["found"])
        self.assertIsNone(res["root"])

    def test_solve_invalid_bounds(self):
        expr = parse_expression("x")
        with self.assertRaises(ValueError):
            solve_root_numeric(expr, "x", 3, 2)
        with self.assertRaises(ValueError):
            solve_root_numeric(expr, "x", 0, 2, tolerance="0")

    def test_equivalence_polynomial_identity(self):
        a = parse_expression("(x - 1)*(x + 1)")
        b = parse_expression("x^2 - 1")
        res = check_expression_equivalence(a, b)
        self.assertTrue(res["equivalent"])
        self.assertEqual(res["method"], "polynomial_canonical_diff_zero")

    def test_equivalence_counterexample_witness(self):
        a = parse_expression("x^2")
        b = parse_expression("x^3")
        res = check_expression_equivalence(a, b)
        self.assertFalse(res["equivalent"])
        self.assertIsNotNone(res["witness"])
        self.assertNotEqual(res["witness"]["a"], res["witness"]["b"])

    def test_equivalence_constant(self):
        a = parse_expression("2 * 3 + 4")
        b = parse_expression("10")
        res = check_expression_equivalence(a, b)
        self.assertTrue(res["equivalent"])


class TestPlotSvgAndUi(unittest.TestCase):
    def test_svg_accessible_and_escaped(self):
        points = [{"x": Decimal(i), "y": Decimal(i * i - 1)} for i in (-2, -1, 0, 1, 2)]
        svg = render_plot_svg(points, title='<script>alert(1)</script>',
                              x_label="x", y_label="y", roots=[Decimal(-1), Decimal(1)])
        self.assertIn('role="img"', svg)
        self.assertIn("<title>", svg)
        self.assertIn("<desc>", svg)
        self.assertNotIn("<script>", svg)
        self.assertIn("&lt;script&gt;", svg)
        self.assertIn("<circle", svg)

    def test_svg_rejects_empty(self):
        with self.assertRaises(ValueError):
            render_plot_svg([])

    def test_ui_contains_cas_workbench_offline(self):
        html = render_index_html()
        self.assertIn('id="cas"', html)
        self.assertIn('id="cas-simplify"', html)
        self.assertIn('id="cas-integrate"', html)
        self.assertIn('id="cas-taylor"', html)
        self.assertIn('id="cas-poly"', html)
        self.assertIn('id="cas-solve"', html)
        self.assertIn('id="cas-equiv"', html)
        self.assertIn('id="cas-plot-btn"', html)
        self.assertIn("createElementNS", html)
        self.assertNotIn("http://", html.replace("http://www.w3.org/2000/svg", ""))
        self.assertNotIn("https://", html)


class TestCasTransportParity(unittest.TestCase):
    def setUp(self):
        self.db = TheoremDB()

    def tearDown(self):
        self.db.close()

    def test_new_tools_across_registry_rpc_mcp(self):
        cases = [
            ("symbolic_simplify", {"expression": "(x + 1)*(x - 1)"}),
            ("symbolic_integrate", {"expression": "x^2", "variable": "x", "lower": 0, "upper": 3}),
            ("taylor_series", {"expression": "x^3 + x", "variable": "x", "order": 3}),
            ("polynomial_info", {"expression": "x^2 - 4", "variable": "x"}),
            ("numeric_solve", {"expression": "x^2 - 2", "variable": "x", "start": 1, "stop": 2}),
            ("expression_equiv", {"expression_a": "(x + 2)^2",
                                  "expression_b": "x^2 + 4*x + 4"}),
        ]
        for name, args in cases:
            with self.subTest(tool=name):
                direct = call_tool(name, args, self.db)
                self.assertIs(direct["formally_verified"], False)
                self.assertIn("NOT a proof", direct["note"])

                rpc = handle_request(
                    {"jsonrpc": "2.0", "id": 1, "method": "tools/call",
                     "params": {"name": name, "arguments": args}},
                    self.db,
                )
                self.assertNotIn("error", rpc)
                self.assertIs(rpc["result"]["formally_verified"], False)

                mcp = handle_message(
                    {"jsonrpc": "2.0", "id": 2, "method": "tools/call",
                     "params": {"name": name, "arguments": args}},
                    self.db,
                )
                self.assertFalse(mcp["result"]["isError"])
                payload = json.loads(mcp["result"]["content"][0]["text"])
                self.assertIs(payload["formally_verified"], False)

    def test_web_readonly_tools_parity(self):
        sys.path.insert(0, str(_WEB_DIR))
        try:
            import readonly_tools
        finally:
            sys.path.remove(str(_WEB_DIR))

        cases = [
            ("symbolic_simplify", {"expression": "(x + 1)^2"}),
            ("symbolic_integrate", {"expression": "3*x^2", "variable": "x",
                                    "lower": 0, "upper": 2}),
            ("taylor_series", {"expression": "x^2 + 1", "variable": "x", "order": 2}),
            ("polynomial_info", {"expression": "x^2 - 1", "variable": "x"}),
            ("numeric_solve", {"expression": "x^2 - 9", "variable": "x",
                               "start": 0, "stop": 5}),
            ("expression_equiv", {"expression_a": "x^2 - 1",
                                  "expression_b": "(x - 1)*(x + 1)"}),
        ]
        for name, args in cases:
            with self.subTest(web_tool=name):
                res = readonly_tools.run_readonly_tool(name, json.dumps(args))
                self.assertEqual(res["tool"], name)
                self.assertIs(res["formally_verified"], False)
                self.assertIn("NOT a proof", res["note"])
