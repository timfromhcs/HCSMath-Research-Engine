# BRIDGE_FINAL_IMPLICATION_SCOPE_2026-12-15 — last slice scoping (Lead)

Date: 2026-12-15. Status: scoping only — nothing proved here.
Assigned to Helper (signed 7749197800, priority 1). Inputs on main
`e5452f3` (v0.6.15): `Imo2010P4BridgeNormalization` is PROVED
(`imo2010P4_bridge_normalization`), and
`imo2010P4_complex_statement : Imo2010P4ComplexStatement` is proved
in `Imo2010P4Complex.lean`.

## Target

```lean
theorem imo2010P4_euclidean : Imo2010P4Statement
```

i.e. from the Euclidean hypotheses (non-collinear A B C, P interior,
O equidistant from A B C, K/L/M on circumcircle + collinearity +
distinctness, S on AB line with tangent Pythagoras dist condition,
SC = SP), conclude `dist M K = dist M L`.

## Proof skeleton (expected to be short — all pieces exist)

1. Intro the Euclidean hypotheses (identical antecedent shape in
   `Imo2010P4Statement` and `Imo2010P4BridgeNormalization`).
2. Apply `imo2010P4_bridge_normalization` to obtain R > 0,
   normalized points a b c p k l m s : ℂ, and the full package:
   unit norms, pairwise distinctness, strict barycentric ∃ for p,
   unit norms + distinctness + real-parameter collinearity for
   k/l/m, real-parameter form for s on AB line, tangent condition
   `((s - c) * conj c).re = 0`, normalized `‖s - c‖ = ‖s - p‖`,
   and the two distance identities
   `dist M K = R * ‖m - k‖`, `dist M L = R * ‖m - l‖`.
3. Feed the normalized package into
   `imo2010P4_complex_statement` — CHECK hypothesis-by-hypothesis
   shape agreement (norm notation, ∃ t : ℝ forms, distinctness
   orientations a≠b vs b≠a) before applying; project/adjust with
   Ne.symm etc. as needed. Its conclusion gives `‖m - k‖ = ‖m - l‖`
   (verify the exact conclusion form in
   `Imo2010P4ComplexStatement` — do not assume).
4. Multiply by R using the two distance identities from step 2:
   `dist M K = R * ‖m - k‖ = R * ‖m - l‖ = dist M L`. ∎

## Risks

- Hypothesis-shape mismatch between the bridge package and the
  complex statement (extra dist conjuncts in the bridge package are
  harmless projections; missing/renamed forms are the risk).
- If step 3's conclusion is not literally `‖m - k‖ = ‖m - l‖`,
  record the exact form and adapt step 4 (squaring/monotonicity of
  norm on ℝ≥0) — do not silently restate.

## Claim discipline

Only after this theorem kernel-checks with clean axioms may the
repository say the Euclidean IMO 2010 Problem 4 statement is proved
(exact proposition `Imo2010P4Statement`, fidelity record in
`Imo2010P4.lean`). Until then it remains unproved here.
