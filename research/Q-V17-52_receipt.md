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

### Step 4: Proof attempt
- Attempted pigeonhole-principle proof for lists.
- **Failed**: Full proof is non-trivial. Two viable approaches identified:
  1. Derive from Mathlib's `Theorems100.erdos_szekeres` via List↔Finset conversion
  2. Complete independent pigeonhole proof adapted for lists
- Logged in `FAILED_APPROACHES.md`.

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

1. **Derive from Mathlib**: Convert `Theorems100.erdos_szekeres` (Finset-based)
   to a List-based corollary. This is the most practical approach.
2. **Independent proof**: Complete the pigeonhole-principle proof for lists.
3. **Update documentation**: VERIFIED_RESULTS.md, RESEARCH_LOG.md, STATUS.md,
   AGENT_PLAN_V17.md need updates reflecting the blocked status.

## File SHA-256

`lean/HCSMath/ErdosSzekeres.lean` =
`8acfe3170da76e5c3bb9f5f70829e020ee5d56352705c27a8730c9a0e8f840ce`
