# Q-V17-57 Operating Telemetry Receipt — 2026-12-25

## Scope

Implemented the authorized 30-day telemetry slice as stdlib-only JSONL snapshots.
Each snapshot records:

- corpus theorem/test counts and VERSION using `self_audit` counters;
- streamed attempt outcomes, close/fail/block rates, and corrupt-line count;
- recent CI runs with durations and failing jobs via `ci_ledger.fetch`;
- installed dependency inventory, count, packages, and inventory SHA-256;
- current-process RSS and power context;
- energy as `unavailable` unless a direct measurement exists.

The snapshots are telemetry only. They are not proof claims and do not constitute
the final `research/OPERATING_REPORT_V6.md`.

## Files

- `scripts/operating_telemetry.py` — new snapshot generator and CLI.
- `tests/test_operating_telemetry.py` — 10 regression tests.
- `README.md`, `docs/graphics/readme-status.svg`, `web/data.json`,
  `web/observatory.html` — regenerated/updated for 765 test methods.
- `STATUS.md`, `RESEARCH_LOG.md`, `CHANGELOG.md` — slice status.

## Verification

- `python -m pytest tests/test_operating_telemetry.py -q` → **10 passed**.
- `python -m unittest discover -s tests -p "test_operating_telemetry.py"` → **10 OK**.
- Full `python -m pytest -q` → **761 passed, 4 skipped, 207 subtests passed**.
- Full `python -m unittest discover -s tests` → **765 tests OK (skipped=4)**.
- `python -m ruff check scripts tests` → **All checks passed!**
- `python scripts/self_audit.py` → **ok: true**, 0 failures/warnings;
  counts `theorems=523`, `tests=765`, `version=2.1.1`.
- `python scripts/check_freshness.py` → **freshness: OK**.
- `python scripts/check_readme_freshness.py` → **readme-freshness: OK**.
- `python scripts/check_change.py` → **5 fidelity bridges, 0 failures**.
- `node web/check_dom.mjs` → **WEB DOM CHECK OK**.

## Smoke findings and fixes

Initial Windows smoke tests exposed localized `powercfg` output and the need to
call `GetProcessMemoryInfo` through `psapi` with explicit handle types. Both were
fixed and covered by tests. Final smoke snapshot reported memory `ok`, power
`ok`, CI `ok`, and energy `unavailable` as designed.

## SHWTY follow-up — report 8055200929 (PASS WITH NOTES)

- Outcome rates now use exact single-category names for failed/blocked, so a
  composite outcome such as `blocked_failed` cannot be counted in both rates;
  raw `by_outcome` counts remain visible.
- The CLI rejects `--output` paths targeting attempt ledger JSONL files, and
  `build_snapshot` also excludes its explicit output path from attempt input.
- Regression coverage was extended without changing the test count (10 tests;
  live total remains 765).
- Follow-up report `8055387918` (PASS WITH NOTES): `_path_key` now uses
  `Path.resolve()` with an abspath fallback for symlink-safe guard comparisons;
  all rate outcomes are normalized with `strip().lower()`, while raw
  `by_outcome` keys remain unchanged. A conditional symlink regression was added.

## Remaining work

The 30-day collection is restarted after this audit follow-up commit. The final
operating report, dependency/security audit synthesis, and any signature remain
pending the real elapsed-time evidence. No external publication is performed.
