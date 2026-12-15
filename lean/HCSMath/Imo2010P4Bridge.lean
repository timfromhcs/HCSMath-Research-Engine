/-
Copyright (c) 2026 TimFromHCS / HCSMEDIA. Released under MIT license
(see repository LICENSE).
-/

import Mathlib
import HCSMath.Imo2010P4
import HCSMath.Imo2010P4Complex

/-!
# IMO 2010 Problem 4 — bridge normalization, slice (1)

Status: **transport lemmas + interior sub-lemma; the full
normalization proposition is proved at the end of this file**
(`imo2010P4_bridge_normalization`, interior slice added under the
Lead's signed reassignment, Issue #1 comment 7748155431). Per the Lead's signed assignment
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
the sub-lemma `Imo2010P4BridgeInterior` (strict interior of the
triangle = strict barycentric coordinates after normalization),
which is proved below (`imo2010P4_bridge_interior`: S1 affine
independence, S2 strict barycentric coordinates by perturbation +
uniqueness, S3 normalization is affine), giving
`imo2010P4_bridge_normalization` unconditionally. Nothing here
proves `Imo2010P4Statement` or IMO 2010 Problem 4; the final
implication back to the Euclidean conclusion is the next slice.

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

/-- **Bridge normalization, slice (1).** From the
Euclidean hypotheses of `Imo2010P4Statement`, produce `R > 0` and
complex points satisfying every hypothesis of
`Imo2010P4ComplexStatement` (including transported `SC = SP`),
together with the two distance identities
`dist M K = R * ‖m - k‖` and `dist M L = R * ‖m - l‖` so the next
slice is one rewrite. Proved below as
`imo2010P4_bridge_normalization` via the interior sub-lemma
`Imo2010P4BridgeInterior`. -/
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

/-- **Interior sub-lemma:** strict interior of the triangle
becomes strict barycentric coordinates after normalization.
Stated here, proved below as `imo2010P4_bridge_interior`
(S1+S2+S3 at the end of this file). -/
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
    have hdist : dist X Y = 0 := by linarith
    rw [h1, hdist]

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
    exact h
  refine ⟨rP / rK, ?_⟩
  have hP : P = A + (rP / rK) • (K - A) := by
    have h1 : P - A = rP • v := by
      have h : P = rP • v + A := hrP
      rw [h]
      abel
    have h2 : K - A = rK • v := by
      have h : K = rK • v + A := hrK
      rw [h]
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
    rw [hs_norm, hsc_norm, div_pow, div_pow, htan, hCO]
    field_simp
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

/-- **S1 (interior slice):** non-collinearity of the three vertices
is affine independence of the ordered triple. -/
theorem imo2010P4_affineIndependent_of_not_collinear
    {A B C : EuclideanSpace ℝ (Fin 2)}
    (h : ¬ Collinear ℝ {A, B, C}) :
    AffineIndependent ℝ ![A, B, C] :=
  affineIndependent_iff_not_collinear_set.mpr h

/-- Barycentric coordinates with respect to a non-collinear triple
are unique: two weight triples summing to `1` that give the same
point are equal. Proof via linear independence of `B - A`, `C - A`
(the differences from the first vertex, S1). -/
theorem imo2010P4_barycentric_unique
    {A B C : EuclideanSpace ℝ (Fin 2)}
    (hcol : ¬ Collinear ℝ {A, B, C})
    {α β γ α' β' γ' : ℝ}
    (hsum : α + β + γ = 1) (hsum' : α' + β' + γ' = 1)
    (heq : α • A + β • B + γ • C = α' • A + β' • B + γ' • C) :
    α = α' ∧ β = β' ∧ γ = γ' := by
  have hli : LinearIndependent ℝ ![B - A, C - A] := by
    have h := (affineIndependent_iff_linearIndependent_vsub ℝ
      ![A, B, C] 0).mp
      (imo2010P4_affineIndependent_of_not_collinear hcol)
    have hcomp := h.comp ![⟨1, by decide⟩, ⟨2, by decide⟩]
      (by
        intro i j hij
        fin_cases i <;> fin_cases j <;> simp_all)
    convert hcomp using 1
    funext i
    fin_cases i <;> simp [vsub_eq_sub]
  have hkey : (β - β') • (B - A) + (γ - γ') • (C - A) = 0 := by
    have hα : α = 1 - β - γ := by linarith
    have hα' : α' = 1 - β' - γ' := by linarith
    have hexp : (β - β') • (B - A) + (γ - γ') • (C - A) =
        (α • A + β • B + γ • C) - (α' • A + β' • B + γ' • C) := by
      rw [hα, hα']
      simp [smul_sub, sub_smul, add_smul]
      abel
    rw [hexp, heq, sub_self]
  obtain ⟨hβ, hγ⟩ := (LinearIndependent.pair_iffₛ.mp hli)
    (β - β') (γ - γ') 0 0 (by simpa using hkey)
  exact ⟨by linarith, by linarith, by linarith⟩

/-- **S2, non-strict part:** a point of the convex hull of a
non-collinear triple has barycentric coordinates `≥ 0` summing
to `1`. -/
theorem imo2010P4_barycentric_nonneg_of_mem_convexHull
    {A B C P : EuclideanSpace ℝ (Fin 2)}
    (hcol : ¬ Collinear ℝ {A, B, C})
    (hP : P ∈ convexHull ℝ {A, B, C}) :
    ∃ α β γ : ℝ, 0 ≤ α ∧ 0 ≤ β ∧ 0 ≤ γ ∧ α + β + γ = 1 ∧
      P = α • A + β • B + γ • C := by
  obtain ⟨hAB, hBC, hAC⟩ := imo2010P4_ne_of_not_collinear hcol
  have hP' : P ∈ convexHull ℝ (({A, B, C} : Finset _) : Set _) := by
    simpa using hP
  obtain ⟨w, hw0, hwsum, hwP⟩ := Finset.mem_convexHull'.mp hP'
  have hsum : w A + w B + w C = 1 := by
    have h := hwsum
    rw [Finset.sum_insert (by simp [hAB, hAC]),
      Finset.sum_insert (by simp [hBC]), Finset.sum_singleton] at h
    linarith
  refine ⟨w A, w B, w C, hw0 A (by simp), hw0 B (by simp),
    hw0 C (by simp), hsum, ?_⟩
  have hsumP : w A • A + w B • B + w C • C = P := by
    have h := hwP
    rw [Finset.sum_insert (by simp [hAB, hAC]),
      Finset.sum_insert (by simp [hBC]), Finset.sum_singleton] at h
    rwa [← add_assoc] at h
  exact hsumP.symm

/-- **S2, strict part:** a point in the *interior* of the convex
hull of a non-collinear triple has strictly positive barycentric
coordinates. Strictness is by perturbation: if the first weight
were `0`, moving a little away from the first vertex stays in the
hull (interior) but forces a negative first weight, contradicting
uniqueness of barycentric coordinates. The other two weights are
the same argument applied to the cyclically permuted triple. -/
theorem imo2010P4_barycentric_pos_of_mem_interior
    {A B C P : EuclideanSpace ℝ (Fin 2)}
    (hcol : ¬ Collinear ℝ {A, B, C})
    (hP : P ∈ interior (convexHull ℝ {A, B, C})) :
    ∃ α β γ : ℝ, 0 < α ∧ 0 < β ∧ 0 < γ ∧ α + β + γ = 1 ∧
      P = α • A + β • B + γ • C := by
  obtain ⟨α, β, γ, hα, hβ, hγ, hsum, hPeq⟩ :=
    imo2010P4_barycentric_nonneg_of_mem_convexHull hcol
      (interior_subset hP)
  have aux : ∀ (X Y Z : EuclideanSpace ℝ (Fin 2)) (a b c : ℝ),
      ¬ Collinear ℝ {X, Y, Z} →
      P ∈ interior (convexHull ℝ {X, Y, Z}) →
      0 ≤ a → 0 ≤ b → 0 ≤ c → a + b + c = 1 →
      P = a • X + b • Y + c • Z → 0 < a := by
    intro X Y Z a b c hcolXYZ hPXYZ ha hb hc hsumabc hPeqXYZ
    refine lt_of_le_of_ne ha (Ne.symm ?_)
    intro ha0
    have hcont : Continuous fun t : ℝ => P + t • (P - X) :=
      continuous_const.add (continuous_id.smul continuous_const)
    have hnhds : (fun t : ℝ => P + t • (P - X)) ⁻¹'
        interior (convexHull ℝ {X, Y, Z}) ∈ nhds 0 := by
      have hP0 : P + (0 : ℝ) • (P - X) ∈
          interior (convexHull ℝ {X, Y, Z}) := by
        simpa using hPXYZ
      have h := hcont.tendsto 0 (isOpen_interior.mem_nhds hP0)
      simpa using h
    obtain ⟨δ, hδ, hδball⟩ := Metric.mem_nhds_iff.mp hnhds
    have ht : (0 : ℝ) < δ / 2 := by linarith
    have hQint : P + (δ / 2) • (P - X) ∈
        interior (convexHull ℝ {X, Y, Z}) := by
      apply hδball
      simp only [Metric.mem_ball, dist_zero_right, Real.norm_eq_abs,
        abs_of_pos ht]
      linarith
    obtain ⟨a', b', c', ha', hb', hc', hsum', hQeq⟩ :=
      imo2010P4_barycentric_nonneg_of_mem_convexHull hcolXYZ
        (interior_subset hQint)
    have hQeq2 : P + (δ / 2) • (P - X) =
        (-(δ / 2)) • X + ((1 + δ / 2) * b) • Y +
          ((1 + δ / 2) * c) • Z := by
      rw [hPeqXYZ, ha0]
      simp [smul_sub, sub_smul, add_smul, mul_smul]
      abel
    have hsum2 : (-(δ / 2)) + (1 + δ / 2) * b + (1 + δ / 2) * c = 1 := by
      have hbc : b + c = 1 := by linarith
      linear_combination (1 + δ / 2) * hbc
    obtain ⟨haeq, -, -⟩ := imo2010P4_barycentric_unique hcolXYZ
      hsum' hsum2 (hQeq.symm.trans hQeq2)
    linarith
  have hperm1 : ({B, C, A} : Set (EuclideanSpace ℝ (Fin 2))) =
      {A, B, C} := by
    ext x
    simp only [Set.mem_insert_iff, Set.mem_singleton_iff]
    tauto
  have hperm2 : ({C, A, B} : Set (EuclideanSpace ℝ (Fin 2))) =
      {A, B, C} := by
    ext x
    simp only [Set.mem_insert_iff, Set.mem_singleton_iff]
    tauto
  refine ⟨α, β, γ, aux A B C α β γ hcol hP hα hβ hγ hsum hPeq,
    aux B C A β γ α (by rwa [hperm1]) (by rwa [hperm1])
      hβ hγ hα (by linarith) (by rw [hPeq]; abel),
    aux C A B γ α β (by rwa [hperm2]) (by rwa [hperm2])
      hγ hα hβ (by linarith) (by rw [hPeq]; abel),
    hsum, hPeq⟩

/-- **S3:** normalization is affine: it maps a barycentric
combination with weights summing to `1` to the combination of the
normalized points with the same real weights cast to `ℂ`. -/
theorem imo2010P4_normalize_affine_combination
    (O A B C P : EuclideanSpace ℝ (Fin 2)) (R : ℝ)
    {α β γ : ℝ} (hsum : α + β + γ = 1)
    (hP : P = α • A + β • B + γ • C) :
    imo2010P4Normalize O P R =
      (α : ℂ) * imo2010P4Normalize O A R +
        (β : ℂ) * imo2010P4Normalize O B R +
        (γ : ℂ) * imo2010P4Normalize O C R := by
  have hcoord : ∀ i : Fin 2, P i = α * A i + β * B i + γ * C i := by
    intro i
    have h := congrArg (fun X : EuclideanSpace ℝ (Fin 2) => X i) hP
    simpa using h
  have hto : imo2010P4ToComplex P =
      (α : ℂ) * imo2010P4ToComplex A +
        (β : ℂ) * imo2010P4ToComplex B +
        (γ : ℂ) * imo2010P4ToComplex C := by
    apply Complex.ext <;>
      simp [imo2010P4ToComplex, hcoord 0, hcoord 1]
  have hc2 : (α : ℂ) + (β : ℂ) + (γ : ℂ) = 1 := by
    exact_mod_cast hsum
  simp only [imo2010P4Normalize]
  rw [hto]
  linear_combination (((R⁻¹ : ℝ) : ℂ) * imo2010P4ToComplex O) * hc2

/-- **The interior sub-lemma, proved** (signed reassignment,
Issue #1 comment 7748155431): strict interior of the triangle
becomes strict barycentric coordinates after normalization.
Composition of S2 (strict barycentric coordinates in Euclidean
space) with S3 (normalization is affine); the equidistant
hypotheses are not needed for this identity. This does not prove
`Imo2010P4Statement` or IMO 2010 Problem 4. -/
theorem imo2010P4_bridge_interior : Imo2010P4BridgeInterior := by
  intro A B C P O hcol hP _ _
  obtain ⟨α, β, γ, hα, hβ, hγ, hsum, hPeq⟩ :=
    imo2010P4_barycentric_pos_of_mem_interior hcol hP
  exact ⟨α, β, γ, hα, hβ, hγ, hsum,
    imo2010P4_normalize_affine_combination O A B C P _ hsum hPeq⟩

/-- **Bridge normalization, slice (1), proved:** the conditional
assembly fed with the proved interior sub-lemma. This is the
normalization proposition only; the final implication back to the
Euclidean statement, `Imo2010P4Statement`, and IMO 2010 Problem 4
itself remain unproved. -/
theorem imo2010P4_bridge_normalization :
    Imo2010P4BridgeNormalization :=
  imo2010P4_bridge_normalization_of_interior
    imo2010P4_bridge_interior

/-- **Final bridge implication, proved** (signed Lead assignment,
Issue #1 comment 7749197800): the Euclidean statement
`Imo2010P4Statement` follows by composing the proved bridge
normalization (which produces complex points satisfying every
hypothesis of `Imo2010P4ComplexStatement`, plus the two distance
identities `dist M K = R * ‖m - k‖` and `dist M L = R * ‖m - l‖`)
with the proved complex statement `imo2010P4_complex_statement`.
Exact scope: this proves the formalized proposition
`Imo2010P4Statement` as defined in `HCSMath.Imo2010P4` — no more,
no less; fidelity of that formalization to the official IMO 2010
Problem 4 wording is documented in that file's header. -/
theorem imo2010P4_statement : Imo2010P4Statement := by
  intro A B C P K L M S O hcol hP hOA hOB hAPK hdK hKA hBPL hdL hLB
    hCPM hdM hMC hABS htang hscsp
  obtain ⟨R, a, b, c, p, k, l, m, s, _hR, ha, hb, hc, hab, hbc, hac,
    hp, hk, hka, hpk, hl, hlb, hpl, hm, hmc, hpm, hs, htang', hscsp',
    hdMK, hdML⟩ :=
    imo2010P4_bridge_normalization A B C P K L M S O hcol hP hOA hOB
      hAPK hdK hKA hBPL hdL hLB hCPM hdM hMC hABS htang hscsp
  have h := imo2010P4_complex_statement a b c p k l m s ha hb hc hab
    hbc hac hp hk hka hpk hl hlb hpl hm hmc hpm hs htang' hscsp'
  rw [hdMK, hdML, h]

end HCSMath

-- Axiom audits for the proved transport lemmas above. Output is
-- printed during `lake build`; expected: only the standard axioms
-- (propext, Classical.choice, Quot.sound) or none.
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
#print axioms HCSMath.imo2010P4_affineIndependent_of_not_collinear
#print axioms HCSMath.imo2010P4_barycentric_unique
#print axioms HCSMath.imo2010P4_barycentric_nonneg_of_mem_convexHull
#print axioms HCSMath.imo2010P4_barycentric_pos_of_mem_interior
#print axioms HCSMath.imo2010P4_normalize_affine_combination
#print axioms HCSMath.imo2010P4_bridge_interior
#print axioms HCSMath.imo2010P4_bridge_normalization
#print axioms HCSMath.imo2010P4_statement
