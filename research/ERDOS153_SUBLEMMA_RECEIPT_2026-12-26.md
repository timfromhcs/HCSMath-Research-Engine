# Research receipt — Erdős #153 sub-lemma slice (2026-12-26)

**Date:** 2026-12-26 (UTC)
**Workstream:** theorems (branch `theorem/v23`, worktree `E:/HCSMath-theorem-work`)
**Status:** sub-lemma **formally verified** (kernel-checked); Erdős #153 full conjecture remains **OPEN**.

## 1. Sub-lemma selected

Per `research/ERDOS153_TARGET_RECEIPT_2026-12-26.md` §5, the smallest
suggested sub-lemma is the exact cardinality |A+A| = n(n+1)/2 for a Sidon
set of size n. We formalized the structural core of this claim:

- **`HCSMath.pairSums_length_mul_two`** (`lean/HCSMath/Erdos153.lean`):
  For any list `l`, `2 * |pairSums l| = |l| * (|l| + 1)`.
  Equivalently, `|pairSums l| = n*(n+1)/2` where `n = |l|`.
  (The multiplication-by-2 form avoids Nat division.)
- **`HCSMath.pairSums_length_mul_two_sidon`**: same statement under the
  hypothesis `isSidonList l = true` (the Sidon condition is not needed for
  the length identity, but records the intended use case).
- **`HCSMath.nat_succ_succ_mul_eq`**: helper lemma
  `(k+1)*(k+2) = k*(k+1) + 2*(k+1)` used in the induction step.

## 2. Statement fidelity

- **Source:** https://erdosproblems.com/153 (checked 2026-12-26, see
  `research/ERDOS153_TARGET_RECEIPT_2026-12-26.md` §2 for verbatim statement).
- **Translation choice:** `pairSums` (from `HCSMath.Sidon`) enumerates all
  sums `a+b` with `a ≤ b` by index. For a Sidon set, all these sums are
  distinct, so `|pairSums l|` equals `|A+A|`. The lemma proves the count
  of pairs, which is the combinatorial core of |A+A| = n(n+1)/2.
- The full conjecture (normalized gap sum → ∞) is **not** addressed here.

## 3. Verification evidence

- **Kernel check:** `lean HCSMath/Erdos153.lean` exits 0 (Lean 4.36.0,
  matching `lean-toolchain` pin v4.36.0).
- **Axiom audit:** `#print axioms` on all three theorems reports only
  `propext` and `Quot.sound` — standard Lean axioms, no `sorryAx`.
- **No `sorry`/`admit`:** grep confirms zero occurrences in the file.
- **Standalone check:** the file imports only `HCSMath.Sidon` (core Lean,
  no Mathlib dependency).

## 4. Scope and non-claims

- Erdős #153 full conjecture is **OPEN**. This slice proves only a finite
  structural sub-lemma about the count of pairwise sums.
- No novelty is claimed. The identity |A+A| = n(n+1)/2 for Sidon sets is
  elementary and well-known; it is formalized here as infrastructure for
  future work on #153, not as a solution.
- `VERIFIED_RESULTS.md` was **not** edited — this slice is recorded in this
  receipt instead, per the subagent task instructions.

## 5. Next sub-lemma

The next natural sub-lemma from the receipt's plan would be finite
computational checks of the normalized gap sum for small explicit Sidon
sets (e.g., {1,2,5,10}, {1,2,4,8,13}).
