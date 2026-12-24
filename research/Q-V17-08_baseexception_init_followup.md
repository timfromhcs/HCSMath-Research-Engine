# Q-V17-8 — BaseException initialization cleanup follow-up (2026-12-24)

**Status: Lead engineering micro-slice implemented and reviewed; Q-V17-8 remains IN PROGRESS.**

This is a coordinator-authored engineering receipt, not a SHWTY attestation.
The independent review is an unsigned static draft. SHWTY PGP signature,
V16-A12 recheck, Lead V11 disposition, and human review remain pending.

## Scope

Only the initialization cleanup paths were changed:

- `src/hcsmath/db.py`: `TheoremDB.__init__` now catches `BaseException` around
  PRAGMA/schema setup, closes the connection, marks `_closed`, and re-raises.
- `packaging/hcsmath_app.py`: `_start` now catches `BaseException` around server
  construction/thread startup, closes the owned server or DB, and re-raises.
- `tests/test_db.py`: injects `KeyboardInterrupt` during PRAGMA setup and proves
  that the real SQLite connection is closed and the interrupt propagates.
- `tests/test_packaging.py`: extends the existing startup-failure test with a
  `KeyboardInterrupt` during server construction and proves the owned DB closes.

No change was made to the public raw `conn` attribute, savepoint handling, the
final import commit boundary, CRUD commit policy, transport error contracts, or
Lean sources. `web/py/hcsmath/db.py` was regenerated with
`scripts/build_web_demo.py`; generated counts were regenerated with
`scripts/make_readme_graphics.py` and `scripts/observatory.py`.

## Verification (coordinator-run)

- Focused tests: `32 passed, 21 subtests passed`.
- Full suite: `740 passed, 4 skipped, 207 subtests passed`.
- Ruff `src tests scripts packaging`: All checks passed.
- `self_audit.py`: `ok: true`, zero failures/warnings; counts 523 theorems,
  744 test methods, version 2.1.0.
- `check_readme_freshness.py`, `check_freshness.py`, `check_change.py`: OK.
- `node web/check_dom.mjs`: WEB DOM CHECK OK; `node web/smoke.mjs`: WEB SMOKE OK.
- All workflow YAML parsed; `git diff --check`: clean.
- `cmp src/hcsmath/db.py web/py/hcsmath/db.py`: identical.

## Independent review

`qv17-08-s1-review` returned **PASS (static review)**. It verified the two
cleanup branches, test validity, 32/32 web mirror equality, and counts 523/744.
Its execution policy denied shell commands, so it did not run pytest or git;
the coordinator's command results above are the execution evidence. Its
non-blocking notes record that an exception raised by `close()`/`server_close()`
inside an error handler can still mask the original error; those pre-existing
residual risks were not expanded in this slice.

## Residual boundaries

R-1 (raw `conn` bypass) and R-2 (final import commit/outer-transaction policy)
require a human design decision and remain unchanged. Keep-alive/process-exit
cleanup deferral, unowned `make_handler()` DB creation, other deadline cases,
V16-A12, PGP signature, Lead V11 disposition, and human review also remain open.
No release, tag, PyPI upload, Vercel deployment, prize submission, or other
external publication is part of this slice.
