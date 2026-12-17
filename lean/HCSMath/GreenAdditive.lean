/-
  HCSMath.GreenAdditive — Sum-free & square-difference sub-lemmas
  (additive combinatorics / Ben Green Open Problems context).

  Statement fidelity record (per AGENTS.md rule 8 & AGENT_PLAN_V7):
  - Source: Ben Green's 100 Open Problems (ox.ac.uk) & DeepMind
    formal-conjectures (checked 2026-12-16).
  - Scope of this file: standalone `hasSchurTriple` and `hasSquareDiff`
    predicates on `List Nat`, the universal theorem that every
    odd-only list is sum-free (`schur_odd_list_sum_free`), and
    kernel-checked finite witnesses ONLY.
  - Check standalone: lean lean/HCSMath/GreenAdditive.lean
-/

namespace HCSMath

/-- True iff `l` contains `x, y, z` with `x + y = z`. -/
def hasSchurTriple (l : List Nat) : Bool :=
  l.any (fun x => l.any (fun y => l.any (fun z => x + y == z)))

/-- True iff `l` contains `x > y` with `x - y = k * k` for some `1 ≤ k ≤ x`. -/
def hasSquareDiff (l : List Nat) : Bool :=
  l.any (fun x => l.any (fun y =>
    (y < x) && (List.range x).any (fun i =>
      let k := i + 1
      x - y == k * k)))

theorem odd_add_odd_ne_odd (x y z : Nat)
    (hx : x % 2 = 1) (hy : y % 2 = 1) (hz : z % 2 = 1) : x + y ≠ z := by
  omega

theorem schur_odd_list_sum_free (l : List Nat)
    (hodd : l.all (fun x => x % 2 == 1) = true) :
    hasSchurTriple l = false := by
  rw [hasSchurTriple, Bool.eq_false_iff]
  intro h
  rw [List.any_eq_true] at h
  rcases h with ⟨x, hx_mem, h1⟩
  rw [List.any_eq_true] at h1
  rcases h1 with ⟨y, hy_mem, h2⟩
  rw [List.any_eq_true] at h2
  rcases h2 with ⟨z, hz_mem, heq⟩
  rw [List.all_eq_true] at hodd
  have hx : x % 2 = 1 := by simpa using hodd x hx_mem
  have hy : y % 2 = 1 := by simpa using hodd y hy_mem
  have hz : z % 2 = 1 := by simpa using hodd z hz_mem
  have hsum : x + y = z := by simpa using heq
  omega

theorem schur_1_4_5 : hasSchurTriple [1, 4, 5] = true := by decide

theorem schur_1_3_sum_free : hasSchurTriple [1, 3] = false := by decide

theorem squareDiff_1_5 : hasSquareDiff [1, 5] = true := by decide

theorem squareDiff_1_2_5 : hasSquareDiff [1, 2, 5] = true := by decide

theorem squareDiff_1_3 : hasSquareDiff [1, 3] = false := by decide

end HCSMath
