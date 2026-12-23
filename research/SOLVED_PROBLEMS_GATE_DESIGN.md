# Soft Gate: Solved Problems Registry

## Purpose

Track which mathematical problems have kernel-checked Lean proofs,
WITHOUT making it a hard release gate. This is a **soft gate**:
informational, non-blocking, progress-tracking.

## Design

### 1. Registry: `research/SOLVED_PROBLEMS.md`

A curated list of problems with their status:

| Problem | Status | Proof Location | Kernel-Checked | Date |
|---|---|---|---|---|
| AM-GM inequality | solved | `lean/HCSMath/AmGm.lean` | yes | 2026-12-15 |
| Erdős #406 (n ≤ 1152) | partial | `lean/HCSMath/Erdos406*.lean` | yes | 2026-12-18 |
| Erdős-Szekeres | in progress | SHWTY 2 (P01) | pending | — |
| Category C refutation | solved | `lean/HCSMath/BenchmarkC1.lean` | yes | 2026-12-23 |

Status vocabulary:
- `solved` — full kernel-checked proof of the exact statement
- `partial` — finite checks or sub-lemmas only, full conjecture open
- `in progress` — active proof attempt
- `blocked` — honest blocked state with exact gap
- `open` — no formal work yet

### 2. CI Soft-Gate Job

Add a CI job `solved-problems-report` that:
- Reads `research/SOLVED_PROBLEMS.md`
- Runs `axiom_sweep.py` to verify kernel checks
- Reports which problems are `solved` vs `partial` vs `open`
- Exits 0 always (soft gate — never fails CI)
- Posts a comment summary

### 3. Self-Audit Integration

Extend `self_audit.py` to:
- Count `solved` vs `partial` problems
- Verify that every `solved` entry has a corresponding Lean file
- Verify that every `solved` entry passes `axiom_sweep`

### 4. Web Dashboard

Add a "Solved Problems" section to the cockpit UI (`ui.py`) and
web demo (`web/index.html`) showing:
- List of solved problems with links to Lean files
- Progress bars (solved / partial / open)
- Honest scope notes (finite checks ≠ full conjecture)

## Hard Gates (unchanged)

The existing hard gates (G1-G34) remain in force. The soft gate
is ADDITIONAL — it does not replace or weaken any hard gate.

## Implementation Steps

1. Create `research/SOLVED_PROBLEMS.md` with initial entries
2. Create `scripts/solved_problems_report.py` for CI
3. Add CI job to `.github/workflows/ci.yml`
4. Extend `self_audit.py` with solved-problems check
5. Add UI section to cockpit
6. Update web demo
