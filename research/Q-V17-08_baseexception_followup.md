# Q-V17-8 — BaseException cleanup follow-up (2026-12-24)

**Status: Lead engineering follow-up implemented; Q-V17-8 remains IN PROGRESS.**

This is a coordinator-authored engineering receipt, not a SHWTY attestation.
The independent audit and reviews remain unsigned drafts. SHWTY PGP signature,
V16-A12 recheck, Lead V11 disposition, and human review remain pending.

## Scope and implementation

Only the five savepoint cleanup handlers in `TheoremDB.import_jsonl()` are
changed. They now catch `BaseException`, latch `_transaction_broken`, attach a
cleanup note to the primary exception, and preserve fail-closed recovery.

- Ordinary `Exception` cleanup failures retain the existing behavior: the
  primary exception is re-raised unchanged with `from None`, and the cleanup
  failure is recorded in `__notes__`/`__context__`.
- `KeyboardInterrupt` and `SystemExit` raised *during cleanup* are no longer
  silently absorbed. They are re-raised with the primary exception as `__cause__`;
  the recovery flag remains latched.
- A primary `KeyboardInterrupt`/`SystemExit` from insertion still propagates
  when ordinary cleanup fails.
- The final primary `raise` statements remain outside the nested cleanup
  handlers where required, so a successful release still re-raises the original
  import error rather than accidentally returning success.
- The final `self.conn.commit()` boundary and raw public `conn` escape hatch are
  unchanged; this slice does not claim to redesign them.

`web/py/hcsmath/db.py` was regenerated with `scripts/build_web_demo.py` and is
byte-identical to `src/hcsmath/db.py`.

## Regression coverage

`tests/test_db.py::TestDB.test_import_jsonl_baseexception_cleanup_fails_closed`
now covers:

1. rollback cleanup failure after an import error;
2. release-after-rollback cleanup failure;
3. success-path release plus compensating-rollback double fault;
4. second RELEASE failure after a successful compensating rollback;
5. secondary `KeyboardInterrupt` during rollback, including primary exception
   chaining and recovery;
6. a primary `KeyboardInterrupt` from `_insert` with ordinary cleanup failure,
   including propagation, notes, recovery gate, and clean recovery.

The test helper accepts an injectable exception type; existing RuntimeError
tests are unchanged.

## Local verification (2026-12-24 UTC)

- `.venv/Scripts/python.exe -m pytest tests/test_db.py -q` →
  **12 passed, 19 subtests passed**.
- `.venv/Scripts/python.exe -m pytest -q` →
  **735 passed, 4 skipped, 202 subtests passed**.
- `.venv/Scripts/python.exe -m ruff check src tests scripts packaging` →
  **All checks passed!**
- `.venv/Scripts/python.exe scripts/self_audit.py` → **ok: true**, zero
  failures/warnings; counts **523 theorems, 739 test methods, version 2.1.0**.
- `.venv/Scripts/python.exe scripts/check_readme_freshness.py` →
  **readme-freshness: OK**.
- `.venv/Scripts/python.exe scripts/check_freshness.py` → **freshness: OK**.
- `.venv/Scripts/python.exe scripts/check_change.py` →
  **fidelity bridges: 5 records, 0 failures**.
- `node web/check_dom.mjs` → **WEB DOM CHECK OK**.
- `node web/smoke.mjs` → **WEB SMOKE OK**.
- `cmp src/hcsmath/db.py web/py/hcsmath/db.py` → identical.
- `git diff --check` and PyYAML parsing of all **5** workflow files → clean.

## Independent review

The read-only `explore` child `qv17-08-baseexception-review` returned **PASS —
no remaining findings** after review of the interrupt-priority revision. It
verified all five handlers, flag/note ordering, nested-`except` indentation,
primary/secondary interrupt behavior, and the expanded tests. The reviewer could
not execute git or tests under its approval policy; all command results above
are coordinator-run evidence. The review is an unsigned draft.

## Residual boundaries (not claimed fixed)

- Non-KI/SE `BaseException` cleanup failures are intentionally absorbed into a
  note on the primary exception; this is tested with the test-only
  `_InjectedBaseException` and does not claim complete low-level transaction
  safety.
- Direct KI-during-cleanup execution coverage is present for handler 1; the
  other KI branches are structurally identical but not separately executed.
- Raw `conn` callers can still bypass the recovery gate, and the final commit
  boundary is outside this slice. Keep-alive/process-exit cleanup deferral,
  deadline limitations, unowned `make_handler()` DB creation, semaphore drain
  edge cases, V16-A12, PGP signature, Lead V11 disposition, and human review
  remain open as recorded in the Q-V17-8 reports.

No Lean corpus or freeze files were changed. No tag, GitHub release, PyPI
upload, Vercel deployment, prize submission, or other external publication is
part of this engineering slice. Exact-SHA CI evidence is tracked separately in
GitHub Actions; this receipt is not a release gate or SHWTY signature.
