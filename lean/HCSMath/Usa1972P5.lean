/-
Copyright (c) 2026 TimFromHCS / HCSMEDIA. Released under MIT license
(see repository LICENSE).
-/

import Mathlib

/-!
# USAMO 1972 Problem 5 — area theorem, statement only (fidelity-first slice)

Status: **statement formalization only, NOT formally verified.**
This file defines the proposition `HCSMath.Usa1972P5AreaStatement` and the
area helpers; it contains no proof and no unsound placeholder. Nothing here
may be cited as a verified result. A verified claim requires a proof accepted
by the Lean kernel in CI plus an axiom audit, per `VERIFIED_RESULTS.md`.

The separate infinitude/non-congruence part of the source is deliberately not
in this statement-only proposition; it is a separate formalization decision
(parameterization + congruence quotient).

## Source statement (compilation text)

A given convex pentagon `ABCDE` has the property that the area of each of the
five triangles `ABC`, `BCD`, `CDE`, `DEA`, and `EAB` is unity. Show that all
pentagons with the above property have the same area, and calculate that area.

Source: M. Klamkin, *USA Mathematical Olympiads 1972–1986* (MAA Press /
Anneli Lax New Mathematical Library 33, 1988), Problem 5; cross-checked against
the AoPS Wiki page for 1972 USAMO Problem 5 and prase.cz's 1972 problem list.
The official 1972 USAMO paper/PDF was not independently fetched in this slice;
the compilation/AoPS text is used. **Fidelity caveat:** obtaining the official
paper is the next fidelity step before any proof. The 1972 USAMO had five
problems; the dashboard's `P6` slot is not part of the paper.

## Translation choices (core vs Mathlib)

Mathlib, not core Lean: core Lean has no Euclidean area or polygons. Points are
`EuclideanSpace ℝ (Fin 2)`. The pentagon is `P : Fin 5 → EuclideanSpace ℝ (Fin 2)`,
assumed to list the vertices in cyclic order; `Convex ℝ (Set.range P)` and
`Function.Injective P` encode convexity and distinct vertices. The source's
"convex pentagon" order is an assumption, not derived.

Triangle area uses the 2D cross product:
`triangleArea A B C = |cross (B-A) (C-A)| / 2`. Pentagon area uses the
shoelace formula: `|∑ i : Fin 5, cross (P i) (P (i+1))| / 2`, with `Fin 5`
addition modulo 5, so the five triangles are `ABC`, `BCD`, `CDE`, `DEA`,
`EAB`. The conclusion is `pentagonArea P = (5 + sqrt 5) / 2`.

No proof, no unsound placeholder, and no formalization of the infinitude/
non-congruence part is claimed. The hard proof work is the Euclidean area
algebra and the convex-pentagon decomposition; this slice only fixes the
statement.

## References

- M. Klamkin, *USA Mathematical Olympiads 1972–1986*, MAA Press, Anneli Lax
  New Mathematical Library 33 (1988), Problem 5.
- AoPS Wiki, "1972 USAMO Problems/Problem 5"
  (<https://artofproblemsolving.com/wiki/index.php/1972_USAMO_Problems/Problem_5>),
  accessed 2026-12-27 (cross-check).
- prase.cz, "1st USAMO 1972"
  (<https://prase.cz/kalva/usa/usa72.html>), accessed 2026-12-27 (cross-check;
  wording changed for copyright, substance used).

Made with love by HCSMEDIA and TimFromHCS.
-/

namespace HCSMath

abbrev Point2 := EuclideanSpace ℝ (Fin 2)

/-- 2D cross product `u × v`. -/
def cross2 (u v : Point2) : ℝ :=
  u 0 * v 1 - u 1 * v 0

/-- Unsigned area of triangle `A B C`. -/
noncomputable def triangleArea (A B C : Point2) : ℝ :=
  |cross2 (B - A) (C - A)| / 2

/-- Shoelace area of a cyclically ordered pentagon `P : Fin 5 → Point2`. -/
noncomputable def pentagonArea (P : Fin 5 → Point2) : ℝ :=
  |∑ i : Fin 5, cross2 (P i) (P (i + 1))| / 2

/-- **USAMO 1972 Problem 5, area theorem, statement only.** See the file
header for the source/fidelity caveat, translation choices, and status: this
proposition is defined, not proved, and is not a formally verified result. -/
def Usa1972P5AreaStatement : Prop :=
  ∀ P : Fin 5 → Point2,
    Convex ℝ (Set.range P) →
    Function.Injective P →
    (∀ i : Fin 5, triangleArea (P i) (P (i + 1)) (P (i + 2)) = 1) →
    pentagonArea P = (5 + Real.sqrt 5) / 2

end HCSMath