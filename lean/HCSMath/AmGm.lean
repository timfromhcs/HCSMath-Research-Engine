/-
Copyright (c) 2026 TimFromHCS / HCSMEDIA. Released under MIT license
(see repository LICENSE).
-/

import Mathlib

/-!
# Two-variable AM-GM corollaries

This file formalizes two elementary corollaries of the two-variable
arithmetic-geometric mean inequality over the real numbers, together
with the squared form of AM-GM itself. The verbatim source statement
for the ratio corollary is recorded in `RESEARCH_LOG.md`
(2026-12-15): "Let a and b be positive real numbers. Show that
a / b + b / a ≥ 2." The squared form is the cross-multiplied core of
the same classical inequality.

Status: formally verified for the exact statements below. CI run
49548076915 (2026-12-15) kernel-checked this file (`lake build`,
exit 0); both theorems depend only on the standard axioms
(propext, Classical.choice, Quot.sound) — see `VERIFIED_RESULTS.md`.
No novelty is claimed; these are classical textbook inequalities.

## Main statements

- `HCSMath.four_mul_le_add_sq`: for all real `a`, `b`,
  `4 * a * b ≤ (a + b) ^ 2`. This is AM-GM squared, and it holds for
  all reals (no positivity needed).
- `HCSMath.ratio_add_ratio_ge_two`: for positive reals `a`, `b`,
  `2 ≤ a / b + b / a`.

## Implementation notes

Both proofs reduce to the single fact that a square is nonnegative:
`(a + b) ^ 2 - 4 * a * b = (a - b) ^ 2`. The ratio form clears the
denominators with `field_simp` (using positivity to get
non-vanishing hypotheses) and then applies the same square fact.

## References

- Brilliant.org wiki, "Applying the Arithmetic Mean Geometric Mean
  Inequality", <https://brilliant.org/wiki/applying-the-arithmetic-mean-geometric-mean/>
  (statement checked 2026-12-15; see `RESEARCH_LOG.md`).

## Tags

am-gm, arithmetic mean, geometric mean, inequality, real numbers
-/

namespace HCSMath

/-- **AM-GM, squared form.** For all real numbers `a` and `b`,
`4 * a * b ≤ (a + b) ^ 2`.

Proof idea: the difference of the two sides is the square
`(a - b) ^ 2`, which is nonnegative for every real `a - b`. -/
theorem four_mul_le_add_sq (a b : ℝ) : 4 * a * b ≤ (a + b) ^ 2 := by
  nlinarith [sq_nonneg (a - b)]

/-- For positive real numbers `a` and `b`, `a / b + b / a ≥ 2`.

Proof idea: clearing denominators turns the claim into
`a * a + b * b ≥ 2 * (a * b)`, again because the difference is the
square `(a - b) ^ 2`. Equality holds exactly when `a = b`. -/
theorem ratio_add_ratio_ge_two {a b : ℝ} (ha : 0 < a) (hb : 0 < b) :
    2 ≤ a / b + b / a := by
  have ha0 : a ≠ 0 := ne_of_gt ha
  have hb0 : b ≠ 0 := ne_of_gt hb
  have hab : (0 : ℝ) < a * b := mul_pos ha hb
  have hsq : (2 : ℝ) * (a * b) ≤ a * a + b * b := by
    nlinarith [sq_nonneg (a - b)]
  have heq : a / b + b / a = (a * a + b * b) / (a * b) := by
    field_simp
  rw [heq, le_div_iff₀ hab]
  exact hsq

end HCSMath

-- Axiom audit for the theorems above. Expected output: only the
-- standard axioms (propext, Classical.choice, Quot.sound) or none.
#print axioms HCSMath.four_mul_le_add_sq
#print axioms HCSMath.ratio_add_ratio_ge_two
