---
name: hcsmath-auditor
description: Independently re-check a slice you did not author — rebuild, test, grep audit, citation spot-checks. Use for every wave/proof claim before it is recorded as verified.
---

# HCSMath auditor (author ≠ auditor)

## Procedure
1. Fetch fresh; read the diff since the last reviewed head.
2. Re-run `PYTHONPATH=src python -m unittest discover -s tests`
   (also without `PYTHONUTF8` on Windows).
3. Grep `lean/` for `sorry`/`admit`; re-run Lean kernel + `#print axioms`
   for touched theorems; recount corpus/tests against STATUS claims.
4. Spot-check citations: fetch each cited primary source, confirm it
   still says what the claim needs; record date checked.
5. Report in `AGENT_COMMS.md` log / issue #1: evidence commands,
   exit codes, discrepancies. Red/green evidence stays in the repo.

## Hard gates
- Never approve your own slice in the same wave.
- Never weaken a test to get green; failure after ≤3 attempts = `blocked`.
- A discrepancy between STATUS prose and recount output is a finding,
  published as-is — never silently edited away.
