# FAILED_APPROACHES.md

Every failed or abandoned approach gets an entry here — failures are
data, and re-trying a known dead end without new information is waste.
This file is for HCSMath approaches only.

## Entries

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
