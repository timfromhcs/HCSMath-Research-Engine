"""Mathematical invariant tests across CAS, linear algebra, and number theory."""
from __future__ import annotations

import unittest
from fractions import Fraction

from hcsmath.cas import (
    integrate_polynomial,
    polynomial_info,
    taylor_series,
    to_polynomial,
)
from hcsmath.linalg import determinant, inverse, mul_matrices, parse_matrix
from hcsmath.numtheory import (
    divisors_from_factors,
    extended_gcd,
    factorize,
    goldbach_pairs,
    is_prime,
    totient,
)
from hcsmath.translator import parse_expression


class TestWorkbenchInvariants(unittest.TestCase):
    def test_ftc_derivative_of_antiderivative_matches_integrand(self):
        for raw in ("0", "5", "x", "x^2 + 3*x - 7", "(x - 1)^3", "sum i = 1 to 4, (i * x^2)"):
            with self.subTest(expr=raw):
                expr = parse_expression(raw)
                integ = integrate_polynomial(expr, "x")
                p_orig = to_polynomial(expr, "x")
                p_anti = {t["degree"]: Fraction(t["coefficient"]) for t in integ["terms"]}
                p_diff = {d - 1: c * d for d, c in p_anti.items() if d > 0}
                self.assertEqual(p_diff, p_orig)

    def test_taylor_series_reproduces_polynomial_exactly(self):
        for raw in ("x^3 - 2*x + 5", "(x + 1)^4", "7"):
            with self.subTest(expr=raw):
                expr = parse_expression(raw)
                poly = to_polynomial(expr, "x")
                order = max(poly) if poly else 0
                series = taylor_series(expr, "x", center=0, order=order)
                reconstructed = {
                    t["order"]: Fraction(t["coefficient"])
                    for t in series["terms"]
                    if Fraction(t["coefficient"]) != 0
                }
                self.assertEqual(reconstructed, poly)

    def test_rational_roots_evaluate_to_zero(self):
        for raw in ("(2*x - 1)*(3*x + 2)*(x - 5)", "x^4 - 1", "6*x^3 - 11*x^2 + 6*x - 1"):
            with self.subTest(expr=raw):
                expr = parse_expression(raw)
                info = polynomial_info(expr, "x")
                poly = to_polynomial(expr, "x")
                for root_str in info["rational_roots"]:
                    r = Fraction(root_str)
                    val = sum((c * (r ** d) for d, c in poly.items()), Fraction(0))
                    self.assertEqual(val, 0)

    def test_matrix_determinant_multiplicative_and_inverse_identity(self):
        a = parse_matrix([[2, 1, 0], [1, 3, -1], [0, 2, 4]])
        b = parse_matrix([[1, 0, 2], [-1, 2, 1], [3, 1, -2]])
        self.assertEqual(determinant(mul_matrices(a, b)), determinant(a) * determinant(b))
        inv_a = inverse(a)
        expected_id = [[Fraction(1 if i == j else 0) for j in range(3)] for i in range(3)]
        self.assertEqual(mul_matrices(a, inv_a), expected_id)
        self.assertEqual(mul_matrices(inv_a, a), expected_id)

    def test_euler_totient_divisor_sum_and_bezout(self):
        for n in (1, 12, 36, 72, 100, 360, 1001):
            with self.subTest(n=n):
                facs = factorize(n)
                rebuilt = 1
                for p, e in facs:
                    self.assertTrue(is_prime(p))
                    rebuilt *= p ** e
                self.assertEqual(rebuilt, n)
                if n <= 400:
                    divs = divisors_from_factors(facs)
                    self.assertEqual(sum(totient(d) for d in divs), n)
        for a, b in ((0, 5), (240, 46), (-18, 12), (1071, 462)):
            with self.subTest(a=a, b=b):
                g, u, v = extended_gcd(a, b)
                self.assertGreaterEqual(g, 0)
                self.assertEqual(a * u + b * v, g)

    def test_goldbach_exhaustive_4_to_500(self):
        for n in range(4, 502, 2):
            res = goldbach_pairs(n)
            self.assertGreaterEqual(res["pair_count"], 1)
            for p, q in res["pairs_preview"]:
                self.assertEqual(p + q, n)
                self.assertTrue(is_prime(p))
                self.assertTrue(is_prime(q))
