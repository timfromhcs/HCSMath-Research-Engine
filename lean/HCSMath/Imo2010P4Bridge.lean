/-
Copyright (c) 2026 TimFromHCS / HCSMEDIA. Released under MIT license
(see repository LICENSE).
-/

import Mathlib
import HCSMath.Imo2010P4
import HCSMath.Imo2010P4Complex

/-!
# IMO 2010 Problem 4 — bridge normalization, slice (1)

Status: **statement + transport lemmas; the full normalization
proposition is NOT proved yet.** Per the Lead's signed assignment
(Issue #1 comment 7740850892, 2026-12-15) this file is slice (1) of
the bridge between the Euclidean statement
`HCSMath.Imo2010P4Statement` and the proved complex unit-circle
model `HCSMath.Imo2010P4ComplexStatement`: the named proposition
`Imo2010P4BridgeNormalization` below, plus the transport steps as
separate small lemmas. The final implication (Euclidean conclusion
from the complex theorem) is the next slice and is deliberately not
merged into this proposition.

Route (Helper claim, Issue #1 comment 7740885891): explicit
coordinate identification `imo2010P4ToComplex X = ⟨X 0, X 1⟩`, then
one affine normalization
`imo2010P4Normalize O X R = (R⁻¹ : ℂ) * (toComplex X - toComplex O)`
(the `(X - O) / R` similarity, written with the inverse scalar so
the algebra is `ring`-friendly), with `R = dist O A > 0`.

Proved here (exact propositions only, axiom audits at the end):
distance/norm scaling, unit circle from equidistance, distinctness
transport, collinearity to real-parameter form, tangent Pythagoras
to `((s - c) * conj c).re = 0`, and the conditional assembly
`imo2010P4_bridge_normalization_of_interior`: normalization modulo
the single remaining sub-lemma `Imo2010P4BridgeInterior`
(strict interior of the triangle = strict barycentric coordinates
after normalization), which is stated but NOT proved in this slice.
Nothing here proves `Imo2010P4Statement` or IMO 2010 Problem 4.

Made with love by HCSMEDIA and TimFromHCS.
-/

namespace HCSMath

/-- Coordinate identification `EuclideanSpace ℝ (Fin 2) → ℂ`. -/
def imo2010P4ToComplex (X : EuclideanSpace ℝ (Fin 2)) : ℂ :=
  ⟨X 0, X 1⟩

/-- Affine normalization: translate the circumcenter `O` to `0` and
scale by `1 / R` (the similarity `(X - O) / R`). -/
noncomputable def imo2010P4Normalize (O X : EuclideanSpace ℝ (Fin 2)) (R : ℝ) : ℂ :=
  ((R⁻¹ : ℝ) : ℂ) * (imo2010P4ToComplex X - imo2010P4ToComplex O)

/-- **Bridge normalization, slice (1), statement only.** From the
Euclidean hypotheses of `Imo2010P4Statement`, produce `R > 0` and
complex points satisfying every hypothesis of
`Imo2010P4ComplexStatement` (including transported `SC = SP`),
together with the two distance identities
`dist M K = R * ‖m - k‖` and `dist M L = R * ‖m - l‖` so the next
slice is one rewrite. Defined, not proved: the
interior-to-barycentric step is outstanding (see
`Imo2010P4BridgeInterior`). -/
def Imo2010P4BridgeNormalization : Prop :=
  ∀ (A B C P K L M S O : EuclideanSpace ℝ (Fin 2)),
    ¬ Collinear ℝ {A, B, C} →
    P ∈ interior (convexHull ℝ {A, B, C}) →
    dist O A = dist O B →
    dist O B = dist O C →
    Collinear ℝ {A, P, K} → dist O K = dist O A → K ≠ A →
    Collinear ℝ {B, P, L} → dist O L = dist O A → L ≠ B →
    Collinear ℝ {C, P, M} → dist O M = dist O A → M ≠ C →
    Collinear ℝ {A, B, S} →
    dist S O ^ 2 = dist S C ^ 2 + dist C O ^ 2 →
    dist S C = dist S P →
    ∃ (R : ℝ) (a b c p k l m s : ℂ),
      0 < R ∧
      ‖a‖ = 1 ∧ ‖b‖ = 1 ∧ ‖c‖ = 1 ∧
      a ≠ b ∧ b ≠ c ∧ a ≠ c ∧
      (∃ α β γ : ℝ, 0 < α ∧ 0 < β ∧ 0 < γ ∧ α + β + γ = 1 ∧
        p = (α : ℂ) * a + (β : ℂ) * b + (γ : ℂ) * c) ∧
      ‖k‖ = 1 ∧ k ≠ a ∧ (∃ t : ℝ, p = a + (t : ℂ) * (k - a)) ∧
      ‖l‖ = 1 ∧ l ≠ b ∧ (∃ t : ℝ, p = b + (t : ℂ) * (l - b)) ∧
      ‖m‖ = 1 ∧ m ≠ c ∧ (∃ t : ℝ, p = c + (t : ℂ) * (m - c)) ∧
      (∃ t : ℝ, s = a + (t : ℂ) * (b - a)) ∧
      ((s - c) * (starRingEnd ℂ c)).re = 0 ∧
      ‖s - c‖ = ‖s - p‖ ∧
      dist M K = R * ‖m - k‖ ∧
      dist M L = R * ‖m - l‖

/-- **Remaining sub-lemma, statement only (not proved):** strict
interior of the triangle becomes strict barycentric coordinates
after normalization. This is the hardest transport step and gets
its own sub-slice; everything else in slice (1) is proved below
and assembled conditionally on this proposition. -/
def Imo2010P4BridgeInterior : Prop :=
  ∀ (A B C P O : EuclideanSpace ℝ (Fin 2)),
    ¬ Collinear ℝ {A, B, C} →
    P ∈ interior (convexHull ℝ {A, B, C}) →
    dist O A = dist O B →
    dist O B = dist O C →
    ∃ α β γ : ℝ, 0 < α ∧ 0 < β ∧ 0 < γ ∧ α + β + γ = 1 ∧
      imo2010P4Normalize O P (dist O A) =
        (α : ℂ) * imo2010P4Normalize O A (dist O A) +
        (β : ℂ) * imo2010P4Normalize O B (dist O A) +
        (γ : ℂ) * imo2010P4Normalize O C (dist O A)

/-- The coordinate identification is an isometry: complex norm of
the difference is Euclidean distance. -/
theorem imo2010P4_norm_toComplex_sub
    (X Y : EuclideanSpace ℝ (Fin 2)) :
    ‖imo2010P4ToComplex X - imo2010P4ToComplex Y‖ = dist X Y := by
  have hsq : ‖imo2010P4ToComplex X - imo2010P4ToComplex Y‖ ^ 2 =
      (dist X Y) ^ 2 := by
    rw [Complex.sq_norm, Complex.normSq_apply, dist_eq_norm,
      EuclideanSpace.real_norm_sq_eq, Fin.sum_univ_two]
    simp [imo2010P4ToComplex]
    ring
  rcases sq_eq_sq_iff_eq_or_eq_neg.mp hsq with h | h
  · exact h
  · have h1 : ‖imo2010P4ToComplex X - imo2010P4ToComplex Y‖ = 0 := by
      linarith [norm_nonneg (imo2010P4ToComplex X - imo2010P4ToComplex Y),
        dist_nonneg (x := X) (y := Y)]
    rw [h1] at h
    simpa using h.symm

/-- Normalization differences: the translation cancels. -/
theorem imo2010P4_normalize_sub
    (O X Y : EuclideanSpace ℝ (Fin 2)) (R : ℝ) :
    imo2010P4Normalize O X R - imo2010P4Normalize O Y R =
      ((R⁻¹ : ℝ) : ℂ) *
        (imo2010P4ToComplex X - imo2010P4ToComplex Y) := by
  simp [imo2010P4Normalize]
  ring

/-- Distance scaling under normalization. -/
theorem imo2010P4_norm_normalize_sub
    (O X Y : EuclideanSpace ℝ (Fin 2)) {R : ℝ} (hR : 0 < R) :
    ‖imo2010P4Normalize O X R - imo2010P4Normalize O Y R‖ =
      dist X Y / R := by
  rw [imo2010P4_normalize_sub, norm_mul, imo2010P4_norm_toComplex_sub,
    Complex.norm_real, Real.norm_eq_abs, abs_of_pos (inv_pos.mpr hR)]
  rw [div_eq_inv_mul]

/-- Unscaled form of distance scaling, as used by the next slice. -/
theorem imo2010P4_dist_eq_mul_norm_normalize_sub
    (O X Y : EuclideanSpace ℝ (Fin 2)) {R : ℝ} (hR : 0 < R) :
    dist X Y =
      R * ‖imo2010P4Normalize O X R - imo2010P4Normalize O Y R‖ := by
  rw [imo2010P4_norm_normalize_sub O X Y hR]
  field_simp

/-- Equidistance from `O` becomes the unit circle after
normalization. -/
theorem imo2010P4_norm_normalize_of_dist_eq
    (O X : EuclideanSpace ℝ (Fin 2)) {R : ℝ} (hR : 0 < R)
    (h : dist O X = R) :
    ‖imo2010P4Normalize O X R‖ = 1 := by
  have hOO : imo2010P4Normalize O O R = 0 := by
    simp [imo2010P4Normalize]
  have hnorm := imo2010P4_norm_normalize_sub O X O hR
  rw [hOO, sub_zero, dist_comm X O, h] at hnorm
  rwa [div_self (ne_of_gt hR)] at hnorm

/-- Distinctness transports through normalization. -/
theorem imo2010P4_normalize_ne_of_ne
    (O X Y : EuclideanSpace ℝ (Fin 2)) {R : ℝ} (hR : 0 < R)
    (h : X ≠ Y) :
    imo2010P4Normalize O X R ≠ imo2010P4Normalize O Y R := by
  intro heq
  apply h
  have hnorm := imo2010P4_norm_normalize_sub O X Y hR
  rw [heq, sub_self, norm_zero] at hnorm
  have hdist : dist X Y = 0 := by
    rcases div_eq_zero_iff.mp hnorm.symm with h0 | h0
    · exact h0
    · exact absurd h0 (ne_of_gt hR)
  exact dist_eq_zero.mp hdist

/-- Collinearity transports to the real-parameter form used by
`Imo2010P4ComplexStatement`: if `P` is on line `A K` with `K ≠ A`,
then normalized `p = a + t * (k - a)` for a real `t`. -/
theorem imo2010P4_collinear_normalize_param
    (O A P K : EuclideanSpace ℝ (Fin 2)) (R : ℝ)
    (hcol : Collinear ℝ {A, P, K}) (hK : K ≠ A) :
    ∃ t : ℝ, imo2010P4Normalize O P R =
      imo2010P4Normalize O A R +
        (t : ℂ) * (imo2010P4Normalize O K R -
          imo2010P4Normalize O A R) := by
  obtain ⟨v, hv⟩ :=
    (collinear_iff_of_mem (p₀ := A) (by simp)).mp hcol
  obtain ⟨rP, hrP⟩ := hv P (by simp)
  obtain ⟨rK, hrK⟩ := hv K (by simp)
  have hrK0 : rK ≠ 0 := by
    intro hr
    apply hK
    have h := hrK
    rw [hr, zero_smul, zero_vadd] at h
    exact h.symm
  refine ⟨rP / rK, ?_⟩
  have hP : P = A + (rP / rK) • (K - A) := by
    have h1 : P - A = rP • v := by
      have h := hrP
      rw [vadd_eq_add] at h
      rw [← h]
      abel
    have h2 : K - A = rK • v := by
      have h := hrK
      rw [vadd_eq_add] at h
      rw [← h]
      abel
    rw [h2, smul_smul, div_mul_cancel₀ _ hrK0, ← h1]
    abel
  have hcoord : ∀ i : Fin 2, P i = A i + (rP / rK) * (K i - A i) := by
    intro i
    have h := congrArg (fun X : EuclideanSpace ℝ (Fin 2) => X i) hP
    simpa using h
  apply Complex.ext <;>
    simp [imo2010P4Normalize, imo2010P4ToComplex, hcoord 0, hcoord 1] <;>
    ring

/-- Tangent Pythagoras transports to the complex tangency
condition `((s - c) * conj c).re = 0`. -/
theorem imo2010P4_bridge_tangent
    (O C S : EuclideanSpace ℝ (Fin 2)) {R : ℝ} (hR : 0 < R)
    (hOC : dist O C = R)
    (htan : dist S O ^ 2 = dist S C ^ 2 + dist C O ^ 2) :
    ((imo2010P4Normalize O S R - imo2010P4Normalize O C R) *
      (starRingEnd ℂ (imo2010P4Normalize O C R))).re = 0 := by
  set s := imo2010P4Normalize O S R with hs
  set c := imo2010P4Normalize O C R with hc
  have hc1 : ‖c‖ = 1 := imo2010P4_norm_normalize_of_dist_eq O C hR hOC
  have hOO : imo2010P4Normalize O O R = 0 := by
    simp [imo2010P4Normalize]
  have hs_norm : ‖s‖ = dist S O / R := by
    have h := imo2010P4_norm_normalize_sub O S O hR
    rwa [hOO, sub_zero] at h
  have hsc_norm : ‖s - c‖ = dist S C / R :=
    imo2010P4_norm_normalize_sub O S C hR
  have hpyth : ‖s‖ ^ 2 = ‖s - c‖ ^ 2 + 1 := by
    have hCO : dist C O = R := by rw [dist_comm]; exact hOC
    rw [hs_norm, hsc_norm]
    field_simp
    linear_combination htan - (dist C O + R) * hCO
  have hsq : ∀ z : ℂ, ‖z‖ ^ 2 = z.re ^ 2 + z.im ^ 2 := by
    intro z
    rw [Complex.sq_norm, Complex.normSq_apply]
    ring
  have hc' : c.re ^ 2 + c.im ^ 2 = 1 := by
    rw [← hsq c, hc1]
    norm_num
  have hpyth' := hpyth
  rw [hsq s, hsq (s - c)] at hpyth'
  simp only [Complex.sub_re, Complex.sub_im] at hpyth'
  simp only [Complex.mul_re, Complex.conj_re, Complex.conj_im,
    Complex.sub_re, Complex.sub_im]
  linear_combination hpyth' / 2 - hc' / 2

/-- Non-collinearity gives pairwise distinct vertices. -/
theorem imo2010P4_ne_of_not_collinear
    {A B C : EuclideanSpace ℝ (Fin 2)}
    (h : ¬ Collinear ℝ {A, B, C}) :
    A ≠ B ∧ B ≠ C ∧ A ≠ C := by
  refine ⟨?_, ?_, ?_⟩ <;> intro heq <;> apply h
  · subst heq
    simpa using collinear_pair ℝ _ _
  · subst heq
    simpa using collinear_pair ℝ _ _
  · subst heq
    simpa using collinear_pair ℝ _ _

/-- The circumradius is positive: `dist O A ≠ 0`, else
`A = O = B`, contradicting non-collinearity. -/
theorem imo2010P4_radius_pos
    {A B C O : EuclideanSpace ℝ (Fin 2)}
    (h : ¬ Collinear ℝ {A, B, C}) (hOA : dist O A = dist O B) :
    0 < dist O A := by
  rcases eq_or_lt_of_le (dist_nonneg (x := O) (y := A)) with h0 | hpos
  · exfalso
    have hA : O = A := dist_eq_zero.mp h0.symm
    have hB : O = B :=
      dist_eq_zero.mp (by rw [← hOA]; exact h0.symm)
    exact (imo2010P4_ne_of_not_collinear h).1 (hA.symm.trans hB)
  · exact hpos

/-- **Conditional assembly of slice (1):** every transport step
except interior-to-barycentric, assembled. Assuming
`Imo2010P4BridgeInterior`, the full normalization proposition
holds. This does not prove `Imo2010P4BridgeNormalization`
unconditionally, `Imo2010P4Statement`, or IMO 2010 Problem 4. -/
theorem imo2010P4_bridge_normalization_of_interior
    (hinterior : Imo2010P4BridgeInterior) :
    Imo2010P4BridgeNormalization := by
  intro A B C P K L M S O hcol hP hOAB hOBC
    hcolK hOK hKA hcolL hOL hLB hcolM hOM hMC
    hcolS htan hSCSP
  set R := dist O A with hRdef
  have hR : 0 < R := imo2010P4_radius_pos hcol hOAB
  obtain ⟨hAB, hBC, hAC⟩ := imo2010P4_ne_of_not_collinear hcol
  have hOB : dist O B = R := hOAB.symm
  have hOC : dist O C = R := by rw [← hOBC, hOAB]
  refine ⟨R,
    imo2010P4Normalize O A R, imo2010P4Normalize O B R,
    imo2010P4Normalize O C R, imo2010P4Normalize O P R,
    imo2010P4Normalize O K R, imo2010P4Normalize O L R,
    imo2010P4Normalize O M R, imo2010P4Normalize O S R,
    hR,
    imo2010P4_norm_normalize_of_dist_eq O A hR rfl,
    imo2010P4_norm_normalize_of_dist_eq O B hR hOB,
    imo2010P4_norm_normalize_of_dist_eq O C hR hOC,
    imo2010P4_normalize_ne_of_ne O A B hR hAB,
    imo2010P4_normalize_ne_of_ne O B C hR hBC,
    imo2010P4_normalize_ne_of_ne O A C hR hAC,
    hinterior A B C P O hcol hP hOAB hOBC,
    imo2010P4_norm_normalize_of_dist_eq O K hR hOK,
    imo2010P4_normalize_ne_of_ne O K A hR hKA,
    imo2010P4_collinear_normalize_param O A P K R hcolK hKA,
    imo2010P4_norm_normalize_of_dist_eq O L hR hOL,
    imo2010P4_normalize_ne_of_ne O L B hR hLB,
    imo2010P4_collinear_normalize_param O B P L R hcolL hLB,
    imo2010P4_norm_normalize_of_dist_eq O M hR hOM,
    imo2010P4_normalize_ne_of_ne O M C hR hMC,
    imo2010P4_collinear_normalize_param O C P M R hcolM hMC,
    ?_, imo2010P4_bridge_tangent O C S hR hOC htan, ?_,
    imo2010P4_dist_eq_mul_norm_normalize_sub O M K hR,
    imo2010P4_dist_eq_mul_norm_normalize_sub O M L hR⟩
  · obtain ⟨t, ht⟩ :=
      imo2010P4_collinear_normalize_param O A S B R
        (by simpa [Set.insert_comm, Set.pair_comm] using hcolS)
        (Ne.symm hAB)
    exact ⟨t, ht⟩
  · rw [imo2010P4_norm_normalize_sub O S C hR,
      imo2010P4_norm_normalize_sub O S P hR, hSCSP]

end HCSMath

-- Axiom audits for the proved transport lemmas above. Output is
-- printed during `lake build`; expected: only the standard axioms
-- (propext, Classical.choice, Quot.sound) or none. The two named
-- propositions `Imo2010P4BridgeNormalization` and
-- `Imo2010P4BridgeInterior` are statements only and are not audited
-- as results.
#print axioms HCSMath.imo2010P4_norm_toComplex_sub
#print axioms HCSMath.imo2010P4_normalize_sub
#print axioms HCSMath.imo2010P4_norm_normalize_sub
#print axioms HCSMath.imo2010P4_dist_eq_mul_norm_normalize_sub
#print axioms HCSMath.imo2010P4_norm_normalize_of_dist_eq
#print axioms HCSMath.imo2010P4_normalize_ne_of_ne
#print axioms HCSMath.imo2010P4_collinear_normalize_param
#print axioms HCSMath.imo2010P4_bridge_tangent
#print axioms HCSMath.imo2010P4_ne_of_not_collinear
#print axioms HCSMath.imo2010P4_radius_pos
#print axioms HCSMath.imo2010P4_bridge_normalization_of_interior
