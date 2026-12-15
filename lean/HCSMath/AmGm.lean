/-
Copyright (c) 2026 TimFromHCS / HCSMEDIA. Released under MIT license
(see repository LICENSE).
-/

import Mathlib

/-!
# Two-variable AM-GM corollaries

This file formalizes a family of classical inequalities over the
real numbers around the two-variable arithmetic-geometric mean
inequality: the squared form, the ratio/product/reciprocal forms,
the harmonic-geometric-arithmetic chain, Titu's lemma (Engel form)
for two and three terms, Nesbitt's inequality, Cauchy-Schwarz for
two and three terms, the AM-GM equality case, quadratic-mean
domination, and the two-term triangle inequality. Verbatim source
statements are recorded in `RESEARCH_LOG.md` (2026-12-15; Brilliant
AM-GM, Titu's Lemma and Cauchy-Schwarz pages). Positivity
hypotheses are load-bearing where stated (an independent auditor
pass on 2026-12-15 found explicit sign counterexamples for the
ratio, reciprocal, product, Titu, Nesbitt and sqrt forms if
positivity is dropped — see
`research/HELPER_AUDIT_AMGM_BRIDGE_2026-12-15.md`).

Status: formally verified for the exact statements below. Each was
kernel-checked by CI (`lake build`, exit 0; per-theorem run ids in
`VERIFIED_RESULTS.md`), and every theorem depends only on the
standard axioms (propext, Classical.choice, Quot.sound).
No novelty is claimed; these are classical textbook inequalities.

## Main statements

- `HCSMath.four_mul_le_add_sq`: for all real `a`, `b`,
  `4 * a * b ≤ (a + b) ^ 2`. This is AM-GM squared, and it holds for
  all reals (no positivity needed).
- `HCSMath.ratio_add_ratio_ge_two`: for positive reals `a`, `b`,
  `2 ≤ a / b + b / a`.
- `HCSMath.four_mul_le_one_add_sq_mul`: for all reals `a`, `b`,
  `4 * a * b ≤ (1 + a ^ 2) * (1 + b ^ 2)`.
- `HCSMath.four_div_le_inv_add_inv`: for positive reals `a`, `b`,
  `4 / (a + b) ≤ 1 / a + 1 / b`.
- `HCSMath.eight_mul_le_prod_add`: for positive reals `a`, `b`, `c`,
  `8 * a * b * c ≤ (a + b) * (b + c) * (c + a)`.
- `HCSMath.add_sq_le_one_add_sq_mul`: for all reals `a`, `b`,
  `(a + b) ^ 2 ≤ (1 + a ^ 2) * (1 + b ^ 2)`.
- `HCSMath.sq_div_add_sq_div_ge`: Titu's lemma (Engel form of
  Cauchy-Schwarz) for two terms: for reals `a`, `b` and positive
  reals `x`, `y`, `(a + b) ^ 2 / (x + y) ≤ a ^ 2 / x + b ^ 2 / y`.
- `HCSMath.sq_div_add_sq_div_add_sq_div_ge`: the three-term form,
  by applying the two-term form twice.
- `HCSMath.sq_sum_three_ge_three_mul_sum_prod`: for all reals
  `a`, `b`, `c`, `3 * (a * b + b * c + c * a) ≤ (a + b + c) ^ 2`
  (the key lemma inside Nesbitt's proof, named separately), with
  equality characterization `sq_sum_three_eq_iff`, and the upper
  sandwich `sq_sum_le_three_mul_sum_sq`.
- `HCSMath.nesbitt`: **Nesbitt's inequality.** For positive reals
  `a`, `b`, `c`, `3 / 2 ≤ a / (b + c) + b / (c + a) + c / (a + b)`.
- `HCSMath.geom_mean_le_arith_mean_two`: the classical two-variable
  AM-GM itself: for nonnegative reals `a`, `b`,
  `Real.sqrt (a * b) ≤ (a + b) / 2`.
- `HCSMath.harmonic_mean_le_geom_mean_two`: the left half of the
  harmonic-geometric-arithmetic chain: for positive reals `a`, `b`,
  `2 * a * b / (a + b) ≤ Real.sqrt (a * b)`.
- `HCSMath.cauchy_schwarz_two`: the two-term Cauchy-Schwarz
  inequality `(a * c + b * d) ^ 2 ≤ (a ^ 2 + b ^ 2) * (c ^ 2 + d ^ 2)`
  for all reals.
- `HCSMath.cauchy_schwarz_three`: the three-term form
  `(a * d + b * e + c * f) ^ 2 ≤ (a ^ 2 + b ^ 2 + c ^ 2) *
  (d ^ 2 + e ^ 2 + f ^ 2)` for all reals.
- `HCSMath.geom_mean_eq_arith_iff`: equality case of two-variable
  AM-GM: for nonnegative `a`, `b`,
  `Real.sqrt (a * b) = (a + b) / 2 ↔ a = b`.
- `HCSMath.arith_le_quadratic_mean_two`: quadratic mean dominates
  arithmetic mean for all reals:
  `(a + b) / 2 ≤ Real.sqrt ((a ^ 2 + b ^ 2) / 2)`.
- `HCSMath.sqrt_add_sqrt_ge_sqrt_add_two`: triangle inequality for
  two-term vectors: `Real.sqrt ((a + c) ^ 2 + (b + d) ^ 2)
  ≤ Real.sqrt (a ^ 2 + b ^ 2) + Real.sqrt (c ^ 2 + d ^ 2)`.
- `HCSMath.brahmagupta_fibonacci_identity`: the product-of-sums-of-
  squares identity `(a²+b²)(c²+d²) = (ac-bd)² + (ad+bc)²`.
- `HCSMath.three_mul_le_sum_cubes`: AM-GM for three cubes,
  `3abc ≤ a³ + b³ + c³` for nonnegative reals.
- `HCSMath.sq_arith_mean_le_mean_sq_two`: squared arithmetic mean
  `((a+b)/2)² ≤ (a²+b²)/2` for all reals.

## Implementation notes

Most proofs reduce to a single fact: a square is nonnegative, via
an explicit sum-of-squares identity ((a - b) ^ 2 for AM-GM,
(a * d - b * c) ^ 2 for two-term Cauchy-Schwarz, the pairwise
Lagrange sum for three terms, (a * y - b * x) ^ 2 for Titu).
Forms with denominators clear them with `field_simp` (using
positivity to get non-vanishing hypotheses) and finish by the
same square fact. Harmonic-mean positivity is classical (not
sharp in Lean's totalized sqrt semantics, per the auditor note
above); it is kept to match the classical statement.

## References

- Brilliant.org wiki, "Applying the Arithmetic Mean Geometric Mean
  Inequality", <https://brilliant.org/wiki/applying-the-arithmetic-mean-geometric-mean/>
  (statement checked 2026-12-15; see `RESEARCH_LOG.md`).
- Brilliant.org wiki, "Titu's Lemma",
  <https://brilliant.org/wiki/titus-lemma/> (general Engel-form
  statement checked 2026-12-15; the `n = 2` specialization is
  formalized here).
- Brilliant.org wiki, "Cauchy-Schwarz Inequality",
  <https://brilliant.org/wiki/cauchy-schwarz-inequality/>
  (two-term case via the Fibonacci-Brahmagupta identity checked
  2026-12-15; general finite-sum form not claimed here).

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

/-- For all real numbers `a` and `b`, `4 * a * b ≤ (1 + a ^ 2) * (1 + b ^ 2)`.

Proof idea: the difference of the two sides is the sum of two squares,
`(a * b - 1) ^ 2 + (a - b) ^ 2`, hence nonnegative. The source states
this for positive reals; the squared-decomposition proof needs no
positivity assumption, so the formal statement is stronger. -/
theorem four_mul_le_one_add_sq_mul (a b : ℝ) :
    4 * a * b ≤ (1 + a ^ 2) * (1 + b ^ 2) := by
  nlinarith [sq_nonneg (a * b - 1), sq_nonneg (a - b)]

/-- For positive real numbers `a` and `b`, `4 / (a + b) ≤ 1 / a + 1 / b`
(the harmonic-arithmetic form of AM-GM for two variables).

Proof idea: cross-multiplying by the positive denominators reduces
the claim to `4 * (a * b) ≤ (a + b) * (a + b)`, which is
`four_mul_le_add_sq` above. -/
theorem four_div_le_inv_add_inv {a b : ℝ} (ha : 0 < a) (hb : 0 < b) :
    4 / (a + b) ≤ 1 / a + 1 / b := by
  have ha0 : a ≠ 0 := ne_of_gt ha
  have hb0 : b ≠ 0 := ne_of_gt hb
  have hs : (0 : ℝ) < a + b := add_pos ha hb
  have hab : (0 : ℝ) < a * b := mul_pos ha hb
  have hsq : 4 * (a * b) ≤ (a + b) * (a + b) := by
    have h := four_mul_le_add_sq a b
    nlinarith [h]
  have step1 : (4 : ℝ) / (a + b) ≤ (a + b) / (a * b) := by
    rw [div_le_div_iff₀ hs hab]
    exact hsq
  have heq : (a + b) / (a * b) = 1 / a + 1 / b := by
    field_simp
    ring
  rwa [heq] at step1

/-- For positive real numbers `a`, `b`, `c`,
`8 * a * b * c ≤ (a + b) * (b + c) * (c + a)`.

Proof idea: the difference of the two sides is the sum of squares
`a * (b - c) ^ 2 + b * (c - a) ^ 2 + c * (a - b) ^ 2`, and positivity
makes each summand nonnegative. This is the three-variable product
form obtained by multiplying the pairwise AM-GM bounds. -/
theorem eight_mul_le_prod_add {a b c : ℝ} (ha : 0 < a) (hb : 0 < b)
    (hc : 0 < c) :
    8 * a * b * c ≤ (a + b) * (b + c) * (c + a) := by
  nlinarith [mul_nonneg ha.le (sq_nonneg (b - c)),
    mul_nonneg hb.le (sq_nonneg (c - a)),
    mul_nonneg hc.le (sq_nonneg (a - b))]

/-- For all real numbers `a` and `b`,
`(a + b) ^ 2 ≤ (1 + a ^ 2) * (1 + b ^ 2)`.

Proof idea: the difference of the two sides is `(a * b - 1) ^ 2`,
a single square. -/
theorem add_sq_le_one_add_sq_mul (a b : ℝ) :
    (a + b) ^ 2 ≤ (1 + a ^ 2) * (1 + b ^ 2) := by
  nlinarith [sq_nonneg (a * b - 1)]

/-- **Titu's lemma (Engel form), two terms.** For real numbers
`a`, `b` and positive real numbers `x`, `y`,
`(a + b) ^ 2 / (x + y) ≤ a ^ 2 / x + b ^ 2 / y`.

Proof idea: the difference of the two sides is
`(a * y - b * x) ^ 2 / (x * y * (x + y))`, a square divided by a
positive quantity. This is the `n = 2` specialization of the
classical Engel form of Cauchy-Schwarz (see References); the
general `n`-term statement is not claimed here. -/
theorem sq_div_add_sq_div_ge {a b x y : ℝ} (hx : 0 < x) (hy : 0 < y) :
    (a + b) ^ 2 / (x + y) ≤ a ^ 2 / x + b ^ 2 / y := by
  have hx0 : x ≠ 0 := ne_of_gt hx
  have hy0 : y ≠ 0 := ne_of_gt hy
  have hxy : (0 : ℝ) < x * y * (x + y) :=
    mul_pos (mul_pos hx hy) (add_pos hx hy)
  have hdiff : 0 ≤ a ^ 2 / x + b ^ 2 / y - (a + b) ^ 2 / (x + y) := by
    have heq : a ^ 2 / x + b ^ 2 / y - (a + b) ^ 2 / (x + y)
        = (a * y - b * x) ^ 2 / (x * y * (x + y)) := by
      field_simp
      ring
    rw [heq]
    exact div_nonneg (sq_nonneg _) hxy.le
  linarith

/-- **Titu's lemma (Engel form), three terms.** For real numbers
`a`, `b`, `c` and positive real numbers `x`, `y`, `z`,
`(a + b + c) ^ 2 / (x + y + z) ≤ a ^ 2 / x + b ^ 2 / y + c ^ 2 / z`.

Proof idea: apply the two-term lemma to the first two terms, then
again to the combined fraction and the third term. -/
theorem sq_div_add_sq_div_add_sq_div_ge {a b c x y z : ℝ}
    (hx : 0 < x) (hy : 0 < y) (hz : 0 < z) :
    (a + b + c) ^ 2 / (x + y + z) ≤ a ^ 2 / x + b ^ 2 / y + c ^ 2 / z := by
  have h1 := sq_div_add_sq_div_ge (a := a) (b := b) (x := x) (y := y) hx hy
  have h2 := sq_div_add_sq_div_ge (a := a + b) (b := c) (x := x + y)
    (y := z) (add_pos hx hy) hz
  linarith

/-- For all real numbers `a`, `b`, `c`,
`3 * (a * b + b * c + c * a) ≤ (a + b + c) ^ 2`.

Proof idea: the difference of the two sides is half the sum of
the three squared pairwise differences
`((a - b) ^ 2 + (b - c) ^ 2 + (c - a) ^ 2) / 2`. This is the
elementary inequality behind the second step of Nesbitt's proof
below, isolated as a named lemma. -/
theorem sq_sum_three_ge_three_mul_sum_prod (a b c : ℝ) :
    3 * (a * b + b * c + c * a) ≤ (a + b + c) ^ 2 := by
  nlinarith [sq_nonneg (a - b), sq_nonneg (b - c), sq_nonneg (c - a)]

/-- **Equality case of the three-variable sum lemma.** For all real
numbers `a`, `b`, `c`,
`(a + b + c) ^ 2 = 3 * (a * b + b * c + c * a)` if and only if
`a = b ∧ b = c`.

Proof idea: the difference of the two sides is half the sum of
the three squared pairwise differences,
`((a - b) ^ 2 + (b - c) ^ 2 + (c - a) ^ 2) / 2`, which vanishes
exactly when each square does. -/
theorem sq_sum_three_eq_iff {a b c : ℝ} :
    (a + b + c) ^ 2 = 3 * (a * b + b * c + c * a) ↔ a = b ∧ b = c := by
  constructor
  · intro h
    have hsum : (a - b) ^ 2 + (b - c) ^ 2 + (c - a) ^ 2 = 0 := by
      nlinarith [h]
    have hab : (a - b) ^ 2 = 0 := by
      nlinarith [sq_nonneg (a - b), sq_nonneg (b - c), sq_nonneg (c - a)]
    have hbc : (b - c) ^ 2 = 0 := by
      nlinarith [sq_nonneg (a - b), sq_nonneg (b - c), sq_nonneg (c - a)]
    constructor
    · have hab0 : a - b = 0 := by simpa using hab
      exact sub_eq_zero.mp hab0
    · have hbc0 : b - c = 0 := by simpa using hbc
      exact sub_eq_zero.mp hbc0
  · rintro ⟨rfl, rfl⟩
    ring

/-- For all real numbers `a`, `b`, `c`,
`(a + b + c) ^ 2 ≤ 3 * (a ^ 2 + b ^ 2 + c ^ 2)`.

Proof idea: the difference of the two sides is the sum of the
three squared pairwise differences
`(a - b) ^ 2 + (b - c) ^ 2 + (c - a) ^ 2`. Together with
`sq_sum_three_ge_three_mul_sum_prod` this sandwiches the cross
terms between the square of the sum and three times the sum of
squares. -/
theorem sq_sum_le_three_mul_sum_sq (a b c : ℝ) :
    (a + b + c) ^ 2 ≤ 3 * (a ^ 2 + b ^ 2 + c ^ 2) := by
  nlinarith [sq_nonneg (a - b), sq_nonneg (b - c), sq_nonneg (c - a)]

/-- **Nesbitt's inequality.** For positive real numbers `a`, `b`, `c`,
`3 / 2 ≤ a / (b + c) + b / (c + a) + c / (a + b)`.

Proof idea: write each term as a square over a product,
`a / (b + c) = a ^ 2 / (a * (b + c))`, apply the three-term Engel
form, and finish with
`(a + b + c) ^ 2 ≥ 3 * (a * b + b * c + c * a)`, whose difference is
half the sum of the three squared pairwise differences. -/
theorem nesbitt {a b c : ℝ} (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) :
    (3 : ℝ) / 2 ≤ a / (b + c) + b / (c + a) + c / (a + b) := by
  have h1 : (0 : ℝ) < a * (b + c) := mul_pos ha (add_pos hb hc)
  have h2 : (0 : ℝ) < b * (c + a) := mul_pos hb (add_pos hc ha)
  have h3 : (0 : ℝ) < c * (a + b) := mul_pos hc (add_pos ha hb)
  have ht := sq_div_add_sq_div_add_sq_div_ge (a := a) (b := b) (c := c)
    (x := a * (b + c)) (y := b * (c + a)) (z := c * (a + b)) h1 h2 h3
  have e1 : a ^ 2 / (a * (b + c)) = a / (b + c) := by
    field_simp
  have e2 : b ^ 2 / (b * (c + a)) = b / (c + a) := by
    field_simp
  have e3 : c ^ 2 / (c * (a + b)) = c / (a + b) := by
    field_simp
  have hden : a * (b + c) + b * (c + a) + c * (a + b)
      = 2 * (a * b + b * c + c * a) := by ring
  have hpos : (0 : ℝ) < 2 * (a * b + b * c + c * a) := by
    positivity
  have h3half : (3 : ℝ) / 2 ≤ (a + b + c) ^ 2 / (2 * (a * b + b * c + c * a)) := by
    rw [le_div_iff₀ hpos]
    have hle := sq_sum_three_ge_three_mul_sum_prod a b c
    linarith [hle]
  rw [hden, e1, e2, e3] at ht
  linarith

/-- **AM-GM inequality, two variables.** For nonnegative real
numbers `a` and `b`, the geometric mean does not exceed the
arithmetic mean: `Real.sqrt (a * b) ≤ (a + b) / 2`.

Proof idea: apply the squared form `four_mul_le_add_sq` to
`Real.sqrt a` and `Real.sqrt b`. With `Real.sqrt_mul` and
`Real.sq_sqrt` this gives
`4 * Real.sqrt (a * b) ≤ a + b + 2 * Real.sqrt (a * b)`, and the
claim follows by rearranging. -/
theorem geom_mean_le_arith_mean_two {a b : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) :
    Real.sqrt (a * b) ≤ (a + b) / 2 := by
  have h := four_mul_le_add_sq (Real.sqrt a) (Real.sqrt b)
  have hsqa : Real.sqrt a ^ 2 = a := Real.sq_sqrt ha
  have hsqb : Real.sqrt b ^ 2 = b := Real.sq_sqrt hb
  rw [Real.sqrt_mul ha]
  nlinarith [h, hsqa, hsqb]

/-- **Harmonic-geometric mean inequality, two variables.** For
positive real numbers `a` and `b`,
`2 * a * b / (a + b) ≤ Real.sqrt (a * b)`.

Together with `geom_mean_le_arith_mean_two` this pins the classical
chain harmonic mean ≤ geometric mean ≤ arithmetic mean for two
positive numbers. Proof idea: clearing the denominator reduces the
claim to `2 * (a * b) ≤ Real.sqrt (a * b) * (a + b)`; writing
`a * b` as `Real.sqrt (a * b) ^ 2` and using AM-GM for the
nonnegative factor `(a + b) - 2 * Real.sqrt (a * b)` closes it. -/
theorem harmonic_mean_le_geom_mean_two {a b : ℝ} (ha : 0 < a) (hb : 0 < b) :
    2 * a * b / (a + b) ≤ Real.sqrt (a * b) := by
  have hsum : (0 : ℝ) < a + b := add_pos ha hb
  have hgm := geom_mean_le_arith_mean_two ha.le hb.le
  have hsq : Real.sqrt (a * b) ^ 2 = a * b :=
    Real.sq_sqrt (mul_pos ha hb).le
  have hfactor : (0 : ℝ) ≤ Real.sqrt (a * b) * ((a + b) - 2 * Real.sqrt (a * b)) :=
    mul_nonneg (Real.sqrt_nonneg _) (by linarith)
  rw [div_le_iff₀ hsum]
  nlinarith [hfactor, hsq]

/-- **Cauchy-Schwarz inequality, two terms.** For all real numbers
`a`, `b`, `c`, `d`,
`(a * c + b * d) ^ 2 ≤ (a ^ 2 + b ^ 2) * (c ^ 2 + d ^ 2)`.

Proof idea: Lagrange's identity — the difference of the two sides
is `(a * d - b * c) ^ 2`, a single square. This is the `n = 2`
case of the classical Cauchy-Schwarz inequality; the general
finite-sum form is not claimed here. -/
theorem cauchy_schwarz_two (a b c d : ℝ) :
    (a * c + b * d) ^ 2 ≤ (a ^ 2 + b ^ 2) * (c ^ 2 + d ^ 2) := by
  nlinarith [sq_nonneg (a * d - b * c)]

/-- **Cauchy-Schwarz inequality, three terms.** For all real
numbers `a`, `b`, `c`, `d`, `e`, `f`,
`(a * d + b * e + c * f) ^ 2
  ≤ (a ^ 2 + b ^ 2 + c ^ 2) * (d ^ 2 + e ^ 2 + f ^ 2)`.

Proof idea: Lagrange's identity in three terms — the difference
of the two sides is the sum of the three pairwise squares
`(a * e - b * d) ^ 2 + (a * f - c * d) ^ 2 + (b * f - c * e) ^ 2`. -/
theorem cauchy_schwarz_three (a b c d e f : ℝ) :
    (a * d + b * e + c * f) ^ 2
      ≤ (a ^ 2 + b ^ 2 + c ^ 2) * (d ^ 2 + e ^ 2 + f ^ 2) := by
  nlinarith [sq_nonneg (a * e - b * d), sq_nonneg (a * f - c * d),
    sq_nonneg (b * f - c * e)]

/-- **Equality case of two-variable AM-GM.** For nonnegative real
numbers `a` and `b`, `Real.sqrt (a * b) = (a + b) / 2` if and only
if `a = b`.

Proof idea: the equality hypothesis rewrites
`(Real.sqrt a - Real.sqrt b) ^ 2` to `0` (using `Real.sq_sqrt` on
both sides), so `Real.sqrt a = Real.sqrt b` and squaring gives
`a = b`; the converse is `Real.sqrt_mul_self`. -/
theorem geom_mean_eq_arith_iff {a b : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) :
    Real.sqrt (a * b) = (a + b) / 2 ↔ a = b := by
  have hsqa : Real.sqrt a ^ 2 = a := Real.sq_sqrt ha
  have hsqb : Real.sqrt b ^ 2 = b := Real.sq_sqrt hb
  constructor
  · intro h
    rw [Real.sqrt_mul ha] at h
    have hzero : (Real.sqrt a - Real.sqrt b) ^ 2 = 0 := by
      linear_combination hsqa + hsqb - 2 * h
    have hroots : Real.sqrt a = Real.sqrt b := by
      have := pow_eq_zero_iff (show (2 : ℕ) ≠ 0 by norm_num) |>.mp hzero
      exact sub_eq_zero.mp this
    calc a = Real.sqrt a ^ 2 := hsqa.symm
      _ = Real.sqrt b ^ 2 := by rw [hroots]
      _ = b := hsqb
  · intro h
    subst h
    rw [Real.sqrt_mul_self ha]
    ring

/-- **Quadratic mean dominates arithmetic mean, two variables.**
For all real numbers `a` and `b`,
`(a + b) / 2 ≤ Real.sqrt ((a ^ 2 + b ^ 2) / 2)`.

Proof idea: squaring is monotone on nonnegative reals, and
`((a + b) / 2) ^ 2 ≤ (a ^ 2 + b ^ 2) / 2` because the difference is
`(a - b) ^ 2 / 4`. Taking square roots and using
`Real.sqrt_sq_eq_abs` together with `le_abs_self` finishes. -/
theorem arith_le_quadratic_mean_two (a b : ℝ) :
    (a + b) / 2 ≤ Real.sqrt ((a ^ 2 + b ^ 2) / 2) := by
  have h : ((a + b) / 2) ^ 2 ≤ (a ^ 2 + b ^ 2) / 2 := by
    nlinarith [sq_nonneg (a - b)]
  have h2 := Real.sqrt_le_sqrt h
  rw [Real.sqrt_sq_eq_abs] at h2
  exact (le_abs_self _).trans h2

/-- **Triangle inequality, two terms.** For all real numbers
`a`, `b`, `c`, `d`,
`Real.sqrt ((a + c) ^ 2 + (b + d) ^ 2)
  ≤ Real.sqrt (a ^ 2 + b ^ 2) + Real.sqrt (c ^ 2 + d ^ 2)`.

Proof idea: square both sides (both are nonnegative). With
`X = Real.sqrt (a ^ 2 + b ^ 2)` and `Y = Real.sqrt (c ^ 2 + d ^ 2)`,
the squared claim expands to `2 * (a * c + b * d) ≤ 2 * (X * Y)`,
and `a * c + b * d ≤ X * Y` is the two-term Cauchy-Schwarz
inequality `cauchy_schwarz_two` after taking square roots
(`abs_le_of_sq_le_sq`). This is the `n = 2` case of the classical
triangle inequality for vectors; the general inner-product-space
form is not claimed here. -/
theorem sqrt_add_sqrt_ge_sqrt_add_two (a b c d : ℝ) :
    Real.sqrt ((a + c) ^ 2 + (b + d) ^ 2)
      ≤ Real.sqrt (a ^ 2 + b ^ 2) + Real.sqrt (c ^ 2 + d ^ 2) := by
  have hX2 : Real.sqrt (a ^ 2 + b ^ 2) ^ 2 = a ^ 2 + b ^ 2 :=
    Real.sq_sqrt (by positivity)
  have hY2 : Real.sqrt (c ^ 2 + d ^ 2) ^ 2 = c ^ 2 + d ^ 2 :=
    Real.sq_sqrt (by positivity)
  have hcs := cauchy_schwarz_two a b c d
  have hXY : a * c + b * d
      ≤ Real.sqrt (a ^ 2 + b ^ 2) * Real.sqrt (c ^ 2 + d ^ 2) := by
    have hsq : (a * c + b * d) ^ 2
        ≤ (Real.sqrt (a ^ 2 + b ^ 2) * Real.sqrt (c ^ 2 + d ^ 2)) ^ 2 := by
      rw [mul_pow, hX2, hY2]
      exact hcs
    exact (le_abs_self _).trans
      (abs_le_of_sq_le_sq hsq (mul_nonneg (Real.sqrt_nonneg _)
        (Real.sqrt_nonneg _)))
  have hsum : (a + c) ^ 2 + (b + d) ^ 2
      ≤ (Real.sqrt (a ^ 2 + b ^ 2) + Real.sqrt (c ^ 2 + d ^ 2)) ^ 2 := by
    nlinarith [hXY, hX2, hY2]
  have hle := Real.sqrt_le_sqrt hsum
  rwa [Real.sqrt_sq (add_nonneg (Real.sqrt_nonneg _) (Real.sqrt_nonneg _))]
    at hle

/-- **Brahmagupta-Fibonacci identity.** For all real numbers
`a`, `b`, `c`, `d`,
`(a ^ 2 + b ^ 2) * (c ^ 2 + d ^ 2)
  = (a * c - b * d) ^ 2 + (a * d + b * c) ^ 2`.

Proof idea: expand both sides; every cross term cancels. This is
the algebraic identity behind the two-term Cauchy-Schwarz proof
above (its difference form), stated here as an equality. -/
theorem brahmagupta_fibonacci_identity (a b c d : ℝ) :
    (a ^ 2 + b ^ 2) * (c ^ 2 + d ^ 2)
      = (a * c - b * d) ^ 2 + (a * d + b * c) ^ 2 := by
  ring

/-- **AM-GM for three cubes.** For nonnegative real numbers
`a`, `b`, `c`, `3 * a * b * c ≤ a ^ 3 + b ^ 3 + c ^ 3`.

Proof idea: the difference factors as
`(a + b + c) * (a ^ 2 + b ^ 2 + c ^ 2 - a * b - b * c - c * a)`,
the first factor is nonnegative by assumption and the second is
half the sum of the three squared pairwise differences. -/
theorem three_mul_le_sum_cubes {a b c : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hc : 0 ≤ c) :
    3 * a * b * c ≤ a ^ 3 + b ^ 3 + c ^ 3 := by
  have hfactor : (0 : ℝ) ≤ (a + b + c)
      * (a ^ 2 + b ^ 2 + c ^ 2 - (a * b + b * c + c * a)) := by
    apply mul_nonneg (by positivity)
    nlinarith [sq_nonneg (a - b), sq_nonneg (b - c), sq_nonneg (c - a)]
  nlinarith [hfactor]

/-- **Square of the arithmetic mean ≤ mean of squares, two
variables.** For all real numbers `a` and `b`,
`((a + b) / 2) ^ 2 ≤ (a ^ 2 + b ^ 2) / 2`.

Proof idea: the difference of the two sides is `(a - b) ^ 2 / 4`.
This is the squared form behind `arith_le_quadratic_mean_two`,
stated separately because several proofs manipulate the squared
form directly. -/
theorem sq_arith_mean_le_mean_sq_two (a b : ℝ) :
    ((a + b) / 2) ^ 2 ≤ (a ^ 2 + b ^ 2) / 2 := by
  nlinarith [sq_nonneg (a - b)]

end HCSMath

-- Axiom audit for the theorems above. Expected output: only the
-- standard axioms (propext, Classical.choice, Quot.sound) or none.
#print axioms HCSMath.four_mul_le_add_sq
#print axioms HCSMath.ratio_add_ratio_ge_two
#print axioms HCSMath.four_mul_le_one_add_sq_mul
#print axioms HCSMath.four_div_le_inv_add_inv
#print axioms HCSMath.eight_mul_le_prod_add
#print axioms HCSMath.add_sq_le_one_add_sq_mul
#print axioms HCSMath.sq_div_add_sq_div_ge
#print axioms HCSMath.sq_div_add_sq_div_add_sq_div_ge
#print axioms HCSMath.sq_sum_three_ge_three_mul_sum_prod
#print axioms HCSMath.sq_sum_three_eq_iff
#print axioms HCSMath.sq_sum_le_three_mul_sum_sq
#print axioms HCSMath.brahmagupta_fibonacci_identity
#print axioms HCSMath.sq_arith_mean_le_mean_sq_two
#print axioms HCSMath.three_mul_le_sum_cubes
#print axioms HCSMath.nesbitt
#print axioms HCSMath.geom_mean_le_arith_mean_two
#print axioms HCSMath.harmonic_mean_le_geom_mean_two
#print axioms HCSMath.cauchy_schwarz_two
#print axioms HCSMath.cauchy_schwarz_three
#print axioms HCSMath.geom_mean_eq_arith_iff
#print axioms HCSMath.arith_le_quadratic_mean_two
#print axioms HCSMath.sqrt_add_sqrt_ge_sqrt_add_two
