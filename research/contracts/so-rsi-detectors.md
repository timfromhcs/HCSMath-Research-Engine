# Slice contract - SO-RSI detectors: bounded diagnostics over attempt ledger (Q-V19/G38)

## Goal (one paragraph, testable)

`src/hcsmath/so_rsi.py` detects the three arXiv:2610.05701 §4.1 anomalies
(recurrence, reversal, expectation-mismatch heuristic) as pure functions
over `AttemptRecord` dicts; `scripts/so_rsi_report.py` renders a JSON
report over any ledger (default `attempts.jsonl`); observed by unit tests
on synthetic traces plus a real run over the stability ledger.

## Non-goals (explicit)

- No new registered MCP/CLI tool this slice (tool counts stay stable);
  registration is a follow-up slice.
- No workflow rewriting, no self-modification of gates/audits (verifier
  boundary), no proof claims: output is diagnostics only (G16,
  `formally_verified: False`).

## Invariants that must still hold

- [ ] Kernel evidence only upgrades a status (G1).
- [ ] No `sorry`/`admit` under `lean/`.
- [ ] `self_audit` 0 failures / 0 warnings.
- [ ] Existing tests stay green (no weakened assertions).
- [ ] Stdlib-only runtime (G30); web mirror byte-identical (self_audit).

## Allowed files / dependencies

| Allowed paths | Not allowed |
|---|---|
| `src/hcsmath/so_rsi.py`, `web/py/hcsmath/so_rsi.py`, `web/py/modules.json`, `scripts/so_rsi_report.py`, `tests/test_so_rsi.py`, `research/contracts/so-rsi-detectors.md`, `STATUS.md`, `AGENT_PLAN_V19.md`, count-sync files (`README.md`, `web/data.json`, `web/observatory.html`) | `scripts/self_audit.py`, `scripts/failure_classifier.py`, Lean corpus, workflows |

New dependencies: none.

## Risk lane

`low` - new isolated module + read-only script; no existing behavior change.

## Required evidence

- [x] `pytest tests/test_so_rsi.py` -> 7 passed (2026-12-25)
- [x] `python scripts/so_rsi_report.py --jsonl research/stability/q-v17-50/attempts.jsonl` -> exit 0; 1165 records, 1 recurrence found
- [x] `python scripts/self_audit.py` -> ok:true 0/0 (after count sync to 839)
- [ ] CI run on the exact commit: `<pending>`
- [ ] Independent review by SHWTY (author != reviewer) - follow-up

## Rollback

`git revert <sha>` (additive slice, no data migration).

## Post-merge receipt

- Commit: `<pending>`
- Evidence summary: `<pending>`
- Follow-ups created: register `so_rsi_report` as tool only if counts/test cascade is wanted in its own slice
