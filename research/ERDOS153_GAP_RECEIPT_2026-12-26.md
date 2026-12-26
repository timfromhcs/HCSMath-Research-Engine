# Research receipt — Erdős #153 finite gap-sum checks (2026-12-26)

**Date:** 2026-12-26 (UTC)
**Workstream:** theorems (branch `theorem/v23-3`, worktree `E:/HCSMath-theorem3`)
**Status:** finite computational checks **formally verified** (kernel-checked, zero axioms); Erdős #153 full conjecture remains **OPEN**.

## 1. Slice selected

Per `research/ERDOS153_SUBLEMMA_RECEIPT_2026-12-26.md` §5, the next sub-lemma
is finite computational checks of the normalized gap sum
(1/t) · Σ (s_{i+1} − s_i)² for small explicit Sidon sets.

Four concrete Sidon sets were checked (two in v23-2, two added in v23-3):
- **A = {1, 2, 5, 10}** — |A+A| = 10, sorted A+A = [2,3,4,6,7,10,11,12,15,20],
  sum of squared gaps = 52, normalized value = 52/10 = 26/5 = 5.2
- **A = {1, 2, 4, 8, 13}** — |A+A| = 15, sorted A+A =
  [2,3,4,5,6,8,9,10,12,14,15,16,17,21,26],
  sum of squared gaps = 62, normalized value = 62/15 ≈ 4.133
- **A = {1, 2, 5, 11}** — |A+A| = 10, sorted A+A = [2,3,4,6,7,10,12,13,16,22],
  sum of squared gaps = 66, normalized value = 66/10 = 33/5 = 6.6
- **A = {1, 3, 7, 8}** — |A+A| = 10, sorted A+A = [2,4,6,8,9,10,11,14,15,16],
  sum of squared gaps = 26, normalized value = 26/10 = 13/5 = 2.6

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

New file: `lean/HCSMath/Erdos153Gap.lean` (imported in `lean/HCSMath.lean`).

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

## 4. Verification evidence

- **Kernel check:** `lake build HCSMath.Erdos153Gap` exits 0 (Lean 4.36.0).
  Note: full `lake build` (all of mathlib) was not run locally in the fresh
  worktree `E:/HCSMath-theorem3` (no `.lake`); the module-targeted build
  `lake build HCSMath.Erdos153Gap` suffices since this module depends only on
  `HCSMath.Sidon` (core Lean, no Mathlib).
- **Axiom audit:** `#print axioms` on all 14 theorems reports **zero axioms**
  (not even `propext`/`Quot.sound` — `decide` produces axiom-free proofs).
  The 8 new theorems (`sidon_1_2_5_11`, `sortedSumset_1_2_5_11`,
  `sumSqGaps_1_2_5_11`, `card_sumset_1_2_5_11`, `sidon_1_3_7_8`,
  `sortedSumset_1_3_7_8`, `sumSqGaps_1_3_7_8`, `card_sumset_1_3_7_8`)
  were individually checked and all report "does not depend on any axioms".
- **No `sorry`/`admit`:** grep confirms zero occurrences.
- **Standalone check:** the file imports only `HCSMath.Sidon` (core Lean,
  no Mathlib dependency for this module).

## 5. Gates

- `scripts/self_audit.py`: **ok: true**
- `scripts/check_change.py`: **ok: true** (fidelity bridges, readme-freshness, freshness all OK;
  replay-exclusions gate unchanged — `Erdos153Gap` was already excluded in v23-2)
- `scripts/validate_workflows.py`: **OK**
- README badge and corpus count updated; `web/data.json`, `docs/graphics/`,
  `web/observatory.html` regenerated via `make_readme_graphics.py` and `observatory.py`.

## 6. Scope and non-claims

- Erdős #153 full conjecture is **OPEN**. This slice proves only finite
  computational facts about four specific Sidon sets.
- No novelty is claimed. The normalized gap sum values (26/5, 62/15, 33/5, 13/5) are
  elementary finite computations, formalized as infrastructure for future
  work on #153.
- `VERIFIED_RESULTS.md` was **not** edited — this slice is recorded in this
  receipt instead, per the subagent task instructions.
