/-
Copyright (c) 2026 TimFromHCS / HCSMEDIA. Released under MIT license
(see repository LICENSE).
-/

import Mathlib

/-!
# IMO 2010 Problem 4 — complex unit-circle model

Status: **the complex-model statement below is proved**
(`imo2010P4_complex_statement`); equivalence with the Euclidean
official statement is NOT claimed (bridge lemma outstanding). The proved
results in this file are the power-of-the-point identity
`imo2010P4_power_of_point` (exact proposition
`Imo2010P4PowerOfPoint`), the second-intersection formula
`imo2010P4_second_intersection_formula` (exact proposition
`Imo2010P4SecondIntersectionFormula`), the step-2 transport
`imo2010P4_step2_transport` (exact proposition
`Imo2010P4Step2Transport`) and its signed similarity corollary
`imo2010P4_similarity_signed` (exact proposition
`Imo2010P4SimilaritySigned`) and the step-2(b) chord-uniqueness
bridge `imo2010P4_second_intersection_unique` (exact
proposition `Imo2010P4SecondIntersectionUnique`) and the
SC = SP condition polynomial `imo2010P4_sc_sp_condition`
(exact proposition `Imo2010P4ScSpCondition`, identity
Lemma 1), and only those may be cited
as kernel-checked, subject to the axiom audits printed at the end
of this file. Neither proves the IMO conclusion.

Context: `HCSMath.Imo2010P4Statement` (in `HCSMath/Imo2010P4.lean`)
formalizes the official statement in Euclidean terms. Per the
Lead's signed decision (Issue #1 comment 7736700707, 2026-12-15),
the primary proof route is the coordinate/complex model on the
unit circle, because the second intersections `K, L, M` become
rational functions of `P` and the conclusion becomes an algebraic
identity, with configuration cases handled algebraically instead
of by directed-angle case splits. This file is step 1 of that
route: the complex-model statement, with the same fidelity
discipline, plus the algebraic skeleton steps proved below (the
power-of-the-point identity and the rational second-intersection
formula). **Equivalence with the Euclidean statement is not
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

Step 2 is the rational second-intersection formula, stated below
as `Imo2010P4SecondIntersectionFormula` and proved as
`imo2010P4_second_intersection_formula` (Lead's signed decision,
Issue #1 comment 7737491290): for a vertex `a` on the unit circle
and `p ≠ a`, the point `k = (p - a) / (1 - a * conj p)` lies on
the unit circle, satisfies the chord equation
`p + a * k * conj p = a + k` (the line through `a` and `k`, in
complex form), and is the unique point satisfying that equation.
Applied cyclically with `a := b` and `a := c` this gives the
rational expressions for `l` and `m`; no separate copies are
formalized. Note `k ≠ a` is NOT claimed: for `p` on the tangent
line at `a` (e.g. `a = 1`, `p = 1 + i`) the formula gives `k = a`,
the double intersection; distinctness needs the interior
hypothesis and belongs to a later slice, as does converting the
chord equation to the real-parameter collinearity used in
`Imo2010P4ComplexStatement`.

Step 2(a) (Lead's signed assignment, Issue #1 comment
7738589038): transport the power identity along the hypothesis
`‖s - c‖ = ‖s - p‖` (the `SC = SP` configuration) to get
`‖s - p‖ ^ 2 = -t * (1 - t) * ‖b - a‖ ^ 2`, stated exactly as
`Imo2010P4Step2Transport` and proved as
`imo2010P4_step2_transport`. This is deliberately a separate
named proposition, not merged with the similarity reading: the
corollary `SP ^ 2 = SA * SB` in signed coordinate form,
`‖s - p‖ ^ 2 = (-t * ‖b - a‖) * ((1 - t) * ‖b - a‖)` with the
signed displacements from `s` to `a` resp. `b` along the
direction `a → b`, is stated separately as
`Imo2010P4SimilaritySigned` and proved as
`imo2010P4_similarity_signed`. Note `p` enters step 2(a) only
through the norm equality: no interior/barycentric hypothesis
is needed or added, and neither result proves the IMO
conclusion.

Step 2(b), first intermediate (Lead's signed assignment,
Issue #1 comment 7738852320): the chord-uniqueness bridge
`imo2010P4_second_intersection_unique` converts the statement's
real-parameter collinearity for `k` (resp. `l`, `m` cyclically)
into the rational formula: a unit-circle point `k'` with `p`
on the real line through `a` and `k'` satisfies the chord
equation, hence equals `(p - a) / (1 - a * conj p)` by the
uniqueness part of the second-intersection formula. This is
what lets the norm identity `‖m - k‖ = ‖m - l‖` be substituted
with rational expressions at all; that identity itself is not
proved here.

Step 3 (later): with `‖s - c‖ = ‖s - p‖`, the power identity pins
`p` to a real-algebraic curve; substituting the rational
expressions for `k, l, m` should reduce `‖m - k‖ = ‖m - l‖` to an
identity in `a, b, c, p` and their conjugates with
`conj a = a⁻¹` etc. on the unit circle. Whether that computation
stays tractable is the open risk the Lead named; directed angles
are the fallback.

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

/-- **Second-intersection formula.** For `a` on the unit circle and
`p ≠ a`, the rational expression `k = (p - a) / (1 - a * conj p)`
lies on the unit circle, satisfies the chord equation
`p + a * k * conj p = a + k`, and is the unique point satisfying
that equation. Cyclically this gives `l` (with `a := b`) and `m`
(with `a := c`). Distinctness `k ≠ a` is not claimed (tangent
case `k = a` occurs for `p` on the tangent line at `a`).
Proved as `imo2010P4_second_intersection_formula` below. -/
def Imo2010P4SecondIntersectionFormula : Prop :=
  ∀ (a p : ℂ), ‖a‖ = 1 → p ≠ a →
    let k := (p - a) / (1 - a * (starRingEnd ℂ p))
    ‖k‖ = 1 ∧
    p + a * k * (starRingEnd ℂ p) = a + k ∧
    ∀ k' : ℂ, p + a * k' * (starRingEnd ℂ p) = a + k' → k' = k

/-- **Second-intersection formula, proved.** Exact proposition
`Imo2010P4SecondIntersectionFormula`, nothing stronger; in
particular this does not prove `Imo2010P4ComplexStatement` or the
IMO 2010 Problem 4 conclusion.

Proof: write `d = 1 - a * conj p`. From `‖a‖ = 1`,
`a * conj a = 1` (coordinate expansion), so
`d = a * conj (a - p)`, hence `d ≠ 0` when `p ≠ a` and
`‖d‖ = ‖p - a‖`, which gives `‖k‖ = 1` for `k = (p - a) / d`.
The chord equation and uniqueness are then the single algebraic
identity `k' * d = p - a` rearranged (`linear_combination`). -/
theorem imo2010P4_second_intersection_formula :
    Imo2010P4SecondIntersectionFormula := by
  intro a p ha hpa
  set d := 1 - a * (starRingEnd ℂ p) with hd
  have ha' : a.re ^ 2 + a.im ^ 2 = 1 := by
    have hsq : ‖a‖ ^ 2 = a.re ^ 2 + a.im ^ 2 := by
      rw [Complex.sq_norm, Complex.normSq_apply]
      ring
    rw [← hsq, ha]
    norm_num
  have haa : a * (starRingEnd ℂ a) = 1 := by
    apply Complex.ext <;>
      simp only [Complex.mul_re, Complex.mul_im, Complex.conj_re,
        Complex.conj_im, Complex.one_re, Complex.one_im]
    · linear_combination ha'
    · ring
  have hden_eq : d = a * (starRingEnd ℂ (a - p)) := by
    rw [hd, map_sub, mul_sub, haa]
  have ha0 : a ≠ 0 := by
    intro h
    rw [h] at ha
    simp at ha
  have hden : d ≠ 0 := by
    rw [hden_eq]
    apply mul_ne_zero ha0
    rw [map_sub, sub_ne_zero]
    intro h
    apply hpa
    have h2 := congrArg (starRingEnd ℂ) h
    simpa using h2.symm
  have hnorm_den : ‖d‖ = ‖p - a‖ := by
    rw [hden_eq, norm_mul, ha, one_mul, norm_sub_rev p a,
      Complex.norm_def, Complex.norm_def, Complex.normSq_conj]
  have hk : (p - a) / d * d = p - a := div_mul_cancel₀ _ hden
  show ‖(p - a) / d‖ = 1 ∧
    p + a * ((p - a) / d) * (starRingEnd ℂ p) = a + (p - a) / d ∧
    ∀ k' : ℂ, p + a * k' * (starRingEnd ℂ p) = a + k' →
      k' = (p - a) / d
  refine ⟨?_, ?_, ?_⟩
  · rw [norm_div, hnorm_den]
    exact div_self (norm_ne_zero_iff.mpr (sub_ne_zero.mpr hpa))
  · apply mul_right_cancel₀ hden
    linear_combination
      (a * (starRingEnd ℂ p) - 1) * hk + (p - a) * hd
  · intro k' hk'
    rw [eq_div_iff hden]
    linear_combination -hk' + k' * hd

/-- **Step-2 transport.** From the hypotheses of
`Imo2010P4PowerOfPoint` (unit circle, `s = a + t * (b - a)` with
`t` real, tangency at `c`) plus the `SC = SP` hypothesis
`‖s - c‖ = ‖s - p‖`, the signed power identity transports to
`p`: `‖s - p‖ ^ 2 = -t * (1 - t) * ‖b - a‖ ^ 2`. Proved as
`imo2010P4_step2_transport` below (Lead's signed assignment,
Issue #1 comment 7738589038). -/
def Imo2010P4Step2Transport : Prop :=
  ∀ (a b c s p : ℂ) (t : ℝ),
    ‖a‖ = 1 → ‖b‖ = 1 → ‖c‖ = 1 →
    s = a + (t : ℂ) * (b - a) →
    ((s - c) * (starRingEnd ℂ c)).re = 0 →
    ‖s - c‖ = ‖s - p‖ →
    ‖s - p‖ ^ 2 = -t * (1 - t) * ‖b - a‖ ^ 2

/-- **Step-2 transport, proved.** Exact proposition
`Imo2010P4Step2Transport`, nothing stronger; in particular this
does not prove `Imo2010P4ComplexStatement` or the IMO 2010
Problem 4 conclusion. Proof: one rewrite along `‖s - c‖ =
‖s - p‖`, then `imo2010P4_power_of_point`. The value is the
named exact proposition: step 2(b) can consume `‖s - p‖ ^ 2`
directly without re-deriving the sign convention. -/
theorem imo2010P4_step2_transport : Imo2010P4Step2Transport := by
  intro a b c s p t ha hb hc hs htang hsp
  rw [← hsp]
  exact imo2010P4_power_of_point a b c s t ha hb hc hs htang

/-- **Similarity corollary, signed coordinate form.** Under the
same hypotheses as `Imo2010P4Step2Transport`, `SP ^ 2 = SA * SB`
with signed lengths along line `AB`: the signed displacement
from `s = a + t * (b - a)` to `a` in the direction `a → b` is
`-t * ‖b - a‖`, and from `s` to `b` is `(1 - t) * ‖b - a‖`, so
`‖s - p‖ ^ 2 = (-t * ‖b - a‖) * ((1 - t) * ‖b - a‖)`. Stated
separately from the transport, not merged into one lemma.
Proved as `imo2010P4_similarity_signed` below. -/
def Imo2010P4SimilaritySigned : Prop :=
  ∀ (a b c s p : ℂ) (t : ℝ),
    ‖a‖ = 1 → ‖b‖ = 1 → ‖c‖ = 1 →
    s = a + (t : ℂ) * (b - a) →
    ((s - c) * (starRingEnd ℂ c)).re = 0 →
    ‖s - c‖ = ‖s - p‖ →
    ‖s - p‖ ^ 2 = (-t * ‖b - a‖) * ((1 - t) * ‖b - a‖)

/-- **Similarity corollary, proved.** Exact proposition
`Imo2010P4SimilaritySigned`, nothing stronger; in particular
this does not prove `Imo2010P4ComplexStatement` or the IMO 2010
Problem 4 conclusion. Proof: `imo2010P4_step2_transport`, then
`ring` to read the right side as the signed product. -/
theorem imo2010P4_similarity_signed : Imo2010P4SimilaritySigned := by
  intro a b c s p t ha hb hc hs htang hsp
  rw [imo2010P4_step2_transport a b c s p t ha hb hc hs htang hsp]
  ring

/-- **Second-intersection uniqueness bridge.** For `a` and `k'`
on the unit circle, `p ≠ a`, and `p` on the real line through
`a` and `k'` (the collinearity encoding of
`Imo2010P4ComplexStatement`), `k'` is the rational expression
`(p - a) / (1 - a * conj p)`. Cyclically this identifies `l`
and `m` with their formulas. Proved as
`imo2010P4_second_intersection_unique` below (Lead's signed
assignment, Issue #1 comment 7738852320). -/
def Imo2010P4SecondIntersectionUnique : Prop :=
  ∀ (a p k' : ℂ), ‖a‖ = 1 → ‖k'‖ = 1 → p ≠ a →
    (∃ t : ℝ, p = a + (t : ℂ) * (k' - a)) →
    k' = (p - a) / (1 - a * (starRingEnd ℂ p))

/-- **Second-intersection uniqueness bridge, proved.** Exact
proposition `Imo2010P4SecondIntersectionUnique`, nothing
stronger; in particular this does not prove
`Imo2010P4ComplexStatement`, the norm identity
`‖m - k‖ = ‖m - l‖`, or the IMO 2010 Problem 4 conclusion.

Proof: real-parameter collinearity plus `a * conj a = 1` and
`k' * conj k' = 1` gives the chord equation
`p + a * k' * conj p = a + k'` by `linear_combination`; the
uniqueness part of `imo2010P4_second_intersection_formula`
then identifies `k'` with the rational expression. -/
theorem imo2010P4_second_intersection_unique :
    Imo2010P4SecondIntersectionUnique := by
  intro a p k' ha hk hpa hcol
  obtain ⟨t, hp⟩ := hcol
  have hunit : ∀ z : ℂ, ‖z‖ = 1 → z * (starRingEnd ℂ z) = 1 := by
    intro z hz
    have hz' : z.re ^ 2 + z.im ^ 2 = 1 := by
      have hsq : ‖z‖ ^ 2 = z.re ^ 2 + z.im ^ 2 := by
        rw [Complex.sq_norm, Complex.normSq_apply]
        ring
      rw [← hsq, hz]
      norm_num
    apply Complex.ext <;>
      simp only [Complex.mul_re, Complex.mul_im, Complex.conj_re,
        Complex.conj_im, Complex.one_re, Complex.one_im]
    · linear_combination hz'
    · ring
  have haa := hunit a ha
  have hkk := hunit k' hk
  have hconj : (starRingEnd ℂ p) =
      (starRingEnd ℂ a) +
        (t : ℂ) * ((starRingEnd ℂ k') - (starRingEnd ℂ a)) := by
    rw [hp]
    simp only [map_add, map_mul, map_sub, Complex.conj_ofReal]
  have hchord : p + a * k' * (starRingEnd ℂ p) = a + k' := by
    rw [hconj, hp]
    linear_combination (k' - (t : ℂ) * k') * haa + (a * (t : ℂ)) * hkk
  exact (imo2010P4_second_intersection_formula a p ha hpa).2.2 k' hchord

/-- **SC = SP condition polynomial (identity Lemma 1).** Under the
unit-circle, chord, tangency and `‖s - c‖ = ‖s - p‖` hypotheses,
the complex polynomial
`C = 2abc·conj p - ab·p·conj p - ab - ac²·conj p + ap
     - bc²·conj p + bp + c²·p·conj p + c² - 2cp`
vanishes. This is the exact factor isolated in the step-2(b)
factorization of the goal numerator `(a - b)(p·conj p - 1)²·C`
(Lead's signed assignment, Issue #1 comment 7739325658; claim
7739416653, queue confirmed 7739430288). Proved as
`imo2010P4_sc_sp_condition` below. This does not prove
`‖m - k‖ = ‖m - l‖`, `Imo2010P4ComplexStatement`, or the IMO
2010 Problem 4 conclusion: denominator nonvanishing and the
norm-equality assembly are the remaining identity lemmas. -/
def Imo2010P4ScSpCondition : Prop :=
  ∀ (a b c s p : ℂ),
    ‖a‖ = 1 → ‖b‖ = 1 → ‖c‖ = 1 →
    (∃ t : ℝ, s = a + (t : ℂ) * (b - a)) →
    ((s - c) * (starRingEnd ℂ c)).re = 0 →
    ‖s - c‖ = ‖s - p‖ →
    2 * a * b * c * (starRingEnd ℂ p) - a * b * p * (starRingEnd ℂ p) -
      a * b - a * c ^ 2 * (starRingEnd ℂ p) + a * p -
      b * c ^ 2 * (starRingEnd ℂ p) + b * p +
      c ^ 2 * p * (starRingEnd ℂ p) + c ^ 2 - 2 * c * p = 0

/-- **SC = SP condition polynomial, proved.** Exact proposition
`Imo2010P4ScSpCondition`, nothing stronger.

Proof (complex-native, no re/im expansion of the goal): the
chord equation `s + ab·conj s = a + b` and the tangency equation
in the form `s + c²·conj s = 2c` give, by subtraction and by the
`ab`/`c²` combination respectively,
`(ab - c²)·conj s = a + b - 2c` and
`(ab - c²)·s = 2abc - c²(a + b)`.
The hypothesis `‖s - c‖ = ‖s - p‖` plus tangency gives
`p·conj p - s·conj p - p·conj s + 1 = 0`.
The goal is then the exact polynomial combination
`(c² - ab)` times that equation, minus `p` times the first
displayed equation, minus `conj p` times the second
(`linear_combination`; coefficients checked symbolically
before submission, kernel verdict is the CI build). -/
theorem imo2010P4_sc_sp_condition : Imo2010P4ScSpCondition := by
  intro a b c s p ha hb hc hs htang hsp
  obtain ⟨t, hs⟩ := hs
  have hsq : ∀ z : ℂ, ‖z‖ ^ 2 = z.re ^ 2 + z.im ^ 2 := by
    intro z
    rw [Complex.sq_norm, Complex.normSq_apply]
    ring
  have hc' : c.re ^ 2 + c.im ^ 2 = 1 := by
    rw [← hsq c, hc]
    norm_num
  have hunit : ∀ z : ℂ, ‖z‖ = 1 → z * (starRingEnd ℂ z) = 1 := by
    intro z hz
    have hz' : z.re ^ 2 + z.im ^ 2 = 1 := by
      rw [← hsq z, hz]
      norm_num
    apply Complex.ext <;>
      simp only [Complex.mul_re, Complex.mul_im, Complex.conj_re,
        Complex.conj_im, Complex.one_re, Complex.one_im]
    · linear_combination hz'
    · ring
  have haa := hunit a ha
  have hbb := hunit b hb
  have hcc := hunit c hc
  have hconj_s : (starRingEnd ℂ s) =
      (starRingEnd ℂ a) +
        (t : ℂ) * ((starRingEnd ℂ b) - (starRingEnd ℂ a)) := by
    rw [hs]
    simp only [map_add, map_mul, map_sub, Complex.conj_ofReal]
  have hchord : s + a * b * (starRingEnd ℂ s) = a + b := by
    rw [hconj_s, hs]
    linear_combination (b * (1 - (t : ℂ))) * haa + (a * (t : ℂ)) * hbb
  have htang' : (s.re - c.re) * c.re + (s.im - c.im) * c.im = 0 := by
    have h := htang
    simp only [Complex.mul_re, Complex.sub_re, Complex.sub_im,
      Complex.conj_re, Complex.conj_im] at h
    linear_combination h
  have htang_c : s * (starRingEnd ℂ c) + c * (starRingEnd ℂ s) =
      ((2 : ℝ) : ℂ) := by
    apply Complex.ext <;>
      simp only [Complex.add_re, Complex.add_im, Complex.mul_re,
        Complex.mul_im, Complex.conj_re, Complex.conj_im,
        Complex.ofReal_re, Complex.ofReal_im]
    · linear_combination 2 * htang' + 2 * hc'
    · ring
  have htwo : ((2 : ℝ) : ℂ) = 2 := by norm_num
  rw [htwo] at htang_c
  have htang2 : s + c ^ 2 * (starRingEnd ℂ s) = 2 * c := by
    linear_combination c * htang_c - s * hcc
  have hI : (a * b - c ^ 2) * (starRingEnd ℂ s) = a + b - 2 * c := by
    linear_combination hchord - htang2
  have hS : (a * b - c ^ 2) * s = 2 * a * b * c - c ^ 2 * (a + b) := by
    linear_combination a * b * htang2 - c ^ 2 * hchord
  have hsp2 : (s.re - p.re) ^ 2 + (s.im - p.im) ^ 2 =
      (s.re - c.re) ^ 2 + (s.im - c.im) ^ 2 := by
    have h : ‖s - p‖ ^ 2 = ‖s - c‖ ^ 2 := by rw [← hsp]
    rw [hsq (s - p), hsq (s - c)] at h
    simp only [Complex.sub_re, Complex.sub_im] at h
    exact h
  have hII : p * (starRingEnd ℂ p) - s * (starRingEnd ℂ p) -
      p * (starRingEnd ℂ s) + 1 = 0 := by
    apply Complex.ext <;>
      simp only [Complex.add_re, Complex.add_im, Complex.sub_re,
        Complex.sub_im, Complex.mul_re, Complex.mul_im,
        Complex.conj_re, Complex.conj_im, Complex.one_re,
        Complex.one_im, Complex.zero_re, Complex.zero_im]
    · linear_combination hsp2 - 2 * htang' - hc'
    · ring
  linear_combination (c ^ 2 - a * b) * hII - p * hI -
    (starRingEnd ℂ p) * hS

/-- **Norm identity from the SC = SP condition polynomial.**
For `a, b, c` on the unit circle, `p ≠ a, b, c`, and the
condition polynomial `C = 0` of `Imo2010P4ScSpCondition`, the
rational second-intersection expressions for `k` and `l` are
equidistant from the expression for `m`:
`‖m - k‖ = ‖m - l‖` with `k, l, m` replaced by their formulas.
Proved as `imo2010P4_norm_identity_from_condition` below.
Combined with `imo2010P4_second_intersection_unique` (which
identifies the statement's `k, l, m` with these formulas) and
`imo2010P4_sc_sp_condition` (which derives `C = 0`), this is
the remaining algebraic step toward
`Imo2010P4ComplexStatement`; that assembly, the bridge to
`Imo2010P4Statement`, and the IMO 2010 Problem 4 conclusion
are not proved here. -/
def Imo2010P4NormIdentity : Prop :=
  ∀ (a b c p : ℂ),
    ‖a‖ = 1 → ‖b‖ = 1 → ‖c‖ = 1 →
    p ≠ a → p ≠ b → p ≠ c →
    2 * a * b * c * (starRingEnd ℂ p) - a * b * p * (starRingEnd ℂ p) -
      a * b - a * c ^ 2 * (starRingEnd ℂ p) + a * p -
      b * c ^ 2 * (starRingEnd ℂ p) + b * p +
      c ^ 2 * p * (starRingEnd ℂ p) + c ^ 2 - 2 * c * p = 0 →
    ‖(p - c) / (1 - c * (starRingEnd ℂ p)) -
        (p - a) / (1 - a * (starRingEnd ℂ p))‖ =
      ‖(p - c) / (1 - c * (starRingEnd ℂ p)) -
        (p - b) / (1 - b * (starRingEnd ℂ p))‖

/-- **Norm identity from `C = 0`, proved.** Exact proposition
`Imo2010P4NormIdentity`, nothing stronger; in particular this
does not prove `Imo2010P4ComplexStatement` or the IMO 2010
Problem 4 conclusion.

Proof: the differences factor,
`m - k = (a - c)(1 - p·conj p) / ((1 - c·conj p)(1 - a·conj p))`
and cyclically for `m - l` (numerator by `ring`). Each
denominator `1 - z·conj p = z·conj (z - p)` for `z` on the unit
circle, hence is nonzero for `p ≠ z` with norm `‖p - z‖`. So
the goal reduces to the cross equality
`‖a - c‖·‖p - b‖ = ‖b - c‖·‖p - a‖`, whose squared form, read
in `ℂ` via `‖z‖² = z·conj z` and `conj z = z⁻¹` on the unit
circle, differs by `(a - b)·conj a·conj b·conj c·C`
(coefficients checked symbolically before submission; the
kernel verdict is the CI build), hence vanishes by `C = 0`.
Nonnegativity removes the sign ambiguity of the square. -/
theorem imo2010P4_norm_identity_from_condition :
    Imo2010P4NormIdentity := by
  intro a b c p ha hb hc hpa hpb hpc hC
  have hunit : ∀ z : ℂ, ‖z‖ = 1 → z * (starRingEnd ℂ z) = 1 := by
    intro z hz
    have hz' : z.re ^ 2 + z.im ^ 2 = 1 := by
      have hsq : ‖z‖ ^ 2 = z.re ^ 2 + z.im ^ 2 := by
        rw [Complex.sq_norm, Complex.normSq_apply]
        ring
      rw [← hsq, hz]
      norm_num
    apply Complex.ext <;>
      simp only [Complex.mul_re, Complex.mul_im, Complex.conj_re,
        Complex.conj_im, Complex.one_re, Complex.one_im]
    · linear_combination hz'
    · ring
  have haa := hunit a ha
  have hbb := hunit b hb
  have hcc := hunit c hc
  have ha0 : a ≠ 0 := by
    intro h
    rw [h] at ha
    simp at ha
  have hb0 : b ≠ 0 := by
    intro h
    rw [h] at hb
    simp at hb
  have hc0 : c ≠ 0 := by
    intro h
    rw [h] at hc
    simp at hc
  have hden : ∀ z : ℂ, ‖z‖ = 1 → p ≠ z →
      (1 - z * (starRingEnd ℂ p)) ≠ 0 ∧
        ‖1 - z * (starRingEnd ℂ p)‖ = ‖p - z‖ := by
    intro z hz hpz
    have hzz := hunit z hz
    have hz0 : z ≠ 0 := by
      intro h
      rw [h] at hz
      simp at hz
    have heq : 1 - z * (starRingEnd ℂ p) =
        z * (starRingEnd ℂ (z - p)) := by
      rw [map_sub, mul_sub, hzz]
    constructor
    · rw [heq]
      apply mul_ne_zero hz0
      rw [map_sub, sub_ne_zero]
      intro h
      apply hpz
      have h2 := congrArg (starRingEnd ℂ) h
      simpa using h2.symm
    · rw [heq, norm_mul, hz, one_mul, norm_sub_rev p z,
        Complex.norm_def, Complex.norm_def, Complex.normSq_conj]
  obtain ⟨hda, hda_norm⟩ := hden a ha hpa
  obtain ⟨hdb, hdb_norm⟩ := hden b hb hpb
  obtain ⟨hdc, hdc_norm⟩ := hden c hc hpc
  have hdiff : ∀ z : ℂ, (1 - z * (starRingEnd ℂ p)) ≠ 0 →
      (p - c) / (1 - c * (starRingEnd ℂ p)) -
          (p - z) / (1 - z * (starRingEnd ℂ p)) =
        (z - c) * (1 - p * (starRingEnd ℂ p)) /
          ((1 - c * (starRingEnd ℂ p)) *
            (1 - z * (starRingEnd ℂ p))) := by
    intro z hzden
    rw [div_sub_div _ _ hdc hzden]
    congr 1
    ring
  have hnorm_diff : ∀ z : ℂ, ‖z‖ = 1 → p ≠ z →
      ‖(p - c) / (1 - c * (starRingEnd ℂ p)) -
          (p - z) / (1 - z * (starRingEnd ℂ p))‖ =
        ‖z - c‖ * ‖1 - p * (starRingEnd ℂ p)‖ /
          (‖p - c‖ * ‖p - z‖) := by
    intro z hz hpz
    obtain ⟨hzden, hz_norm⟩ := hden z hz hpz
    rw [hdiff z hzden, norm_div, norm_mul, norm_mul, hdc_norm,
      hz_norm]
  have hcross_sq : (‖a - c‖ * ‖p - b‖) ^ 2 =
      (‖b - c‖ * ‖p - a‖) ^ 2 := by
    have hsqC : ∀ z : ℂ, ((‖z‖ ^ 2 : ℝ) : ℂ) =
        z * (starRingEnd ℂ z) := by
      intro z
      rw [Complex.sq_norm]
      exact (Complex.mul_conj z).symm
    have hconj_a : (starRingEnd ℂ a) = a⁻¹ := by
      field_simp
      linear_combination haa
    have hconj_b : (starRingEnd ℂ b) = b⁻¹ := by
      field_simp
      linear_combination hbb
    have hconj_c : (starRingEnd ℂ c) = c⁻¹ := by
      field_simp
      linear_combination hcc
    have hE : (a - c) * ((starRingEnd ℂ a) - (starRingEnd ℂ c)) *
          (p - b) * ((starRingEnd ℂ p) - (starRingEnd ℂ b)) -
        (b - c) * ((starRingEnd ℂ b) - (starRingEnd ℂ c)) *
          (p - a) * ((starRingEnd ℂ p) - (starRingEnd ℂ a)) =
        (a - b) * ((starRingEnd ℂ a) * (starRingEnd ℂ b) *
          (starRingEnd ℂ c)) *
          (2 * a * b * c * (starRingEnd ℂ p) -
            a * b * p * (starRingEnd ℂ p) - a * b -
            a * c ^ 2 * (starRingEnd ℂ p) + a * p -
            b * c ^ 2 * (starRingEnd ℂ p) + b * p +
            c ^ 2 * p * (starRingEnd ℂ p) + c ^ 2 - 2 * c * p) := by
      rw [hconj_a, hconj_b, hconj_c]
      field_simp
      ring
    rw [mul_pow, mul_pow]
    apply Complex.ofReal_injective
    simp only [Complex.ofReal_mul, hsqC, map_sub]
    linear_combination hE +
      (a - b) * ((starRingEnd ℂ a) * (starRingEnd ℂ b) *
        (starRingEnd ℂ c)) * hC
  have hcross : ‖a - c‖ * ‖p - b‖ = ‖b - c‖ * ‖p - a‖ := by
    have hnn1 : 0 ≤ ‖a - c‖ * ‖p - b‖ :=
      mul_nonneg (norm_nonneg _) (norm_nonneg _)
    have hnn2 : 0 ≤ ‖b - c‖ * ‖p - a‖ :=
      mul_nonneg (norm_nonneg _) (norm_nonneg _)
    rcases sq_eq_sq_iff_eq_or_eq_neg.mp hcross_sq with h | h
    · exact h
    · linarith
  rw [hnorm_diff a ha hpa, hnorm_diff b hb hpb,
    div_eq_div_iff
      (mul_ne_zero (norm_ne_zero_iff.mpr (sub_ne_zero.mpr hpc))
        (norm_ne_zero_iff.mpr (sub_ne_zero.mpr hpa)))
      (mul_ne_zero (norm_ne_zero_iff.mpr (sub_ne_zero.mpr hpc))
        (norm_ne_zero_iff.mpr (sub_ne_zero.mpr hpb)))]
  linear_combination
    (‖1 - p * (starRingEnd ℂ p)‖ * ‖p - c‖) * hcross

/-- **Interior point is not a vertex.** For `a, b, c` on the unit
circle with `a ≠ b`, `a ≠ c`, a strict barycentric interior point
`p = α•a + β•b + γ•c` (`α, β, γ > 0`, `α + β + γ = 1`) satisfies
`p ≠ a`. Cyclically (permute the barycentric coordinates) this
gives `p ≠ b` and `p ≠ c`, which is exactly the denominator
nonvanishing input `imo2010P4_norm_identity_from_condition`
needs. Proved as `imo2010P4_interior_ne_vertex` below (Lead's
signed assignment, Issue #1 comment 7740598014). -/
def Imo2010P4InteriorNeVertex : Prop :=
  ∀ (a b c p : ℂ),
    ‖a‖ = 1 → ‖b‖ = 1 → ‖c‖ = 1 → a ≠ b → a ≠ c →
    (∃ α β γ : ℝ, 0 < α ∧ 0 < β ∧ 0 < γ ∧ α + β + γ = 1 ∧
      p = (α : ℂ) * a + (β : ℂ) * b + (γ : ℂ) * c) →
    p ≠ a

/-- **Interior point is not a vertex, proved.** Exact proposition
`Imo2010P4InteriorNeVertex`, nothing stronger.

Proof: for a unit point `z ≠ a`, the real dot product
`a.re * z.re + a.im * z.im = 1 - ‖a - z‖ ^ 2 / 2 < 1`. Dotting
the barycentric expansion of `p` with `a` gives
`α + β * (a·b) + γ * (a·c) < α + β + γ = 1`, while `p = a`
would give `a·p = ‖a‖ ^ 2 = 1`, contradiction. -/
theorem imo2010P4_interior_ne_vertex : Imo2010P4InteriorNeVertex := by
  intro a b c p ha hb hc hab hac hinterior
  obtain ⟨α, β, γ, hα, hβ, hγ, hsum, hp⟩ := hinterior
  have hsq : ∀ z : ℂ, ‖z‖ ^ 2 = z.re ^ 2 + z.im ^ 2 := by
    intro z
    rw [Complex.sq_norm, Complex.normSq_apply]
    ring
  have ha' : a.re ^ 2 + a.im ^ 2 = 1 := by
    rw [← hsq a, ha]
    norm_num
  have hdot : ∀ z : ℂ, ‖z‖ = 1 → a ≠ z →
      a.re * z.re + a.im * z.im < 1 := by
    intro z hz haz
    have hz' : z.re ^ 2 + z.im ^ 2 = 1 := by
      rw [← hsq z, hz]
      norm_num
    have hpos : 0 < (a.re - z.re) ^ 2 + (a.im - z.im) ^ 2 := by
      have h1 : 0 < ‖a - z‖ ^ 2 :=
        pow_pos (norm_pos_iff.mpr (sub_ne_zero.mpr haz)) 2
      rw [hsq (a - z)] at h1
      simpa using h1
    nlinarith [hpos, ha', hz']
  have hdot_b := hdot b hb hab
  have hdot_c := hdot c hc hac
  intro hpa
  have hp_re : p.re = α * a.re + β * b.re + γ * c.re := by
    rw [hp]
    simp only [Complex.add_re, Complex.mul_re, Complex.ofReal_re,
      Complex.ofReal_im]
    ring
  have hp_im : p.im = α * a.im + β * b.im + γ * c.im := by
    rw [hp]
    simp only [Complex.add_im, Complex.mul_im, Complex.ofReal_re,
      Complex.ofReal_im]
    ring
  have hdot_p : a.re * p.re + a.im * p.im = 1 := by
    rw [hpa]
    linear_combination ha'
  rw [hp_re, hp_im] at hdot_p
  have hαa : α * (a.re ^ 2 + a.im ^ 2) = α := by
    rw [ha']
    ring
  nlinarith [mul_lt_mul_of_pos_left hdot_b hβ,
    mul_lt_mul_of_pos_left hdot_c hγ, hsum, hαa, hdot_p]

/-- **IMO 2010 Problem 4, complex unit-circle model, proved.**
Exact proposition `Imo2010P4ComplexStatement`: under the full
statement hypotheses (unit circle, pairwise distinct vertices,
strict barycentric interior `p`, second intersections `k, l, m`,
tangent point `s` on line `AB`, `SC = SP`), the conclusion
`‖m - k‖ = ‖m - l‖` holds. This is the assembly of the lemmas
above (Lead's signed assignment, Issue #1 comment 7740598014):
`imo2010P4_interior_ne_vertex` gives `p ≠ a, b, c` (denominators
nonzero), `imo2010P4_second_intersection_unique` identifies
`k, l, m` with their rational formulas,
`imo2010P4_sc_sp_condition` derives the condition polynomial
`C = 0` from the `s` hypotheses (eliminating `s` and its line
parameter), and `imo2010P4_norm_identity_from_condition` turns
`C = 0` into the norm identity. Equivalence with the Euclidean
statement `Imo2010P4Statement` is still NOT claimed: that bridge
(unit-circle normalization, interior and tangent
characterizations in Euclidean terms) remains a separate lemma,
so this is not yet a formal verification of the official IMO
2010 Problem 4 statement. -/
theorem imo2010P4_complex_statement : Imo2010P4ComplexStatement := by
  intro a b c p k l m s ha hb hc hab hbc hac hinterior
    hk _hka hkcol hl _hlb hlcol hm _hmc hmcol hs htang hsp
  obtain ⟨α, β, γ, hα, hβ, hγ, hsum, hp⟩ := hinterior
  have hpa : p ≠ a :=
    imo2010P4_interior_ne_vertex a b c p ha hb hc hab hac
      ⟨α, β, γ, hα, hβ, hγ, hsum, hp⟩
  have hpb : p ≠ b :=
    imo2010P4_interior_ne_vertex b a c p hb ha hc
      (fun h => hab h.symm) hbc
      ⟨β, α, γ, hβ, hα, hγ, by linarith, by rw [hp]; ring⟩
  have hpc : p ≠ c :=
    imo2010P4_interior_ne_vertex c a b p hc ha hb
      (fun h => hac h.symm) (fun h => hbc h.symm)
      ⟨γ, α, β, hγ, hα, hβ, by linarith, by rw [hp]; ring⟩
  have hk_eq : k = (p - a) / (1 - a * (starRingEnd ℂ p)) :=
    imo2010P4_second_intersection_unique a p k ha hk hpa hkcol
  have hl_eq : l = (p - b) / (1 - b * (starRingEnd ℂ p)) :=
    imo2010P4_second_intersection_unique b p l hb hl hpb hlcol
  have hm_eq : m = (p - c) / (1 - c * (starRingEnd ℂ p)) :=
    imo2010P4_second_intersection_unique c p m hc hm hpc hmcol
  have hC := imo2010P4_sc_sp_condition a b c s p ha hb hc hs htang hsp
  rw [hk_eq, hl_eq, hm_eq]
  exact imo2010P4_norm_identity_from_condition a b c p ha hb hc
    hpa hpb hpc hC

end HCSMath

-- Axiom audits for the proved results above. Output is printed
-- during `lake build`; expected: only the standard axioms
-- (propext, Classical.choice, Quot.sound) or none.
#print axioms HCSMath.imo2010P4_power_of_point
#print axioms HCSMath.imo2010P4_second_intersection_formula
#print axioms HCSMath.imo2010P4_step2_transport
#print axioms HCSMath.imo2010P4_similarity_signed
#print axioms HCSMath.imo2010P4_second_intersection_unique
#print axioms HCSMath.imo2010P4_sc_sp_condition
#print axioms HCSMath.imo2010P4_norm_identity_from_condition
#print axioms HCSMath.imo2010P4_interior_ne_vertex
#print axioms HCSMath.imo2010P4_complex_statement
