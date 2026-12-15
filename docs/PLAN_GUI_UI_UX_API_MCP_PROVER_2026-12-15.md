# PLAN — GUI / UI / UX / API / MCP / Skills / Prover (no oracle) / Counter-prover / Anti-hallucination

- Date: 2026-12-15 (checked against sources below on this date)
- Author: Lead agent (Muse main session), per TimFromHCS 2026-12-15
  ("du lead, er helper"); Helper = existing endless-loop agent.
  Note: labels in the Helper's `docs/AGENT_COORDINATION.md` are
  reversed (it calls itself Lead) — substance stays binding, this
  plan + `AGENT_COMMS.md` + issue #1 carry Tim's current naming.
- Status: **plan only.** Nothing here claims a result. `formally_verified`
  keeps the repository meaning (`AGENTS.md` rule 1): exact proposition,
  Lean kernel accepted, no `sorry`/`admit`, no `sorryAx`.

---

## 1. Current state (verified 2026-12-15, local)

| Area | What exists | Evidence |
|---|---|---|
| Lean corpus | Helper claims 159 total at Wave 15 (`STATUS.md`, incl. big-problem partial lemmas; recount by auditor still owed), toolchain `leanprover/lean4:v4.36.0`, Mathlib `v4.36.0` pinned in `lean/lakefile.toml`; plus `src/hcsmath/adversarial.py`, `scripts/make_graphics.py`, `docs/proofs/WAVE1{4,5}_EXPLAINED.md` | `STATUS.md` Wave 14/15; CI green per `STATUS.md` (run 49534107621) |
| Python engine | stdlib only: `translator`, `ast_nodes`, `fidelity`, `counterexample`, `audit`, `db` (SQLite + proposition-hash guard), `experiments`, `agents` (bounded loop), `api` stub | `src/hcsmath/` |
| API | Honestly-labelled foundation stub: stdlib `http.server` + JSON-RPC/MCP-*style* `handle_request`; tools `list_theorems`, `verify_statement`, `audit_lean`, `search_problems`; **no auth/TLS, in-memory DB default** | `src/hcsmath/api.py:1-6` docstring |
| GUI | **None.** Only `scripts/status_page.py` → static `publication/status.html` (deterministic, stdlib, escapes all text, blocks `javascript:` links) | `scripts/status_page.py` |
| Agent loop | `LoopRunner.loop_once`, hard-bounded (`MAX_ITERATIONS=10`), failure = record + continue, checkpoint/recover; stages DISCOVER…TEST (14) | `src/hcsmath/agents.py` |
| Tests | 79 `unittest` tests (Helper, Wave 15); CI: python + lean build + sorry/admit grep | lead-reproduced 2026-12-15 on a1ca611 + encoding fix: 79/79 OK without `PYTHONUTF8`; `/.github/workflows/ci.yml` |
| Bugs found today | Windows cp1252: `scripts/auto_release.py` read Lean files without `encoding=` → 2 test errors. **Fixed in the handoff commit** (all reads/writes now `encoding="utf-8"`); not yet covered by a Windows CI job | `AGENT_COMMS.md` log |

Non-goals carried over from `ROADMAP.md`: no prize-problem claims, no
novelty without a recorded literature search, no paid infra/credentials.

## 2. How the sibling HCS repos do it (pattern-fit, read-only audit)

Sources: public GitHub trees via REST API on 2026-12-15
(`timfromhcs/HCScrypt`, `timfromhcs/HCSInfer`, `timfromhcs/hcs-discovery-studio`),
plus this repo's own `research/DISCOVERY_AUDIT.md` §3–5 (2026-12-15).
Licenses per file still to be checked before copying any code (§7 of the audit).

| Pattern | HCScrypt | HCSInfer | hcs-discovery-studio | Adopt for HCSMath? |
|---|---|---|---|---|
| Layering | crates: `core / cert / store / api / mcp / ui / cli` (one responsibility each) | one control plane over engines | Python backend + `apps/web` frontend | **Yes** — mirror the *layer names* in Python modules: `core` (existing engine), `certify` (kernel/axiom), `store` (`db.py`), `api`, `mcp`, `ui`, `cli` |
| GUI | single static `index.html` in `crates/hcscrypt-ui` | embedded local web UI, `docs/gui.md`, ADR-009 | React+Vite+TS, pages (Library/Runs/Results/Settings/WorkflowEditor), `Layout.tsx`, `ui.tsx`, `theme.tsx`, light/dark/narrow screenshots | **Yes, staged** — Phase 1: single-file static UI served by the API process (HCScrypt/HCSInfer style, zero build step, fits stdlib rule). Phase 2 (only if justified): React app under `apps/web/` |
| API+MCP | `hcscrypt-api`, `hcscrypt-mcp` crates | HTTP API + MCP stdio, `docs/api.md`, `docs/mcp.md`, ADR-007 (security) | versioned API, typed client `api/client.ts` + `types.ts` | **Yes** — one tool registry feeding HTTP JSON-RPC **and** real MCP stdio (§5) |
| Verification | certificate verifier **recomputes**, ignores stored booleans (`hcscrypt-cert`) | doctor command, evidence folders `docs/test-evidence/` | validation protocol, provenance-first pages | **Yes** — kernel re-check recomputes everything; GUI badges derive from evidence objects, never from stored text (§7) |
| Agent ops | big `AGENTS.md` master spec | `docs/roadmap/HANDOFF_NEXT_AGENT.md`, ADRs in `docs/decisions/` | `docs/engineering/AGENT_LOG.md`, `docs/ops/HOURLY_LOOP.md` | **Yes** — `AGENT_COMMS.md` (handoff/lease), ADR per big decision, agent log = comms log |
| Tests | CI + Lean workflow | `ctest` evidence red/green pairs kept in repo | Playwright e2e incl. `a11y.spec.ts`, offline spec, visual QA scripts | **Yes** — keep red/green evidence for fixes; add Playwright+axe when GUI lands (§8) |
| Do not copy | RSA core, Vulkan bridge | Vulkan/inference engines | chemistry domain code | Keep HCSMath stdlib-only core; no build coupling to HCSUDA/GPU |

## 3. GUI / UI / UX design (Phase 1: embedded static UI)

Serve from the existing API process (`src/hcsmath/api.py` extended, or a
narrow `ui.py`): `GET /` → one self-contained HTML file (inline CSS/JS,
no CDN, works offline — matches the local-first stance of all sibling
repos). No new Python dependencies.

Pages (single-page app, hash routes — same shape as discovery-studio):

1. **Dashboard** — corpus counts, last kernel-check evidence, CI status,
   agent heartbeat/lease (from `AGENT_COMMS.md` head block), open blockers.
   Every number links to its evidence object (§7).
2. **Theorems** — library over `TheoremDB`: title, status badge, proposition
   hash, search. Badge logic is *derived*: `formally_verified` shown only
   when the evidence object has kernel exit 0 + axioms clean + hash match.
3. **Statement check** — input (natural-language subset or Lean subset) →
   parse → Lean statement → fidelity diff (reuse `check_fidelity`).
   Explicit banner: “Parse/fidelity only — not a proof.” (wording already
   in `api.py:_verify_statement`).
4. **Prover run** — pick a statement, run the tactic ladder (§6), show each
   attempt: tactic, timeout, kernel exit code, `#print axioms` output.
   Failed attempts stay visible (evidence, not embarrassment).
5. **Counter-prover** — bounded search / Z3 backend (§6): bound, seed,
   assignments checked, counterexample if found (re-evaluated live), else
   `none_within_bound` — never “true”.
6. **Audit** — paste/upload Lean source → `audit_lean_source` findings +
   trust-boundary report; `sorry/admit/axiom/unsafe/native_decide` flagged.
7. **Agent loop** — stage table (same 14 `STAGES`), last `LoopReport`,
   checkpoint status; read-only in Phase 1 (controls Phase 2, behind lease).

UX rules (durable, sibling-consistent):

- Local-first: binds `127.0.0.1` only; works with no network; offline test required.
- Status is never colour-only: icon + text label (`formally_verified`,
  `pending_verification`, `claimed / unverified`, `conjecture`, `blocked`).
- Light + dark themes, narrow/phone layout (discovery-studio keeps
  `*-narrow.png` screenshots — we do the same before calling GUI done).
- Accessibility target **WCAG 2.2 AA**: semantic landmarks, focus-visible,
  keyboard-operable controls, `prefers-reduced-motion`. Test with
  Playwright + `@axe-core/playwright` (official Playwright a11y docs).
- Language: repo docs English; UI chrome English, human reports may be German.
- No claim upgrading anywhere: the UI cannot promote a status; only the
  `db.py` guard + kernel evidence can (existing `_guard`, `src/hcsmath/db.py:64-72`).

## 4. API design (versioned, one registry)

Keep the current honest stub shape, harden it in slices:

- `GET /health`, `GET /theorems`, `POST /verify_statement`, `POST /audit_lean` (existing).
- Add `/api/v1/...` aliases; keep JSON-RPC 2.0 `handle_request` as the
  canonical dispatch so HTTP, MCP and CLI share **one tool registry**
  (`TOOL_REGISTRY: name → (handler, input_schema, output_schema, annotations)`).
- New tools: `kernel_check` (§6), `axiom_audit`, `counterexample_search`,
  `search_problems` (existing), `list_runs`, `get_evidence`, `mathlib_search`
  (local index first; Loogle-style pattern search only as a documented
  external lookup, result labelled with source+date).
- Every response is an **evidence object** (§7), machine-readable, with
  `status` from the fixed vocabulary — no free-text verdicts.
- Security (ADR-007 pattern from HCSInfer): loopback bind by default,
  optional bearer token env var, request-size cap, subprocess timeouts,
  no shell interpolation (argv lists only), audit log line per call.

## 5. MCP design (real protocol, not “MCP-style”)

Target: MCP spec **2025-11-25** (stable; transports doc: stdio = client
launches server as subprocess, newline-delimited JSON-RPC, nothing but
protocol messages on stdout). Later revisions exist (2026-07-28 RC per
search results) — pin the negotiated version in `tools/list` output and
re-check before release; do not chase RCs in the corpus path.

- New module `src/hcsmath/mcp_server.py`: stdio server, `initialize`
  handshake, `tools/list`, `tools/call`; maps 1:1 onto the §4 registry.
- Tool annotations honest per spec practice: read-only tools
  (`readOnlyHint: true`) vs process-spawning tools (`kernel_check`,
  `counterexample_search` → not read-only, `destructiveHint: false`).
- Structured tool output (MCP 2025-06-18+): return the §7 evidence object
  as structured content **plus** a short text summary. The text never
  upgrades the structured status.
- **No-oracle rule (hard):** no MCP tool returns a truth verdict from a
  model. `kernel_check` returns only what the Lean kernel did. Tools that
  spawn Lean run with pinned toolchain, temp dir, timeout, and capture
  stdout/stderr/exit code into evidence.
- Client config example in README (OpenCode/Claude-style `mcpServers`
  stdio entry) once the server passes contract tests (§8).

## 6. Prover (no oracle) + Counter-prover

### Prover pipeline (deterministic ladder, kernel decides)

```
statement ─▶ fidelity check (hash must match DB record)
          ─▶ premise search: local Mathlib index (exact? / grep over
             pinned Mathlib checkout), results cited with file+line
          ─▶ tactic ladder in isolated temp file, each rung timed:
             decide (small) · omega · grind · aesop · simp [*] · exact <premise>
          ─▶ candidate accepted ONLY if: `lake env lean` exit 0 in a clean
             temp project copy AND `#print axioms` ⊆ {propext,
             Classical.choice, Quot.sound} AND no sorry/admit tokens
          ─▶ evidence object written; db._guard re-checks hash before
             status may become formally_verified
```

- Rung order and timeouts are config, recorded per run. A rung that
  times out is evidence (“grind ≥30s, no result”), not failure of the theorem.
- Programmatic Lean access: start with stdlib subprocess to the pinned
  `lean`/`lake` (already the CI path). Evaluate behind an adapter
  interface, in this order, each with version pin + licence check:
  official REPL (`leanprover-community/repl`) → LeanInteract (Python
  wrapper over REPL) → Pantograph (machine-to-machine Lean 4 interface)
  → LeanDojo-v2 (gym-like state/tactic loop; original LeanDojo is
  deprecated upstream, v2 is the successor — verify pin before use).
  The adapter must never bypass the final clean-kernel re-check.
- LLM involvement, if any: may *propose* tactic scripts/premises.
  Proposals are untrusted input; only the kernel gate above accepts.
  This is the “no oracle” rule: **no model is ever the verifier.**

### Counter-prover (adversarial by design)

- Existing bounded brute force (`counterexample.py`, Nat semantics match
  Lean incl. truncated subtraction, `0|0`) stays the deterministic base;
  result vocabulary stays `counterexample_found | none_within_bound`.
- Add Z3 backend (optional dependency, off by default): encode the same
  AST, pinned `random_seed`, model output is **re-evaluated by the Python
  evaluator** (CQ-HECS certificate pattern: recompute, never trust the
  stored/solver boolean). Timeout = `unknown`, never “true”.
- Property-based generation for translator/evaluator agreement
  (Hypothesis-style shrinking once §8 lands): random ASTs, assert
  parse→Lean→reparse hash equality or a reported fidelity diff.
- Mutation suite (proves the gates have teeth): seeded false statements
  (swapped quantifier/operator/bound, `∀`→`∃`, `<`→`≤`) must be
  refuted or stay unverified; a mutation that slips through fidelity or
  audit fails CI. This is the anti-hallucination test for our own guards.

## 7. Anti-hallucination (evidence objects everywhere)

One schema, used by DB, API, MCP, GUI and publication artifacts:

```json
{
  "claim": "theorem <name> …",
  "status": "formally_verified | pending_verification | claimed / unverified | conjecture | blocked | refuted",
  "proposition_hash": "…",
  "source": "primary URL or path",
  "date_checked": "2026-12-15",
  "command": ["lake", "env", "lean", "…"],
  "exit_code": 0,
  "stdout_sha256": "…", "axioms": ["propext", "Classical.choice", "Quot.sound"],
  "agent": "lead|helper|auditor:<id>"
}
```

Rules:

- GUI/API/MCP render status **only** from evidence objects; editing text
  cannot upgrade a badge (extends the existing `db.py` hash guard to the UI).
- Citations: every external fact carries source + date checked
  (`AGENTS.md` convention); a checker script fetches cited URLs and
  flags dead/changed sources into `STATUS.md` blockers (self-healing §9).
- Novelty defaults to `unverified` until a per-target literature report
  exists in `research/` (ROADMAP Wave 5 exit criterion).
- **LLM-as-judge is forbidden as a verifier.** It may summarise evidence;
  it may not create or upgrade it. (Search note: judge-based hallucination
  detection is itself unreliable — kernel/simulator recomputation is our judge.)
- Fail-closed defaults everywhere (CQ-HECS pattern): parse error,
  timeout, missing file → `pending_verification`/`blocked`, never success.

## 8. Tests (pyramid + gates)

Current: 69 unit tests (stdlib `unittest`), CI = python + lean + sorry-grep.

| Layer | Add | Gate |
|---|---|---|
| Unit (existing) | keep; add encoding regression (Windows cp1252 run) | CI ubuntu + new windows job |
| Property-based | Hypothesis dev-dependency: AST generators, translator round-trip, audit blanking (comments/strings), DB guard fuzz, evaluator vs brute-force agreement | shrinked counterexamples committed as regression tests |
| Mutation | §6 mutation suite for fidelity/audit/db guards | must catch 100% of seeded mutations |
| Kernel corpus | golden files: known-true (must verify), known-false (must not verify), sorry-injection (must be caught by audit+CI grep) | local `lake env lean` + CI |
| API/MCP contract | registry schema tests; MCP stdio handshake test (spawn server, `initialize`, `tools/list`, one `tools/call` per transport) | no network in tests (in-process transport) |
| GUI e2e/a11y | Playwright + axe-core WCAG scan, offline spec, light/dark/narrow screenshots (discovery-studio pattern) | axe violations = CI fail |
| Adversarial review | Auditor role re-runs slice + spot-checks citations (author ≠ auditor) | recorded in `AGENT_COMMS.md` log |

Not weakening tests to get green (`AGENTS.md` roles table) — a red gate
becomes a blocker entry after ≤3 fix attempts, per rule 7.

## 9. Self-healing loop for agents (bounded, leased, honest)

Exists today: `LoopRunner` (bounded ≤10 iterations, record+continue,
checkpoint/recover with RUNNING→PENDING reset), CI cancel-in-progress
(group `ci-ref`) so a 3-minute loop cannot pile up runs.

Add, in order:

1. **Lease protocol** (`AGENT_COMMS.md` §Lease): one writer to `main`
   per round, 15-min leases, own-branch work otherwise. This is what
   makes *two* endless agents safe instead of colliding.
2. **Triage taxonomy** mapped to blockers in `STATUS.md`:
   `build | test | pin | stale-status | citation-dead | kernel-timeout`.
   Each failure writes evidence + becomes a task or a blocker; after
   3 failed fix attempts on a slice → `blocked` with the exact decision
   needed from TimFromHCS (AGENTS rule 7). Never fake green.
3. **Stale-status sweep**: nightly (in-loop) script compares
   `STATUS.md`/`VERIFIED_RESULTS.md` claims against recount commands
   (theorem count, test count, CI run ids) and files discrepancies.
   Today’s cp1252 bug is exactly this class — found by running tests,
   fixed, regression test owed (§8).
4. **Pin watcher**: toolchain/Mathlib pin changes go through a slice
   with full `lake build` evidence before merge (existing blocker #1 pattern).
5. **Ping cadence**: the Helper (endless) loop runs every 3 min
   (per `STATUS.md` + issue #1). The Lead session additionally sets a
   **2-minute ping automation** (OpenCode automation → prompt to this
   session) that: fetches `origin`, reads `AGENT_COMMS.md` heartbeat
   + issue #1, reviews/tests new Helper pushes, claims the next lead
   slice in issue #1, and yields while a Helper `main` push/lease is
   fresh. The ping is a reminder to continue, **not** a licence to
   push recklessly: lease + claim-in-issue + one-bundled-commit-per-
   slice rules still apply every time (contract rules 1–4).

## 10. Skills (OpenCode `SKILL.md` per role)

Pattern follows sibling repos (`skills/*/SKILL.md` in HCSUDA) and the
OpenCode skills format (frontmatter `name`+`description`, loaded on
demand). One skill per role in `AGENTS.md`; skills encode gates, they
do not replace them:

| Skill | Trigger | Hard gates inside |
|---|---|---|
| `hcsmath-fidelity` | formalizing any statement | verbatim source + date in log first; hash recorded |
| `hcsmath-prover` | attempting a proof | tactic ladder §6; kernel+axioms evidence only |
| `hcsmath-counterprover` | checking a conjecture | bounded/Z3 search; `none_within_bound` wording mandatory |
| `hcsmath-auditor` | reviewing a slice (≠ author) | rebuild + grep + citation spot-check; red/green evidence kept |
| `hcsmath-literature` | novelty/status checks | primary sources, date checked, `unverified` default |
| `hcsmath-publisher` | artifacts/releases | manifest SHA-256; human approval before publish (AGENTS rule 4) |

## 11. Execution order (slices, each independently mergeable)

1. ✅ **This handoff**: `AGENT_COMMS.md` + this plan + `auto_release.py`
   UTF-8 fix; push on `agent/helper-handoff`; Tim tells the Helper
   agent (branch + paths; contract + issue #1 already exist, labels
   to be flipped by Helper per Tim's decision). Lead comments claim +
   SHAs in issue #1. Tim enables Discussions (Settings toggle) →
   Lead posts pinned handoff discussion linking both files; until
   then issue #1 is the channel.
2. Windows CI job (cp1252 regression) + encoding sweep in `src/`/`scripts/`
   (one slice, claimed in issue #1).
3. Tool registry refactor in `api.py` (no behaviour change; contract tests).
4. Real MCP stdio server + handshake contract test; README client config.
5. `kernel_check` + `axiom_audit` tools (subprocess, timeouts, evidence objects).
6. GUI Phase 1 (static single-file UI over the registry) + Playwright/axe.
7. Counter-prover Z3 backend (optional) + mutation suite in CI.
8. Hypothesis property tests; REPL/Pantograph adapter evaluation spike
   (report in `research/`, no corpus-path adoption without pin+licence check).
9. ADR for each adopted decision (`docs/decisions/ADR-0xx-*.md`, HCSInfer pattern).

## 12. Sources (checked 2026-12-15)

- Repo state: local files cited inline; GitHub REST
  `GET /repos/timfromhcs/HCSMath-Research-Engine` (`has_discussions: false`,
  default branch `main`, MIT).
- Sibling repos: GitHub REST trees for `HCScrypt` (`crates/hcscrypt-{api,mcp,ui,cert,…}`),
  `HCSInfer` (`docs/gui.md`, `docs/mcp.md`, ADR-007/009, `docs/test-evidence/`),
  `hcs-discovery-studio` (`apps/web` pages, `a11y.spec.ts`, `docs/ops/HOURLY_LOOP.md`).
- MCP: specification 2025-11-25 + transports (stdio) —
  <https://modelcontextprotocol.io/specification/2025-11-25/basic/transports>;
  2026-07-28 RC noted via search, not adopted.
- Lean automation: Lean Reference (grind, tactic reference) —
  <https://lean-lang.org/doc/reference/latest/>; Aesop repo (white-box proof search).
- Lean programmatic interfaces: REPL (`leanprover-community/repl`),
  LeanInteract, Pantograph (arXiv:2410.16429 / Stanford PDF), LeanDojo-v2
  (original deprecated upstream — pin v2 only after verification).
- Testing: Hypothesis docs (<https://hypothesis.readthedocs.io/>);
  Playwright accessibility testing + axe-core (<https://playwright.dev/docs/accessibility-testing>);
  WCAG 2.2 (<https://www.w3.org/TR/WCAG22/>).
- Counterexample/SMT: Z3 (Microsoft Research; `random_seed` parameter in Z3 guide).
- Discussions: GitHub GraphQL discussions guide + community reports that
  enablement is a settings toggle (no public API field found) —
  <https://docs.github.com/en/graphql/guides/using-the-graphql-api-for-discussions>.
- OpenCode: skills + automations docs (<https://opencode.ai/docs/skills/>).
- Anti-hallucination stance: kernel/certificate recomputation over
  LLM-as-judge (judge unreliability noted in 2025 hallucination-detection
  literature, e.g. Datadog/arXiv surveys found via search 2026-12-15);
  project rule remains `AGENTS.md` rule 1 regardless.

*Unverified until re-checked at slice time: exact REPL/Pantograph/LeanDojo-v2
version pins and licences; MCP 2026-07-28 changes; Loogle availability terms.*
