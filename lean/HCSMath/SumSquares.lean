/-
  HCSMath.SumSquares — Ungleichung a²+b²+c² ≥ ab+bc+ca.

  Statement fidelity record (per AGENTS.md rule 8):
  - Classical inequality: for real a, b, c,
    a² + b² + c² ≥ ab + bc + ca.
  - Equivalent to (a-b)² + (b-c)² + (c-a)² ≥ 0 (sum of squares).
  - Also equivalent to 2(a²+b²+c²) ≥ 2(ab+bc+ca).
  - Source: Well-known algebraic inequality.
  - No prize, no novelty claim.
-/

import Mathlib

namespace HCSMath

/-- For all real a, b, c: a² + b² + c² ≥ ab + bc + ca.
    Proof: equivalent to (a-b)² + (b-c)² + (c-a)² ≥ 0. -/
theorem sum_sq_ge_sum_prod (a b c : ℝ) :
    a ^ 2 + b ^ 2 + c ^ 2 ≥ a * b + b * c + c * a := by
  have h_identity : 2 * (a ^ 2 + b ^ 2 + c ^ 2 - (a * b + b * c + c * a)) =
      (a - b) ^ 2 + (b - c) ^ 2 + (c - a) ^ 2 := by
    ring
  have h_nonneg : 0 ≤ (a - b) ^ 2 + (b - c) ^ 2 + (c - a) ^ 2 := by
    positivity
  nlinarith

/-- Alternative form: 2(a²+b²+c²) ≥ 2(ab+bc+ca). -/
theorem two_sum_sq_ge_two_sum_prod (a b c : ℝ) :
    2 * (a ^ 2 + b ^ 2 + c ^ 2) ≥ 2 * (a * b + b * c + c * a) := by
  have h := sum_sq_ge_sum_prod a b c
  nlinarith

/-- For all real a, b: a² + b² ≥ 2ab (equivalent to (a-b)² ≥ 0). -/
theorem sum_sq_ge_two_mul (a b : ℝ) :
    a ^ 2 + b ^ 2 ≥ 2 * a * b := by
  have h : (a - b) ^ 2 ≥ 0 := by positivity
  nlinarith

end HCSMath
