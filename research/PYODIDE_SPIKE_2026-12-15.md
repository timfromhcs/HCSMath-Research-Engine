# Spike: Pyodide (CPython→WASM) running the HCSMath engine in-browser

- Date: 2026-12-15 · Author: Lead agent · Cross-check: Helper Runde D
  web notes (`research/WEB_ROUNDS_D_2026-12-15.md` §2, same date).
- Question: can the *real* Python engine (translator, fidelity,
  counterexample, audit) run in a browser via Pyodide, replacing the
  hand-written JS mini-parser in `web/`? Kernel checking cannot
  (no Lean in WASM at our pin) and is not claimed.

## Measured run (this machine, Node 26, pyodide npm, 2026-12-15)

Method: `loadPyodide()` in Node, mount all of `src/hcsmath/*.py` into
the WASM filesystem, import and run:

- parse `for all natural n, n + 1 = n`, render Lean, fidelity check
- bounded counterexample search (bound 20)
- audit a `sorry` source (must flag) and a clean source (must pass)

Result:

```json
{ "pyodide_load_ms": 3745, "run_total_ms": 737,
  "result": { "python": "3.14.2", "lean": "∀ n : Nat, n + 1 = n",
    "fidelity_ok": true, "counterexample_status": "counterexample_found",
    "counterexample": { "n": 0 }, "audit_bad_ok": false,
    "audit_good_ok": true, "engine_seconds": 0.72 } }
```

- `pyodide.asm.wasm` on disk: **9.2 MB** (matches Helper's sourced
  9.154 MiB for Pyodide 314.x). First load ≈3.7 s locally; subsequent
  loads browser-cached.
- Import chain note: package `__init__` pulls in the whole engine;
  mounting all modules worked out of the box in Node. Browser use
  should import only the needed modules and run in a Web Worker.

## Implications for `web/` (Vercel demo upgrade, future slice)

1. Replace the JS mini-parser demos with the real engine via
   Pyodide: fidelity + counterexample + audit run *identical code*
   to the local package. Demo-only labelling stays: no kernel, no
   `formally_verified`, statuses `pending_verification`-safe.
2. Hosting: jsDelivr CDN with pinned version (Helper Runde D §2)
   vs self-hosting ~7 MB compressed first load against Vercel Hobby
   transfer. Start CDN+pinned; self-host only for offline needs.
3. `kernel_check`/HTTP/MCP stay local-only (subprocess/server code
   is not imported by the demo path; sqlite DB stays in-memory demo
   or is not shipped at all).
4. CSP: Pyodide needs `wasm-unsafe-eval` (or newer permissive
   directives as browsers evolve) — reflect in `vercel.json` when
   the upgrade lands, with a dated re-check.

## Verdict

Feasible and worth it as the web-demo v2 slice: real engine in the
browser for ~9 MB WASM + ~0.7 s compute on this machine, no code
fork. Not a verification path — CI/Lean kernel remains the only
authority (ADR-001).

## Sources (checked 2026-12-15)

- Pyodide deployment docs: https://pyodide.org/en/0.27.6/usage/downloading-and-deploying.html
- Helper Runde D §2 (sizes, CDN vs self-host, Worker advice):
  `research/WEB_ROUNDS_D_2026-12-15.md`
- Local measurement: this spike (Node + npm `pyodide`, 2026-12-15).
