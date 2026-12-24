# Local ↔ Web Functionality Parity Matrix

- **Base commit:** `7f26e3136796affab161828f5116d8f19ca39f69` (`main`, "P24 + parallel GUI/CLI and Vercel web UX integration")
- **Analysis date:** 2026-12-24 (UTC)
- **Scope:** documentation/analysis only. No code, tests, CI, or other docs were modified; nothing was committed, pushed, tagged, released, or deployed.
- **Method:** direct source inspection of the files listed at the bottom. Every statement below is traceable to those files. Where behavior could not be confirmed from source, it is marked `unverified`.
- **Status vocabulary:** per repo hard rules, `formally_verified` means kernel-checked exact proposition only. Nothing in the browser demo can be `formally_verified` (no Lean kernel in the browser).

## 1. Surfaces compared

| Surface | Entry point | Transport | Source |
|---|---|---|---|
| Local agent CLI | `python -m hcsmath agent {capabilities\|list\|doctor\|call}` | stdio JSON | `src/hcsmath/agent_cli.py` |
| Local HTTP API | `python -m hcsmath serve` (default 127.0.0.1:8765) | loopback HTTP + JSON | `src/hcsmath/api.py` |
| Local MCP server | `python -m hcsmath mcp` | stdio JSON-RPC (protocols 2025-11-25, 2026-07-28) | `src/hcsmath/mcp_server.py` (supplementary) |
| Embedded local cockpit | `GET /` on the local API | self-contained HTML+JS | `src/hcsmath/ui.py` |
| Static browser demo | `web/index.html` (+ `web/demo.js`, Pyodide from CDN) | static hosting (Vercel) + WASM | `web/index.html`, `web/demo.js`, `web/readonly_tools.py` |

Shared tool registry (single source for CLI, HTTP, MCP): `TOOL_REGISTRY` in `src/hcsmath/registry.py` — **12 tools**.
Browser dispatcher: `web/readonly_tools.py` — **4 tools**, loaded into Pyodide by `web/demo.js` and by `web/smoke.mjs` (same file, single source of truth).

## 2. Tool parity matrix (12 registry tools)

Legend: ✅ available · ⚠️ partial/different data source · ❌ unavailable in browser · 🚫 unsafe or impossible to port without a backend.

| # | Tool (registry) | read_only | Local CLI | Local HTTP | MCP | Browser demo | Portability verdict |
|---|---|---|---|---|---|---|---|
| 1 | `list_theorems` | yes | ✅ `agent call` | ✅ `POST /tools/call`, `GET /theorems` | ✅ | ⚠️ static `data.json` corpus explorer (file→count snapshot, **not** the theorem DB) | Portable only as a read-only embedded snapshot; DB-backed listing stays local |
| 2 | `verify_statement` | yes | ✅ | ✅ `POST /verify_statement`, `/tools/call` | ✅ | ⚠️ related browser tools `check_fidelity` + `proposition_hash`; different tool names and response schema | Related parse/fidelity/hash functionality, **not identical API parity**; never a proof in either surface |
| 3 | `audit_lean` | yes | ✅ | ✅ `POST /audit_lean`, `/tools/call` | ✅ | ⚠️ related browser tool `audit_lean_source`; local response also includes `trust_boundary`, browser response includes findings and `formally_verified: false` | Related text-audit functionality, **not identical response schema**; not a kernel |
| 4 | `search_problems` | yes | ✅ | ✅ `/tools/call` | ✅ | ⚠️ client-side filter of `data.json` by **file name**, not title-substring over DB records | Partial; DB search stays local unless a snapshot with records is embedded |
| 5 | `counterexample_search` | yes | ✅ | ✅ `POST /counterexample_search`, `/tools/call` | ✅ | ⚠️ related browser tool `search_counterexample` (same pure-Python engine and bound cap 0..200, but different tool name and response fields) | Related bounded-search functionality, **not identical API parity**; `none_within_bound` is not a proof in both |
| 6 | `counterexample_search_z3` | yes (flag) | ✅ (needs `z3` installed; `agent doctor` reports) | ✅ `/tools/call` | ✅ | ❌ not in `readonly_tools.py` | 🚫 requires a Z3 backend (WASM Z3 not vendored/pinned); stays local-only |
| 7 | `kernel_check` | **no** (spawns Lean) | ✅ | ✅ `POST /kernel_check`, `/tools/call` **rejected** (HTTP `/tools/call` allows read-only only; dedicated route exists) | ✅ | ❌ explicitly rejected — `web/smoke.mjs` asserts `kernel_check` is an unknown tool in the browser dispatcher | 🚫 requires the Lean kernel/toolchain; Lean-in-WASM is experimental and not shipped (see `research/PYODIDE_SPIKE_2026-12-15.md`) |
| 8 | `repl_probe` | **no** | ✅ (needs a REPL built against the toolchain) | ✅ `/tools/call` rejected (not read-only) | ✅ | ❌ | 🚫 requires a live Lean REPL subprocess |
| 9 | `llm_propose` | **no**, open_world | ✅ (local loopback LLM endpoint) | ✅ `/tools/call` rejected (not read-only) | ✅ | ❌ | 🚫 open-world, untrusted network endpoint; unsafe for a static page |
| 10 | `repl_search` | **no** | ✅ | ✅ `/tools/call` rejected (not read-only) | ✅ | ❌ | 🚫 requires a live Lean REPL subprocess |
| 11 | `axiom_audit` | **no** | ✅ | ✅ `POST /axiom_audit`, `/tools/call` rejected (not read-only) | ✅ | ❌ | 🚫 requires kernel check + `#print axioms` via Lean |
| 12 | `ingest_conjecture` | **no**, open_world, writes DB | ✅ | ✅ `/tools/call` rejected (not read-only) | ✅ | ❌ | 🚫 open-world ingestion + DB write; unsafe for a static page |

**Result: the browser demo exposes 4 browser-specific tools. Three have related local counterparts (2, 3, 5), but none of those pairs has an identical tool name and response schema; 1 and 4 are only static-snapshot approximations. There is no identical-API parity claim.**

## 3. HTTP endpoint parity

| Endpoint | Local API (`api.py`) | Static browser demo |
|---|---|---|
| `GET /` (embedded cockpit, `ui.py`) | ✅ | ❌ different page (`web/index.html`); cockpit is local-only |
| `GET /health` | ✅ | ❌ (demo has its own engine-status badge instead) |
| `GET /capabilities` | ✅ (tool schemas + limits) | ⚠️ hardcoded 4-tool `<select>` + `TOOL_ARG_TEMPLATES` in `index.html`/`demo.js`, not derived from the registry |
| `GET /theorems` | ✅ (paginated DB records) | ⚠️ static `data.json` corpus table (file→declaration counts) |
| `GET /attempts/summary` | ✅ | ❌ no attempt log in the static demo |
| `GET /attempts/statements` | ✅ | ❌ |
| `GET /attempts/records` | ✅ | ❌ |
| `GET /attempts/tracker` | ✅ | ⚠️ demo.js has a "Load tracker" button that fetches `/attempts/tracker`; on the deployed static origin this is same-origin to the static host and **fails closed** with an honest "local API not reachable" message. It can only succeed when the page is served same-origin with the local API |
| `GET /evidence` | ✅ (reads fixed repo-relative `web/data.json`) | ⚠️ snapshot view only: the demo renders corpus counts + trust badges from the same file, but does not implement the local `/evidence` JSON endpoint |
| `POST /tools/call` (read-only tools only) | ✅ | ⚠️ related dispatcher `readonly_tools.run_readonly_tool` in Pyodide, but different tool names, only 4 tools, and no identical schema |
| `POST /verify_statement` | ✅ | ⚠️ related UI functionality via `check_fidelity`/`proposition_hash`; no browser HTTP endpoint with the local name/schema |
| `POST /audit_lean` | ✅ | ⚠️ related UI functionality via `audit_lean_source`; no browser HTTP endpoint with the local name/schema |
| `POST /counterexample_search` | ✅ | ⚠️ related UI functionality via `search_counterexample`; no browser HTTP endpoint with the local name/schema |
| `POST /kernel_check` | ✅ | ❌ impossible (no Lean kernel); rejected by dispatcher |
| `POST /axiom_audit` | ✅ | ❌ impossible (no Lean kernel); rejected by dispatcher |

## 4. Explicit lists

### 4.1 Related functionality available locally **and** in the browser (not identical APIs)
- Statement parse + fidelity check + proposition hash (local `verify_statement`; browser `check_fidelity` + `proposition_hash`)
- Lean source **text** audit (local `audit_lean`; browser `audit_lean_source`, with different response fields)
- Bounded brute-force counterexample search (local `counterexample_search`; browser `search_counterexample`, bound 0..200 in both, but different names/schema)
- Corpus/evidence snapshot view (local `GET /evidence` reads `web/data.json`; browser renders the same file without implementing that endpoint)

### 4.2 Available locally, unavailable in the browser
- `list_theorems` / `search_problems` against the live SQLite `TheoremDB` (browser has only the static `data.json` snapshot)
- All `GET /attempts/*` endpoints (attempt log is a local file, `HCSMATH_ATTEMPTS_LOG`; the demo has no log — tracker button fails closed)
- `GET /capabilities` derived live from the registry (browser list is hardcoded)
- `counterexample_search_z3`
- `kernel_check`, `axiom_audit`, `repl_probe`, `repl_search`
- `llm_propose`, `ingest_conjecture`
- MCP stdio server entirely (no browser-native stdio; a streamable-HTTP MCP transport would be new work)
- Embedded cockpit UI (`ui.py`, served at local `GET /`)
- CLI `agent doctor` (reports lean/lake/z3 availability on the local machine)

### 4.3 Unsafe or impossible to port without a Lean kernel / Z3 / Vulkan / CUDA backend
- **Lean kernel dependent (impossible in current browser demo):** `kernel_check`, `axiom_audit`, `repl_probe`, `repl_search`. The Lean toolchain (lean/lake subprocesses) cannot run in the static page; Lean-in-WASM is upstream-experimental and explicitly not shipped (`research/PYODIDE_SPIKE_2026-12-15.md`). `web/smoke.mjs` guards this: `kernel_check` must be rejected as unknown.
- **Z3 dependent:** `counterexample_search_z3`. No Z3 WASM build is vendored or pinned; the tool stays local-only.
- **Local LLM endpoint:** `llm_propose` is `open_world` and talks to an untrusted loopback LLM; porting it to a public static page would expose an untrusted network dependency — not safe.
- **DB-writing / open-world ingestion:** `ingest_conjecture` writes to the theorem DB with external provenance — unsafe for a read-only static page.
- **Vulkan/CUDA:** no registry tool directly exposes GPU compute, but any GPU-backed local inference/search infrastructure (e.g. the loopback LLM behind `llm_propose`) is local-hardware-bound and cannot be reproduced in a browser static demo.
- **MCP stdio transport:** process-bound; not portable to a static page without a new HTTP transport design.

## 5. Honesty and trust-boundary requirements (must be preserved in any browser work)

1. **No `formally_verified` in the browser, ever.** Every browser tool result carries `formally_verified: false` (`web/readonly_tools.py`); only Lean-kernel-checked exact propositions with a clean `#print axioms` audit may be called formally verified (repo hard rule 1).
2. **Fail closed:** if Pyodide/CDN is unreachable or tampered, the demo produces no engine result and shows an error (`web/demo.js` `initEngine` catch; `index.html` 5 s fallback via `__hcsmathDemoLoaded`). There is **no SRI pin** on the dynamic `import()` of Pyodide from `cdn.jsdelivr.net` — a documented, accepted trust-boundary weakness; any change must keep the fail-closed behavior.
3. **Bounded-search honesty:** `none_within_bound` is never a proof; bound capped at 200 in both local registry (`MAX_COUNTEREXAMPLE_BOUND`) and browser dispatcher (`_MAX_BOUND`).
4. **Closed ≠ verified:** campaign/attempt metrics are measurements over logged data, labelled as such in both UIs.
5. **Server-configured paths only:** the attempts log path comes from `HCSMATH_ATTEMPTS_LOG`, never from browser input; `evidence_summary()` reads only the fixed repo-relative `web/data.json`.
6. **Local HTTP hardening (local-only, not reproducible in a static page):** loopback `Host` required, `Origin` check on POST, optional anti-CSRF `X-HCSMath-Token` mode, request/response size caps, bounded concurrency (8) and 30 s deadline (`api.py`).
7. **CI guards that must keep passing for any browser change:** `web/smoke.mjs` (Pyodide engine parity + `kernel_check` rejection) and `web/check_dom.mjs` (honesty strings present, fails-closed paths, DOM regression guards).
8. **Code freshness:** at this commit the `web/py/hcsmath/*.py` files are byte-identical to `src/hcsmath/*.py` (verified with `diff -rq`, excluding `__pycache__`/`*.pyc`). This is mechanically enforced by `tests/test_packaging.py::test_web_engine_copies_match_src` and the `web copy drift` check in `scripts/self_audit.py`. Any future change to `src/` must regenerate the `web/py/` copies with `scripts/build_web_demo.py`.

## 6. Prioritized plan for browser-safe read-only additions

- **P0 — preserve invariants:** keep fail-closed loading, honesty strings, and the `smoke.mjs`/`check_dom.mjs` guards green; keep `kernel_check` and all non-read-only tools rejected in the browser dispatcher.
- **P1 — close the easy parity gaps (pure Python, kernel-free, read-only):**
  1. Keep `proposition_hash` as a first-class selectable browser tool (it is already present in `web/index.html`, `readonly_tools.py`, and `TOOL_ARG_TEMPLATES`).
  2. Add explicitly named compatibility aliases for `verify_statement`, `audit_lean`, and `counterexample_search` in the browser dispatcher, with response fields matched to the local schemas; until then, document them as related functionality rather than identical APIs.
  3. Extend the embedded snapshot: generate `data.json` (or a new snapshot file) with theorem **records** (title/status/hash) so `list_theorems`/`search_problems` become meaningful read-only browser tools over a clearly-labelled static snapshot — never the live DB.
  4. Add a build-time **attempts snapshot** (summary only, labelled "snapshot, not live") if the tracker section should show something on the deployed page; the live `/attempts/*` endpoints remain local-only.
- **P2 — conditional, only with pinned vendored backends:**
  1. `counterexample_search_z3` only if a Z3 WASM build is vendored with integrity pinning and a smoke test; otherwise keep local-only.
  2. A registry-derived `/capabilities` equivalent in the browser (generate the tool list from `readonly_tools.py`, not hardcoded HTML).
- **P3 — explicitly out of scope for the browser:** `kernel_check`, `axiom_audit`, `repl_probe`, `repl_search`, `llm_propose`, `ingest_conjecture`, MCP stdio, the embedded cockpit, and any GPU-backed capability. These remain local-only (EXE / `serve` / `mcp`); the browser must continue to reject them.

## 7. Non-claims (what parity does **not** exist)

- The browser demo is **not** functionally equivalent to the local engine: 4 of 12 tools, no kernel, no Z3, no theorem DB, no attempt log, no MCP, no cockpit.
- The static demo's corpus/trust view is a **snapshot** of `web/data.json`, not live repo or kernel state; its badges are editorial, not kernel verdicts (as the page itself states).
- The "Load tracker" button working requires same-origin hosting with the local API; on the deployed static site it fails closed by design.
- `web/py/hcsmath/` identity with `src/hcsmath/` holds **only at commit `7f26e31`** and is not continuously enforced.

## 8. Files inspected (exact)

Required:
- `src/hcsmath/agent_cli.py`
- `src/hcsmath/api.py`
- `src/hcsmath/registry.py`
- `src/hcsmath/ui.py`
- `web/index.html`
- `web/demo.js`
- `web/readonly_tools.py`
- `web/smoke.mjs`
- `web/check_dom.mjs`

Supplementary (for MCP/data-source context only):
- `src/hcsmath/mcp_server.py` (header/dispatcher, first 80 lines)
- `src/hcsmath/__main__.py` (CLI command grep)
- `web/py/modules.json`, `web/py/hcsmath/` (full-tree `diff -rq` vs `src/hcsmath/` — identical at this commit)
- `web/data.json` (header)
