# Q-V17-52 Receipt — Erdős–Szekeres Theorem Formalization (2026-12-23)

## Summary

Q-V17-52 attempted the complete Lean 4 formalization of the Erdős–Szekeres
theorem on monotone subsequences. The statement record from Q-V17-51 was read,
a Mathlib duplicate check was performed, a List-based Lean file was created,
and the file was kernel-checked via WSL Ubuntu.

**Result: `blocked`** — The definitions and statement are kernel-checked, but
the full theorem proof is not complete. The theorem is already in Mathlib
(`Theorems100.erdos_szekeres`), so this is a duplication situation.

## Steps Completed

### Step 1: Read Q-V17-51 statement record
- File: `research/Q-V17-51_statement_record.md`
- Statement: For positive integers r, s, every sequence of distinct real
  numbers with length ≥ (r−1)(s−1)+1 contains a strictly increasing
  subsequence of length r OR a strictly decreasing subsequence of length s.
- Primary source: Erdős & Szekeres, Compositio Mathematica 2 (1935), 463–470.

### Step 2: Mathlib duplicate check
- **FOUND**: Mathlib v4.36.0 already has the Erdős–Szekeres theorem at:
  `Archive/Wiedijk100Theorems/AscendingDescendingSequences.lean`
- Mathlib theorem: `Theorems100.erdos_szekeres`
  - Statement: given `r*s < Fintype.card α` and injective `f : α → β`,
    there exists `t : Finset α` with `r < #t ∧ StrictMonoOn f t` OR
    `s < #t ∧ StrictAntiOn f t`.
- This is equivalent to the Q-V17-51 statement (with r'=r-1, s'=s-1).

### Step 3: Lean file created
- File: `lean/HCSMath/ErdosSzekeres.lean`
- Contents:
  - `StrictlyIncreasing` / `StrictlyDecreasing` predicates for `List α`
  - `listLength` (equals `List.length`)
  - Helper lemmas (nil, singleton, head_lt, tail)
  - `erdos_szekeres_list_statement` as a `def` (statement only, not a `theorem`)
- No `sorry`/`admit` in the file.
- No Mathlib imports needed (works with core Lean `[LT α] [DecidableEq α]`).

### Step 4: Proof attempt (a) — Derive from Mathlib
- Attempted to derive List version from `Theorems100.erdos_szekeres`.
- **Core application compiles**: `List.nodup_iff_injective_get` gives
  injectivity of `l.get`, `Fintype.card_fin` gives cardinality.
- **Full conversion chain FAILED**: Converting the resulting `Finset (Fin l.length)`
  to a sorted `List` that is a sublist of `l` requires:
  1. Typeclass change: `[LinearOrder α]` instead of `[LT α] [DecidableEq α]`
  2. Helper lemma `sublist_of_sorted_fin_map_get` (induction on sorted list)
  3. Lemma connecting `StrictMonoOn` on Finset to `StrictlyIncreasing` on List
  4. Exact length handling via `Finset.exists_subset_card_eq`
- Estimated 100+ lines of Lean with several helper lemmas — too complex for
  this slice after 2-3 focused attempts.
- Logged in `FAILED_APPROACHES.md` (new entry: "Q-V17-52 Approach (a)").
- Approach (b) (independent pigeonhole) NOT attempted.

### Step 5: Kernel check via WSL Ubuntu
- Command: `lean HCSMath/ErdosSzekeres.lean` (from `lean/` directory)
- Result: **exit 0** — file compiles successfully.
- Lean version: 4.36.0 (pinned toolchain)
- Only warnings: unused variables in the `def` (expected for statement-only).

### Step 6: Root module updated
- Added `import HCSMath.ErdosSzekeres` to `lean/HCSMath.lean`.

## Status

| Item | Status |
|---|---|
| Statement record read | ✅ Done |
| Mathlib duplicate check | ✅ Done (FOUND in Mathlib) |
| Lean definitions + statement | ✅ Done, kernel-checked |
| Full theorem proof | ❌ Blocked (pending) |
| Kernel check via WSL | ✅ exit 0 |
| Receipt | ✅ This file |

## Next Steps

1. **Change statement typeclass**: Modify `erdos_szekeres_list_statement`
   to require `[LinearOrder α]` instead of `[LT α] [DecidableEq α]` to match
   Mathlib's `Theorems100.erdos_szekeres` requirements.
2. **Prove helper lemma**: `sublist_of_sorted_fin_map_get` — if `is` is a
   sorted list of distinct `Fin n` values, then `is.map l.get <+ l`.
   Prove by induction on `is`.
3. **Prove StrictMonoOn → StrictlyIncreasing**: Connect Mathlib's
   `StrictMonoOn` on a Finset to the custom `StrictlyIncreasing` on a List.
4. **Alternative**: Complete independent pigeonhole proof adapted for lists
   (approach b, not yet tried).
5. **Update documentation**: VERIFIED_RESULTS.md, RESEARCH_LOG.md, STATUS.md,
   AGENT_PLAN_V17.md need updates reflecting the blocked status.

## File SHA-256

`lean/HCSMath/ErdosSzekeres.lean` =
`8acfe3170da76e5c3bb9f5f70829e020ee5d56352705c27a8730c9a0e8f840ce`
