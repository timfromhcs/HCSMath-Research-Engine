import Mathlib.Data.List.Nodup
import Mathlib.Data.Fintype.Pigeonhole
import Mathlib.Data.Fintype.Prod
import Mathlib.Basic.Real.Basic

/-
  HCSMath.ErdosSzekeres — Erdős–Szekeres theorem on monotone subsequences.

  Statement fidelity record (per AGENTS.md rule 8 & AGENT_PLAN_V17):
  - Source: P. Erdős, G. Szekeres, "A combinatorial problem in geometry",
    Compositio Mathematica 2 (1935), 463–470.
    https://www.numdam.org/item/CM_1935__2__463_0/ (checked 2026-12-23).
  - Source statement (verbatim, from research/Q-V17-51_statement_record.md;
    primary full text not fetched, cross-confirmed by Wikipedia and
    Wolfram MathWorld as recorded there):
    > For any two positive integers r and s, every sequence of distinct real
    > numbers with length at least (r−1)(s−1)+1 contains a monotonically
    > increasing subsequence of length r or a monotonically decreasing
    > subsequence of length s.
  - Translation notes:
    - `r`, `s` are positive integers (Nat, with 1 ≤ r, 1 ≤ s)
    - "distinct real numbers" = pairwise distinct (`List.Nodup`)
    - "monotonically increasing" = strictly increasing
    - "monotonically decreasing" = strictly decreasing
    - "subsequence" preserves original order (`List.Sublist`, `<+`)
    - The exact intended proposition is stated for a `LinearOrder` type
      (the reals are the intended instance, see the `ℝ` corollary below).
      An earlier draft used only `[LT α] [DecidableEq α]`; that
      over-general statement is false/unprovable (no trichotomy or
      transitivity) and has been replaced by the `LinearOrder` form.

  Mathlib duplicate check (2026-12-23, rechecked for Q-V17-52):
  - Mathlib HAS this theorem: `Theorems100.erdos_szekeres` in
    `Archive/Wiedijk100Theorems/AscendingDescendingSequences.lean`
    (formulation: `r * s < Fintype.card α`, injective `f : α → β`,
    conclusion `r < #t ∧ StrictMonoOn f t` or `s < #t ∧ StrictAntiOn f t`).
  - This file does NOT import or use that Archive theorem. The proof below
    is an independent formalization of the classical pigeonhole/label
    argument for the List formulation, using Mathlib only for general
    lemmas (order, list, finiteness/pigeonhole, `omega`).
  - No novelty claimed — formalization of a known published result
    (Category B), with the Mathlib duplicate disclosed above.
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

/-! ## Label construction

For each position in the list we compute a pair `(inc, dec)` where `inc` is
the length of the longest strictly increasing subsequence starting at that
position, and `dec` is the length of the longest strictly decreasing
subsequence starting at that position.  The labels are computed from right
to left by recursion on the list: the head's label is one plus the maximum
label among later elements that can follow it.
-/

section Labels

variable {α : Type} [LinearOrder α]

/-- Maximum `inc`-label among pairs whose value is greater than `a`
(0 if there is no such pair). -/
def maxIncLabel (a : α) (pairs : List (α × ℕ × ℕ)) : ℕ :=
  (pairs.filterMap fun p => if a < p.1 then some p.2.1 else none).foldr max 0

/-- Maximum `dec`-label among pairs whose value is smaller than `a`
(0 if there is no such pair). -/
def maxDecLabel (a : α) (pairs : List (α × ℕ × ℕ)) : ℕ :=
  (pairs.filterMap fun p => if p.1 < a then some p.2.2 else none).foldr max 0

/-- The `(inc, dec)` labels of a list, aligned position by position. -/
def labels : List α → List (ℕ × ℕ)
  | [] => []
  | a :: l =>
      (1 + maxIncLabel a (l.zip (labels l)),
       1 + maxDecLabel a (l.zip (labels l))) :: labels l

theorem labels_nil : labels ([] : List α) = [] := rfl

theorem labels_cons (a : α) (l : List α) :
    labels (a :: l) =
      (1 + maxIncLabel a (l.zip (labels l)),
       1 + maxDecLabel a (l.zip (labels l))) :: labels l := rfl

theorem labels_length (l : List α) : (labels l).length = l.length := by
  induction l with
  | nil => rfl
  | cons a l ih => simp [labels_cons, ih]

/-- The label at position `i` of `l`. -/
def labelAt (l : List α) (i : Fin l.length) : ℕ × ℕ :=
  (labels l).get ⟨i, by rw [labels_length]; exact i.2⟩

private theorem le_foldr_max_zero {l : List ℕ} {x : ℕ} (hx : x ∈ l) :
    x ≤ l.foldr max 0 := by
  induction l with
  | nil => simp at hx
  | cons y l ih =>
      simp only [List.foldr_cons]
      rcases List.mem_cons.mp hx with rfl | hx
      · exact le_max_left _ _
      · exact le_trans (ih hx) (le_max_right _ _)

private theorem foldr_max_zero_eq_zero_or_mem {l : List ℕ} :
    l.foldr max 0 = 0 ∨ l.foldr max 0 ∈ l := by
  induction l with
  | nil => exact Or.inl rfl
  | cons y l ih =>
      simp only [List.foldr_cons]
      rcases ih with h | h
      · rw [h]
        by_cases hy : y = 0
        · exact Or.inl (by simp [hy])
        · exact Or.inr (by simp)
      · rcases le_total y (l.foldr max 0) with hle | hle
        · exact Or.inr (List.mem_cons_of_mem _ (by rwa [max_eq_right hle]))
        · exact Or.inr (by rw [max_eq_left hle]; exact List.mem_cons_self)

theorem le_maxIncLabel_of_mem {a x : α} {m n : ℕ} {pairs : List (α × ℕ × ℕ)}
    (hmem : (x, m, n) ∈ pairs) (hax : a < x) : m ≤ maxIncLabel a pairs := by
  unfold maxIncLabel
  apply le_foldr_max_zero
  exact List.mem_filterMap.mpr ⟨(x, m, n), hmem, by simp [hax]⟩

theorem le_maxDecLabel_of_mem {a x : α} {m n : ℕ} {pairs : List (α × ℕ × ℕ)}
    (hmem : (x, m, n) ∈ pairs) (hxa : x < a) : n ≤ maxDecLabel a pairs := by
  unfold maxDecLabel
  apply le_foldr_max_zero
  exact List.mem_filterMap.mpr ⟨(x, m, n), hmem, by simp [hxa]⟩

theorem maxIncLabel_eq_zero_or_exists {a : α} {pairs : List (α × ℕ × ℕ)} :
    maxIncLabel a pairs = 0 ∨
      ∃ x m n, (x, m, n) ∈ pairs ∧ a < x ∧ m = maxIncLabel a pairs := by
  unfold maxIncLabel
  have hfold := foldr_max_zero_eq_zero_or_mem (l :=
      pairs.filterMap fun p => if a < p.1 then some p.2.1 else none)
  rcases hfold with h | h
  · exact Or.inl h
  · right
    obtain ⟨p, hp, hpm⟩ := List.mem_filterMap.mp h
    obtain ⟨x, m, n⟩ := p
    by_cases hax : a < x
    · simp only [hax, ↓reduceIte] at hpm
      exact ⟨x, m, n, hp, hax, Option.some.inj hpm⟩
    · simp only [hax, ↓reduceIte] at hpm
      exact absurd hpm (by simp)

theorem maxDecLabel_eq_zero_or_exists {a : α} {pairs : List (α × ℕ × ℕ)} :
    maxDecLabel a pairs = 0 ∨
      ∃ x m n, (x, m, n) ∈ pairs ∧ x < a ∧ n = maxDecLabel a pairs := by
  unfold maxDecLabel
  have hfold := foldr_max_zero_eq_zero_or_mem (l :=
      pairs.filterMap fun p => if p.1 < a then some p.2.2 else none)
  rcases hfold with h | h
  · exact Or.inl h
  · right
    obtain ⟨p, hp, hpm⟩ := List.mem_filterMap.mp h
    obtain ⟨x, m, n⟩ := p
    by_cases hxa : x < a
    · simp only [hxa, ↓reduceIte] at hpm
      exact ⟨x, m, n, hp, hxa, Option.some.inj hpm⟩
    · simp only [hxa, ↓reduceIte] at hpm
      exact absurd hpm (by simp)

theorem labelAt_cons_zero (a : α) (l : List α) (h : 0 < (a :: l).length) :
    labelAt (a :: l) ⟨0, h⟩ =
      (1 + maxIncLabel a (l.zip (labels l)),
       1 + maxDecLabel a (l.zip (labels l))) := rfl

theorem labelAt_cons_succ (a : α) (l : List α) (j : ℕ) (h : j + 1 < (a :: l).length) :
    labelAt (a :: l) ⟨j + 1, h⟩ = labelAt l ⟨j, by simp at h ⊢; omega⟩ := rfl

theorem one_le_labelAt_fst (l : List α) (i : Fin l.length) :
    1 ≤ (labelAt l i).1 := by
  induction l with
  | nil => exact absurd i.2 (by simp)
  | cons a l ih =>
      obtain ⟨i, hi⟩ := i
      cases i with
      | zero =>
          show 1 ≤ 1 + maxIncLabel a (l.zip (labels l))
          omega
      | succ j =>
          rw [labelAt_cons_succ]
          exact ih ⟨j, by simp at hi ⊢; omega⟩

theorem one_le_labelAt_snd (l : List α) (i : Fin l.length) :
    1 ≤ (labelAt l i).2 := by
  induction l with
  | nil => exact absurd i.2 (by simp)
  | cons a l ih =>
      obtain ⟨i, hi⟩ := i
      cases i with
      | zero =>
          show 1 ≤ 1 + maxDecLabel a (l.zip (labels l))
          omega
      | succ j =>
          rw [labelAt_cons_succ]
          exact ih ⟨j, by simp at hi ⊢; omega⟩

/-- Membership in the zipped value/label list at a given position. -/
theorem mem_zip_labelAt (l : List α) (j : Fin l.length) :
    (l.get j, (labelAt l j).1, (labelAt l j).2) ∈ l.zip (labels l) := by
  have hlen : (l.zip (labels l)).length = l.length := by
    simp [labels_length]
  have hmem := List.get_mem (l.zip (labels l)) ⟨j.1, by rw [hlen]; exact j.2⟩
  have hget : (l.zip (labels l)).get ⟨j.1, by rw [hlen]; exact j.2⟩ =
      (l.get j, (labelAt l j).1, (labelAt l j).2) := by
    simp [labelAt, List.get_eq_getElem, List.getElem_zip]
  rwa [hget] at hmem

/-- If a pair occurs in the zipped value/label list, it comes from a position. -/
theorem exists_labelAt_of_mem_zip {l : List α} {x : α} {m n : ℕ}
    (hmem : (x, m, n) ∈ l.zip (labels l)) :
    ∃ j : Fin l.length, l.get j = x ∧ labelAt l j = (m, n) := by
  obtain ⟨k, hk⟩ := List.mem_iff_get.mp hmem
  have hlen : (l.zip (labels l)).length = l.length := by
    simp [labels_length]
  refine ⟨⟨k.1, by rw [← hlen]; exact k.2⟩, ?_, ?_⟩
  · have h := congrArg Prod.fst hk
    simp [List.get_eq_getElem, List.getElem_zip] at h
    exact h
  · have h := congrArg Prod.snd hk
    simp [List.get_eq_getElem, List.getElem_zip] at h
    exact h

/-- Key monotonicity (increasing): a later, larger element has a strictly
smaller `inc`-label. -/
theorem labelAt_fst_lt_of_lt (l : List α) (i j : Fin l.length)
    (hij : i < j) (h : l.get i < l.get j) :
    (labelAt l j).1 < (labelAt l i).1 := by
  induction l with
  | nil => exact absurd i.2 (by simp)
  | cons a l ih =>
      obtain ⟨i, hi⟩ := i
      obtain ⟨j, hj⟩ := j
      cases i with
      | zero =>
          cases j with
          | zero => simp at hij
          | succ j =>
              rw [labelAt_cons_succ]
              have hmem := mem_zip_labelAt l ⟨j, by simp at hj ⊢; omega⟩
              have hlt : a < l.get ⟨j, by simp at hj ⊢; omega⟩ := h
              have hle := le_maxIncLabel_of_mem hmem hlt
              show (labelAt l ⟨j, by simp at hj ⊢; omega⟩).1 <
                1 + maxIncLabel a (l.zip (labels l))
              omega
      | succ i =>
          cases j with
          | zero => simp at hij
          | succ j =>
              rw [labelAt_cons_succ, labelAt_cons_succ]
              apply ih ⟨i, by simp at hi ⊢; omega⟩ ⟨j, by simp at hj ⊢; omega⟩
              · simp at hij ⊢; omega
              · have := h
                simp only [List.get_cons_succ] at this
                exact this

/-- Key monotonicity (decreasing): a later, smaller element has a strictly
smaller `dec`-label. -/
theorem labelAt_snd_lt_of_gt (l : List α) (i j : Fin l.length)
    (hij : i < j) (h : l.get j < l.get i) :
    (labelAt l j).2 < (labelAt l i).2 := by
  induction l with
  | nil => exact absurd i.2 (by simp)
  | cons a l ih =>
      obtain ⟨i, hi⟩ := i
      obtain ⟨j, hj⟩ := j
      cases i with
      | zero =>
          cases j with
          | zero => simp at hij
          | succ j =>
              rw [labelAt_cons_succ]
              have hmem := mem_zip_labelAt l ⟨j, by simp at hj ⊢; omega⟩
              have hlt : l.get ⟨j, by simp at hj ⊢; omega⟩ < a := h
              have hle := le_maxDecLabel_of_mem hmem hlt
              show (labelAt l ⟨j, by simp at hj ⊢; omega⟩).2 <
                1 + maxDecLabel a (l.zip (labels l))
              omega
      | succ i =>
          cases j with
          | zero => simp at hij
          | succ j =>
              rw [labelAt_cons_succ, labelAt_cons_succ]
              apply ih ⟨i, by simp at hi ⊢; omega⟩ ⟨j, by simp at hj ⊢; omega⟩
              · simp at hij ⊢; omega
              · have := h
                simp only [List.get_cons_succ] at this
                exact this

/-- Extraction (increasing): the `inc`-label at a position is realized by a
strictly increasing subsequence starting at that position. -/
theorem exists_inc_sublist_labelAt (l : List α) (i : Fin l.length) :
    ∃ sub, sub <+ l ∧ sub.length = (labelAt l i).1 ∧ StrictlyIncreasing sub ∧
      ∃ t, sub = l.get i :: t := by
  induction l with
  | nil => exact absurd i.2 (by simp)
  | cons a l ih =>
      obtain ⟨i, hi⟩ := i
      cases i with
      | zero =>
          rcases maxIncLabel_eq_zero_or_exists (a := a)
              (pairs := l.zip (labels l)) with h0 | ⟨x, m, n, hmem, hax, hm⟩
          · refine ⟨[a], by simp, ?_, strictlyIncreasing_singleton a, [], rfl⟩
            show 1 = 1 + maxIncLabel a (l.zip (labels l))
            rw [h0]
          · obtain ⟨j, hjx, hjlabel⟩ := exists_labelAt_of_mem_zip hmem
            obtain ⟨sub, hsub, hlen, hinc, t, rfl⟩ := ih j
            refine ⟨a :: l.get j :: t, List.Sublist.cons_cons a hsub, ?_, ?_, l.get j :: t, rfl⟩
            · show (l.get j :: t).length + 1 = 1 + maxIncLabel a (l.zip (labels l))
              rw [hjlabel] at hlen
              simp at hlen ⊢
              omega
            · show a < l.get j ∧ StrictlyIncreasing (l.get j :: t)
              exact ⟨by rw [hjx]; exact hax, hinc⟩
      | succ j =>
          obtain ⟨sub, hsub, hlen, hinc, t, ht⟩ :=
            ih ⟨j, by simp at hi ⊢; omega⟩
          refine ⟨sub, hsub.cons a, ?_, hinc, t, ?_⟩
          · rw [labelAt_cons_succ]; exact hlen
          · rw [ht]; simp

/-- Extraction (decreasing): the `dec`-label at a position is realized by a
strictly decreasing subsequence starting at that position. -/
theorem exists_dec_sublist_labelAt (l : List α) (i : Fin l.length) :
    ∃ sub, sub <+ l ∧ sub.length = (labelAt l i).2 ∧ StrictlyDecreasing sub ∧
      ∃ t, sub = l.get i :: t := by
  induction l with
  | nil => exact absurd i.2 (by simp)
  | cons a l ih =>
      obtain ⟨i, hi⟩ := i
      cases i with
      | zero =>
          rcases maxDecLabel_eq_zero_or_exists (a := a)
              (pairs := l.zip (labels l)) with h0 | ⟨x, m, n, hmem, hxa, hn⟩
          · refine ⟨[a], by simp, ?_, strictlyDecreasing_singleton a, [], rfl⟩
            show 1 = 1 + maxDecLabel a (l.zip (labels l))
            rw [h0]
          · obtain ⟨j, hjx, hjlabel⟩ := exists_labelAt_of_mem_zip hmem
            obtain ⟨sub, hsub, hlen, hdec, t, rfl⟩ := ih j
            refine ⟨a :: l.get j :: t, List.Sublist.cons_cons a hsub, ?_, ?_, l.get j :: t, rfl⟩
            · show (l.get j :: t).length + 1 = 1 + maxDecLabel a (l.zip (labels l))
              rw [hjlabel] at hlen
              simp at hlen ⊢
              omega
            · show l.get j < a ∧ StrictlyDecreasing (l.get j :: t)
              exact ⟨by rw [hjx]; exact hxa, hdec⟩
      | succ j =>
          obtain ⟨sub, hsub, hlen, hdec, t, ht⟩ :=
            ih ⟨j, by simp at hi ⊢; omega⟩
          refine ⟨sub, hsub.cons a, ?_, hdec, t, ?_⟩
          · rw [labelAt_cons_succ]; exact hlen
          · rw [ht]; simp

end Labels

/-- Taking a prefix preserves strict increase. -/
theorem StrictlyIncreasing.take {α : Type} [LT α] :
    ∀ (k : ℕ) {l : List α}, StrictlyIncreasing l → StrictlyIncreasing (l.take k)
  | 0, _, _ => strictlyIncreasing_nil
  | 1, [], _ => strictlyIncreasing_nil
  | 1, [a], _ => strictlyIncreasing_singleton a
  | 1, _a :: _ :: _, _ => strictlyIncreasing_singleton _a
  | _k + 2, [], _ => strictlyIncreasing_nil
  | _k + 2, [a], _ => strictlyIncreasing_singleton a
  | k + 2, a :: b :: l, h =>
      ⟨strictlyIncreasing_head_lt h,
       StrictlyIncreasing.take (k + 1) (strictlyIncreasing_tail h)⟩

/-- Taking a prefix preserves strict decrease. -/
theorem StrictlyDecreasing.take {α : Type} [LT α] :
    ∀ (k : ℕ) {l : List α}, StrictlyDecreasing l → StrictlyDecreasing (l.take k)
  | 0, _, _ => strictlyDecreasing_nil
  | 1, [], _ => strictlyDecreasing_nil
  | 1, [a], _ => strictlyDecreasing_singleton a
  | 1, _a :: _ :: _, _ => strictlyDecreasing_singleton _a
  | _k + 2, [], _ => strictlyDecreasing_nil
  | _k + 2, [a], _ => strictlyDecreasing_singleton a
  | k + 2, a :: b :: l, h =>
      ⟨strictlyDecreasing_head_lt h,
       StrictlyDecreasing.take (k + 1) (strictlyDecreasing_tail h)⟩

/-! ## The Erdős–Szekeres theorem -/

/--
**Erdős–Szekeres theorem (List formulation, exact intended proposition).**

For positive integers `r`, `s`, every list of distinct elements of a
`LinearOrder` type, with length at least `(r - 1) * (s - 1) + 1`, contains a
strictly increasing subsequence of length `r` or a strictly decreasing
subsequence of length `s`.

Proof: classical label/pigeonhole argument.  Each position gets the pair
(length of longest strictly increasing subsequence starting there, length of
longest strictly decreasing subsequence starting there).  If some label
reaches `r` resp. `s`, extraction gives the subsequence.  Otherwise all
labels lie in the `(r - 1) × (s - 1)` grid, so by pigeonhole two positions
share a label; the later element is larger or smaller than the earlier one
(distinctness), forcing the corresponding label to drop — contradiction.
-/
theorem erdos_szekeres_list {α : Type} [LinearOrder α]
    (r s : ℕ) (_hr : 1 ≤ r) (_hs : 1 ≤ s)
    (l : List α) (hnodup : l.Nodup)
    (hlen : (r - 1) * (s - 1) + 1 ≤ l.length) :
    (∃ sub, sub <+ l ∧ sub.length = r ∧ StrictlyIncreasing sub) ∨
    (∃ sub, sub <+ l ∧ sub.length = s ∧ StrictlyDecreasing sub) := by
  by_cases hinc : ∃ i : Fin l.length, r ≤ (labelAt l i).1
  · obtain ⟨i, hi⟩ := hinc
    obtain ⟨sub, hsub, hsublen, hsubinc, _⟩ := exists_inc_sublist_labelAt l i
    refine Or.inl ⟨sub.take r, (List.take_sublist r sub).trans hsub, ?_,
      hsubinc.take r⟩
    rw [List.length_take]
    omega
  by_cases hdec : ∃ i : Fin l.length, s ≤ (labelAt l i).2
  · obtain ⟨i, hi⟩ := hdec
    obtain ⟨sub, hsub, hsublen, hsubdec, _⟩ := exists_dec_sublist_labelAt l i
    refine Or.inr ⟨sub.take s, (List.take_sublist s sub).trans hsub, ?_,
      hsubdec.take s⟩
    rw [List.length_take]
    omega
  · -- All labels lie in the (r - 1) × (s - 1) grid: pigeonhole.
    push Not at hinc hdec
    have key : ∀ i j : Fin l.length, i < j → labelAt l i ≠ labelAt l j := by
      intro i j hij hlabel
      have hne : l.get i ≠ l.get j := by
        intro hget
        have : i = j := by
          have h := (List.Nodup.get_inj_iff hnodup).mp hget
          exact h
        omega
      rcases lt_trichotomy (l.get i) (l.get j) with h | h | h
      · have := labelAt_fst_lt_of_lt l i j hij h
        rw [hlabel] at this
        exact lt_irrefl _ this
      · exact hne h
      · have := labelAt_snd_lt_of_gt l i j hij h
        rw [hlabel] at this
        exact lt_irrefl _ this
    let f : Fin l.length → Fin (r - 1) × Fin (s - 1) := fun i =>
      (⟨(labelAt l i).1 - 1, by
        have h1 := one_le_labelAt_fst l i
        have h2 := hinc i
        omega⟩,
       ⟨(labelAt l i).2 - 1, by
        have h1 := one_le_labelAt_snd l i
        have h2 := hdec i
        omega⟩)
    have hcard : Fintype.card (Fin (r - 1) × Fin (s - 1)) <
        Fintype.card (Fin l.length) := by
      simp [Fintype.card_prod]
      omega
    obtain ⟨i, j, hij, hEq⟩ := Fintype.exists_ne_map_eq_of_card_lt f hcard
    have hlabel : labelAt l i = labelAt l j := by
      have h1 : (labelAt l i).1 - 1 = (labelAt l j).1 - 1 := by
        have := congrArg (fun p => p.1.1) hEq
        exact this
      have h2 : (labelAt l i).2 - 1 = (labelAt l j).2 - 1 := by
        have := congrArg (fun p => p.2.1) hEq
        exact this
      have hi1 := one_le_labelAt_fst l i
      have hj1 := one_le_labelAt_fst l j
      have hi2 := one_le_labelAt_snd l i
      have hj2 := one_le_labelAt_snd l j
      exact Prod.ext (by omega) (by omega)
    rcases lt_or_gt_of_ne hij with h | h
    · exact absurd hlabel (key i j h)
    · exact absurd hlabel.symm (key j i h)

/--
**Erdős–Szekeres theorem for distinct real numbers** — the classical
statement: for positive integers `r`, `s`, every sequence of distinct real
numbers with length at least `(r - 1) * (s - 1) + 1` contains a strictly
increasing subsequence of length `r` or a strictly decreasing subsequence of
length `s`.
-/
theorem erdos_szekeres_real
    (r s : ℕ) (hr : 1 ≤ r) (hs : 1 ≤ s)
    (l : List ℝ) (hnodup : l.Nodup)
    (hlen : (r - 1) * (s - 1) + 1 ≤ l.length) :
    (∃ sub, sub <+ l ∧ sub.length = r ∧ StrictlyIncreasing sub) ∨
    (∃ sub, sub <+ l ∧ sub.length = s ∧ StrictlyDecreasing sub) :=
  erdos_szekeres_list r s hr hs l hnodup hlen

end HCSMath
