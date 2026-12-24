# Q-V17-53 — Web read-only parity receipt (browser-safe additions)

- **Date:** 2026-12-24 (UTC)
- **Base commit:** `96b20481fa2455ed43e2c00b765802048f8d7da2` (worktree branch
  `vibe/implement-browser-safe-readonly-parity`)
- **Spec:** `research/LOCAL_WEB_PARITY_MATRIX.md` §6 (P1 items 2 and 3, adapted)
- **Files changed (only these, nothing committed/pushed):**
  `web/readonly_tools.py`, `web/demo.js`, `web/index.html`, `web/smoke.mjs`,
  `web/check_dom.mjs`. `web/data.json`, `web/py/`, `src/`, scripts, tests, Lean,
  publication/ and generated files were **not** touched.

## 1. What was added to the browser dispatcher (`web/readonly_tools.py`)

The dispatcher now exposes **9 read-only tools** (was 4). Every result still
carries `formally_verified: False` and is **NOT a proof**; there is no Lean
kernel, no Z3, no LLM, no MCP, no DB write in the browser.

### 1.1 Compatibility aliases of local registry tools (schema-superset match)

Request arguments are validated with the **same validator** the local registry
uses (`hcsmath.tool_schema.validate_arguments`, present in the Pyodide bundle)
and **schemas copied verbatim** from `src/hcsmath/registry.py` `TOOL_REGISTRY`.
Missing required args, unknown args, wrong types, enum violations and
out-of-range bounds raise `ValueError` exactly as locally (no clamping).

| Alias | Local response fields (all present, identical semantics) | Browser-added fields |
|---|---|---|
| `verify_statement` | `parsed`, `lean_statement`, `proposition_hash`, `fidelity_ok`, `formally_verified` (already `False` locally), `note` (same string) | `tool` |
| `audit_lean` | `ok`, `summary`, `trust_boundary` (via `hcsmath.audit.trust_boundary_report`, available in the bundle) | `tool`, `formally_verified: False`, `note` |
| `counterexample_search` | `status`, `bound`, `counterexample`, `checked`, `note` (same string), `bound_coupling_warning` (`asdict` of `CounterexampleResult`, local default bound **10**, range 0..200 enforced) | `tool`, `formally_verified: False` |

This is a **documented superset match, not identical API**: local strict
consumers with `additionalProperties: false` response validation would reject
the extra `tool`/`formally_verified` fields. Existing browser-native tools
(`proposition_hash`, `check_fidelity`, `search_counterexample`,
`audit_lean_source`) keep their original schemas and behavior unchanged
(e.g. `search_counterexample` still clamps bound with default 20 — the alias
`counterexample_search` provides the local-matching behavior).

### 1.2 Static-snapshot tools (honest schema difference — NOT parity)

| Tool | Data source | Response schema |
|---|---|---|
| `list_theorems` | embedded copy of `web/data.json` (written next to `readonly_tools.py` in the Pyodide FS by `demo.js`/`smoke.mjs`) | `snapshot: true`, `source`, `theorems_total`, `module_count`, `modules: [{module, declarations}]`, `limit`, `offset`, `formally_verified: False`, `note` |
| `search_problems` | same snapshot; `query` matches **file names** (case-insensitive), not DB titles | same as above plus `query` |

The snapshot contains only file → declaration counts, **no theorem records**
(title/statement/hash/status), so these responses **differ from the local
DB-backed `list_theorems`/`search_problems` schemas** and state so in their
`note`. Request params (`limit` 1..200 default 50, `offset` ≥ 0, `query`
≤ 512) are validated against schemas copied from the local registry.
If the snapshot cannot be read, the tools raise an honest
`ValueError("snapshot unavailable: ...")` — fail closed.

### 1.3 Still rejected in the browser dispatcher (verified by smoke test)

`kernel_check`, `axiom_audit`, `repl_probe`, `repl_search`, `llm_propose`,
`ingest_conjecture`, `counterexample_search_z3` — all raise
`ValueError("unknown read-only tool")` (no Lean kernel / Z3 / LLM / DB write
in the browser). `kernel_check` remains unavailable.

## 2. UI changes

- `web/index.html`: `#tool` select now offers all 9 tools with honest labels
  (aliases marked as local-field supersets; snapshot tools marked "NOT the
  theorem DB"); the section text documents the superset/snapshot distinctions.
  All existing honesty strings and the fails-closed fallback are preserved.
- `web/demo.js`: `initEngine` embeds `data.json` into the Pyodide FS at
  `/pkg/data.json` (fail-soft: a missing snapshot does not kill the engine;
  snapshot tools report "snapshot unavailable"); `TOOL_ARG_TEMPLATES` extended
  with the 5 new tools.

## 3. Commands run and results (all from repo root)

| Command | Result |
|---|---|
| `node --check web/demo.js` / `web/smoke.mjs` / `web/check_dom.mjs` | all OK |
| `node web/check_dom.mjs` | **WEB DOM CHECK OK** (38 checks incl. new guards: 9 tool options ↔ templates ↔ dispatcher handlers, blocked tools absent, `formally_verified: False` in every handler, snapshot labelling, template swap on select change) |
| `npm install --no-save pyodide@314.0.8` | installed (same pin as CI `.github/workflows/packaging.yml`; `node_modules/` is gitignored, `package.json` unchanged) |
| `node web/smoke.mjs` | **WEB SMOKE OK** — aliases return local fields + honesty fields; alias bound default 10; `bound: 999`, unknown args, missing args rejected; snapshot counts match `data.json` (63 modules, 523 declarations, goldbach → 15 modules); all 7 blocked tools rejected |
| `python -m pytest tests/test_packaging.py -k web -q` | **4 passed** (incl. `test_web_engine_copies_match_src`, `test_web_smoke_job_runs_committed_bundle`, `test_web_demo_never_claims_kernel`) |
| `python scripts/self_audit.py` | exit 0 |
| `git status --porcelain` | only the 5 allowed web files modified |

## 4. Honest non-claims and remaining work (for coordinator)

- **No full API parity is claimed.** The browser still has no Lean kernel, no
  Z3, no theorem DB, no attempt log, no MCP, no LLM, no cockpit. Alias
  responses are supersets of the local schemas (extra `tool` /
  `formally_verified` fields); snapshot tools have different response schemas
  by construction and say so in `note`.
- **P1.3 (the parity matrix) is only partially implemented:** embedding
  theorem *records* into a snapshot would require creating/editing a data file
  (`web/data.json` or a new snapshot), which this slice's file boundaries
  forbade. `web/data.json` was used read-only and not hand-edited. To make
  `list_theorems`/`search_problems` record-compatible, a follow-up slice must
  generate a records snapshot (e.g. via `scripts/build_web_demo.py`) — that
  is **remaining work**, not done here.
- **P1.4 (attempts snapshot)** not implemented (would need a new data file).
- **P2/P3 items** (Z3 WASM, registry-derived capabilities, kernel tools, MCP)
  remain out of scope / local-only as before.
- `web/py/hcsmath/` copies are untouched and still byte-identical to
  `src/hcsmath/` (packaging test confirms); `readonly_tools.py` is not part of
  that copy mechanism and was edited directly as permitted.
- Nothing was committed, pushed, tagged, released, or deployed.
