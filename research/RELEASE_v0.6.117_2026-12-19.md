# Release receipt — v0.6.117 (2026-12-19, UTC)

Gates: G4 (CI green on `be7119d`), G9 (freeze v7 unchanged), G10, G12, G13,
G19/G20, G27/G28 — and the first release where the **release gate ran inside
the workflow and printed `release gate: OK`** before the release was created.

## Identity

| Item | Value |
|---|---|
| Tag | `v0.6.117` |
| Tagged commit | `be7119d21694ad4fefc37d6825b3e929af2c582c` |
| `VERSION` at tag | `0.6.117` |
| Release published | 2026-12-19T00:32:55Z |
| CI on the tagged commit | `50417132939` = **success** (13m15s; all jobs incl. lint) |
| Auto Release | `50418823996` = success; log: `release gate: OK`, `tagging be7119d…` |
| Assets | wheel, sdist, `SHA256SUMS.txt` |
| Slice contract | `research/contracts/v0.6.117.md` |

## What shipped

- **Release-gate step order fixed**: the fail-closed `release_gate.py --offline
  --require-contract` now runs *before* `release-notes.md` is generated. The
  v0.6.116 attempt (`50416427582`) failed there — the gate behaved correctly
  (dirty worktree), the step order was wrong. v0.6.116 was never tagged.
- **F-H680**: 45 per-theorem docstrings restored from `f0a8f92` into the six
  Erdos406 modules (comments only; statements/proofs untouched; the helper's
  T6 audit had found 83/83 statements byte-identical pre/post).
- **F-H682/F-H683/F-H685..F-H687**: `check_freshness.py` watches
  `research/WEB_RECHECK_*.md` and `research/CI_TIMING_LEDGER.md`; rejects future
  dates, accepts ISO timestamps, validates calendar dates strictly, recognises
  dated section headings; WEB_RECHECK rows dated; `--strict-rows` green.
- Carried: offline observatory (`web/observatory.html`) and the release-gate
  workflow enforcement from the untagged v0.6.116 content.

## Honest notes

- `v0.6.116` exists only as a contract and commit history; no release, no tag.
- The observatory is built offline and committed; no deployment (OQ-4).
- Post-tag commits in the same train (`6bba258`, `1a6656b`) harden
  `release_gate.py` and `ci_ledger.py` against SHWTY T5 findings; they ride in
  the next release.

## Reproduce

```
git fetch --tags && git checkout v0.6.117
python -m pip install -r requirements-dev.txt
python -m ruff check src scripts tests                     # clean
PYTHONPATH=src python -m unittest discover -s tests        # 442 tests at this tag
PYTHONPATH=src python scripts/self_audit.py                # 381/442/0.6.117
python scripts/check_freshness.py --strict-rows            # OK
python scripts/release_gate.py --offline --require-contract --allow-existing-tag
```