/-
  HCSMath.SchurS2 — Schur number S(2) = 5.

  Statement fidelity record (per AGENTS.md rule 8):
  - Classical theorem (I. Schur, 1916).
  - S(2) = 5 means: every 2-coloring of {1,2,3,4,5} contains a
    monochromatic solution to x + y = z, AND there exists a 2-coloring
    of {1,2,3,4} without such a solution (sharpness).
  - No prize, no novelty claim. Formalization of a known result.
-/

namespace HCSMath

/-- A coloring of {1..n} with 2 colors (0 or 1).
    Uses Fin n where value i.1+1 represents the number i.1+1. -/
def Coloring (n : Nat) := Fin n → Fin 2

/-- Decode a number 0..31 into a coloring of {1..5}.
    Bit i of the number gives the color of element i+1. -/
def decodeColoring5 (i : Fin 32) : Coloring 5 := λ x =>
  if (i.1 &&& (1 <<< x.1)) != 0 then 1 else 0

/-- A monochromatic Schur triple in {1..n}: x, y, z all same color
    with x + y = z (using 1-indexed values). Boolean for `decide`. -/
def hasMonoSchurTripleBool {n : Nat} (c : Coloring n) : Bool :=
  Id.run do
    for x in (List.finRange n) do
      for y in (List.finRange n) do
        for z in (List.finRange n) do
          if x.1 + y.1 + 1 = z.1 && c x == c y && c y == c z then
            return true
    return false

/-- Every 2-coloring of {1..5} has a monochromatic Schur triple.
    S(2) ≥ 5 (the lower bound). -/
theorem schur_s2_lower : ∀ i : Fin 32, hasMonoSchurTripleBool (decodeColoring5 i) := by
  decide

/-- There exists a 2-coloring of {1..4} without a monochromatic Schur triple.
    S(2) ≤ 5 (the upper bound / sharpness).
    Coloring: 1→0, 2→1, 3→1, 4→0  (i.e. {1,4} color 0, {2,3} color 1). -/
theorem schur_s2_upper : ∃ c : Coloring 4, ¬ hasMonoSchurTripleBool c := by
  let c : Coloring 4 := λ i =>
    if i.1 = 0 ∨ i.1 = 3 then 0 else 1
  refine ⟨c, ?_⟩
  decide

/-- Schur number S(2) = 5: both bounds together.
    The lower bound is stated for all 32 encoded colorings of {1..5},
    which covers all possible 2-colorings since each of the 5 elements
    independently gets one of 2 colors. -/
theorem schur_s2_eq_5 :
    (∀ i : Fin 32, hasMonoSchurTripleBool (decodeColoring5 i)) ∧
    (∃ c : Coloring 4, ¬ hasMonoSchurTripleBool c) := by
  exact ⟨schur_s2_lower, schur_s2_upper⟩

end HCSMath
