# Q-V17-8 — compatibility characterization follow-up (2026-12-24)

**Status: HUMAN DIRECTION RECORDED — COMPATIBILITY + CHARACTERIZATION TESTS; Q-V17-8 REMAINS IN PROGRESS.**

The human selected compatibility with explicit characterization tests for the
remaining raw-`conn` and import-commit boundary questions. This slice changes
only tests and documentation. It does not change production transaction or
lifecycle semantics and does not claim that the documented behavior is safe.

## Characterization coverage

- `tests/test_db.py::test_lifecycle_markers_preserve_close_and_recovery_boundaries`
  now records that the public `add()` guard raises `TransactionRecoveryError`
  while raw `db.conn.execute()` can still execute SQL in the broken state. The
  test explicitly labels this as a compatibility characterization, not a safety
  claim. Raw `conn.commit()` is not used to persist partial import rows.
- `tests/test_db.py::test_import_jsonl_uses_savepoint_inside_outer_transaction`
  now records, in both legacy and autocommit modes, that a successful nested
  import remains in the caller's outer transaction and that a later public
  `add()` retains the existing unconditional commit policy, committing the
  outer and imported rows together. Reopening the file database verifies the
  persisted titles. The existing raw-rollback characterization remains intact.

No change was made to `src/hcsmath/db.py`, `src/hcsmath/api.py`,
`packaging/hcsmath_app.py`, the public `conn` attribute, savepoint handling,
CRUD commit policy, or transport contracts in this slice. The preceding S1
initialization-cleanup change remains separately committed as `076f4fd…`.

## Verification (coordinator-run)

- Focused tests: `32 passed, 21 subtests passed`.
- Full suite: `740 passed, 4 skipped, 207 subtests passed` (744 test methods).
- Ruff, `self_audit` (523 theorems/744 tests/2.1.0), README freshness,
  freshness/change checks, web DOM, Pyodide smoke, YAML parsing, and
  `git diff --check`: all green.

## Residual boundaries and review

The tests make the compatibility behavior executable; they do not eliminate
the raw-`conn` recovery bypass or the final commit/outer-transaction design
risk. Those risks remain documented for Lead V11, V16-A12, SHWTY PGP, and
human review. Q-V17-8 is not complete. No release, tag, PyPI upload, Vercel
deployment, prize submission, or other external publication is part of this
slice.
