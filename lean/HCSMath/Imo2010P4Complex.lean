/-
Copyright (c) 2026 TimFromHCS / HCSMEDIA. Released under MIT license
(see repository LICENSE).
-/

import Mathlib

/-!
# IMO 2010 Problem 4 — complex unit-circle model

Status: **the IMO statement below is NOT formally verified.**
`Imo2010P4ComplexStatement` is defined, not proved. The one proved
result in this file is the power-of-the-point identity
`imo2010P4_power_of_point` (exact proposition
`Imo2010P4PowerOfPoint`), and only that identity may be cited as
kernel-checked, subject to the axiom audit printed at the end of
this file. It does not prove the IMO conclusion.

Context: `HCSMath.Imo2010P4Statement` (in `HCSMath/Imo2010P4.lean`)
formalizes the official statement in Euclidean terms. Per the
Lead's signed decision (Issue #1 comment 7736700707, 2026-12-15),
the primary proof route is the coordinate/complex model on the
unit circle, because the second intersections `K, L, M` become
rational functions of `P` and the conclusion becomes an algebraic
identity, with configuration cases handled algebraically instead
of by directed-angle case splits. This file is step 1 of that
route: the complex-model statement, with the same fidelity
discipline, plus step 1 of the algebraic skeleton (the
power-of-the-point identity, proved below). **Equivalence with the Euclidean statement is not
claimed here** — that bridge (unit-circle normalization of a
general triangle, interior = strict barycentric coordinates,
tangent characterization) is its own lemma for a later slice.

## Translation choices

Points are complex numbers; the circumcircle is the unit circle
(centre `0`, radius `1`), which is without loss of generality for
the Euclidean statement by similarity, but that reduction is part
of the unproved bridge, not assumed silently.

- Triangle: `‖a‖ = ‖b‖ = ‖c‖ = 1` with `a, b, c` pairwise distinct.
  Three distinct points on a circle are never collinear, so this
  matches the non-degenerate triangle.
- `P` inside: strict barycentric coordinates
  `p = α • a + β • b + γ • c` with real `α, β, γ > 0`,
  `α + β + γ = 1` (written with casts to `ℂ`). Strict positivity
  is the strict interior, matching "inside" in the official paper.
- Second intersections: `‖k‖ = 1`, `k ≠ a`, and `p` on the real
  line through `a` and `k`, encoded as `∃ t : ℝ, p = a + t * (k - a)`.
  A real parameter is exactly collinearity over `ℝ`; likewise
  `l` for `b`, `m` for `c`.
- `S`: on line `AB`, `∃ t : ℝ, s = a + t * (b - a)`, and tangent
  at `c`: the radius `0 → c` is perpendicular to `s - c`, encoded
  as `((s - c) * conj c).re = 0`. As in the Euclidean file, the
  existence of such an `s` excludes the parallel case `CA = CB`;
  no separate hypothesis is added, matching the official paper.
- Hypothesis `SC = SP` is `‖s - c‖ = ‖s - p‖`; goal `MK = ML` is
  `‖m - k‖ = ‖m - l‖`. Norms are unsigned distances.

## Algebraic proof skeleton

Step 1 is the power-of-the-point identity, stated below as
`Imo2010P4PowerOfPoint` and proved as `imo2010P4_power_of_point`. With `s = a + t * (b - a)`, `t` real,
the signed lengths along line `AB` give
`‖s - c‖ ^ 2 = -t * (1 - t) * ‖b - a‖ ^ 2`
(the right side is the signed product `SA * SB`; it is positive
exactly when `s` lies outside the segment `AB`, as it must for a
tangent point). Derivation: tangency gives
`Re (s * conj c) = Re (c * conj c) = 1`, hence
`‖s - c‖ ^ 2 = ‖s‖ ^ 2 - 2 * Re (s * conj c) + 1 = ‖s‖ ^ 2 - 1`,
and expanding `‖(1 - t) * a + t * b‖ ^ 2` with `‖a‖ = ‖b‖ = 1`
gives `‖s‖ ^ 2 - 1 = -t * (1 - t) * ‖b - a‖ ^ 2`. Both steps are
coordinate expansions; the proof below does exactly that
(`Complex.sq_norm`, `Complex.normSq_apply`, then
`linear_combination` with the three unit-circle equations and the
tangency equation).

Step 2 (later): with `‖s - c‖ = ‖s - p‖`, the identity pins `p`
to a real-algebraic curve; substituting the rational expressions
for `k, l, m` as second intersections (for a chord through `a`
and `p`, `k` is determined by `k + a * conj k`-style relations
from `‖k‖ = 1` and real collinearity) should reduce
`‖m - k‖ = ‖m - l‖` to an identity in `a, b, c, p` and their
conjugates with `conj a = a⁻¹` etc. on the unit circle. Whether
that computation stays tractable is the open risk the Lead named;
directed angles are the fallback.

Made with love by HCSMEDIA and TimFromHCS.
-/

namespace HCSMath

/-- **IMO 2010 Problem 4, complex unit-circle model, statement
only.** Defined, not proved; equivalence with
`HCSMath.Imo2010P4Statement` is not claimed. See the file header. -/
def Imo2010P4ComplexStatement : Prop :=
  ∀ (a b c p k l m s : ℂ),
    ‖a‖ = 1 → ‖b‖ = 1 → ‖c‖ = 1 →
    a ≠ b → b ≠ c → a ≠ c →
    (∃ α β γ : ℝ, 0 < α ∧ 0 < β ∧ 0 < γ ∧ α + β + γ = 1 ∧
      p = (α : ℂ) * a + (β : ℂ) * b + (γ : ℂ) * c) →
    ‖k‖ = 1 → k ≠ a → (∃ t : ℝ, p = a + (t : ℂ) * (k - a)) →
    ‖l‖ = 1 → l ≠ b → (∃ t : ℝ, p = b + (t : ℂ) * (l - b)) →
    ‖m‖ = 1 → m ≠ c → (∃ t : ℝ, p = c + (t : ℂ) * (m - c)) →
    (∃ t : ℝ, s = a + (t : ℂ) * (b - a)) →
    ((s - c) * (starRingEnd ℂ c)).re = 0 →
    ‖s - c‖ = ‖s - p‖ →
    ‖m - k‖ = ‖m - l‖

/-- **Power of the point `S`.** For
`s = a + t * (b - a)` with `t` real and `a, b, c` on the unit
circle, tangency at `c` gives
`‖s - c‖ ^ 2 = -t * (1 - t) * ‖b - a‖ ^ 2` (signed `SA * SB`).
Proved as `imo2010P4_power_of_point` below; derivation in the
file header. -/
def Imo2010P4PowerOfPoint : Prop :=
  ∀ (a b c s : ℂ) (t : ℝ),
    ‖a‖ = 1 → ‖b‖ = 1 → ‖c‖ = 1 →
    s = a + (t : ℂ) * (b - a) →
    ((s - c) * (starRingEnd ℂ c)).re = 0 →
    ‖s - c‖ ^ 2 = -t * (1 - t) * ‖b - a‖ ^ 2

/-- **Power of the point `S`, proved.** This is step 1 of the
algebraic skeleton from the Lead's signed decision (Issue #1
comment 7736700707): the exact proposition
`Imo2010P4PowerOfPoint`, nothing stronger. In particular this
does not prove `Imo2010P4ComplexStatement` or the IMO 2010
Problem 4 conclusion.

Proof: expand all squared norms in real/imaginary coordinates
(`Complex.sq_norm`, `Complex.normSq_apply`); the goal is then a
polynomial identity modulo the three unit-circle equations and
the tangency equation, closed by `linear_combination` with
coefficients `(1 - t)`, `t`, `-1`, `-2` respectively. -/
theorem imo2010P4_power_of_point : Imo2010P4PowerOfPoint := by
  intro a b c s t ha hb hc hs htang
  have hsq : ∀ z : ℂ, ‖z‖ ^ 2 = z.re ^ 2 + z.im ^ 2 := by
    intro z
    rw [Complex.sq_norm, Complex.normSq_apply]
    ring
  have ha' : a.re ^ 2 + a.im ^ 2 = 1 := by
    rw [← hsq a, ha]
    norm_num
  have hb' : b.re ^ 2 + b.im ^ 2 = 1 := by
    rw [← hsq b, hb]
    norm_num
  have hc' : c.re ^ 2 + c.im ^ 2 = 1 := by
    rw [← hsq c, hc]
    norm_num
  have hs_re : s.re = a.re + t * (b.re - a.re) := by
    rw [hs]
    simp only [Complex.add_re, Complex.mul_re, Complex.ofReal_re,
      Complex.ofReal_im, Complex.sub_re, Complex.sub_im]
    ring
  have hs_im : s.im = a.im + t * (b.im - a.im) := by
    rw [hs]
    simp only [Complex.add_im, Complex.mul_im, Complex.ofReal_re,
      Complex.ofReal_im, Complex.sub_re, Complex.sub_im]
    ring
  have htang' : (s.re - c.re) * c.re + (s.im - c.im) * c.im = 0 := by
    have h := htang
    simp only [Complex.mul_re, Complex.sub_re, Complex.sub_im,
      Complex.conj_re, Complex.conj_im] at h
    linear_combination h
  rw [hs_re, hs_im] at htang'
  rw [hsq (s - c), hsq (b - a)]
  simp only [Complex.sub_re, Complex.sub_im]
  rw [hs_re, hs_im]
  linear_combination (1 - t) * ha' + t * hb' - hc' - 2 * htang'

end HCSMath

-- Axiom audit for the one proved result above. Output is printed
-- during `lake build`; expected: only the standard axioms
-- (propext, Classical.choice, Quot.sound) or none.
#print axioms HCSMath.imo2010P4_power_of_point
