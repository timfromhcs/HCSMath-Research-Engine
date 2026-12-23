# FAILED_APPROACHES.md

Every failed or abandoned approach gets an entry here — failures are
data, and re-trying a known dead end without new information is waste.
This file is for HCSMath approaches only.

## Entries

### 2026-12-23 — Q-V17-52 Erdős–Szekeres full proof attempt

- Target: Q-V17-52 — Complete Lean 4 formalization of the Erdős–Szekeres theorem
  (List-based formulation matching Q-V17-51 statement record)
- Approach: Attempted to state and prove the full Erdős–Szekeres theorem for
  `List α` with `[LT α] [DecidableEq α]`, using the pigeonhole principle:
  for each element, track (longest increasing subseq ending here, longest
  decreasing subseq ending here). If neither reaches r or s, there are at most
  (r-1)(s-1) distinct pairs but (r-1)(s-1)+1 elements, contradiction.
- Evidence:
  - Mathlib duplicate check FOUND: `Theorems100.erdos_szekeres` already exists in
    `Archive/Wiedijk100Theorems/AscendingDescendingSequences.lean` (Mathlib v4.36.0)
  - The Mathlib proof uses `Finset`/`Fintype`/`StrictMonoOn`/`StrictAntiOn`,
    which is a different style from the List-based approach
  - Attempted to write definitions (`StrictlyIncreasing`, `StrictlyDecreasing`,
    `listLength`) and the theorem statement as a `def` (not `theorem`) to avoid
    `sorry` in the file
  - File compiles successfully with `lean HCSMath/ErdosSzekeres.lean` (exit 0)
- Failure mode: The full proof of the Erdős–Szekeres theorem is non-trivial and
  requires either:
  1. A complete pigeonhole-principle proof adapted for lists (significant effort)
  2. Derivation from the existing Mathlib `Theorems100.erdos_szekeres` via
     List ↔ Finset conversion (also non-trivial)
  Neither was completed in this slice.
- Cost: ~30 minutes (Mathlib duplicate check, Lean file authoring, WSL build attempts)
- Retry condition: Either (a) derive the List version from Mathlib's Finset version,
  or (b) complete an independent pigeonhole proof. Both require substantial Lean work.
- Status: `blocked` — statement recorded as `def`, definitions and helper lemmas
  kernel-checked, full theorem proof pending.

### 2026-12-23 — Q-V17-44 BenchmarkC1 initial proof attempt

- Target: Q-V17-44 Category C benchmark — refutation of "∀ n ≥ 1, n²+n+1 is not powerful"
- Approach: First draft used `native_decide` for arithmetic and a manual `Powerful` Prop with a `sorry` for the prime-divisor argument
- Evidence: WSL `lake build HCSMath.BenchmarkC1` failed with:
  - `native_decide` not allowed per AGENTS.md (adds compiler trust axiom)
  - `sorry` in `benchmarkC1_343_powerful` proof
  - `Bool.false_ne_true h18` type mismatch (h18 : true = false, expected false = true)
- Failure mode: Wrong tactic choice (`native_decide` instead of `decide`), incomplete proof term, wrong lemma direction
- Cost: ~2 minutes (WSL build attempt)
- Retry condition: Use `decide` for decidable Nat arithmetic, `simp` for Bool contradiction — already fixed
- Status: superseded by corrected proof in `lean/HCSMath/BenchmarkC1.lean` (build exit 0)

### 2026-12-23 — Wave16 gcd_mul_right wrong argument order

- Target: Q-V17-24 sub-lemma `gcd_mul_right` (Wave16.lean)
- Approach: `exact Nat.gcd_mul_right a b c` with wrong argument order
- Evidence: `attempts.jsonl` record with `outcome: error`, detail
  "temporary candidate rejected by Lean: wrong gcd_mul_right argument order"
- Failure mode: Lean kernel rejected the proof term due to incorrect
  argument order in `Nat.gcd_mul_right`
- Cost: ~9s kernel check (recorded in attempts.jsonl)
- Retry condition: use correct argument order (already fixed in Wave16.lean)
- Status: superseded by corrected proof in `lean/HCSMath/Wave16.lean`

## Template

```markdown
### YYYY-MM-DD — <short title>

- Target: <problem/statement, link to OPEN_PROBLEMS.md entry>
- Approach: <what was tried, tools/versions, bounds/seeds>
- Evidence: <command + output, file paths, or source>
- Failure mode: <where/why it failed — timeout, wrong statement,
  missing lemma, counterexample found, literature already solved it>
- Cost: <time/compute, must be $0 unless approved otherwise>
- Retry condition: <what would have to change to try again, or "never">
- Status: abandoned | blocked | superseded by <link>
```
