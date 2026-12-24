# Q-V17-8 — semaphore-exhaustion follow-up (2026-12-24)

**Status: Lead engineering follow-up implemented; Q-V17-8 remains IN PROGRESS.**

This is a coordinator-authored engineering receipt, not a SHWTY attestation.
The independent audit and reviews remain unsigned drafts. SHWTY PGP signature,
Lead V11 disposition, V16-A12 recheck, and human review remain pending.

## Scope

Only the documented semaphore-exhaustion limitation is changed. Normal request
handling, the public tool API, and the existing error contracts are unchanged.
Other Q-V17-8 limitations remain open and are not claimed fixed.

## Implementation

- `make_handler()` no longer raises `ConnectionError` when its per-handler
  semaphore cannot be acquired. The handler records that no slot was acquired.
- After the normal `super().parse_request()` has parsed the request line and
  headers, an over-capacity request follows this path:
  1. `_drain_declared_body()` performs the existing bounded declared-body drain;
  2. `close_connection` is set to `True`;
  3. `_send(503, {"error": "too many concurrent connections"}, close=True)`
     emits a bounded JSON response with `Connection: close`;
  4. `parse_request()` returns `False`, ending the connection without dispatching
     a tool or reading another keep-alive request.
- `_send()` has an optional keyword-only `close` argument. It is propagated
  through its internal deadline/masked-error/response-cap recursion paths and
  adds the `Connection: close` header only when requested. Existing call sites
  are unchanged.
- The rejected connection never acquired a slot and therefore does not release
  one. Acquired slots retain the single guarded release in `finish()`'s
  `finally` block.
- `web/py/hcsmath/api.py` was regenerated with `scripts/build_web_demo.py` and
  is byte-identical to `src/hcsmath/api.py`.

## Regression coverage

`tests/test_agent_transports.py::TestHTTPTransport
.test_semaphore_exhaustion_returns_503_and_recovers`:

- uses `ThreadingHTTPServer`, matching the production threading model;
- exhausts all `MAX_CONCURRENT_REQUESTS` slots;
- sends a real POST with a declared body and verifies exactly one call to the
  bounded drain helper;
- checks `HTTP/1.1 503`, the bounded JSON error, and `Connection: close`;
- performs `MAX_CONCURRENT_REQUESTS + 1` sequential recovery connections, so a
  broken `finish()` slot release deterministically fails the final request.

## Local verification (2026-12-24 UTC)

- `.venv/Scripts/python.exe -m pytest tests/test_agent_transports.py -q` →
  **37 passed, 17 subtests passed**.
- `.venv/Scripts/python.exe -m pytest -q` →
  **734 passed, 4 skipped, 197 subtests passed**.
- `.venv/Scripts/python.exe -m ruff check src tests scripts packaging` →
  **All checks passed!**
- `.venv/Scripts/python.exe scripts/self_audit.py` → **ok: true**, zero
  failures/warnings; counts **523 theorems, 738 test methods, version 2.1.0**.
- `.venv/Scripts/python.exe scripts/check_readme_freshness.py` →
  **readme-freshness: OK**.
- `.venv/Scripts/python.exe scripts/check_freshness.py` → **freshness: OK**.
- `.venv/Scripts/python.exe scripts/check_change.py` →
  **fidelity bridges: 5 records, 0 failures**.
- `node web/check_dom.mjs` → **WEB DOM CHECK OK**.
- `node web/smoke.mjs` → **WEB SMOKE OK**.
- `cmp src/hcsmath/api.py web/py/hcsmath/api.py` → identical.
- `git diff --check` and PyYAML parsing of all **5** workflow files → clean.

## Independent review

The read-only `explore` child `qv17-08-semaphore-review` first returned PASS
with two low-severity test/drain findings, then **PASS — no remaining blocking
findings** after the parser/drain revision and strengthened test. The reviewer
could not execute git or tests under its approval policy; all command results
above are coordinator-run evidence. The reviews are unsigned drafts.

## Residual boundaries (not claimed fixed)

- The inherited drain helper handles only one well-formed `Content-Length` up
  to `MAX_REQUEST_BYTES`. Duplicate lengths, chunked transfer encoding,
  oversized declarations, and pipelined bytes are not drained; closing those
  edge cases can still have platform-specific RST behavior.
- A client that declares a body but withholds it can delay the 503 until the
  existing 10-second socket timeout. This is bounded and does not hold a
  semaphore slot, but it can occupy a handler thread.
- The capacity check precedes Host validation, so an over-capacity request gets
  503 rather than 403. No handler logic executes and the response is static.
- Keep-alive/process-exit cleanup deferral, raw-direct-`conn` recovery bypass,
  cleanup-`BaseException` masking, other deadline limitations, unowned
  `make_handler()` DB creation, V16-A12, PGP signature, Lead V11 disposition,
  and human review remain open as recorded in `research/Q-V17-08_audit.md`.

No Lean corpus or freeze files were changed. No tag, GitHub release, PyPI
upload, Vercel deployment, prize submission, or other external publication is
part of this engineering slice. Exact-SHA CI evidence is tracked separately in
GitHub Actions; this receipt is not a release gate or SHWTY signature.
