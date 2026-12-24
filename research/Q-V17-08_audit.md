# Q-V17-8 / V16-A06 — SQLite locking and GUI shutdown audit

**Status: IN PROGRESS / UNSIGNED DRAFT — SHWTY PGP signature and human review pending**

## Scope and independence

Independent read-only static audit of the Q-V17-8 scope at baseline commit
`35c2121e1c74644cc56c90e44c36d428ccef70d3`, followed by a coordinator fix and
an independent static re-check of the working tree. The child auditor could not
run git or pytest because of its approval policy; no test result is attributed
to that child. The coordinator ran the tests listed below. No files were
edited by the auditor and no external action was performed.

## Original findings

The independent static audit returned **PASS WITH NOTES**:

- single reentrant `RLock` per `TheoremDB`, with no lock-order inversion;
- `check_same_thread=False` is serialized by that lock;
- `close()` is lock-guarded and idempotent;
- explicit DB lifetime is present in `run_server`, MCP, and registry paths.

### F-1 — Medium: GUI launcher did not explicitly close its DB

`packaging/hcsmath_app.py` called `make_handler()` without a DB. The handler
created a DB implicitly, and GUI shutdown only closed the HTTP server. The
port-in-use fallback could also abandon the first handler's DB. Cleanup relied
on destructor timing rather than explicit ownership.

### Lower-severity notes retained for follow-up

- **F-2:** use-after-close raises `sqlite3.ProgrammingError`, mapped to a
  generic server error rather than a client-error code.
- **F-3:** `export_jsonl`/`import_jsonl` are not synchronized; import is not
  atomic and can leave a partial import after a mid-file failure.
- **F-4:** the request deadline is per connection, so keep-alive requests after
  30 seconds can receive 503.
- **F-5:** `_request_slots` is module-global and shared by server instances in
  one process.
- Residual note: daemon handler threads are not joined by `server_close()`, so
  an in-flight request can race a just-closed DB during process shutdown.

These notes are **not claimed fixed** by the F-1 change.

## Coordinator fix

`packaging/hcsmath_app.py` now defines `_OwnedTheoremServer`:

- one explicitly owned `TheoremDB` is created by `_start` and reused across the
  port fallback;
- the server closes its DB in `server_close()`;
- an initialization flag prevents `TCPServer.__init__` bind-failure cleanup
  from closing a DB that the fallback will reuse;
  construction and thread-start failures close the DB explicitly;
- `_start` retains its existing `(server, thread)` return contract.

`tests/test_packaging.py` now checks that the fallback DB is open after startup
and closed after `server_close()` and thread join.

## Verification

Coordinator results:

- `python -m pytest tests/test_packaging.py -q` → **16 passed**.
- Full suite → **717 passed, 4 skipped, 181 subtests passed**.
- Ruff, `self_audit`, README freshness, change checks, web DOM and Pyodide
  smoke checks → **green**.

Independent static re-check of the F-1 fix: **PASS**. It verified constructor
failure, fallback DB reuse, normal close, and thread shutdown by reading the
working tree. The child did not execute tests and did not verify the commit
SHA; its report remains an **UNSIGNED DRAFT**.

## Remaining acceptance work

- F-2 was initially an open follow-up item; its contract-preserving follow-up is
  documented below. F-3/F-4/F-5 were addressed in the
  independently re-reviewed follow-up below; the owned-server shutdown race is
  addressed in the final follow-up below.
- Constructor-failure and thread-start-failure cleanup branches and double
  `server_close()` lack direct regression coverage; they were checked statically.
- V16-A12 independent recheck, SHWTY PGP signature, and human review remain
  pending. **Q-V17-8 is not complete.**

## Follow-up 2026-12-24 — F-3/F-4/F-5

### Implemented and tested

- **F-3:** `export_jsonl` is synchronized with database writers. `import_jsonl`
  parses the complete input before SQL and uses explicit `BEGIN`, rollback on
  `BaseException`, and commit on success. The regression tests cover a late
  guard failure, malformed JSON, and autocommit mode; no partial import remains.
- **F-4:** the handler defaults to HTTP/1.1 and `parse_request()` starts the
  per-request timer after the request line has been read. Idle time between
  keep-alive requests is excluded; a regression test verifies both a fresh
  successful request and an actual slow-handler 503 response.
- **F-5:** each `make_handler()` class owns its semaphore instead of sharing a
  module-global semaphore. A regression test checks handler independence.
- **Failure-path coverage:** `tests/test_packaging.py` now exercises constructor
  failure, OSError on port 0 and fallback-retry failure, thread-start failure,
  and repeated `server_close()`. It tracks every DB and asserts both the closed
  flag and an actual `sqlite3.ProgrammingError` on the closed connection.
- The `web/py` mirrors, README test count (736 methods), `web/data.json`, SVG
  graphics, and Observatory were regenerated with the repository scripts.

### Independent review and verification

Independent read-only static reviews of F-3/F-4/F-5 returned **PASS WITH NOTES**;
the final failure-path delta re-review returned **PASS**. All are **UNSIGNED
DRAFTS**, not SHWTY attestations. Coordinator verification: **732 passed, 4
skipped, 197 subtests passed**; Ruff, `self_audit`, README freshness, change
checks, web DOM, and Pyodide smoke checks are green.

### Remaining limitations and acceptance work

- F-2 use-after-close error mapping was initially open. The added
  constructor/OSError/thread-start/double-close coverage does not resolve F-2;
  the owned-server shutdown race and the contract-preserving F-2 guard are
  addressed in the follow-ups below. Other failure-path scenarios remain subject
  to separate review.
- The deadline remains a send-time check for successful (200) responses only;
  it does not interrupt handler execution. `_send_html`, non-200 responses, and
  request-line reading retain their documented bypass/timeout behavior.
- Semaphore exhaustion still drops rejected connections without an HTTP response;
  the capabilities label bounds connections rather than individual keep-alive
  requests. An already-open SQLite transaction previously made a later `BEGIN`
  fail; the savepoint-based recovery is implemented in the transaction follow-up
  below. `make_handler()` without an explicit DB still has an unowned DB.
- V16-A12 independent recheck, SHWTY PGP signature, Lead V11 disposition, and
  human review remain pending. **Q-V17-8 is not complete.**

## Final follow-up 2026-12-24 — bounded shutdown race

### Implemented and tested

- Added `HCSMathThreadingHTTPServer` in `src/hcsmath/api.py`. It owns its
  `TheoremDB`, tracks active handler connections independently of the stdlib
  daemon-thread list, rejects new requests after close starts, and keeps handler
  threads daemonic.
- `server_close()` closes the listening socket and waits at most five seconds
  for active handlers. On timeout it returns without closing the DB; the last
  handler closes the DB after finishing. This bounds the caller wait without
  permitting a use-after-close race. `run_server()` no longer closes the DB
  immediately after that bounded wait.
- The GUI `_OwnedTheoremServer` uses the same implementation. Construction-
  failure gating still leaves the DB with the caller for the port fallback.
- `TheoremDB.close()` now publishes `_closed=True` only after `conn.close()`
  returns, while holding the existing RLock. This prevents observers from using
  the connection during an in-progress SQLite close.
- `tests/test_packaging.py` exercises a real HTTP `/theorems` request with the
  synchronized DB method blocked, verifies bounded close and deferred cleanup,
  waits for actual close completion, and checks the final closed-connection
  error. The race test was repeated successfully before and after the final
  synchronization adjustment.
- Regenerated `web/py` mirrors, README count (736 methods), `web/data.json`,
  SVG graphics, and Observatory with the repository scripts.

### Verification and independent review

Coordinator verification after the final test adjustment: **732 passed, 4
skipped, 197 subtests passed**; Ruff, `self_audit`, README freshness, change
checks, web DOM, and Pyodide smoke checks are green. An independent read-only
review of the working tree found **no High/Medium defects** and confirmed the
active-count/constructor-fallback reasoning. That reviewer could not run git or
pytest under its approval policy; its review is an **UNSIGNED DRAFT**, not a
SHWTY attestation or a substitute for V16-A12.

### Remaining limitations and acceptance work

- F-2 use-after-close now has an explicit closed-state domain error and
  contract-preserving masked transport behavior, documented in the F-2 follow-up
  below. Any alternative client-error wire mapping remains a separate decision.
- `_active_handlers` counts connections, not individual requests. HTTP/1.1
  keep-alive can therefore defer DB cleanup beyond the five-second wait. If the
  process exits before a daemon handler finishes, the DB may remain unclosed
  until OS cleanup; the safety property (never close under an in-flight request)
  is retained, but cleanup is not guaranteed in that process-exit case.
- `make_handler()` without an explicit DB still creates an unowned DB, and raw
  `ThreadingHTTPServer` callers do not inherit this server class's protection.
  Current GUI and `run_server` callers pass the same owned DB to both objects.
- A DB-close exception inside a handler can be reported on that handler thread;
  the close-start flag is reset so a later close can retry.
- The previously documented deadline, semaphore-exhaustion, and request-line
  limitations remain unchanged; transaction recovery is addressed below.
- V16-A12 independent recheck, SHWTY PGP signature, Lead V11 disposition, and
  human review remain pending. **Q-V17-8 is not complete.**

## F-2 follow-up 2026-12-24 — explicit closed-state error, stable wire contracts

### Implemented and tested

- Added `DatabaseClosedError`, a subclass of `sqlite3.ProgrammingError`, and an
  RLock-protected closed-state guard in `_synchronized`. All public DB methods
  now fail with the same domain error after `close()`; `close()` remains
  idempotent. Re-entering an already closed context with `__enter__` also fails
  closed instead of succeeding until the first operation.
- No new wire error code was introduced. A closed DB is a server lifecycle
  state, not invalid client input. Existing masked behavior is retained and
  covered: JSON-RPC `-32603` / `Tool execution failed`, HTTP 500 with masked
  internal-error bodies, MCP `isError` / `Tool execution failed`, and CLI exit 3
  with `internal error`. Raw SQLite closed-database details are not surfaced by
  those transports.
- Regression coverage includes every decorated public DB method, context re-entry,
  direct JSON-RPC dispatch, HTTP GET and POST, MCP stdio dispatch, and CLI error
  masking. The low-level public `conn` attribute remains an intentional escape
  hatch for compatibility and can still raise raw `sqlite3.ProgrammingError`.
- Regenerated the `web/py` DB mirror, README count (736 methods), `web/data.json`,
  SVG graphics, and Observatory with the repository scripts.

### Verification and review

Coordinator verification: **732 passed, 4 skipped, 197 subtests passed**; Ruff,
`self_audit`, README freshness, change checks, web DOM, and Pyodide smoke checks
are green. An independent read-only F-2 review confirmed the masked transport
paths and found no lifecycle regression; it identified the post-close coverage
and `__enter__` gaps, which were then fixed and retested. A final independent
delta review returned **PASS with no blocking findings**. Both reviews are
**UNSIGNED DRAFTS**, not SHWTY attestations or V16-A12 replacements.

### Remaining acceptance work

- A different client-error or new `database_unavailable` wire contract would be
  a separate explicit API decision; it is not silently introduced here.
- Keep-alive/process-exit cleanup deferral and the other previously documented
  deadline, semaphore, and request-line limitations remain open; the
  open-transaction import recovery is addressed in the transaction follow-up.
- The closed/broken guard is centralized in `_check_lifecycle` for both the
  decorator and `__enter__`; the private helper relies on callers holding the
  RLock, as documented. Lifecycle operations use explicit markers rather than
  method names. Only a BaseException raised during cleanup remains a
  low-probability masking note.
- V16-A12 independent recheck, SHWTY PGP signature, Lead V11 disposition, and
  human review remain pending. **Q-V17-8 is not complete.**

## Transaction follow-up 2026-12-24 — savepoint-based JSONL import

### Implemented and tested

- Replaced the unconditional `BEGIN` in `import_jsonl()` with a unique SQLite
  savepoint. This works in legacy isolation and autocommit modes and inside an
  already-open caller-owned transaction.
- On import failure, `ROLLBACK TO` plus `RELEASE` removes only the import's rows
  and preserves earlier work in the outer transaction. On success, releasing a
  nested savepoint leaves the outer transaction open; without an outer transaction,
  the outermost release/commit persists the import. Parsing and validation still
  happen before any SQL changes.
- Cleanup failures set `_transaction_broken` and raise `TransactionRecoveryError`
  from subsequent public operations until `recover_transaction()` explicitly
  rolls back and clears the flag. Success-path `RELEASE` failures trigger a
  compensating savepoint rollback; double-fault cleanup is also covered.
- Regression coverage exercises failure and success inside explicit outer
  transactions in both legacy and autocommit modes, verifies outer rollback
  behavior, and reopens a file database to prove normal commit persistence.
- Regenerated the DB mirror, README count (736 methods), `web/data.json`, SVG
  graphics, and Observatory with the repository scripts.

### Verification and review

Coordinator verification: **732 passed, 4 skipped, 197 subtests passed**; Ruff,
`self_audit`, README freshness, change checks, web DOM, and Pyodide smoke checks
are green. An independent read-only review found the savepoint design sound and
no correctness defect. Its autocommit/outer-transaction test gaps were covered
by the expanded regression test. The review remains an **UNSIGNED DRAFT**.

### Remaining limitations

- After a cleanup failure, callers must use `recover_transaction()` (which may
  discard an outer transaction) or close the DB. The public low-level `conn`
  attribute can bypass the recovery gate; raw `commit()` callers must recover or
  close it themselves. A BaseException raised during cleanup remains a separate
  low-probability masking note.
- `add`, `update_status`, and `delete` retain their pre-existing unconditional
  commit policy; changing that separate transaction-boundary policy would require
  its own review.
- V16-A12 independent recheck, SHWTY PGP signature, Lead V11 disposition, and
  human review remain pending. **Q-V17-8 is not complete.**

## Recovery hardening follow-up 2026-12-24 — fail-closed cleanup

### Implemented and verified

- Added `TransactionRecoveryError` and `_transaction_broken`. After a savepoint
  cleanup failure, public DB operations and context re-entry fail closed until
  `recover_transaction()` explicitly rolls back and clears the flag. This prevents
  a later public `add()`/`commit()` from persisting partial import rows.
- Replaced method-name lifecycle exemptions with explicit `_hcsmath_close` and
  `_hcsmath_lifecycle` markers. Tests cover marker propagation, close while broken,
  idempotent close, and recovery rejection after close. Centralized the same guard
  in `_check_lifecycle` for decorated methods and `__enter__`; the independent
  delta review confirmed behavior preservation.
- Success-path `RELEASE` failures now attempt a compensating `ROLLBACK TO`
  savepoint before reporting the error. If compensating rollback or a second
  release fails, the recovery gate is engaged instead of leaving a committable
  partial import.
- Regression tests cover injected rollback failure, release failure after
  rollback, success-path release failure, and the double-fault branch where both
  release and compensating rollback fail. Recovery and empty-DB assertions are
  included.
- Final independent read-only review confirmed both prior medium findings fixed
  and legacy/autocommit/nested behavior intact. It remains an **UNSIGNED DRAFT**.
- Coordinator verification: **732 passed, 4 skipped, 197 subtests passed**;
  **736 test methods**. Ruff, `self_audit`, README freshness, change checks, web
  DOM, and Pyodide smoke checks are green.

### Residual boundary

- The public raw `conn` attribute can bypass the recovery gate; direct
  `conn.commit()` callers must recover or close it themselves. A BaseException
  raised during cleanup also remains a low-probability masking note. These are
  documented limitations, not claims of complete low-level transaction safety.
