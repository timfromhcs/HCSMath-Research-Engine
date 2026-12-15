/-
Copyright (c) 2026 TimFromHCS / HCSMEDIA. Released under MIT license
(see repository LICENSE).
-/

import Mathlib

/-!
# IMO 2010 Problem 4 — statement only (fidelity-first slice)

Status: **statement formalization only, NOT formally verified.**
This file defines the proposition `HCSMath.Imo2010P4Statement`; it
contains no proof of it and no placeholder proof. Nothing here may
be cited as a verified result. A verified claim requires a proof
accepted by the Lean kernel in CI plus an axiom audit, per
`VERIFIED_RESULTS.md`.

## Source statement (verbatim, official paper)

"Problem 4. Let P be a point inside the triangle ABC. The lines AP,
BP and CP intersect the circumcircle Γ of triangle ABC again at the
points K, L and M respectively. The tangent to Γ at C intersects
the line AB at S. Suppose that SC = SP. Prove that MK = ML."

Source: IMO 2010 official English paper, Day 2 (Thursday, July 8,
2010), as mirrored at
<https://dev.skoljka.org/media/documents/d936dfd2-3ac8-4523-a1dc-8dca9d973f3b/IMO-2010-problems-eng.pdf>
(accessed 2026-12-15); cross-checked against Mathematics Magazine
83 (2010) 320–323 and the UK IMO register report for 2010, which
reproduce the same wording. Note: some secondary compilations
(e.g. Evan Chen's IMO 2010 notes, accessed 2026-12-15) restate the
problem with "interior" and an explicit hypothesis `CA ≠ CB`. The
official paper has neither: "inside" is the strict interior, and
the existence of the intersection point `S` already excludes the
parallel case `CA = CB` (then the tangent at `C` is parallel to
`AB`). The formalization below follows the official paper and
therefore does not add a `CA ≠ CB` hypothesis; `S` is quantified
with its defining properties instead.

Correction to `research/COMPFILES_TARGETS.md` (Runde B draft): this
problem is **geometry**, not combinatorics. The process/box problem
of IMO 2010 is Problem 5. No process or state model is needed here;
the fidelity risk is the geometric configuration.

## Translation choices (core vs Mathlib)

Mathlib, not core Lean: core Lean has no Euclidean geometry,
circles, collinearity, or convex hulls. Points are
`EuclideanSpace ℝ (Fin 2)`. The configuration is encoded with
explicit hypotheses rather than constructed points, so that every
geometric noun in the source maps to a checkable hypothesis:

- "triangle ABC": `¬ Collinear ℝ {A, B, C}` (non-degenerate).
- "P inside the triangle": `P ∈ interior (convexHull ℝ {A, B, C})`
  (strict interior, matching "inside").
- "circumcircle Γ": a centre `O` is quantified with
  `dist O A = dist O B` and `dist O B = dist O C`; membership in Γ
  is `dist O X = dist O A`. Quantifying one shared `O` forces
  `K, L, M` onto the same circle as `A, B, C`. (Uniqueness of `O`
  for a non-degenerate triangle is a theorem to prove later, not
  assumed here; any such `O` gives the same circle.)
- "line AP meets Γ again at K": `Collinear ℝ {A, P, K}`,
  `dist O K = dist O A`, and `K ≠ A`. A line meets a circle in at
  most two points, so these three facts say `K` is the second
  intersection; likewise for `L` (with `B`) and `M` (with `C`).
  That `P` lies between `A` and `K` then follows from `P` being
  inside the triangle; it is not assumed separately.
- "tangent to Γ at C meets line AB at S": `Collinear ℝ {A, B, S}`
  plus the right-angle condition at `C` in Pythagorean form,
  `dist S O ^ 2 = dist S C ^ 2 + dist C O ^ 2`, i.e. the line `SC`
  is perpendicular to the radius `OC`. This avoids inner-product
  notation and is equivalent to tangency in Euclidean geometry;
  the degenerate sub-case `S = C` is excluded because `S` on line
  `AB` and `S = C` would make `A, B, C` collinear.
- "SC = SP" is `dist S C = dist S P`; the goal "MK = ML" is
  `dist M K = dist M L`. Distances are unsigned, as in the source.

## Proof-strategy note (not a proof)

Classical angle chase. Write the six sub-angles at the vertices
as `∠PAB, ∠PAC, ∠PBA, ∠PBC, ∠PCA, ∠PCB`. Power of the point `S`
with the tangent gives `SC ^ 2 = SA * SB` (signed lengths on line
`AB`); with `SC = SP` this yields `SP ^ 2 = SA * SB`, so triangles
`SAP` and `SPB` are similar and `∠SPA = ∠SBP`. The tangent–chord
angle gives `∠SCP = ∠CAB + ∠ABC` in sub-angle terms, and the
isosceles triangle `SCP` (`SC = SP`) then forces the key identity
`∠PAB + ∠PCB = ∠PBA + ∠PCA` (up to the configuration case on
which side of the segment `AB` the point `S` falls). By the
inscribed-angle theorem that identity says the arcs `KB + BM` and
`LA + AM` are equal, hence the chords `MK` and `ML` are equal.
The invariant to formalize first is exactly that sub-angle
identity; the hard formalization work is configuration management
(directed angles modulo π, or a coordinate/complex-number model
with `A, B, C` on the unit circle, where `K, L, M` become rational
functions of `P` and the conclusion is an algebraic identity).
No part of this strategy is formalized yet.

## References

- IMO 2010 official English paper (Day 2), mirror URL above,
  accessed 2026-12-15.
- Evan Chen, IMO 2010 Solution Notes,
  <https://web.evanchen.cc/exams/IMO-2010-notes.pdf>, accessed
  2026-12-15 (secondary restatement with `CA ≠ CB`; harmonic-bundle
  solutions). Used only to flag the wording difference, not as the
  statement source.
- Zuming Feng, "51st International Mathematical Olympiad",
  Mathematics Magazine 83 (2010) 320–323 (statement cross-check).

Made with love by HCSMEDIA and TimFromHCS.
-/

namespace HCSMath

/-- **IMO 2010 Problem 4, statement only.** See the file header for
the verbatim source statement, the translation choices, and the
status: this proposition is defined, not proved, and is not a
formally verified result. -/
def Imo2010P4Statement : Prop :=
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
    dist M K = dist M L

end HCSMath
