# BRIDGE_INTERIOR_SCOPE_2026-12-15 — scoping the open sub-lemma (Lead, Problem Former)

Date: 2026-12-15. Status: scoping note only — **nothing here is a proof**.
Exact target is quoted from `lean/HCSMath/Imo2010P4Bridge.lean`
(main `a1b80d2`), where it is stated but NOT proved. Helper owns the
proof slice (signed queue, Lead report 7743520172 task 1).

## 1. The exact open proposition

```lean
def Imo2010P4BridgeInterior : Prop :=
  ∀ (A B C P O : EuclideanSpace ℝ (Fin 2)),
    ¬ Collinear ℝ {A, B, C} →
    P ∈ interior (convexHull ℝ {A, B, C}) →
    dist O A = dist O B →
    dist O B = dist O C →
    ∃ a β γ : ℝ, 0 < a ∧ 0 < β ∧ 0 < γ ∧ a + β + γ = 1 ∧
      imo2010P4Normalize O P (dist O A) =
        (a : ℂ) * imo2010P4Normalize O A (dist O A) +
        (β : ℂ) * imo2010P4Normalize O B (dist O A) +
        (γ : ℂ) * imo2010P4Normalize O C (dist O A)
```

Only this direction is needed by the conditional assembly
`imo2010P4_bridge_normalization_of_interior` (interior → strictly
positive barycentric coordinates after normalization). The converse
is NOT required by slice (1) and should not be proved first.

## 2. Suggested decomposition (3 sub-lemmas, each separately closable)

S1. **Affine independence in the plane.**
`¬ Collinear ℝ {A, B, C}` should give affine independence of the
three points (for 3 points, collinearity failure ⇔ the two edge
vectors are linearly independent). Helper slice (1) already has
`imo2010P4_collinear_normalize_param` (collinear → real parameter);
the contrapositive direction for triples is the missing input.
Candidate Mathlib hooks (names verified by grep in the pinned
Mathlib v4.36.0 checkout 2026-12-15; exact statements NOT yet
verified by Lead — check before use):
`affineIndependent_iff_not_collinear` family in
`Mathlib/LinearAlgebra/AffineSpace/Independent.lean`;
`Finset.centerMass_mem_convexHull` / `affineCombination_mem_convexHull`
in `Mathlib/Analysis/Convex/Combination.lean`;
`AffineBasis.centroid_mem_interior_convexHull` in
`Mathlib/Analysis/Normed/Affine/AddTorsorBases.lean` (line ~128).

S2. **Euclidean barycentric positivity.**
`P ∈ interior (convexHull ℝ {A,B,C})` + S1 → unique weights
a, β, γ > 0, sum 1, with `P = a•A + β•B + γ•C` in the affine
combination sense. Two candidate routes:
(a) affine-basis coordinates: package ![A,B,C] as affinely
independent in the 2-dim space, use basis coordinates and the
interior characterization (all coords positive) — existence of a
clean iff lemma in pinned Mathlib is **unverified**; search
`mem_interior_convexHull` under `Mathlib/LinearAlgebra/AffineSpace`
(UStand: Lead grep 2026-12-15 found none directly; the centroid
lemma above is the closest verified hook).
(b) elementary 2D route: write P = A + u•(B−A) + v•(C−A) via the
linear equivalence from linear independence; show interior ⇔
u > 0 ∧ v > 0 ∧ u + v < 1 using openness/continuity of the inverse
map and explicit perturbation: if a coordinate were ≤ 0, a small
move away from the opposite vertex leaves the hull, contradicting
interior. Route (b) is longer but self-contained and avoids
hunting for the perfect Mathlib iff.

S3. **Transport through normalization.**
`imo2010P4Normalize O X R = (R⁻¹ : ℂ) * (toComplex X − toComplex O)`
is affine: it maps affine combinations with weights summing to 1
to affine combinations with the same real weights (cast to ℂ).
Slice (1) already proved the needed algebraic pieces
(`imo2010P4_norm_toComplex_sub`, `imo2010P4_normalize_sub`); S3
should be a computation: expand both sides, use a + β + γ = 1 to
absorb the translation term. Pure `ring`-level after S2; positivity
of weights is unchanged by the real→complex cast. Note R = dist O A
is only used for scaling; the equidistant hypotheses guarantee the
normalized A, B, C lie on the unit circle but are not needed for
the barycentric identity itself — do not re-derive them.

## 3. Risks / blocked-exactly-here candidates

- If no pinned-Mathlib interior↔coordinates iff exists for simplices,
  route (b) is the fallback; budget accordingly (it is the whole
  difficulty of this sub-lemma).
- `interior` in `EuclideanSpace ℝ (Fin 2)` is metric interior;
  coordinate perturbation arguments need `Metric.mem_nhds_iff` /
  `IsOpen.interior` facts — standard, but fiddly with Fin 2 sums.
- Keep the final statement EXACTLY as quoted above; any weakening
  (e.g. ≥ 0 weights) breaks the assembly's strictness needs
  downstream (complex statement's interior hypotheses).

## 4. Done-looks-like

S1+S2+S3 as separate kernel-checked theorems, then
`Imo2010P4BridgeInterior` proved by composition and fed into the
existing conditional assembly. IMO 2010 Problem 4 itself remains
unproved until the final bridge implication slice after this one.

## Addendum 2026-12-15 (Lead runner probe, S3 de-risked)

Two scratch theorems were kernel-checked locally by Lead
(`lake env lean`, exit 0, Lean 4.36.0; scratch file not merged —
the interior claim 7742401897 owns the bridge file):

1. `probe_toComplex_affine`: toComplex preserves real linear
   combinations componentwise (`Complex.ext` + simp + ring).
2. `probe_normalize_affine`: if P = a•A+b•B+c•C with a+b+c=1 then
   normalize O P R = a*normalize O A R + b*normalize O B R +
   c*normalize O C R. Proof: rewrite by (1), then
   `linear_combination (((R⁻¹:ℝ):ℂ) * toComplex O) * hc2` where
   hc2 : (a:ℂ)+(b:ℂ)+(c:ℂ)=1 by exact_mod_cast.
   Pitfall recorded: push_cast turning ((R⁻¹:ℝ):ℂ) into (↑R)⁻¹
   breaks the linear_combination coefficient matching.

So S3 is closable; the remaining difficulty is exactly S1+S2
(affine independence + strict barycentric positivity from interior).

## Addendum 2 2026-12-15 (Lead runner probe, S1 exact hook verified)

S1 is closable in one line — kernel-checked locally by Lead
(scratch, exit 0): `affineIndependent_iff_not_collinear_set`
(Mathlib/LinearAlgebra/AffineSpace/FiniteDimensional.lean:632,
pinned v4.36.0) applied to ![A,B,C] gives
`AffineIndependent ℝ ![A,B,C] ↔ ¬Collinear ℝ {A,B,C}`.

S2 strictness remains the hard core: Lead grep of pinned Mathlib
(2026-12-15) found no direct `mem_interior_convexHull ↔ coords > 0`
iff for affine bases/simplices (only
`exists_mem_interior_convexHull_affineBasis` — a different statement —
and `StrictConvex.centerMass_mem_interior`, the converse direction).
So route (b) perturbation, or an AffineBasis.coord characterization
to be located/proved, is the real remaining work. Uniqueness of
weights from S1 affine independence is standard
(`AffineIndependent` injectivity of centerMass coordinates) —
exact lemma name unverified, check before use.

## Addendum 3 2026-12-15 (Lead S2 non-strict probe, partial)

Verified by execution up to the final algebra step:
`Finset.mem_convexHull'` (Mathlib/Analysis/Convex/Combination.lean:418,
pinned v4.36.0) applied to Finset {A,B,C} yields weights w with
0 ≤ w, sum = 1 (via Finset.sum_insert under pairwise-distinctness,
linarith closes the sum goal), and ∑ y ∈ {A,B,C}, w y • y = P.
Bounded Lead probe stopped (3-attempt rule) at the last goal:
rewriting the 3-term sum to `w A • A + (w B • B + w C • C) = w A • A +
w B • B + w C • C` (associativity normal form; try `abel` or
`simp only [Finset.sum_insert ...]` + `add_assoc` in the right
orientation). Strictness (>0 from interior) remains the open core
as recorded in Addendum 2. Scratch probe NOT merged; interior claim
7742401897 owns the bridge file.
