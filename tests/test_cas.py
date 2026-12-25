import unittest
from decimal import Decimal

from hcsmath.ast_nodes import BinOp, IntLit, NatLit, Var
from hcsmath.cas import (differentiate, evaluate_numeric, parse_assignments,
                         sample_function, simplify)
from hcsmath.translator import expression_to_string, parse_expression


class TestExpressionAPI(unittest.TestCase):
    def test_parse_and_format_roundtrip(self) -> None:
        for text in ["x", "x^3 + 2*x", "(x + 1) * (x - 2)",
                     "sum i = 1 to 3, i", "x^-1", "x^(0-1)"]:
            expr = parse_expression(text)
            self.assertEqual(parse_expression(expression_to_string(expr)), expr)

    def test_parse_rejects_trailing_and_empty(self) -> None:
        for text in ["", "x = 1", "x +"]:
            with self.assertRaises(ValueError):
                parse_expression(text)

    def test_format_rejects_unknown_style(self) -> None:
        with self.assertRaises(ValueError):
            expression_to_string(Var("x"), style="unknown")


class TestDifferentiation(unittest.TestCase):
    def test_polynomial_derivative(self) -> None:
        derivative = differentiate(parse_expression("x^3 + 2*x"), "x")
        self.assertEqual(expression_to_string(derivative), "3 * x ^ 2 + 2")

    def test_product_and_power_rules(self) -> None:
        self.assertEqual(
            expression_to_string(differentiate(parse_expression("x*x"), "x")),
            "2 * x",
        )
        self.assertEqual(
            expression_to_string(differentiate(parse_expression("x^2"), "x")),
            "2 * x",
        )
        negative = differentiate(parse_expression("x^-1"), "x")
        self.assertEqual(parse_expression(expression_to_string(negative)), negative)

    def test_constant_and_other_variable(self) -> None:
        self.assertEqual(differentiate(parse_expression("42"), "x"), NatLit(0))
        self.assertEqual(differentiate(parse_expression("y"), "x"), NatLit(0))

    def test_unsupported_forms_fail_closed(self) -> None:
        with self.assertRaises(ValueError):
            differentiate(parse_expression("x^x"), "x")
        with self.assertRaises(ValueError):
            differentiate(parse_expression("sum i = 1 to 3, i"), "i")
        with self.assertRaises(ValueError):
            differentiate(parse_expression("x"), "not a variable")


class TestSimplification(unittest.TestCase):
    def test_identities_and_constant_folding(self) -> None:
        self.assertEqual(simplify(parse_expression("0 + x")), Var("x"))
        self.assertEqual(simplify(parse_expression("x * 1")), Var("x"))
        self.assertEqual(simplify(parse_expression("x^1")), Var("x"))
        self.assertEqual(simplify(parse_expression("2 + 3*4")), NatLit(14))
        self.assertEqual(simplify(parse_expression("x - x")), NatLit(0))


class TestNumericEvaluation(unittest.TestCase):
    def test_decimal_evaluation_and_precision(self) -> None:
        self.assertEqual(
            evaluate_numeric(parse_expression("x^2 + 1"), {"x": 2}),
            Decimal(5),
        )
        negative_power = BinOp("^", Var("x"), IntLit(-1))
        self.assertEqual(
            evaluate_numeric(negative_power, {"x": 3}, precision=10),
            Decimal("0.3333333333"),
        )

    def test_bounded_sum_evaluation(self) -> None:
        expr = parse_expression("sum i = 1 to 3, i")
        self.assertEqual(evaluate_numeric(expr), Decimal(6))

    def test_invalid_numeric_input(self) -> None:
        with self.assertRaises(ValueError):
            evaluate_numeric(Var("x"))
        with self.assertRaises(ValueError):
            evaluate_numeric(parse_expression("x"), {"x": 1}, precision=0)
        with self.assertRaises(ValueError):
            evaluate_numeric(BinOp("^", NatLit(0), IntLit(-1)))
        with self.assertRaises(ValueError):
            evaluate_numeric(parse_expression("sum i = 1 to n, i"),
                             {"n": "1e1000000"})

    def test_assignment_parser(self) -> None:
        self.assertEqual(parse_assignments(["x=2", "y = 0.5"]),
                         {"x": Decimal(2), "y": Decimal("0.5")})
        for items in [["x"], ["x=1", "x=2"], ["x=1", 2]]:
            with self.assertRaises(ValueError):
                parse_assignments(items)


class TestSampling(unittest.TestCase):
    def test_sample_points(self) -> None:
        points = sample_function(parse_expression("x^2"), "x", 0, 1, samples=3)
        self.assertEqual(points, [
            {"x": Decimal(0), "y": Decimal(0)},
            {"x": Decimal("0.5"), "y": Decimal("0.25")},
            {"x": Decimal(1), "y": Decimal(1)},
        ])

    def test_sampling_bounds(self) -> None:
        expr = parse_expression("x")
        for kwargs in [{"samples": 1}, {"samples": 1001}, {"precision": 0},
                       {"precision": 101}, {"start": 2, "stop": 1}]:
            with self.assertRaises(ValueError):
                sample_function(expr, "x", kwargs.pop("start", 0),
                                kwargs.pop("stop", 1), **kwargs)


if __name__ == "__main__":
    unittest.main()
