/-
  HCSMath.Erdos153Struct — Structural length lemmas for the Erdős #153
  finite-computation helpers in HCSMath.Erdos153Gap.

  Statement fidelity record (per AGENTS.md rule 8):
  - Context: Erdős Problem #153 (https://erdosproblems.com/153, checked
    2026-12-26). The full conjecture is OPEN.
  - Scope of this file: small structural lemmas about the list helpers
    `insertNat` and `sortNat` (defined in HCSMath.Erdos153Gap) that
    underlie the cardinality claims |A+A| = n(n+1)/2 for Sidon sets.
    These are pure structural properties of the list functions, hold
    for all inputs, and are proved by simple induction.
  - No novelty claimed. Erdős #153 is NOT solved here.
  - Check standalone: lean lean/HCSMath/Erdos153Struct.lean
-/

import HCSMath.Erdos153Gap

namespace HCSMath

/-- `insertNat` inserts one element, increasing length by exactly 1. -/
theorem insertNat_length (x : Nat) (l : List Nat) :
    (insertNat x l).length = l.length + 1 := by
  induction l with
  | nil => rfl
  | cons y ys ih =>
    simp [insertNat]
    split
    · rfl
    · simp [ih]

/-- `sortNat` (insertion sort) preserves list length. -/
theorem sortNat_length (l : List Nat) : (sortNat l).length = l.length := by
  induction l with
  | nil => rfl
  | cons x xs ih =>
    simp [sortNat, insertNat_length, ih]

/-- `sortedSumset` preserves the length of `pairSums`. -/
theorem sortedSumset_length (l : List Nat) :
    (sortedSumset l).length = (pairSums l).length := by
  simp [sortedSumset, sortNat_length]

end HCSMath
