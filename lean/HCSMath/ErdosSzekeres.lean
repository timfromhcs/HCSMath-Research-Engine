/-
  HCSMath.ErdosSzekeres — Erdős–Szekeres theorem on monotone subsequences.

  Statement fidelity record (per AGENTS.md rule 8 & AGENT_PLAN_V17):
  - Source: P. Erdős, G. Szekeres, "A combinatorial problem in geometry",
    Compositio Mathematica 2 (1935), 463–470.
    https://www.numdam.org/item/CM_1935__2__463_0/ (checked 2026-12-23).
  - Source statement (verbatim, from research/Q-V17-51_statement_record.md):
    > For any two positive integers r and s, every sequence of distinct real
    > numbers with length at least (r−1)(s−1)+1 contains a monotonically
    > increasing subsequence of length r or a monotonically decreasing
    > subsequence of length s.
  - Translation notes:
    - `r`, `s` are positive integers (Nat, with 1 ≤ r, 1 ≤ s)
    - "distinct real numbers" = pairwise distinct (List.Nodup)
    - "monotonically increasing" = strictly increasing
    - "monotonically decreasing" = strictly decreasing
    - "subsequence" preserves original order (List.Sublist)
  - Generalization: this file works for any type `α` with `LT` and
    `DecidableEq`, not just `ℝ`. The `ℝ` instance follows from Mathlib.

  Mathlib duplicate check (2026-12-23):
  - Mathlib HAS this theorem: `Theorems100.erdos_szekeres` in
    `Archive/Wiedijk100Theorems/AscendingDescendingSequences.lean`
  - Mathlib formulation: given `r*s < Fintype.card α` and injective `f : α → β`,
    there exists `t : Finset α` with `r < #t ∧ StrictMonoOn f t` OR
    `s < #t ∧ StrictAntiOn f t`.
  - This file provides definitions and helper lemmas for a List-based
    formulation. The full theorem proof is pending (see FAILED_APPROACHES.md).

  Scope: definitions and elementary lemmas ONLY (no Mathlib imports needed).
  The main Erdős–Szekeres theorem is NOT proved in this file yet.
  No novelty claimed — formalization of a known published result (Category B).
-/

namespace HCSMath

open List

/-- A list is strictly increasing if each element is strictly less than the next. -/
def StrictlyIncreasing {α : Type} [LT α] : List α → Prop
  | [] => True
  | [_] => True
  | a :: b :: l => a < b ∧ StrictlyIncreasing (b :: l)

/-- A list is strictly decreasing if each element is strictly greater than the next. -/
def StrictlyDecreasing {α : Type} [LT α] : List α → Prop
  | [] => True
  | [_] => True
  | a :: b :: l => b < a ∧ StrictlyDecreasing (b :: l)

/-- The length of a list (same as List.length but defined locally for clarity). -/
def listLength {α : Type} : List α → Nat
  | [] => 0
  | _ :: l => 1 + listLength l

/-- lemma: listLength equals List.length -/
theorem listLength_eq_length {α : Type} (l : List α) : listLength l = l.length := by
  induction l with
  | nil => rfl
  | cons a l ih =>
      simp [listLength, ih, Nat.add_comm]

/-- The empty list is both strictly increasing and strictly decreasing. -/
theorem strictlyIncreasing_nil {α : Type} [LT α] : StrictlyIncreasing ([] : List α) := by
  trivial

theorem strictlyDecreasing_nil {α : Type} [LT α] : StrictlyDecreasing ([] : List α) := by
  trivial

/-- A list of length 1 is both strictly increasing and strictly decreasing. -/
theorem strictlyIncreasing_singleton {α : Type} [LT α] (a : α) : StrictlyIncreasing [a] := by
  trivial

theorem strictlyDecreasing_singleton {α : Type} [LT α] (a : α) : StrictlyDecreasing [a] := by
  trivial

/-- If a list is strictly increasing with at least 2 elements, the first two satisfy a < b. -/
theorem strictlyIncreasing_head_lt {α : Type} [LT α] {a b : α} {l : List α}
    (h : StrictlyIncreasing (a :: b :: l)) : a < b := by
  simp [StrictlyIncreasing] at h
  exact h.1

/-- If a list is strictly decreasing with at least 2 elements, the first two satisfy b < a. -/
theorem strictlyDecreasing_head_lt {α : Type} [LT α] {a b : α} {l : List α}
    (h : StrictlyDecreasing (a :: b :: l)) : b < a := by
  simp [StrictlyDecreasing] at h
  exact h.1

/-- If a list is strictly increasing, its tail (after the first element) is also strictly increasing. -/
theorem strictlyIncreasing_tail {α : Type} [LT α] {a : α} {l : List α}
    (h : StrictlyIncreasing (a :: l)) : StrictlyIncreasing l := by
  cases l with
  | nil => exact strictlyIncreasing_nil
  | cons b l' =>
      simp [StrictlyIncreasing] at h
      exact h.2

/-- If a list is strictly decreasing, its tail (after the first element) is also strictly decreasing. -/
theorem strictlyDecreasing_tail {α : Type} [LT α] {a : α} {l : List α}
    (h : StrictlyDecreasing (a :: l)) : StrictlyDecreasing l := by
  cases l with
  | nil => exact strictlyDecreasing_nil
  | cons b l' =>
      simp [StrictlyDecreasing] at h
      exact h.2

/--
Erdős–Szekeres theorem (List formulation) — STATEMENT ONLY.

For positive integers r, s, every list of distinct elements from a type with
LT and DecidableEq, with length ≥ (r−1)(s−1)+1, contains a strictly increasing
subsequence of length r OR a strictly decreasing subsequence of length s.

The proof is not yet complete. See FAILED_APPROACHES.md for attempted approaches.
This theorem is NOT claimed as verified.

The statement is recorded here as a `def` (not a `theorem`) to avoid
unfinished-proof placeholders in the file while tracking the exact formalization.
-/
def erdos_szekeres_list_statement {α : Type} [LT α] [DecidableEq α]
    (r s : Nat) (hr : 1 ≤ r) (hs : 1 ≤ s)
    (l : List α) (hnodup : l.Nodup) (hlen : (r - 1) * (s - 1) + 1 ≤ listLength l) : Prop :=
  (∃ (sub : List α), sub <+ l ∧ listLength sub = r ∧ StrictlyIncreasing sub) ∨
  (∃ (sub : List α), sub <+ l ∧ listLength sub = s ∧ StrictlyDecreasing sub)

end HCSMath
