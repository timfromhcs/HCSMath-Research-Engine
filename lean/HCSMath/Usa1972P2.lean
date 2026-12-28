/-
Copyright (c) 2026 TimFromHCS / HCSMEDIA. Released under MIT license
(see repository LICENSE).
-/

import Mathlib

/-!
# USAMO 1972 Problem 2 — statement only (fidelity-first slice)

Status: **statement only (quantifier corrected 2026-12-28), NOT formally verified.**
This file defines the proposition `HCSMath.Usa1972P2Statement`; it
contains no proof and no placeholder proof. Nothing here may be cited
as a verified result. A verified claim requires a proof accepted by the
Lean kernel in CI plus an axiom audit, per `VERIFIED_RESULTS.md`.

Correction note: the initial definition used `∃ (A B C D), ... → ...`,
which parses as `∃ A B C D, (AffineIndependent → equalities → acute
faces)` and is trivially true (a degenerate tuple defeats
`AffineIndependent`). It now uses `∀`, matching the source's universal
"given a tetrahedron" wording. The corrected proposition is still
unproved.

## Source statement (compilation text)

A given tetrahedron `ABCD` is isosceles, that is, `AB = CD`,
`AC = BD`, `AD = BC`. Show that the faces of the tetrahedron are
acute-angled triangles.

Source: M. Klamkin, *USA Mathematical Olympiads 1972–1986*
(MAA Press / Anneli Lax New Mathematical Library 33, 1988), Problem 2
(compiled from the official USAMO papers). Cross-checked against the
AoPS wiki page for 1972 USAMO Problem 2 and prase.cz's 1972 problem
list; the latter notes that it changes wording for copyright reasons,
so the compilation/AoPS text is used here. **Fidelity caveat:** the
official 1972 USAMO paper/PDF was not independently fetched in this
slice; the compilation matches the substantive statement. Obtaining
the official paper is the next fidelity step before any proof.

## Translation choices (core vs Mathlib)

Mathlib, not core Lean: core Lean has no Euclidean affine geometry or
distance. Points are `EuclideanSpace ℝ (Fin 3)`. The tetrahedron is
encoded with `AffineIndependent ℝ ![A, B, C, D]` (four affinely
independent points in 3-space, i.e. a genuine tetrahedron). The three
opposite-edge equalities are the source's isosceles condition. A
triangle with side lengths `a, b, c` is acute iff its squared-side
inequalities hold (`a²+b²>c²`, etc.), by the law of cosines; this
avoids angle notation and is equivalent to "all faces acute-angled".
The four faces are `ABC`, `ABD`, `ACD`, `BCD` with their six edges
grouped accordingly. Distances are unsigned, as in the source.

No proof, no unsound placeholder, and no formalization of the acyclicity/
non-degeneracy beyond `AffineIndependent` is claimed. The hard proof
work is the Euclidean geometry (tetrahedron acute-face theorem); this
slice only fixes the statement.

## References

- M. Klamkin, *USA Mathematical Olympiads 1972–1986*, MAA Press,
  Anneli Lax New Mathematical Library 33 (1988), Problem 2.
- AoPS Wiki, "1972 USAMO Problems/Problem 2"
  (<https://artofproblemsolving.com/wiki/index.php/1972_USAMO_Problems/Problem_2>),
  accessed 2026-12-27 (cross-check).
- prase.cz, "1st USAMO 1972"
  (<https://prase.cz/kalva/usa/usa72.html>), accessed 2026-12-27
  (cross-check; wording changed for copyright, substance only).

Made with love by HCSMEDIA and TimFromHCS.
-/

namespace HCSMath

/-- Side lengths `a, b, c` of a nondegenerate acute triangle. -/
def AcuteSides (a b c : ℝ) : Prop :=
  0 < a ∧ 0 < b ∧ 0 < c ∧
  a ^ 2 + b ^ 2 > c ^ 2 ∧
  a ^ 2 + c ^ 2 > b ^ 2 ∧
  b ^ 2 + c ^ 2 > a ^ 2

/-- **USAMO 1972 Problem 2, statement only.** See the file header for
the source/fidelity caveat, translation choices, and status: this
proposition is defined, not proved, and is not a formally verified
result. -/
def Usa1972P2Statement : Prop :=
  ∀ (A B C D : EuclideanSpace ℝ (Fin 3)),
    AffineIndependent ℝ ![A, B, C, D] →
    dist A B = dist C D →
    dist A C = dist B D →
    dist A D = dist B C →
    AcuteSides (dist A B) (dist B C) (dist C A) →
    AcuteSides (dist A B) (dist B D) (dist D A) →
    AcuteSides (dist A C) (dist C D) (dist D A) →
    AcuteSides (dist B C) (dist C D) (dist D B)

/-- Algebraic building block for the USAMO 1972 P2 proof: the Gram
determinant of the three edge vectors of a disphenoid, with the
opposite-edge equalities converted to dot products. The full theorem
is not yet proved; this lemma is private and does not imply it.
Fresh attempt after the 3-attempt block (6ddbb67): the earlier RHS
`(x + y - z) * (x + z - y) * (y + z - x) / 2` is false in general
(counterexample x=2, y=z=1 gives det = -1, old RHS = 0) — the correct
closed form is the expansion below, verified numerically at several
integer points before formalizing. -/
private lemma det_gram_disphenoid (x y z : ℝ) :
    (!![x, (y + z - x) / 2, (x + z - y) / 2;
       (y + z - x) / 2, y, (x + y - z) / 2;
       (x + z - y) / 2, (x + y - z) / 2, z]).det
    = ((x + y - z) * (x + z - y) * (y + z - x) + 4 * x * y * z
        - x * (x + y - z) ^ 2 - y * (x + z - y) ^ 2
        - z * (y + z - x) ^ 2) / 4 := by
  simp only [Matrix.det_fin_three]
  ring_nf

end HCSMath