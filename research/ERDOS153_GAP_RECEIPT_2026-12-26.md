# Research receipt — Erdős #153 finite gap-sum checks (2026-12-26)

**Date:** 2026-12-26 (UTC)
**Workstream:** theorems (branch `theorem/v23-15`, worktree `E:/HCSMath-theorem15`; v23-14 in `E:/HCSMath-theorem14`, v23-13 in `E:/HCSMath-theorem13`, v23-12 in `E:/HCSMath-theorem12`, v23-11 in `E:/HCSMath-theorem11`, v23-10 in `E:/HCSMath-theorem10`, v23-9 in `E:/HCSMath-theorem9`, v23-8 in `E:/HCSMath-theorem8`, v23-7 in `E:/HCSMath-theorem7`, v23-6 in `E:/HCSMath-theorem6`, v23-5 in `E:/HCSMath-theorem5`, v23-4 in `E:/HCSMath-theorem4`, v23-3 in `E:/HCSMath-theorem3`)
**Status:** finite computational checks **formally verified** (kernel-checked, zero axioms); Erdős #153 full conjecture remains **OPEN**.

## 1. Slice selected

Per `research/ERDOS153_SUBLEMMA_RECEIPT_2026-12-26.md` §5, the next sub-lemma
is finite computational checks of the normalized gap sum
(1/t) · Σ (s_{i+1} − s_i)² for small explicit Sidon sets.

Twenty-eight concrete Sidon sets were checked (two in v23-2, two added in v23-3,
two added in v23-4, two added in v23-5, two added in v23-6, two added in v23-7,
two added in v23-8, two added in v23-9, two added in v23-10, two added in v23-11,
two added in v23-12, two added in v23-13, two added in v23-14, and two added in
v23-15) — twenty-eight in total:
- **A = {1, 2, 5, 10}** — |A+A| = 10, sorted A+A = [2,3,4,6,7,10,11,12,15,20],
  sum of squared gaps = 52, normalized value = 52/10 = 26/5 = 5.2
- **A = {1, 2, 4, 8, 13}** — |A+A| = 15, sorted A+A =
  [2,3,4,5,6,8,9,10,12,14,15,16,17,21,26],
  sum of squared gaps = 62, normalized value = 62/15 ≈ 4.133
- **A = {1, 2, 5, 11}** — |A+A| = 10, sorted A+A = [2,3,4,6,7,10,12,13,16,22],
  sum of squared gaps = 66, normalized value = 66/10 = 33/5 = 6.6
- **A = {1, 3, 7, 8}** — |A+A| = 10, sorted A+A = [2,4,6,8,9,10,11,14,15,16],
  sum of squared gaps = 26, normalized value = 26/10 = 13/5 = 2.6
- **A = {1, 2, 6, 9}** (new in v23-4) — |A+A| = 10, sorted A+A =
  [2,3,4,7,8,10,11,12,15,18],
  sum of squared gaps = 36, normalized value = 36/10 = 18/5 = 3.6
- **A = {1, 3, 4, 9}** (new in v23-4) — |A+A| = 10, sorted A+A =
  [2,4,5,6,7,8,10,12,13,18],
  sum of squared gaps = 42, normalized value = 42/10 = 21/5 = 4.2
- **A = {1, 2, 7, 10}** (new in v23-5) — |A+A| = 10, sorted A+A = [2,3,4,8,9,11,12,14,17,20],
  sum of squared gaps = 46, normalized value = 46/10 = 23/5 = 4.6
- **A = {1, 4, 6, 10}** (new in v23-5) — |A+A| = 10, sorted A+A = [2,5,7,8,10,11,12,14,16,20],
  sum of squared gaps = 44, normalized value = 44/10 = 22/5 = 4.4
- **A = {1, 2, 8, 11}** (new in v23-6) — |A+A| = 10, sorted A+A =
  [2,3,4,9,10,12,13,16,19,22],
  sum of squared gaps = 60, normalized value = 60/10 = 6.0
- **A = {1, 5, 6, 8}** (new in v23-6) — |A+A| = 10, sorted A+A =
  [2,6,7,9,10,11,12,13,14,16],
  sum of squared gaps = 30, normalized value = 30/10 = 3.0
- **A = {1, 2, 8, 12}** (new in v23-7) — |A+A| = 10, sorted A+A =
  [2,3,4,9,10,13,14,16,20,24],
  sum of squared gaps = 74, normalized value = 74/10 = 37/5 = 7.4
- **A = {1, 3, 6, 10}** (new in v23-7) — |A+A| = 10, sorted A+A =
  [2,4,6,7,9,11,12,13,16,20],
  sum of squared gaps = 44, normalized value = 44/10 = 22/5 = 4.4
- **A = {1, 2, 10, 13}** (new in v23-8) — |A+A| = 10, sorted A+A = [2,3,4,11,12,14,15,20,23,26],
  sum of squared gaps = 100, normalized value = 100/10 = 10.0
- **A = {1, 4, 8, 13}** (new in v23-8) — |A+A| = 10, sorted A+A = [2,5,8,9,12,14,16,17,21,26],
  sum of squared gaps = 78, normalized value = 78/10 = 39/5 = 7.8
- **A = {2, 3, 7, 9}** (new in v23-9) — |A+A| = 10, sorted A+A =
  [4,5,6,9,10,11,12,14,16,18],
  sum of squared gaps = 26, normalized value = 26/10 = 13/5 = 2.6
- **A = {1, 6, 7, 10}** (new in v23-9) — |A+A| = 10, sorted A+A =
  [2,7,8,11,12,13,14,16,17,20],
  sum of squared gaps = 52, normalized value = 52/10 = 26/5 = 5.2
- **A = {1, 2, 12, 15}** (new in v23-10) — |A+A| = 10, sorted A+A =
  [2,3,4,13,14,16,17,24,27,30],
  sum of squared gaps = 156, normalized value = 156/10 = 78/5 = 15.6
- **A = {2, 4, 5, 9}** (new in v23-10) — |A+A| = 10, sorted A+A =
  [4,6,7,8,9,10,11,13,14,18],
  sum of squared gaps = 30, normalized value = 30/10 = 3.0
- **A = {1, 2, 13, 16}** (new in v23-11) — |A+A| = 10, sorted A+A =
  [2,3,4,14,15,17,18,26,29,32],
  sum of squared gaps = 190, normalized value = 190/10 = 19.0
- **A = {2, 3, 8, 11}** (new in v23-11) — |A+A| = 10, sorted A+A =
  [4,5,6,10,11,13,14,16,19,22],
  sum of squared gaps = 46, normalized value = 46/10 = 23/5 = 4.6
- **A = {2, 5, 6, 12}** (new in v23-12) — |A+A| = 10, sorted A+A =
  [4,7,8,10,11,12,14,17,18,24],
  sum of squared gaps = 66, normalized value = 66/10 = 33/5 = 6.6
- **A = {1, 2, 14, 17}** (new in v23-12) — |A+A| = 10, sorted A+A =
  [2,3,4,15,16,18,19,28,31,34],
  sum of squared gaps = 228, normalized value = 228/10 = 114/5 = 22.8
- **A = {1, 4, 10, 14}** (new in v23-13) — |A+A| = 10, sorted A+A =
  [2,5,8,11,14,15,18,20,24,28],
  sum of squared gaps = 82, normalized value = 82/10 = 41/5 = 8.2
- **A = {2, 3, 10, 13}** (new in v23-13) — |A+A| = 10, sorted A+A =
  [4,5,6,12,13,15,16,20,23,26],
  sum of squared gaps = 78, normalized value = 78/10 = 39/5 = 7.8
- **A = {1, 2, 4, 17}** (new in v23-14) — |A+A| = 10, sorted A+A =
  [2,3,4,5,6,8,18,19,21,34],
  sum of squared gaps = 282, normalized value = 282/10 = 141/5 = 28.2
- **A = {2, 4, 9, 13}** (new in v23-14) — |A+A| = 10, sorted A+A =
  [4,6,8,11,13,15,17,18,22,26],
  sum of squared gaps = 62, normalized value = 62/10 = 31/5 = 6.2
- **A = {1, 3, 8, 14}** (new in v23-15) — |A+A| = 10, sorted A+A =
  [2,4,6,9,11,15,16,17,22,28],
  sum of squared gaps = 100, normalized value = 100/10 = 10.0
- **A = {2, 5, 7, 14}** (new in v23-15) — |A+A| = 10, sorted A+A =
  [4,7,9,10,12,14,16,19,21,28],
  sum of squared gaps = 88, normalized value = 88/10 = 44/5 = 8.8

Note: the originally proposed candidate {1,5,9,14} was rejected after Python
verification showed it is **not** a Sidon set (1+9 = 5+5 = 10, a sum
collision). It was replaced by {1,2,4,17} per the task fallback instructions.
{2,4,9,13} was verified Sidon as proposed.
Note (v23-15): the originally proposed candidate {1,3,8,15} was rejected after
Python verification showed it is **not** a Sidon set (1+15 = 8+8 = 16, a sum
collision). It was replaced by {1,3,8,14} per the task fallback instructions.
{2,5,7,14} was verified Sidon as proposed.

## 2. Statement fidelity

- **Source:** https://erdosproblems.com/153 (checked 2026-12-26, verbatim in
  `research/ERDOS153_TARGET_RECEIPT_2026-12-26.md` §2).
- **Translation choices:**
  - A+A via `pairSums` (from `HCSMath.Sidon`); for a Sidon set all sums are
    distinct, so no deduplication is needed.
  - Sorting via custom `sortNat` (insertion sort) instead of `List.mergeSort`,
    because `decide` can reduce structural recursion but not `mergeSort`'s
    well-founded recursion. This keeps the axiom audit clean (zero axioms).
  - The normalized gap sum is split into two `Nat` computations (`sumSqGaps`
    and cardinality) to avoid rational arithmetic.
- The full conjecture (normalized gap sum → ∞ as |A| → ∞) is **not** addressed.

## 3. Formalization

File: `lean/HCSMath/Erdos153Gap.lean` (imported in `lean/HCSMath.lean`).

Definitions:
- `insertNat` / `sortNat` — insertion sort on `List Nat` (structural recursion)
- `consecutiveGaps` — consecutive differences of a sorted list
- `sumSqGaps` — sum of squared consecutive gaps
- `sortedSumset` — sorted `pairSums` of a list

Theorems (all proved by `decide`, kernel-checked):
- `sortedSumset_1_2_5_10`, `sumSqGaps_1_2_5_10`, `card_sumset_1_2_5_10`
- `sortedSumset_1_2_4_8_13`, `sumSqGaps_1_2_4_8_13`, `card_sumset_1_2_4_8_13`
- `sidon_1_2_5_11`, `sortedSumset_1_2_5_11`, `sumSqGaps_1_2_5_11`, `card_sumset_1_2_5_11`
- `sidon_1_3_7_8`, `sortedSumset_1_3_7_8`, `sumSqGaps_1_3_7_8`, `card_sumset_1_3_7_8`
- `sidon_1_2_6_9`, `sortedSumset_1_2_6_9`, `sumSqGaps_1_2_6_9`, `card_sumset_1_2_6_9` (new in v23-4)
- `sidon_1_3_4_9`, `sortedSumset_1_3_4_9`, `sumSqGaps_1_3_4_9`, `card_sumset_1_3_4_9` (new in v23-4)
- `sidon_1_2_7_10`, `sortedSumset_1_2_7_10`, `sumSqGaps_1_2_7_10`, `card_sumset_1_2_7_10` (new in v23-5)
- `sidon_1_4_6_10`, `sortedSumset_1_4_6_10`, `sumSqGaps_1_4_6_10`, `card_sumset_1_4_6_10` (new in v23-5)
- `sidon_1_2_8_11`, `sortedSumset_1_2_8_11`, `sumSqGaps_1_2_8_11`, `card_sumset_1_2_8_11` (new in v23-6)
- `sidon_1_5_6_8`, `sortedSumset_1_5_6_8`, `sumSqGaps_1_5_6_8`, `card_sumset_1_5_6_8` (new in v23-6)
- `sidon_1_2_8_12`, `sortedSumset_1_2_8_12`, `sumSqGaps_1_2_8_12`, `card_sumset_1_2_8_12` (new in v23-7)
- `sidon_1_3_6_10`, `sortedSumset_1_3_6_10`, `sumSqGaps_1_3_6_10`, `card_sumset_1_3_6_10` (new in v23-7)
- `sidon_1_2_10_13`, `sortedSumset_1_2_10_13`, `sumSqGaps_1_2_10_13`, `card_sumset_1_2_10_13` (new in v23-8)
- `sidon_1_4_8_13`, `sortedSumset_1_4_8_13`, `sumSqGaps_1_4_8_13`, `card_sumset_1_4_8_13` (new in v23-8)
- `sidon_2_3_7_9`, `sortedSumset_2_3_7_9`, `sumSqGaps_2_3_7_9`, `card_sumset_2_3_7_9` (new in v23-9)
- `sidon_1_6_7_10`, `sortedSumset_1_6_7_10`, `sumSqGaps_1_6_7_10`, `card_sumset_1_6_7_10` (new in v23-9)
- `sidon_1_2_12_15`, `sortedSumset_1_2_12_15`, `sumSqGaps_1_2_12_15`, `card_sumset_1_2_12_15` (new in v23-10)
- `sidon_2_4_5_9`, `sortedSumset_2_4_5_9`, `sumSqGaps_2_4_5_9`, `card_sumset_2_4_5_9` (new in v23-10)
- `sidon_1_2_13_16`, `sortedSumset_1_2_13_16`, `sumSqGaps_1_2_13_16`, `card_sumset_1_2_13_16` (new in v23-11)
- `sidon_2_3_8_11`, `sortedSumset_2_3_8_11`, `sumSqGaps_2_3_8_11`, `card_sumset_2_3_8_11` (new in v23-11)
- `sidon_2_5_6_12`, `sortedSumset_2_5_6_12`, `sumSqGaps_2_5_6_12`, `card_sumset_2_5_6_12` (new in v23-12)
- `sidon_1_2_14_17`, `sortedSumset_1_2_14_17`, `sumSqGaps_1_2_14_17`, `card_sumset_1_2_14_17` (new in v23-12)
- `sidon_1_4_10_14`, `sortedSumset_1_4_10_14`, `sumSqGaps_1_4_10_14`, `card_sumset_1_4_10_14` (new in v23-13)
- `sidon_2_3_10_13`, `sortedSumset_2_3_10_13`, `sumSqGaps_2_3_10_13`, `card_sumset_2_3_10_13` (new in v23-13)
- `sidon_1_2_4_17`, `sortedSumset_1_2_4_17`, `sumSqGaps_1_2_4_17`, `card_sumset_1_2_4_17` (new in v23-14)
- `sidon_2_4_9_13`, `sortedSumset_2_4_9_13`, `sumSqGaps_2_4_9_13`, `card_sumset_2_4_9_13` (new in v23-14)
- `sidon_1_3_8_14`, `sortedSumset_1_3_8_14`, `sumSqGaps_1_3_8_14`, `card_sumset_1_3_8_14` (new in v23-15)
- `sidon_2_5_7_14`, `sortedSumset_2_5_7_14`, `sumSqGaps_2_5_7_14`, `card_sumset_2_5_7_14` (new in v23-15)

110 theorems in total. No existing theorem statements were changed; the new
sections only append finite checks for {1,3,8,14} and {2,5,7,14}.

## 4. Verification evidence

- **Kernel check:** `lake build HCSMath.Erdos153Gap` exits 0 (Lean 4.36.0,
  worktree `E:/HCSMath-theorem15`, branch `theorem/v23-15`). This module
  depends only on `HCSMath.Sidon` (core Lean, no Mathlib); a full mathlib
  build was not needed or attempted.
- **Axiom audit:** `#print axioms` on all 110 theorems reports **zero axioms**
  (not even `propext`/`Quot.sound` — `decide` produces axiom-free proofs).
  The 8 new theorems (`sidon_1_3_8_14`, `sortedSumset_1_3_8_14`,
  `sumSqGaps_1_3_8_14`, `card_sumset_1_3_8_14`, `sidon_2_5_7_14`,
  `sortedSumset_2_5_7_14`, `sumSqGaps_2_5_7_14`, `card_sumset_2_5_7_14`)
  and all 102 pre-existing theorems were checked via `lake env lean` on a
  temporary audit file; every one reports "does not depend on any axioms".
  The temporary file was deleted after the audit.
- **No `sorry`/`admit`:** grep confirms zero occurrences.
- **Standalone check:** the file imports only `HCSMath.Sidon` (core Lean,
  no Mathlib dependency for this module).

## 5. Gates

- `scripts/self_audit.py`: **ok: true** (656 theorems, 1118 tests, version 3.16.0)
- `scripts/check_change.py`: **ok: true** (fidelity bridges: 5 records, 0
  failures; readme-freshness: OK; replay-exclusions gate unchanged —
  `Erdos153Gap` was already excluded and the exclusion entry in
  `lean/replay_exclusions.txt` was not modified; "OK: 13 replayed + 57
  excluded modules account for the whole lean/HCSMath inventory")
- `scripts/validate_workflows.py`: **OK**
- `scripts/check_readme_freshness.py`: **OK**
- README badge and corpus count updated (656 Lean declarations, +8 additions
  with 110 Erdos153Gap); `web/data.json`, `docs/graphics/`,
  `web/observatory.html` regenerated via `make_readme_graphics.py`
  (recount: theorems=656 tests=1118) and `observatory.py`;
  `build_web_demo.py` run (37 modules copied to web/py).

## 6. Scope and non-claims

- Erdős #153 full conjecture is **OPEN**. This slice proves only finite
  computational facts about twenty-eight specific Sidon sets.
- No novelty is claimed. The normalized gap sum values (26/5, 62/15, 33/5,
  13/5, 18/5, 21/5, 23/5, 22/5, 6.0, 3.0, 37/5, 22/5, 10.0, 39/5, 13/5, 26/5,
  78/5, 3.0, 19.0, 23/5, 33/5, 114/5, 41/5, 39/5, 141/5, 31/5, 10.0, 44/5)
  are elementary finite computations, formalized as infrastructure for future
  work on #153.
- `VERIFIED_RESULTS.md` was **not** edited — this slice is recorded in this
  receipt instead, per the subagent task instructions.
