/-
  HCSMath.Sidon — Sidon set predicate, structural tail lemma & finite
  witnesses (context: Erdős #707 / additive combinatorics).

  Statement fidelity record (per AGENTS.md rule 8 & AGENT_PLAN_V7):
  - Source: https://erdosproblems.com/707 (checked 2026-12-16; disproved
    in 2026 with Sidon-set counterexample {1, 2, 4, 8, 13} in the
    relevant variant).
  - Scope of this file: standalone `isSidonSet` predicate on `List Nat`,
    structural monotonicity (`isSidonSet (a :: l) = true → isSidonSet l = true`),
    and kernel-checked witnesses including `[1, 2, 4, 8, 13]` ONLY.
  - Check standalone: lean lean/HCSMath/Sidon.lean
-/

namespace HCSMath

/-- All pairwise sums `x + y` with `x ≤ y` drawn from `l`. -/
def pairSums : List Nat → List Nat
  | [] => []
  | x :: xs => (x + x) :: (xs.map (fun y => x + y) ++ pairSums xs)

/-- True iff all elements of a `Nat` list are pairwise distinct. -/
def allDistinctSidon : List Nat → Bool
  | [] => true
  | x :: xs => !(xs.contains x) && allDistinctSidon xs

/-- True iff `l` has all pairwise sums `x + y` (with `x ≤ y` by index) distinct. -/
def isSidonList (l : List Nat) : Bool :=
  allDistinctSidon (pairSums l)

theorem allDistinctSidon_append_right :
    ∀ (xs ys : List Nat), allDistinctSidon (xs ++ ys) = true → allDistinctSidon ys = true := by
  intro xs ys h
  induction xs with
  | nil => exact h
  | cons x xs ih =>
    simp only [List.cons_append, allDistinctSidon, Bool.and_eq_true] at h
    exact ih h.2

theorem isSidonList_nil : isSidonList [] = true := rfl

theorem isSidonList_singleton (x : Nat) : isSidonList [x] = true := by
  simp [isSidonList, pairSums, allDistinctSidon]

theorem isSidonList_tail (x : Nat) (xs : List Nat) :
    isSidonList (x :: xs) = true → isSidonList xs = true := by
  intro h
  simp only [isSidonList, pairSums, allDistinctSidon, Bool.and_eq_true] at h
  exact allDistinctSidon_append_right (xs.map (fun y => x + y)) (pairSums xs) h.2

theorem sidon_1_2_4_8_13 : isSidonList [1, 2, 4, 8, 13] = true := by
  decide

theorem not_sidon_1_2_3_4 : isSidonList [1, 2, 3, 4] = false := by
  decide

theorem sidon_1_2_5_10 : isSidonList [1, 2, 5, 10] = true := by
  decide

end HCSMath
