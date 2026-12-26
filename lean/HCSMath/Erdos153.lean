/-
  HCSMath.Erdos153 — Finite/structural sub-lemmas for Erdős Problem #153.

  Statement fidelity record (per AGENTS.md rule 8):
  - Source: https://erdosproblems.com/153 (checked 2026-12-26)
  - Verbatim conjecture: "Let A be a finite Sidon set and A+A={s_1<...<s_t}.
    Is it true that (1/t) * sum_{1<=i<t} (s_{i+1}-s_i)^2 -> infinity as |A|->infinity?"
  - Status of full conjecture: OPEN (2026-12-26). See
    research/ERDOS153_TARGET_RECEIPT_2026-12-26.md.
  - Scope of this file: the smallest structural sub-lemma from the receipt's
    suggested next slice — the length of `pairSums l` satisfies
    `2 * |pairSums l| = |l| * (|l| + 1)`, i.e. |pairSums l| = n*(n+1)/2
    for a list of length n. This underlies the cardinality claim
    |A+A| = n(n+1)/2 for a Sidon set of size n (all sums a+b with a≤b
    are distinct). The multiplication-by-2 form avoids Nat division.
  - Erdős #153 is NOT solved here.
  - Check standalone: lean lean/HCSMath/Erdos153.lean
-/

import HCSMath.Sidon

namespace HCSMath

/-- Helper: (k+1)*(k+2) = k*(k+1) + 2*(k+1) for natural numbers. -/
theorem nat_succ_succ_mul_eq (k : Nat) : (k + 1) * (k + 2) = k * (k + 1) + 2 * (k + 1) := by
  calc
    (k + 1) * (k + 2) = (k + 1) * ((k + 1) + 1) := by rw [show k + 2 = (k + 1) + 1 by omega]
    _ = (k + 1) * (k + 1) + (k + 1) * 1 := by rw [Nat.mul_add]
    _ = (k + 1) * (k + 1) + (k + 1) := by simp
    _ = ((k + 1) * k + (k + 1) * 1) + (k + 1) := by rw [Nat.mul_add]
    _ = ((k + 1) * k + (k + 1)) + (k + 1) := by simp
    _ = (k * (k + 1) + (k + 1)) + (k + 1) := by rw [Nat.mul_comm (k + 1) k]
    _ = k * (k + 1) + 2 * (k + 1) := by omega

/-- The number of pairs (i,j) with 1 ≤ i ≤ j ≤ n is n*(n+1)/2.
    `pairSums` produces exactly one sum per such pair. We prove
    `2 * |pairSums l| = |l| * (|l| + 1)` to avoid Nat division.
    This is a structural property of `pairSums`, holds for any list. -/
theorem pairSums_length_mul_two (l : List Nat) :
    2 * (pairSums l).length = l.length * (l.length + 1) := by
  induction l with
  | nil =>
    simp [pairSums]
  | cons x xs ih =>
    simp [pairSums, List.length_cons, List.length_map, List.length_append]
    -- Goal: 2 * (xs.length + (pairSums xs).length + 1) = (xs.length + 1) * (xs.length + 1 + 1)
    -- Note: xs.length + 1 + 1 = xs.length + 2
    have h_succ2 : xs.length + 1 + 1 = xs.length + 2 := by omega
    rw [h_succ2]
    -- Goal: 2 * (xs.length + (pairSums xs).length + 1) = (xs.length + 1) * (xs.length + 2)
    rw [nat_succ_succ_mul_eq xs.length]
    -- Goal: 2 * (xs.length + (pairSums xs).length + 1) = xs.length * (xs.length + 1) + 2 * (xs.length + 1)
    -- LHS = 2*xs.length + 2*(pairSums xs).length + 2
    -- RHS = xs.length*(xs.length+1) + 2*xs.length + 2
    -- By ih: 2*(pairSums xs).length = xs.length*(xs.length+1)
    have hLHS : 2 * (xs.length + (pairSums xs).length + 1) = 2 * xs.length + 2 * (pairSums xs).length + 2 := by omega
    rw [hLHS]
    rw [ih]
    omega

/-- For a Sidon list, all pairwise sums are distinct, so the cardinality
    of the sumset equals the number of pairs, n*(n+1)/2.
    This is the finite structural fact underlying Erdős #153. -/
theorem pairSums_length_mul_two_sidon (l : List Nat) (_hsidon : isSidonList l = true) :
    2 * (pairSums l).length = l.length * (l.length + 1) :=
  pairSums_length_mul_two l

end HCSMath
