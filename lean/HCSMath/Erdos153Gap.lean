/-
  HCSMath.Erdos153Gap — Finite computational checks of the normalized gap sum
  for small explicit Sidon sets (context: Erdős Problem #153).

  Statement fidelity record (per AGENTS.md rule 8):
  - Source: https://erdosproblems.com/153 (checked 2026-12-26)
  - Verbatim conjecture: "Let A be a finite Sidon set and A+A={s_1<...<s_t}.
    Is it true that (1/t) * sum_{1<=i<t} (s_{i+1}-s_i)^2 -> infinity as |A|->infinity?"
  - Status of full conjecture: OPEN (2026-12-26).
  - Scope of this file: finite computational checks of the normalized gap sum
    (1/t) * Σ (s_{i+1} - s_i)^2 for twenty-eight small explicit Sidon sets:
    {1,2,5,10}, {1,2,4,8,13}, {1,2,5,11}, {1,3,7,8}, {1,2,6,9}, {1,3,4,9},
    {1,2,7,10}, {1,4,6,10}, {1,2,8,11}, {1,5,6,8}, {1,2,8,12}, {1,3,6,10},
    {1,2,10,13}, {1,4,8,13}, {2,3,7,9}, {1,6,7,10}, {1,2,12,15}, {2,4,5,9},
    {1,2,13,16}, {2,3,8,11}, {2,5,6,12}, {1,2,14,17}, {1,4,10,14},
    {2,3,10,13}, {1,2,4,17}, {2,4,9,13}, {1,3,8,14} and {2,5,7,14}.
    These are finite computations, not a proof
    of the asymptotic conjecture.
  - Translation choices:
    * A+A is computed via `pairSums` (from HCSMath.Sidon), which enumerates
      all sums a+b with a ≤ b by index. For a Sidon set all these sums are
      distinct (by `isSidonList`), so |pairSums l| = |A+A| and no
      deduplication is needed.
    * The sumset is sorted ascending via `sortNat` (custom insertion sort,
      chosen over `List.mergeSort` because `decide` can reduce structural
      recursion but not `mergeSort`'s well-founded recursion).
    * The normalized gap sum is split into two Nat computations to avoid
      rational arithmetic: `sumSqGaps` (sum of squared consecutive gaps)
      and the cardinality t. The normalized value is sumSqGaps / t.
  - Erdős #153 is NOT solved here.
  - Check standalone: lean lean/HCSMath/Erdos153Gap.lean
-/

import HCSMath.Sidon

namespace HCSMath

/-- Insert a natural number into a sorted list, keeping it sorted. -/
def insertNat (x : Nat) : List Nat → List Nat
  | [] => [x]
  | y :: ys => if x ≤ y then x :: y :: ys else y :: insertNat x ys

/-- Sort a list of Nats ascending (insertion sort, structurally recursive
    so that `decide` can reduce it). -/
def sortNat : List Nat → List Nat
  | [] => []
  | x :: xs => insertNat x (sortNat xs)

/-- Consecutive gaps of a sorted list: [s₁,…,s_t] ↦ [s₂-s₁, …, s_t-s_{t-1}]. -/
def consecutiveGaps : List Nat → List Nat
  | [] => []
  | [_] => []
  | x :: y :: xs => (y - x) :: consecutiveGaps (y :: xs)

/-- Sum of squared consecutive gaps of a sorted list: Σ (s_{i+1} - s_i)². -/
def sumSqGaps (sortedSumset : List Nat) : Nat :=
  ((consecutiveGaps sortedSumset).map (fun g => g * g)).sum

/-- The sorted sumset A+A of a list. For a Sidon set, `pairSums` already
    produces distinct values (by `isSidonList`), so no deduplication is needed. -/
def sortedSumset (l : List Nat) : List Nat :=
  sortNat (pairSums l)

/-! ### Sidon set {1, 2, 5, 10} -/

/-- The sorted sumset of {1,2,5,10} is [2,3,4,6,7,10,11,12,15,20]. -/
theorem sortedSumset_1_2_5_10 : sortedSumset [1,2,5,10] = [2,3,4,6,7,10,11,12,15,20] := by
  decide

/-- Sum of squared gaps for {1,2,5,10}: 1²+1²+2²+1²+3²+1²+1²+3²+5² = 52. -/
theorem sumSqGaps_1_2_5_10 : sumSqGaps (sortedSumset [1,2,5,10]) = 52 := by
  decide

/-- |A+A| = 10 = 4·5/2 for the Sidon set {1,2,5,10}. -/
theorem card_sumset_1_2_5_10 : (sortedSumset [1,2,5,10]).length = 10 := by
  decide

/-! ### Sidon set {1, 2, 4, 8, 13} -/

/-- The sorted sumset of {1,2,4,8,13} is
    [2,3,4,5,6,8,9,10,12,14,15,16,17,21,26]. -/
theorem sortedSumset_1_2_4_8_13 : sortedSumset [1,2,4,8,13] =
    [2,3,4,5,6,8,9,10,12,14,15,16,17,21,26] := by
  decide

/-- Sum of squared gaps for {1,2,4,8,13}: 1²+1²+1²+1²+2²+1²+1²+2²+2²+1²+1²+1²+4²+5² = 62. -/
theorem sumSqGaps_1_2_4_8_13 : sumSqGaps (sortedSumset [1,2,4,8,13]) = 62 := by
  decide

/-- |A+A| = 15 = 5·6/2 for the Sidon set {1,2,4,8,13}. -/
theorem card_sumset_1_2_4_8_13 : (sortedSumset [1,2,4,8,13]).length = 15 := by
  decide

/-! ### Sidon set {1, 2, 5, 11} -/

/-- {1,2,5,11} is a Sidon set (all pair sums distinct). -/
theorem sidon_1_2_5_11 : isSidonList [1,2,5,11] = true := by
  decide

/-- The sorted sumset of {1,2,5,11} is [2,3,4,6,7,10,12,13,16,22]. -/
theorem sortedSumset_1_2_5_11 : sortedSumset [1,2,5,11] = [2,3,4,6,7,10,12,13,16,22] := by
  decide

/-- Sum of squared gaps for {1,2,5,11}: 1²+1²+2²+1²+3²+2²+1²+3²+6² = 66. -/
theorem sumSqGaps_1_2_5_11 : sumSqGaps (sortedSumset [1,2,5,11]) = 66 := by
  decide

/-- |A+A| = 10 = 4·5/2 for the Sidon set {1,2,5,11}. -/
theorem card_sumset_1_2_5_11 : (sortedSumset [1,2,5,11]).length = 10 := by
  decide

/-! ### Sidon set {1, 3, 7, 8} -/

/-- {1,3,7,8} is a Sidon set (all pair sums distinct). -/
theorem sidon_1_3_7_8 : isSidonList [1,3,7,8] = true := by
  decide

/-- The sorted sumset of {1,3,7,8} is [2,4,6,8,9,10,11,14,15,16]. -/
theorem sortedSumset_1_3_7_8 : sortedSumset [1,3,7,8] = [2,4,6,8,9,10,11,14,15,16] := by
  decide

/-- Sum of squared gaps for {1,3,7,8}: 2²+2²+2²+1²+1²+1²+3²+1²+1² = 26. -/
theorem sumSqGaps_1_3_7_8 : sumSqGaps (sortedSumset [1,3,7,8]) = 26 := by
  decide

/-- |A+A| = 10 = 4·5/2 for the Sidon set {1,3,7,8}. -/
theorem card_sumset_1_3_7_8 : (sortedSumset [1,3,7,8]).length = 10 := by
  decide

/-! ### Sidon set {1, 2, 6, 9} -/

/-- {1,2,6,9} is a Sidon set (all pair sums distinct). -/
theorem sidon_1_2_6_9 : isSidonList [1,2,6,9] = true := by
  decide

/-- The sorted sumset of {1,2,6,9} is [2,3,4,7,8,10,11,12,15,18]. -/
theorem sortedSumset_1_2_6_9 : sortedSumset [1,2,6,9] = [2,3,4,7,8,10,11,12,15,18] := by
  decide

/-- Sum of squared gaps for {1,2,6,9}: 1²+1²+3²+1²+2²+1²+1²+3²+3² = 36. -/
theorem sumSqGaps_1_2_6_9 : sumSqGaps (sortedSumset [1,2,6,9]) = 36 := by
  decide

/-- |A+A| = 10 = 4·5/2 for the Sidon set {1,2,6,9}. -/
theorem card_sumset_1_2_6_9 : (sortedSumset [1,2,6,9]).length = 10 := by
  decide

/-! ### Sidon set {1, 3, 4, 9} -/

/-- {1,3,4,9} is a Sidon set (all pair sums distinct). -/
theorem sidon_1_3_4_9 : isSidonList [1,3,4,9] = true := by
  decide

/-- The sorted sumset of {1,3,4,9} is [2,4,5,6,7,8,10,12,13,18]. -/
theorem sortedSumset_1_3_4_9 : sortedSumset [1,3,4,9] = [2,4,5,6,7,8,10,12,13,18] := by
  decide

/-- Sum of squared gaps for {1,3,4,9}: 2²+1²+1²+1²+1²+2²+2²+1²+5² = 42. -/
theorem sumSqGaps_1_3_4_9 : sumSqGaps (sortedSumset [1,3,4,9]) = 42 := by
  decide

/-- |A+A| = 10 = 4·5/2 for the Sidon set {1,3,4,9}. -/
theorem card_sumset_1_3_4_9 : (sortedSumset [1,3,4,9]).length = 10 := by
  decide

/-! ### Sidon set {1, 2, 7, 10} -/

/-- {1,2,7,10} is a Sidon set (all pair sums distinct). -/
theorem sidon_1_2_7_10 : isSidonList [1,2,7,10] = true := by
  decide

/-- The sorted sumset of {1,2,7,10} is [2,3,4,8,9,11,12,14,17,20]. -/
theorem sortedSumset_1_2_7_10 : sortedSumset [1,2,7,10] = [2,3,4,8,9,11,12,14,17,20] := by
  decide

/-- Sum of squared gaps for {1,2,7,10}: 1²+1²+4²+1²+2²+1²+2²+3²+3² = 46. -/
theorem sumSqGaps_1_2_7_10 : sumSqGaps (sortedSumset [1,2,7,10]) = 46 := by
  decide

/-- |A+A| = 10 = 4·5/2 for the Sidon set {1,2,7,10}. -/
theorem card_sumset_1_2_7_10 : (sortedSumset [1,2,7,10]).length = 10 := by
  decide

/-! ### Sidon set {1, 4, 6, 10} -/

/-- {1,4,6,10} is a Sidon set (all pair sums distinct). -/
theorem sidon_1_4_6_10 : isSidonList [1,4,6,10] = true := by
  decide

/-- The sorted sumset of {1,4,6,10} is [2,5,7,8,10,11,12,14,16,20]. -/
theorem sortedSumset_1_4_6_10 : sortedSumset [1,4,6,10] = [2,5,7,8,10,11,12,14,16,20] := by
  decide

/-- Sum of squared gaps for {1,4,6,10}: 3²+2²+1²+2²+1²+1²+2²+2²+4² = 44. -/
theorem sumSqGaps_1_4_6_10 : sumSqGaps (sortedSumset [1,4,6,10]) = 44 := by
  decide

/-- |A+A| = 10 = 4·5/2 for the Sidon set {1,4,6,10}. -/
theorem card_sumset_1_4_6_10 : (sortedSumset [1,4,6,10]).length = 10 := by
  decide

/-! ### Sidon set {1, 2, 8, 11} -/

/-- {1,2,8,11} is a Sidon set (all pair sums distinct). -/
theorem sidon_1_2_8_11 : isSidonList [1,2,8,11] = true := by
  decide

/-- The sorted sumset of {1,2,8,11} is [2,3,4,9,10,12,13,16,19,22]. -/
theorem sortedSumset_1_2_8_11 : sortedSumset [1,2,8,11] = [2,3,4,9,10,12,13,16,19,22] := by
  decide

/-- Sum of squared gaps for {1,2,8,11}: 1²+1²+5²+1²+2²+1²+3²+3²+3² = 60. -/
theorem sumSqGaps_1_2_8_11 : sumSqGaps (sortedSumset [1,2,8,11]) = 60 := by
  decide

/-- |A+A| = 10 = 4·5/2 for the Sidon set {1,2,8,11}. -/
theorem card_sumset_1_2_8_11 : (sortedSumset [1,2,8,11]).length = 10 := by
  decide

/-! ### Sidon set {1, 5, 6, 8} -/

/-- {1,5,6,8} is a Sidon set (all pair sums distinct). -/
theorem sidon_1_5_6_8 : isSidonList [1,5,6,8] = true := by
  decide

/-- The sorted sumset of {1,5,6,8} is [2,6,7,9,10,11,12,13,14,16]. -/
theorem sortedSumset_1_5_6_8 : sortedSumset [1,5,6,8] = [2,6,7,9,10,11,12,13,14,16] := by
  decide

/-- Sum of squared gaps for {1,5,6,8}: 4²+1²+2²+1²+1²+1²+1²+1²+2² = 30. -/
theorem sumSqGaps_1_5_6_8 : sumSqGaps (sortedSumset [1,5,6,8]) = 30 := by
  decide

/-- |A+A| = 10 = 4·5/2 for the Sidon set {1,5,6,8}. -/
theorem card_sumset_1_5_6_8 : (sortedSumset [1,5,6,8]).length = 10 := by
  decide

/-! ### Sidon set {1, 2, 8, 12} -/

/-- {1,2,8,12} is a Sidon set (all pair sums distinct). -/
theorem sidon_1_2_8_12 : isSidonList [1,2,8,12] = true := by
  decide

/-- The sorted sumset of {1,2,8,12} is [2,3,4,9,10,13,14,16,20,24]. -/
theorem sortedSumset_1_2_8_12 : sortedSumset [1,2,8,12] = [2,3,4,9,10,13,14,16,20,24] := by
  decide

/-- Sum of squared gaps for {1,2,8,12}: 1²+1²+5²+1²+3²+1²+2²+4²+4² = 74. -/
theorem sumSqGaps_1_2_8_12 : sumSqGaps (sortedSumset [1,2,8,12]) = 74 := by
  decide

/-- |A+A| = 10 = 4·5/2 for the Sidon set {1,2,8,12}. -/
theorem card_sumset_1_2_8_12 : (sortedSumset [1,2,8,12]).length = 10 := by
  decide

/-! ### Sidon set {1, 3, 6, 10} -/

/-- {1,3,6,10} is a Sidon set (all pair sums distinct). -/
theorem sidon_1_3_6_10 : isSidonList [1,3,6,10] = true := by
  decide

/-- The sorted sumset of {1,3,6,10} is [2,4,6,7,9,11,12,13,16,20]. -/
theorem sortedSumset_1_3_6_10 : sortedSumset [1,3,6,10] = [2,4,6,7,9,11,12,13,16,20] := by
  decide

/-- Sum of squared gaps for {1,3,6,10}: 2²+2²+1²+2²+2²+1²+1²+3²+4² = 44. -/
theorem sumSqGaps_1_3_6_10 : sumSqGaps (sortedSumset [1,3,6,10]) = 44 := by
  decide

/-- |A+A| = 10 = 4·5/2 for the Sidon set {1,3,6,10}. -/
theorem card_sumset_1_3_6_10 : (sortedSumset [1,3,6,10]).length = 10 := by
  decide

/-! ### Sidon set {1, 2, 10, 13} -/

/-- {1,2,10,13} is a Sidon set (all pair sums distinct). -/
theorem sidon_1_2_10_13 : isSidonList [1,2,10,13] = true := by
  decide

/-- The sorted sumset of {1,2,10,13} is [2,3,4,11,12,14,15,20,23,26]. -/
theorem sortedSumset_1_2_10_13 : sortedSumset [1,2,10,13] =
    [2,3,4,11,12,14,15,20,23,26] := by
  decide

/-- Sum of squared gaps for {1,2,10,13}: 1²+1²+7²+1²+2²+1²+5²+3²+3² = 100. -/
theorem sumSqGaps_1_2_10_13 : sumSqGaps (sortedSumset [1,2,10,13]) = 100 := by
  decide

/-- |A+A| = 10 = 4·5/2 for the Sidon set {1,2,10,13}. -/
theorem card_sumset_1_2_10_13 : (sortedSumset [1,2,10,13]).length = 10 := by
  decide

/-! ### Sidon set {1, 4, 8, 13} -/

/-- {1,4,8,13} is a Sidon set (all pair sums distinct). -/
theorem sidon_1_4_8_13 : isSidonList [1,4,8,13] = true := by
  decide

/-- The sorted sumset of {1,4,8,13} is [2,5,8,9,12,14,16,17,21,26]. -/
theorem sortedSumset_1_4_8_13 : sortedSumset [1,4,8,13] =
    [2,5,8,9,12,14,16,17,21,26] := by
  decide

/-- Sum of squared gaps for {1,4,8,13}: 3²+3²+1²+3²+2²+2²+1²+4²+5² = 78. -/
theorem sumSqGaps_1_4_8_13 : sumSqGaps (sortedSumset [1,4,8,13]) = 78 := by
  decide

/-- |A+A| = 10 = 4·5/2 for the Sidon set {1,4,8,13}. -/
theorem card_sumset_1_4_8_13 : (sortedSumset [1,4,8,13]).length = 10 := by
  decide

/-! ### Sidon set {2, 3, 7, 9} -/

/-- {2,3,7,9} is a Sidon set (all pair sums distinct). -/
theorem sidon_2_3_7_9 : isSidonList [2,3,7,9] = true := by
  decide

/-- The sorted sumset of {2,3,7,9} is [4,5,6,9,10,11,12,14,16,18]. -/
theorem sortedSumset_2_3_7_9 : sortedSumset [2,3,7,9] =
    [4,5,6,9,10,11,12,14,16,18] := by
  decide

/-- Sum of squared gaps for {2,3,7,9}: 1²+1²+3²+1²+1²+1²+2²+2²+2² = 26. -/
theorem sumSqGaps_2_3_7_9 : sumSqGaps (sortedSumset [2,3,7,9]) = 26 := by
  decide

/-- |A+A| = 10 = 4·5/2 for the Sidon set {2,3,7,9}. -/
theorem card_sumset_2_3_7_9 : (sortedSumset [2,3,7,9]).length = 10 := by
  decide

/-! ### Sidon set {1, 6, 7, 10} -/

/-- {1,6,7,10} is a Sidon set (all pair sums distinct). -/
theorem sidon_1_6_7_10 : isSidonList [1,6,7,10] = true := by
  decide

/-- The sorted sumset of {1,6,7,10} is [2,7,8,11,12,13,14,16,17,20]. -/
theorem sortedSumset_1_6_7_10 : sortedSumset [1,6,7,10] =
    [2,7,8,11,12,13,14,16,17,20] := by
  decide

/-- Sum of squared gaps for {1,6,7,10}: 5²+1²+3²+1²+1²+1²+2²+1²+3² = 52. -/
theorem sumSqGaps_1_6_7_10 : sumSqGaps (sortedSumset [1,6,7,10]) = 52 := by
  decide

/-- |A+A| = 10 = 4·5/2 for the Sidon set {1,6,7,10}. -/
theorem card_sumset_1_6_7_10 : (sortedSumset [1,6,7,10]).length = 10 := by
  decide

/-! ### Sidon set {1, 2, 12, 15} -/

/-- {1,2,12,15} is a Sidon set (all pair sums distinct). -/
theorem sidon_1_2_12_15 : isSidonList [1,2,12,15] = true := by
  decide

/-- The sorted sumset of {1,2,12,15} is [2,3,4,13,14,16,17,24,27,30]. -/
theorem sortedSumset_1_2_12_15 : sortedSumset [1,2,12,15] =
    [2,3,4,13,14,16,17,24,27,30] := by
  decide

/-- Sum of squared gaps for {1,2,12,15}: 1²+1²+9²+1²+2²+1²+7²+3²+3² = 156. -/
theorem sumSqGaps_1_2_12_15 : sumSqGaps (sortedSumset [1,2,12,15]) = 156 := by
  decide

/-- |A+A| = 10 = 4·5/2 for the Sidon set {1,2,12,15}. -/
theorem card_sumset_1_2_12_15 : (sortedSumset [1,2,12,15]).length = 10 := by
  decide

/-! ### Sidon set {2, 4, 5, 9} -/

/-- {2,4,5,9} is a Sidon set (all pair sums distinct). -/
theorem sidon_2_4_5_9 : isSidonList [2,4,5,9] = true := by
  decide

/-- The sorted sumset of {2,4,5,9} is [4,6,7,8,9,10,11,13,14,18]. -/
theorem sortedSumset_2_4_5_9 : sortedSumset [2,4,5,9] =
    [4,6,7,8,9,10,11,13,14,18] := by
  decide

/-- Sum of squared gaps for {2,4,5,9}: 2²+1²+1²+1²+1²+1²+2²+1²+4² = 30. -/
theorem sumSqGaps_2_4_5_9 : sumSqGaps (sortedSumset [2,4,5,9]) = 30 := by
  decide

/-- |A+A| = 10 = 4·5/2 for the Sidon set {2,4,5,9}. -/
theorem card_sumset_2_4_5_9 : (sortedSumset [2,4,5,9]).length = 10 := by
  decide

/-! ### Sidon set {1, 2, 13, 16} -/

/-- {1,2,13,16} is a Sidon set (all pair sums distinct). -/
theorem sidon_1_2_13_16 : isSidonList [1,2,13,16] = true := by
  decide

/-- The sorted sumset of {1,2,13,16} is [2,3,4,14,15,17,18,26,29,32]. -/
theorem sortedSumset_1_2_13_16 : sortedSumset [1,2,13,16] =
    [2,3,4,14,15,17,18,26,29,32] := by
  decide

/-- Sum of squared gaps for {1,2,13,16}: 1²+1²+10²+1²+2²+1²+8²+3²+3² = 190. -/
theorem sumSqGaps_1_2_13_16 : sumSqGaps (sortedSumset [1,2,13,16]) = 190 := by
  decide

/-- |A+A| = 10 = 4·5/2 for the Sidon set {1,2,13,16}. -/
theorem card_sumset_1_2_13_16 : (sortedSumset [1,2,13,16]).length = 10 := by
  decide

/-! ### Sidon set {2, 3, 8, 11} -/

/-- {2,3,8,11} is a Sidon set (all pair sums distinct). -/
theorem sidon_2_3_8_11 : isSidonList [2,3,8,11] = true := by
  decide

/-- The sorted sumset of {2,3,8,11} is [4,5,6,10,11,13,14,16,19,22]. -/
theorem sortedSumset_2_3_8_11 : sortedSumset [2,3,8,11] =
    [4,5,6,10,11,13,14,16,19,22] := by
  decide

/-- Sum of squared gaps for {2,3,8,11}: 1²+1²+4²+1²+2²+1²+2²+3²+3² = 46. -/
theorem sumSqGaps_2_3_8_11 : sumSqGaps (sortedSumset [2,3,8,11]) = 46 := by
  decide

/-- |A+A| = 10 = 4·5/2 for the Sidon set {2,3,8,11}. -/
theorem card_sumset_2_3_8_11 : (sortedSumset [2,3,8,11]).length = 10 := by
  decide

/-! ### Sidon set {2, 5, 6, 12} -/

/-- {2,5,6,12} is a Sidon set (all pair sums distinct). -/
theorem sidon_2_5_6_12 : isSidonList [2,5,6,12] = true := by
  decide

/-- The sorted sumset of {2,5,6,12} is [4,7,8,10,11,12,14,17,18,24]. -/
theorem sortedSumset_2_5_6_12 : sortedSumset [2,5,6,12] =
    [4,7,8,10,11,12,14,17,18,24] := by
  decide

/-- Sum of squared gaps for {2,5,6,12}: 3²+1²+2²+1²+1²+2²+3²+1²+6² = 66. -/
theorem sumSqGaps_2_5_6_12 : sumSqGaps (sortedSumset [2,5,6,12]) = 66 := by
  decide

/-- |A+A| = 10 = 4·5/2 for the Sidon set {2,5,6,12}. -/
theorem card_sumset_2_5_6_12 : (sortedSumset [2,5,6,12]).length = 10 := by
  decide

/-! ### Sidon set {1, 2, 14, 17} -/

/-- {1,2,14,17} is a Sidon set (all pair sums distinct). -/
theorem sidon_1_2_14_17 : isSidonList [1,2,14,17] = true := by
  decide

/-- The sorted sumset of {1,2,14,17} is [2,3,4,15,16,18,19,28,31,34]. -/
theorem sortedSumset_1_2_14_17 : sortedSumset [1,2,14,17] =
    [2,3,4,15,16,18,19,28,31,34] := by
  decide

/-- Sum of squared gaps for {1,2,14,17}: 1²+1²+11²+1²+2²+1²+9²+3²+3² = 228. -/
theorem sumSqGaps_1_2_14_17 : sumSqGaps (sortedSumset [1,2,14,17]) = 228 := by
  decide

/-- |A+A| = 10 = 4·5/2 for the Sidon set {1,2,14,17}. -/
theorem card_sumset_1_2_14_17 : (sortedSumset [1,2,14,17]).length = 10 := by
  decide

/-! ### Sidon set {1, 4, 10, 14} -/

/-- {1,4,10,14} is a Sidon set (all pair sums distinct). -/
theorem sidon_1_4_10_14 : isSidonList [1,4,10,14] = true := by
  decide

/-- The sorted sumset of {1,4,10,14} is [2,5,8,11,14,15,18,20,24,28]. -/
theorem sortedSumset_1_4_10_14 : sortedSumset [1,4,10,14] =
    [2,5,8,11,14,15,18,20,24,28] := by
  decide

/-- Sum of squared gaps for {1,4,10,14}: 3²+3²+3²+3²+1²+3²+2²+4²+4² = 82. -/
theorem sumSqGaps_1_4_10_14 : sumSqGaps (sortedSumset [1,4,10,14]) = 82 := by
  decide

/-- |A+A| = 10 = 4·5/2 for the Sidon set {1,4,10,14}. -/
theorem card_sumset_1_4_10_14 : (sortedSumset [1,4,10,14]).length = 10 := by
  decide

/-! ### Sidon set {2, 3, 10, 13} -/

/-- {2,3,10,13} is a Sidon set (all pair sums distinct). -/
theorem sidon_2_3_10_13 : isSidonList [2,3,10,13] = true := by
  decide

/-- The sorted sumset of {2,3,10,13} is [4,5,6,12,13,15,16,20,23,26]. -/
theorem sortedSumset_2_3_10_13 : sortedSumset [2,3,10,13] =
    [4,5,6,12,13,15,16,20,23,26] := by
  decide

/-- Sum of squared gaps for {2,3,10,13}: 1²+1²+6²+1²+2²+1²+4²+3²+3² = 78. -/
theorem sumSqGaps_2_3_10_13 : sumSqGaps (sortedSumset [2,3,10,13]) = 78 := by
  decide

/-- |A+A| = 10 = 4·5/2 for the Sidon set {2,3,10,13}. -/
theorem card_sumset_2_3_10_13 : (sortedSumset [2,3,10,13]).length = 10 := by
  decide

/-! ### Sidon set {1, 2, 4, 17} -/

/-- {1,2,4,17} is a Sidon set (all pair sums distinct). -/
theorem sidon_1_2_4_17 : isSidonList [1,2,4,17] = true := by
  decide

/-- The sorted sumset of {1,2,4,17} is [2,3,4,5,6,8,18,19,21,34]. -/
theorem sortedSumset_1_2_4_17 : sortedSumset [1,2,4,17] =
    [2,3,4,5,6,8,18,19,21,34] := by
  decide

/-- Sum of squared gaps for {1,2,4,17}: 1²+1²+1²+1²+2²+10²+1²+2²+13² = 282. -/
theorem sumSqGaps_1_2_4_17 : sumSqGaps (sortedSumset [1,2,4,17]) = 282 := by
  decide

/-- |A+A| = 10 = 4·5/2 for the Sidon set {1,2,4,17}. -/
theorem card_sumset_1_2_4_17 : (sortedSumset [1,2,4,17]).length = 10 := by
  decide

/-! ### Sidon set {2, 4, 9, 13} -/

/-- {2,4,9,13} is a Sidon set (all pair sums distinct). -/
theorem sidon_2_4_9_13 : isSidonList [2,4,9,13] = true := by
  decide

/-- The sorted sumset of {2,4,9,13} is [4,6,8,11,13,15,17,18,22,26]. -/
theorem sortedSumset_2_4_9_13 : sortedSumset [2,4,9,13] =
    [4,6,8,11,13,15,17,18,22,26] := by
  decide

/-- Sum of squared gaps for {2,4,9,13}: 2²+2²+3²+2²+2²+2²+1²+4²+4² = 62. -/
theorem sumSqGaps_2_4_9_13 : sumSqGaps (sortedSumset [2,4,9,13]) = 62 := by
  decide

/-- |A+A| = 10 = 4·5/2 for the Sidon set {2,4,9,13}. -/
theorem card_sumset_2_4_9_13 : (sortedSumset [2,4,9,13]).length = 10 := by
  decide

/-! ### Sidon set {1, 3, 8, 14} -/

/-- {1,3,8,14} is a Sidon set (all pair sums distinct). -/
theorem sidon_1_3_8_14 : isSidonList [1,3,8,14] = true := by
  decide

/-- The sorted sumset of {1,3,8,14} is [2,4,6,9,11,15,16,17,22,28]. -/
theorem sortedSumset_1_3_8_14 : sortedSumset [1,3,8,14] =
    [2,4,6,9,11,15,16,17,22,28] := by
  decide

/-- Sum of squared gaps for {1,3,8,14}: 2²+2²+3²+2²+4²+1²+1²+5²+6² = 100. -/
theorem sumSqGaps_1_3_8_14 : sumSqGaps (sortedSumset [1,3,8,14]) = 100 := by
  decide

/-- |A+A| = 10 = 4·5/2 for the Sidon set {1,3,8,14}. -/
theorem card_sumset_1_3_8_14 : (sortedSumset [1,3,8,14]).length = 10 := by
  decide

/-! ### Sidon set {2, 5, 7, 14} -/

/-- {2,5,7,14} is a Sidon set (all pair sums distinct). -/
theorem sidon_2_5_7_14 : isSidonList [2,5,7,14] = true := by
  decide

/-- The sorted sumset of {2,5,7,14} is [4,7,9,10,12,14,16,19,21,28]. -/
theorem sortedSumset_2_5_7_14 : sortedSumset [2,5,7,14] =
    [4,7,9,10,12,14,16,19,21,28] := by
  decide

/-- Sum of squared gaps for {2,5,7,14}: 3²+2²+1²+2²+2²+2²+3²+2²+7² = 88. -/
theorem sumSqGaps_2_5_7_14 : sumSqGaps (sortedSumset [2,5,7,14]) = 88 := by
  decide

/-- |A+A| = 10 = 4·5/2 for the Sidon set {2,5,7,14}. -/
theorem card_sumset_2_5_7_14 : (sortedSumset [2,5,7,14]).length = 10 := by
  decide

end HCSMath
