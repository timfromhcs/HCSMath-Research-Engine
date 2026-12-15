---
name: hcsmath-prover
description: Attempt Lean 4 proofs via the tactic ladder with kernel-only acceptance. Use when asked to prove a formalized statement. No oracle: models may propose, only the kernel decides.
---

# HCSMath prover (no oracle)

## Procedure
1. Confirm fidelity hash matches the DB record first (skill `hcsmath-fidelity`).
2. Search premises locally (pinned Mathlib checkout); cite file+line.
3. Run the tactic ladder in an isolated temp file, each rung timed:
   `decide` (small) → `omega` → `grind` → `aesop` → `simp [*]` → `exact <premise>`.
4. Accept a candidate only if the Lean kernel exits 0 in a clean run AND
   `#print axioms` shows only `propext`, `Classical.choice`, `Quot.sound`
   (no `sorryAx`) AND no `sorry`/`admit` tokens (`kernel_check`/`axiom_audit` tools).
5. Record evidence (command, exit code, stdout hash, axioms) via the DB
   hash guard before any status becomes `formally_verified`.

## Hard gates
- LLM/model output is untrusted proposal input, never a verdict.
- Timeout or error = evidence of no result, labelled honestly — never success.
- Max 3 fix attempts per slice, then `blocked` with the exact decision needed.
