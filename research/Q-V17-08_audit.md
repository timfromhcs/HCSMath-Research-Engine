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

- F-2 and the residual shutdown race remain open follow-up items. F-3/F-4/F-5
  were addressed in the independently re-reviewed follow-up below.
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
- The `web/py` mirrors, README test count (726 methods), `web/data.json`, SVG
  graphics, and Observatory were regenerated with the repository scripts.

### Independent review and verification

Independent read-only static reviews of F-3/F-4/F-5 returned **PASS WITH NOTES**;
the final failure-path delta re-review returned **PASS**. All are **UNSIGNED
DRAFTS**, not SHWTY attestations. Coordinator verification: **722 passed, 4
skipped, 183 subtests passed**; Ruff, `self_audit`, README freshness, change
checks, web DOM, and Pyodide smoke checks are green.

### Remaining limitations and acceptance work

- F-2 use-after-close error mapping and the daemon-thread/DB shutdown race remain
  open. The added constructor/OSError/thread-start/double-close coverage does
  not resolve F-2 or the shutdown race; other failure-path scenarios remain
  subject to separate review.
- The deadline remains a send-time check for successful (200) responses only;
  it does not interrupt handler execution. `_send_html`, non-200 responses, and
  request-line reading retain their documented bypass/timeout behavior.
- Semaphore exhaustion still drops rejected connections without an HTTP response;
  the capabilities label bounds connections rather than individual keep-alive
  requests. An already-open SQLite transaction can make a later `BEGIN` fail;
  this call does not insert partial rows, but transaction recovery remains a
  follow-up. `make_handler()` without an explicit DB still has an unowned DB.
- V16-A12 independent recheck, SHWTY PGP signature, Lead V11 disposition, and
  human review remain pending. **Q-V17-8 is not complete.**
