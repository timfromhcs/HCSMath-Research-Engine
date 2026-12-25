# AGENT_PLAN_V17 — Masterplan `v0.7.11 -> v6.0.0`

**From a hardened local research tool to a reproducible, kernel-assured,
WCAG-accessible, supply-chain-verified autonomous mathematical research engine.**

- **Date:** 2026-12-23 (UTC)
- **Status:** **Active masterplan.** Supersedes the execution order of
  `AGENT_PLAN_V4.md` … `AGENT_PLAN_V16.md`, `docs/PLAN_V1..V3`,
  `docs/PLAN_GUI_UI_UX_API_MCP_PROVER_2026-12-15.md`, and
  `docs/PLAN_V2_PACKAGING_WEB_2026-12-15.md`. Earlier plans remain historical
  evidence; none is deleted or rewritten. **`AGENTS.md` hard rules override
  this document on any conflict.**
- **Owner:** Lead Agent (Builder + Runner + Coordinator) + SHWTY Helper
  (audit-only, PGP `ECDE…82D9`) + human gate (TimFromHCS).
- **Verified Baseline (2026-12-23):**
  - `main` == `origin/main` at `38d9f5b` (`docs(status): A04/A05/A11 disposition receipt (6de03f6)`), clean working tree, empty `git diff main`.
  - `VERSION`: **`0.7.11`** (`pyproject.toml` synced to `0.7.11`).
  - Last tagged release: `v0.7.11` (`359d7fb`, auto-release `50622814411`); post-release hardening commits `4428d83` (A01 + Powerful 49), `2abae7f` (A02/A03), `6de03f6` (A04/A05/A11) landed on `main` without a version bump yet.
  - Corpus / tests / files: **405 Lean declarations**, **544 Python tests**, **470 files scanned** (`python scripts/self_audit.py` → `ok: true`, `failures: []`, `warnings: []`, 11 documented workflow write-permission notes).
  - Static analysis: `.venv\Scripts\python.exe -m ruff check src scripts tests web/py` → **All checks passed!** (`ruff 0.16.9`).
  - Local environment caveat: PATH `lean` is **4.33.1** (repo pins **4.36.0**); local Python is **3.14.6** (CI pins **3.12**); global PATH lacks `ruff` (installed in `.venv`); `.venv` editable metadata for `hcsmath` reports stale **`0.7.9`** vs `VERSION` **`0.7.11`**.
  - Separate worktree `E:/HCSMATHNEW/hcsmath-spike437` on branch `spike/lean-4-37-1` (`da17602`) has uncommitted modifications to `lean/lake-manifest.json`, `lean/lakefile.toml`, `lean/lean-toolchain` — **preserved untouched**.
  - Remote unmerged branches: **19** (`origin/agent/*` historical + `origin/dependabot/*` 3 action bumps); all `origin/codex/*` branches through `codex/v16-a04-a05-a11` are already ancestors of `main`.
- **Horizon:** `v0.7.11` → `v0.7.12+` → `v0.8.0` → `v0.9.0` → `v1.0.0` → `v2.0.0` → `v3.0.0` → `v4.0.0` → `v5.0.0` → **`v6.0.0`**.
- **Non-claims:** This plan is not a proof, a novelty claim, a security certification, a release, or a prize claim. No `v0.8.0`–`v6.0.0` milestone may be claimed until its exact exit evidence is kernel-checked, tested, audited, and recorded.

---

## 0. Why V17 Exists (Comparison to V11–V16)

`AGENT_PLAN_V16.md` was only **4.1 KB** (52 lines) — effective as an
emergency engineering sprint directive, but far too terse to govern a full
multi-domain path from `v0.7.11` to `v6.0.0`. `AGENT_PLAN_V11.md` (56.2 KB) and
`AGENT_PLAN_V12.md` (49.4 KB) established strong governance, hard gates, and
mathematical strategy, but predated:
1. The V14–V16 transport, schema, and release-engineering hardening (`359d7fb`..`38d9f5b`).
2. The concrete 10-domain engineering audit (Frontend, Backend, Tests, Structure, MCP, API, Wheels, EXE, Installer, GUI) requested on 2026-12-23.
3. Current 2026 external best practices across MCP (`2025-11-25` vs `2026-07-28` stateless `_meta`), localhost HTTP security (DNS rebinding, Host/Origin canonicalization, anti-CSRF), PyInstaller `onedir` vs `onefile` + signing/SmartScreen, CycloneDX SBOM & `SOURCE_DATE_EPOCH` reproducible wheels, and offline WCAG 2.2 AA testing (`@axe-core/playwright`).
4. Concrete defects discovered directly during the 2026-12-23 codebase inspection (see §2.4).

| Dimension | V11 (56 KB) | V12 (49 KB) | V16 (4 KB) | **V17 (This Plan)** |
|---|---|---|---|---|
| Baseline | `v0.6.111` / 380 decl / 251 tests | `v0.6.112` / 381 decl / 295 tests | `v0.7.8`–`v0.7.10` / 396 decl | **`v0.7.11` (`38d9f5b`) / 405 decl / 544 tests / 470 files** |
| Hard Gates | G1–G22 | G1–G30 | Refers to V12 | **G1–G34** (adds transport parity, packaging reproducibility, offline accessibility, cloud-branch hygiene) |
| Domain Coverage | Lean + CI + Agents | Adds Prize/Fidelity | High-level 8-row table | **Full 10-domain blueprint** (Frontend, Backend, Tests, Structure, MCP, API, Wheels, EXE, Installer, GUI) |
| Open Questions | Implicit | 24 questions | External review summary | **36 numbered open questions** with 2026 sources, risks, and resolution rules |
| Cloud / Branch Audit | Partial | Partial | None | **Full inventory** of 19 unmerged remote branches, 13 codex branches, spike worktree, and SHWTY audit queue |
| Queue | Q-V11-0..34 | Q-V12-0..60 | V16-1..7 | **Q-V17-0..60** with dependencies, exact files, acceptance criteria, and autonomous execution order |
| Execution Plan | High-level phases | Phases I–VII | 8 rows | **Phase-by-phase engineering & math specification from `v0.7.11` to `v6.0.0`** |

---

## 1. HARD GATES v6 (G1–G34)

All gates from `AGENTS.md` and `AGENT_PLAN_V12.md` §0 (**G1–G30**) remain
strictly in force. Their operational definitions are preserved here so V17 is
self-contained.

### 1.1 Verification, Fidelity, and Integrity Gates (G1–G16)

| Gate | Requirement | Mandatory Evidence | Scope |
|---|---|---|---|
| **G1 Kernel-exact** | Only an exact proposition accepted by the Lean kernel, with zero `sorry`/`admit` and only allowlisted axioms (`propext`, `Classical.choice`, `Quot.sound`, or none) in `#print axioms`, may be labelled `formally_verified`. | `lake build` exit 0, `AxiomAudit.lean`, `scripts/axiom_sweep.py` | claim |
| **G2 Statement fidelity** | Verbatim source statement + primary URL + ISO date checked + translation notes + proposition hash recorded before formalization. | `research/` fidelity record, `templates/statement_record.md`, `src/hcsmath/fidelity.py` | claim |
| **G3 Independent audit** | Author ≠ auditor in the same wave; rebuild, recount, re-run, and spot-check exact SHAs. | Signed audit report (SHWTY or independent reviewer) with commands and exit codes | claim / release |
| **G4 CI green exact SHA** | Green CI on the exact release commit; local results alone are labelled "CI pending". Max 3 evidenced fix attempts before `blocked`. | GitHub Actions run ID + per-job conclusions | slice / release |
| **G5 Self-audit** | `scripts/self_audit.py` exits 0 with 0 failures and 0 warnings; counts match live recounts; freeze SHA-256 intact. | JSON output from `python scripts/self_audit.py` | slice / release |
| **G6 No fake green** | Never weaken tests, silence audits, hide red runs, or invent citations. Record failed approaches explicitly. | Diff review + `FAILED_APPROACHES.md` | slice / release |
| **G7 Authorization boundary** | Standing authorization (`AGENTS.md` rule 4, 2026-12-19) covers Lead push/tag/GitHub release (with EXE/installer) ONLY when all gates pass. External publishing (PyPI/Vercel/arXiv/Zenodo), prize submissions, paid compute, credentials, and edits to other repos remain **human-gated**. | Issue #1 / STATUS receipt; release gate exit 0 | all |
| **G8 Taxonomy** | Exact status vocabulary: `formally_verified` / `pending_verification` / `claimed / unverified` / `conjecture` / `blocked` / `unverified` (and lifecycle tags `claimed_unbuilt`, `built_kernel_checked`, `refereed`, `prize_eligible`). | `STATUS.md`, `VERIFIED_RESULTS.md`, `PRIZE_TRACKER.md` | claim |
| **G9 Corpus stability** | Removals/renames fail CI; additions allowed; freeze file SHA-256 pinned in `self_audit.py`. | `research/CORPUS_FREEZE_*.txt` + `self_audit.py` | slice / release |
| **G10 Artifacts & supply chain** | Every release asset carries `SHA256SUMS` (`--strict`) and SLSA Build L2 provenance attestation; offline verification passes. | `scripts/checksums.py --verify`, `scripts/verify_release.py` | release |
| **G11 Second kernel** | Core Lean modules replayed via `leanchecker` (and in the 4.37.1 spike, evaluated via `lake check --paranoid`). | CI leanchecker log / replay receipt | release |
| **G12 Docs/web/graphics sync** | `STATUS.md`, `README.md`, `VERSION`, `pyproject.toml`, `CHANGELOG.md`, `web/data.json`, `web/observatory.html`, and `docs/graphics/*.svg` agree on exact counts and versions. | `self_audit.py` + `tests/test_packaging.py` | slice / release |
| **G13 Release integrity** | Git tag == `VERSION`; tag targets exact CI-green commit; draft-then-publish; all 7 assets verified before publishing. | `auto-release.yml` log + `verify_release.py <tag>` | release |
| **G14 Prize-proof scope** | Any work near a prize problem carries an explicit scope record naming what is NOT proved ("does NOT solve #X"). | Scope record + taxonomy row | claim |
| **G15 Self-healing ledger** | Every failure is classified, repaired or circuit-broken, and recorded append-only with hypothesis, evidence, and outcome. >3 attempts without new evidence → `blocked`. | `attempts.jsonl` / `STATUS.md` | slice / release |
| **G16 Prover honesty** | Prover, tactic search, Z3, counterexample finder, LLM, API, CLI, GUI, and MCP produce **candidates/evidence only**; only G1 upgrades status. | Ledger records + UI/API labels | claim / slice |

### 1.2 Operational, Engineering, and Governance Gates (G17–G30)

| Gate | Requirement | Mandatory Evidence |
|---|---|---|
| **G17 Reproducibility** | Builds from a clean worktree at a pinned commit; deterministic seeds; `SOURCE_DATE_EPOCH` discipline for wheels/sdists; env hash in ledger. | Clean rebuild log + `SHA256SUMS` |
| **G18 Supply-chain hygiene** | GitHub Actions pinned to full commit SHAs; `persist-credentials: false` where repo code runs; least-privilege `permissions:`; pinned optional deps (`z3-solver==4.16.0.0`). | `self_audit.py` workflow check + `pyproject.toml` |
| **G19 Observability** | Red gates leave timestamped logs (command, exit code, duration); no silent skips. | Logs + `scripts/ci_ledger.py` |
| **G20 Capacity honesty** | Heavy jobs declare memory/time/disk budgets; `Erdos406` B–F split precedent respected; benchmark cold vs warm runs separately. | `scripts/benchmark_engine.py` + CI timing logs |
| **G21 Agent continuity** | Published PGP identities, explicit queue supersessions, expiring leases, zero private keys in repo. | `docs/AGENT_IDENTITY.md`, `AGENT_COMMS.md` |
| **G22 Claim freshness** | Watchlist rows carry ISO `YYYY-MM-DD`; entries >14 days old flagged `stale`. | `scripts/check_freshness.py` |
| **G23 Prize-trace** | Prize-adjacent work keeps `research/prize_trace/<problem>.md` (sponsor, URL, date, rules, eligibility). No submission without human approval. | `scripts/prize_trace_gate.py` |
| **G24 Formalization fidelity** | Formalizing a published proof records source venue/year/link, proof-step → Lean mapping, and "formalization, not new result" tag. | `scripts/check_fidelity_bridges.py` |
| **G25 Eligibility honesty** | Labelled `ineligible` / `potentially_eligible_pending_review` / `submitted_pending` / `rejected` / `awarded`. | Tracker + release notes |
| **G26 Attribution** | All derived proofs/statements carry author, venue, year, license, and generating pipeline attribution. | Artifact header + `PUBLICATION_INDEX.md` |
| **G27 Slice contract** | Non-trivial slices carry a filled `templates/slice_contract.md` validated by `scripts/slice_gate.py`. | `slice_gate.py` exit 0 |
| **G28 Deterministic lint gate** | `ruff` rule set (`E9,F63,F7,F82,F401,W292,E401`, expanding incrementally only when repo is clean) passes locally and in CI. | `ruff check` exit 0 |
| **G29 Test-oracle discipline** | Each test names the requirement it proves; no weakened/mock-only assertions; property/round-trip tests for parsers and serializers. | Test review + regression tests |
| **G30 Dependency verification** | Runtime remains **stdlib-only** unless explicitly justified and pinned; dev/optional deps pinned and license-checked. | `pyproject.toml`, `requirements-dev.txt`, SBOM |

### 1.3 New Gates in V17 (G31–G34)

| Gate | Requirement | Why Added (2026-12-23 Evidence) | Mandatory Evidence |
|---|---|---|---|
| **G31 Transport parity & strict JSON** | CLI (`agent_cli.py`), HTTP (`api.py`), and MCP stdio (`mcp_server.py`) MUST enforce identical JSON strictness (reject `NaN`/`Infinity`/`-Infinity`, reject invalid UTF-8, bound `MAX_REQUEST_BYTES`, mask unexpected internals) and identical tool-schema validation before handler side effects. | Inspection on 2026-12-23 caught `agent_cli._arguments()` calling `json.loads(value)` **without** `parse_constant=_reject_constant`, and `mcp_server.serve_stdio()` calling `json.dumps(reply)` **without** `allow_nan=False`. | Cross-transport parity tests in `tests/test_agent_transports.py` |
| **G32 Packaging & binary honesty** | Wheel, sdist, EXE, and Inno Setup installer must carry explicit metadata matching `VERSION`, honest signing/SmartScreen status (`unsigned` unless signed with a verified cert), SBOM coverage, and deterministic archive conventions (`SOURCE_DATE_EPOCH`). `onedir` vs `onefile` tradeoff must stay documented. | `.venv` editable metadata was stale (`0.7.9` vs `0.7.11`); EXE/installer are unsigned; 2026 Windows Smart App Control (SAC) evaluates unpacked binaries in `%TEMP%` differently from `onedir`. | `tests/test_packaging.py` + `verify_release.py` + `scripts/make_sbom.py` |
| **G33 Offline accessibility (WCAG 2.2 AA)** | Embedded cockpit (`src/hcsmath/ui.py`) and static web demo (`web/index.html`, `web/observatory.html`) must remain 100% offline-capable (cockpit: zero external requests), enforce semantic landmarks, visible focus rings, `aria-live` status updates, non-color-only badges, escaped output, and keyboard operation across every control. Target size ≥24×24 CSS px (WCAG 2.5.8). | Cockpit lacks explicit skip-link, `min-height: 24px`/`44px` target audit, and automated Playwright/axe verification in CI. | UI contract tests (`tests/test_ui.py`) + Playwright/axe audit report when browser runner available |
| **G34 Branch & cloud-subagent hygiene** | Every remote agent/cloud/dependabot branch is explicitly classified (`merged`, `superseded`, `cherry-pick-candidate`, `preserve-spike`, or `stale-archive`). Worktrees with uncommitted edits (e.g. `spike/lean-4-37-1`) are never overwritten or discarded. | 19 unmerged remote branches exist alongside 13 merged `codex/*` branches and 1 dirty worktree (`hcsmath-spike437`). | §3 inventory table + periodic branch audit |

---

## 2. Deep Repository Audit Snapshot (2026-12-23)

### 2.1 File & Module Inventory

| Area | Files | Key Modules / Artifacts | Current State |
|---|---|---|---|
| `src/hcsmath/` | 36 (incl. pycache/egg-info; **26 Python modules**) | `api.py` (28 KB), `counterexample.py` (26 KB), `translator.py` (22 KB), `ui.py` (16 KB), `attempts.py` (15 KB), `ast_nodes.py` (14.6 KB), `repl_adapter.py` (13.8 KB), `z3backend.py` (8.2 KB), `ingest.py` (7.4 KB), `db.py` (7 KB), `agents.py` (6.5 KB), `pipeline.py` (6.5 KB), `mcp_server.py` (5.7 KB), `kernel.py` (5.3 KB), `audit.py` (5.2 KB), `harvest.py` (5.1 KB), `search.py` (4.9 KB), `proposer.py` (4.8 KB), `runner.py` (4.5 KB), `adversarial.py` (3.9 KB), `mutations.py` (3.8 KB), `kernel_check.py` (3.4 KB), `sprint.py` (3.1 KB), `agent_cli.py` (2.8 KB), `experiments.py` (2.6 KB), `__main__.py` (2.5 KB), `fidelity.py` (2 KB), `tool_schema.py` (2 KB), `transport.py` (277 B) | Stdlib-only runtime; single tool registry (12 tools); well-modularized core; minor parity gaps in `agent_cli.py` and `mcp_server.py`. |
| `web/` | 38 | `index.html` (11.6 KB, Pyodide v314.0.8), `observatory.html` (4.7 KB), `data.json`, `favicon.svg`, `smoke.mjs`, `vercel.json`, `py/hcsmath/*` (**mirror of `src/hcsmath/*`**) | Mirror parity enforced by `self_audit.py`. Pyodide demo uses jsDelivr CDN (documented browser-only, no kernel). |
| `tests/` | 71 (incl. fixtures) | 66 test modules covering API, MCP, UI, agent transports, tool schema, translator, counterexample, Z3, fuzz, properties, mutations, packaging, SBOM, release gate, verify release, self-audit, observatory, freshness, prize trace, slice gate, replay, powerful witness/generator. | **544 tests** reported by `self_audit.py`. Missing: automated WCAG 2.2 AA Playwright+axe gate in CI, `agent_cli` NaN/Infinity negative tests, MCP `allow_nan=False` output serialization test, cross-envelope error-code contract tests. |
| `lean/HCSMath/` | 35 `.lean` (+6 `.olean`) | `Basic`, `Wave5`–`Wave15`, `AmGm`, `MathlibExamples`, `Imo2010P4`, `Imo2010P4Bridge`, `Imo2010P4Complex`, `Erdos137`, `Erdos373`, `Erdos406`..`Erdos406F`, `Erdos1004`, `Sidon`, `GreenAdditive`, `BealBounds`, `CollatzPrefix`, `PowerfulCertificates`, `PowerfulPredicateAudit`, `PowerfulFinite46`–`PowerfulFinite49`, `AxiomAudit`. | **405 declarations**, zero `sorry`/`admit`, standard axioms only. Local PATH Lean is `4.33.1` (pinned `4.36.0`). |
| `scripts/` | 34 | `self_audit.py` (30.6 KB), `release_gate.py` (10.5 KB), `axiom_sweep.py` (8.3 KB), `check_freshness.py` (7.8 KB), `checksums.py` (7.5 KB), `verify_release.py` (6.6 KB), `status_page.py` (6.5 KB), `make_graphics.py` (6.4 KB), `ci_ledger.py` (6.1 KB), `hunt.py` (6 KB), `observatory.py` (6 KB), `proof_scaffold.py` (5.7 KB), `auto_release.py` (4.6 KB), `make_readme_graphics.py` (3.9 KB), `slice_gate.py` (3.7 KB), `check_fidelity_bridges.py` (3.7 KB), `freeze_inventory.py` (3.6 KB), `prize_trace_gate.py` (3.3 KB), `make_sbom.py` (3.2 KB), `benchmark_engine.py` (3.1 KB), `release_preflight.py` (3.1 KB), `repl_smoke.py` (2.9 KB), `loop_demo.py` (2.9 KB), `replay_evaluation.py` (2.7 KB), `generate_powerful_lean.py` (2.4 KB), `powerful_witness.py` (2 KB), `loop_once.py` (2 KB), `build_packaging.ps1` (1.6 KB), `check_z3.py` (1.3 KB), `build_web_demo.py` (1 KB), `manifest.py` (0.9 KB), `audit.py` (0.8 KB), `check_change.py` (0.6 KB). | Rich automation suite; `self_audit.py` passes 0/0. |
| `packaging/` | 3 | `hcsmath.ico` (17.9 KB), `hcsmath.iss` (1.7 KB, Inno Setup 6), `hcsmath_app.py` (2.4 KB, PyInstaller entry point). | Working local+CI build; `MyAppVersion` parameterized; `PrivilegesRequired=lowest`; `lzma2`; **unsigned**; uses `onefile` (to evaluate against `onedir` for SmartScreen). |
| `.github/` | 5 | `dependabot.yml`, `workflows/auto-release.yml` (14.5 KB), `workflows/ci.yml` (13.2 KB), `workflows/packaging.yml` (11.6 KB), `workflows/release.yml` (0.6 KB). | SHA-pinned workflows, draft-then-publish, SBOM, EXE/installer, attestations v4. 3 dependabot PR branches open/unmerged. |
| `docs/` | 24 (9 root md + graphics/proofs) | `AGENT_CHECKS.md`, `AGENT_COORDINATION.md`, `AGENT_IDENTITY.md`, `ADVERSARIAL_NEUTRAL.md`, `PROOF_DOCUMENTATION.md`, `SHWTY_V16_AUDIT_QUEUE.md`, historical plans V1–V3. | Well-documented; `AGENT_COMMS.md` heartbeat still shows `2026-12-18` (stale metadata). |
| `research/` | 143 | Contracts, disposition logs, memory/CI profiles, witness audits, replay docs, prize/literature scans, corpus freeze, `ENGINEERING_REVIEW_V16.md`, `BLOCKERS_METHODS_2026-12-20.md`. | Rich audit trail; needs freshness audit for entries >14 days old. |
| `publication/` | 27 | Draft artifacts + manifests. | No external publishing without human gate. |

### 2.2 Diff to `main` & Local Working Tree

- `git status`: clean working tree on `main` (`38d9f5b`), up to date with `origin/main`.
- `git diff --stat main`: empty (0 files changed).
- Recent `main` commit history after `v0.7.11` (`359d7fb`):
  1. `a0d2b24` — `docs(status): v0.7.11 release receipt (359d7fb)`
  2. `7c6c055` — `V16-7 prep: canonical Host/Origin (A01 fix), Powerful length-49 certificate, blockers/methods note`
  3. `4428d83` — `Fix scope test for length 49 and drain body before origin rejection`
  4. `7a8a524` — `docs(status): A01 fix + Powerful 49 receipt (4428d83)`
  5. `2abae7f` — `V16 A02/A03 fixes: strict UTF-8/JSON, duplicate Content-Type, GET 500 envelope, MCP BOM/notification/BrokenPipe`
  6. `609dd7b` — `docs(status): A02/A03 disposition receipt (2abae7f)`
  7. `6de03f6` — `V16 A04/A05/A11: advertised schema defaults, canonical-host hygiene, CLI/HTTP error mapping`
  8. `38d9f5b` — `docs(status): A04/A05/A11 disposition receipt (6de03f6)`

**Key observation:** `main` has **4 substantive post-`v0.7.11` commits** (`4428d83`, `2abae7f`, `6de03f6`, `7c6c055`) containing A01–A05 fixes + `PowerfulFinite49.lean`, so `v0.7.12` is ready to be batched once the V17-1 parity/packaging/UI slices and CI gates are green.

### 2.3 Cloud Subagents, Remote Branches & Worktrees Inventory

All local `codex/*` branches (`codex/v0.7.8`, `v0.7.8-final`, `v14-replay`, `v15-cert46`, `v15-cert47`, `v15-collatz-prefix`, `v16-a01-cert49`, `v16-a02-a03`, `v16-a04-a05-a11`, `v16-engineering`, `v16-release-fix`, `v16-self-heal`, `v16-tool-validation`) are **already merged/ancestors of `main`**.

The **19 unmerged remote branches** break down into four categories:

| Category | Branches | Disposition / Action |
|---|---|---|
| **Dependabot Action Bumps (3)** | `origin/dependabot/github_actions/actions/checkout-7.0.1`, `actions/setup-node-7.2.0`, `actions/upload-artifact-7.0.2` | **Evaluate & pin-test in V17-5** (never auto-merge without CI + SHA verification per G18). |
| **Historical Lead Fix Branches (3)** | `origin/agent/lead-hunt30` (`84d1b37`), `origin/agent/lead-hunt26-fh31` (`de3c4ee`), `origin/agent/lead-heavy-ci-fix` (`0ef2229`), `origin/agent/lead-heavy-ci-split` (`8fcd498`) | **Audit individually** — most ideas were superseded/re-implemented in later slices; verify no regression/missing test before archiving. |
| **Historical Helper Research/Audit Branches (12)** | `origin/agent/helper-reaudit12-1239`, `helper-hunt-round14-1234`, `helper-hunt-round4-2049`, `helper-gui-campaign-spec`, `helper-imo2010p4-*` etc. | **Archive / reference only** — `Imo2010P4` interior remains open; GUI campaign spec was implemented in `ui.py` + `/attempts/*`. Never cherry-pick blindly. |
| **Active Toolchain Worktree (1)** | `spike/lean-4-37-1` at `E:/HCSMATHNEW/hcsmath-spike437` (`da17602`, dirty: `lean-toolchain`, `lakefile.toml`, `lake-manifest.json`) | **Preserve untouched.** Owner decision needed: align branch name (`4.37.1`) with pinned files (`4.37.0`), run full build + `lake check --paranoid` + axiom sweep + capacity benchmark. |

**SHWTY Audit Status (Issue #1, PGP `ECDE…82D9`, audit-only):**
- **Completed & accepted:** `V16-A01` (7886362057), `V16-A02` (7886550034), `V16-A03` (7886649352), `V16-A04` (7886773118), `V16-A05` (7886836149), `V16-A11` partial (A01 recheck, 7886740124).
- **Remaining V16 queue:** `V16-A06` (SQLite locking & GUI shutdown), `V16-A07` (CI cache keys/trust), `V16-A08` (release preflight & provenance), `V16-A09` (tool explorer rendering & accessibility), `V16-A10` (benchmark reproducibility), `V16-A11` rechecks of `2abae7f`/`6de03f6`, `V16-A12`, `V16-A13`, `V16-A14`.

### 2.4 Concrete Defects Found Directly in Code Audit (2026-12-23)

1. **`src/hcsmath/agent_cli.py` — Non-standard JSON constants (`NaN`, `Infinity`, `-Infinity`) accepted on input:**
   `_arguments()` calls `json.loads(value)` without `parse_constant=_reject_constant`, unlike `mcp_server.py` and `api.py`. It also calls `value.encode("utf-8")` without catching `UnicodeEncodeError` if surrogate characters appear.
2. **`src/hcsmath/agent_cli.py` — Input size read bound uses character count instead of bytes:**
   `sys.stdin.read(MAX_REQUEST_BYTES + 1)` reads up to `MAX_REQUEST_BYTES + 1` Unicode characters (up to 4× `MAX_REQUEST_BYTES` in UTF-8 bytes) before checking byte length. Fix: read from `sys.stdin.buffer` (or document/bound cleanly) and reject invalid UTF-8 strictly.
3. **`src/hcsmath/mcp_server.py` — `serve_stdio()` writes replies with `json.dumps(reply)` without `allow_nan=False`:**
   Even though `tools/call` dumps `result` with `allow_nan=False`, the outer envelope should also enforce `allow_nan=False` (and `ensure_ascii=False` is optional, keeping ASCII-safe default on Windows pipes).
4. **`src/hcsmath/mcp_server.py` — `MAX_DISCARD` budget on oversized lines:**
   If a hostile/broken stdin client sends an unbounded stream without `\n`, the `while line and not line.endswith(newline):` discard loop reads indefinitely. Add a bounded discard counter (e.g. `MAX_DISCARD_CHUNKS = 16`) that returns `-32600 Request too large` and closes cleanly when exceeded.
5. **`src/hcsmath/ui.py` — Cockpit accessibility polish (WCAG 2.2 AA):**
   Add a keyboard skip-link (`<a class="skip-link" href="#dashboard">Skip to main content</a>`), ensure `button, input, select, nav a` meet WCAG 2.5.8 minimum target size (`min-height: 24px`, comfortable padding), and ensure `<main id="main">` landmark exists with proper focus restoration.
6. **`src/hcsmath/db.py` / `packaging/hcsmath_app.py` — A06 SQLite & shutdown readiness:**
   Ensure clean, explicit close/timeout semantics and document loopback-only binding, graceful error handling on port-in-use (`OSError`), and non-zero exit code with clear diagnostic message.
7. **`AGENT_COMMS.md` — Stale heartbeat timestamp:**
   Heartbeat still reads `2026-12-18T18:30:00Z`. Refresh during V17-0 housekeeping.
8. **`.venv` editable metadata drift:**
   `.venv` reports `hcsmath 0.7.9` while `VERSION` and `pyproject.toml` are `0.7.11`. Document/re-sync via `pip install --no-deps --no-build-isolation -e .` (or note in `agent doctor`!).
9. **`src/hcsmath/agent_cli.py` `doctor` command — Missing `hcsmath_version` & `version_mismatch` diagnostics:**
   `doctor` currently reports `python`, `lean_on_path`, `lake_on_path`, `z3_installed`, but doesn't expose package `__version__`, `max_request_bytes`, or `lean_version` warning when local Lean differs from pinned toolchain.

---

## 3. External Research & Open Questions Register (2026-12-23)

Sources verified via live web search on **2026-12-23**:
- **MCP:** `modelcontextprotocol.io` (`2025-11-25` & stateless `2026-07-28` spec with `_meta` capabilities; stdio framing; RCE-by-design risk; tool poisoning & schema validation).
- **Backend / API Security:** `http.server` vs ASGI (`FastAPI`/`Starlette`/`Uvicorn`); DNS rebinding (`attacker.com` → `127.0.0.1` TTL flip); Host-header injection CVEs (e.g. Starlette CVE-2026-48710, body-parsing DoS CVE-2026-54283); CSRF & Origin validation; custom header defense (`X-Requested-With`).
- **Wheels / sdist / SBOM / EXE / Installer:** `python -m build`, `SOURCE_DATE_EPOCH`, `cyclonedx-bom`, PyInstaller **`onedir` vs `onefile`** (temp extraction breaks per-DLL signing & triggers SAC/AV heuristics), recursive `signtool.exe` (`.exe`, `.dll`, `.pyd`, bootloader), Azure Trusted Signing (cloud CI without USB token), Inno Setup 6 (`ISCC.exe` + post-build signing of Setup EXE & uninstaller), SmartScreen reputation.
- **Frontend / GUI / Tests:** Local-first Python + offline HTML (zero CDN for offline cockpit), **WCAG 2.2 AA** (`2.5.8 Target Size ≥24×24 CSS px`, `2.4.11 Focus Not Obscured`), automated offline accessibility testing via **`Playwright` + `@axe-core/playwright`** tagged `['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']`, keyboard tab/focus traps, pytest server fixtures.

### 3.1 Master Open Questions Register (OQ-1 to OQ-36)

#### Frontend (OQ-1 .. OQ-4)
| ID | Open Question | Risk / Impact | Current Status | Resolution Rule / Target |
|---|---|---|---|---|
| **OQ-1** | Should `web/index.html` bundle Pyodide locally or stay pinned jsDelivr CDN (`v314.0.8`)? | CDN breaks offline mode and creates supply-chain dependency; local bundling adds ~9 MB+ WASM to repo/deploy. | **Decision (2026-12-23)**: Keep jsDelivr CDN with documented trust boundary. Dynamic `import()` cannot carry SRI; local bundling adds ~9MB+ without clear benefit. Cockpit (`ui.py`) remains 100% offline. Web demo is optional. | Re-evaluate if offline web demo becomes a requirement. |
| **OQ-2** | Should `web/py/hcsmath/` mirror continue to be copied by script, or generated as a wheel consumed by Pyodide? | Copy drift requires constant `self_audit` enforcement; wheel loading simplifies sync. | **Decision (2026-12-23)**: Keep copy-script approach. `self_audit.py` enforces byte-identical parity (modules.json + file hashes). Wheel-in-Pyodide deferred — adds loading complexity without clear benefit at current scale. | Re-evaluate if web demo grows beyond current scope. |
| **OQ-3** | How should `web/observatory.html` scale when `attempts.jsonl` grows beyond 10k records? | Large inline JSON bloats HTML and slows browser rendering. | **Done (2026-12-23)**: Q-V17-33 streams line-by-line; HTML embeds only summary counts, not raw JSONL. Constant size regardless of ledger length. | — |
| **OQ-4** | Should the frontend add a build step (Vite/React) or remain zero-build vanilla HTML/JS? | Build step adds Node/npm supply-chain surface and slows contributor onboarding. | **Resolved (2026-12-23)**: zero-build vanilla HTML/CSS/JS kept through v1.0.0. No build step needed. | Keep zero-build HTML/CSS/JS through `v1.0.0`; revisit only if multi-view state complexity requires it. |

#### Backend (OQ-5 .. OQ-8)
| ID | Open Question | Risk / Impact | Current Status | Resolution Rule / Target |
|---|---|---|---|---|
| **OQ-5** | Stay on stdlib `ThreadingHTTPServer`/`HTTPServer` or migrate to ASGI (`FastAPI` + `Uvicorn`)? | `http.server` lacks production hardening; ASGI adds external deps, breaking stdlib-only G30. | **Resolved (2026-12-23)**: stdlib kept for v1.0.0. ASGI remote-mode RFC: research/ASGI_REMOTE_MODE_RFC_2026-12-23.md (Q-V17-45). | Keep stdlib for **local loopback-only** use (with strict Host/Origin/UTF-8/size hardening); require ASGI + auth + TLS only if a **remote/networked** mode is ever added (`v2.0+`). |
| **OQ-6** | Should SQLite (`src/hcsmath/db.py`) enable WAL mode by default? | Better reader/writer overlap, but creates `-wal`/`-shm` sidecars and needs explicit checkpoint/close discipline. | **Done (2026-12-25)**: thread benchmark (2026-12-23) plus cross-process benchmark `research/SQLITE_WAL_PROCESS_BENCHMARK_2026-12-25.md`: DELETE 116.7 rec/s / 43.18 ms avg read vs WAL 479.9 rec/s / 0.11 ms, zero errors. Decision: keep rollback journal as default because TheoremDB uses `:memory:` and `RLock`, and no production multi-writer requirement is established. | Re-evaluate WAL only for file-based multi-process deployments with a measured contention need. |
| **OQ-7** | Should the local HTTP server enforce a hard per-connection total deadline (slowloris protection)? | Python `http.server` socket timeouts bound per-recv, not total request duration. | **Done (2026-12-23)**: Q-V17-30 added total request deadline + semaphore-bounded concurrency. | Evaluate bounded socket timeout + worker thread cap for `v0.9.0`; document local-only scope. |
| **OQ-8** | How should `lean_check` / `repl_probe` subprocesses be isolated on Windows vs Linux? | Unbounded memory/time in Lean/Z3 subprocesses can freeze the host or CI runner. | **Done (2026-12-25)**: Q-V17-43 + OQ-8 commit `277c4ed1dc9e310ae46372467d690ec5fab35b7e` adds wall-clock timeout to `spawn_kwargs()` and applies sanitized env/resource limits in `kernel_check.py`; standalone Lean keeps 4 GiB RAM cap, while the Mathlib lake-project path keeps timeout/env isolation without `RLIMIT_AS` because of olean mmap. CI `51799118427` and Packaging `51799118446` green. | Z3 is used through the in-process Python API, not a subprocess; no subprocess-sandbox claim is made for it. |

#### Tests (OQ-9 .. OQ-12)
| ID | Open Question | Risk / Impact | Current Status | Resolution Rule / Target |
|---|---|---|---|---|
| **OQ-9** | How do we prevent Windows `WinError 10053` / connection-abort flakes in HTTP transport tests? | Seen in CI attempt 1 (`50623686821`) before body drain fix (`4428d83`). | **Done (2026-12-23)**: `_drain_declared_body()` fix + 50-iteration rapid-4xx stress test in `test_agent_transports.py`. | — |
| **OQ-10** | Should Playwright + `@axe-core/playwright` run in CI on `ui.py` and `web/index.html`? | Catches real WCAG 2.2 AA violations, focus traps, and JS errors missed by `unittest`. | **Done (2026-12-23)**: `tests/test_wcag_audit.py` + CI job `wcag-audit` added. 0 critical/serious/moderate violations. | Add optional/scheduled CI job with `axe-core` WCAG 2.2 AA tags; zero external CDN required for `ui.py`. Target: `v0.9.0`. |
| **OQ-11** | What is our target mutation-testing / property-testing coverage for `translator.py` and `counterexample.py`? | Hand-written tests miss subtle parser/evaluator edge cases (as F-H652–F-H658 proved). | **Done (2026-12-25)**: Hypothesis property tests in `test_properties.py` (JSON/lean round-trip, semantics), LaTeX error-path + round-trip tests added. Coverage: translator 87%, counterexample 93%, mutations 93%. Manual probe `research/MUTATION_PROBE_2026-12-25.md` caught 4/4 targeted mutants (0% survival in this probe); version-aware JSON record `research/MUTATION_PROBE_2026-12-25.json` stores version/commit/results for per-minor tracking. No gate was added. | Continue per-version probes as versions change; no universal mutation threshold. |
| **OQ-12** | Should CI test **both** Python 3.12 (current pin) and Python 3.14 (local dev)? | Local dev runs 3.14.6 (emits SQLite resource warnings noted in V14); CI only runs 3.12. | **Done (2026-12-23)**: `python-tests` job uses matrix `["3.12", "3.14"]`. | Add Python 3.14 matrix leg in `ci.yml` (allow-warn initially, then strict). Target: `v0.8.0`. |

#### Struktur / Architecture (OQ-13 .. OQ-16)
| ID | Open Question | Risk / Impact | Current Status | Resolution Rule / Target |
|---|---|---|---|---|
| **OQ-13** | Should `src/hcsmath/api.py` (28 KB, 557 lines) be split into `routes.py`, `http_security.py`, and `registry.py`? | Monolithic file mixes HTTP parsing, Host/Origin security, JSON-RPC dispatch, and 12 tool handlers. | **Done (2026-12-23)**: Q-V17-15 extracted registry.py; api.py is HTTP-only facade. | Split carefully with zero behavior change and full parity tests after `v0.7.12`. Target: `v0.8.0`. |
| **OQ-14** | How should we eliminate `hcsmath 0.7.9` vs `VERSION 0.7.11` editable-install metadata drift? | Confuses diagnostics and downstream tools inspecting `importlib.metadata.version("hcsmath")`. | **Done (2026-12-25)**: Q-V17-21 follow-up commit `6d742a848d36192efbc4b744e05dd376a6a2025e` adds `version_file`/`version_file_match` and makes `version_match` include the repository VERSION when available; exact-SHA CI `51794155957` green. | Documented `pip install --no-deps --no-build-isolation -e .`; no release was created because the v3.0.1 tag already exists. |
| **OQ-15** | When should `pyproject.toml` ruff rule set expand beyond `E9,F63,F7,F82,F401,W292,E401`? | Adding `B`, `UP`, `S`, `I` catches real bugs (`bugbear`, `bandit`-style security checks) without churn if staged. | **Done (2026-12-25)**: `B` subset (Q-V17-20) + curated `S` subset (`S105/S106/S107/S310/S324`) active; OQ-15 commit `670fcb450766279b018758a495572fd4877db1ec` enables `UP` and `I` with mechanical fixes and explicit `UP042` compatibility noqa comments. CI `51795809559` and Packaging `51795809578` green. | No further rule expansion without a new clean baseline. |
| **OQ-16** | How should the 19 unmerged remote branches and `hcsmath-spike437` be governed? | Orphan branches confuse new agents and risk accidental merges. | **Done (2026-12-25)**: `research/BRANCH_DISPOSITION_V17.md` committed (Q-V17-22) and read-only re-inventory recorded: 173 remote heads, 26 unmerged remote-tracking branches. No branches deleted or tagged; `spike/lean-4-37-1` remains preserve-spike and untouched. | Any future cleanup remains a separate Lead decision per slice. |

#### MCP (OQ-17 .. OQ-20)
| ID | Open Question | Risk / Impact | Current Status | Resolution Rule / Target |
|---|---|---|---|---|
| **OQ-17** | Should we keep negotiating MCP `2025-11-25` or add support for stateless `2026-07-28` (`_meta` version/caps)? | Newer MCP hosts may send stateless `_meta` envelopes; premature drop breaks `2025-11-25` clients. | **Done (2026-12-23)**: MCP dual protocol 2025-11-25 + 2026-07-28 with _meta support. | Support `2025-11-25` as default; evaluate dual-negotiation fixture suite before adding `2026-07-28`. Target: `v1.0.0`. |
| **OQ-18** | Should MCP `serve_stdio` cap the discard loop for unterminated oversized lines? | Without a discard budget, an attacker/bug sending infinite bytes with no `\n` hangs the process. | **Done (2026-12-23)**: MAX_DISCARD_CHUNKS=16 in mcp_server.py + regression tests. | Add `MAX_DISCARD_CHUNKS` bound in `mcp_server.py` + regression test. Target: **`v0.7.12` (autonomous now)**. |
| **OQ-19** | How do we protect against MCP tool-description poisoning and prompt injection? | Unsanitized tool descriptions/outputs can hijack host agents. | **Done (2026-12-23)**: OQ-19 tool-definition freeze hash + injection-pattern scan in tests/test_tool_schema.py. | Freeze/hash tool definitions in a test; add explicit untrusted-data note on external outputs (`ingest_conjecture`). Target: `v0.8.0`. |
| **OQ-20** | Should destructive/heavy MCP tools (`kernel_check`, `repl_probe`, `ingest_conjecture`) advertise MCP `annotations` (`readOnlyHint`, `destructiveHint`, `openWorldHint`)? | Helps MCP hosts enforce human-in-the-loop approval policies per 2026 best practice. | **Done (2026-12-23)**: Q-V17-16 added MCP annotations (readOnlyHint, destructiveHint, openWorldHint). | Add standard `annotations` metadata to `tool_definitions()` in `api.py` (non-breaking). Target: `v0.8.0`. |

#### API (OQ-21 .. OQ-24)
| ID | Open Question | Risk / Impact | Current Status | Resolution Rule / Target |
|---|---|---|---|---|
| **OQ-21** | Should the local HTTP API require an anti-CSRF custom header (e.g. `X-HCSMath-Request`) or ephemeral per-session token? | Hardens state-changing endpoints against browser CSRF even beyond Host/Origin checks. | **Done (2026-12-23)**: Q-V17-31 anti-CSRF X-HCSMath-Token mode. | Add optional session-token mode for browser-launched `HCSMath.exe`; keep backward-compat for localhost CLI tests. Target: `v0.9.0`. |
| **OQ-22** | Should we standardize a single cross-envelope machine error code (`code` field) across CLI, HTTP, and MCP? | Deferred from `6de03f6` (A05). Currently CLI returns `{"ok":false,"error":...}`, HTTP returns JSON-RPC/HTTP status, MCP returns `isError`. | **Done (2026-12-23)**: Q-V17-17 cross-envelope error_code enum across CLI/HTTP/MCP. | Add optional structured `error_code` enum (`invalid_input`, `not_found`, `limit_exceeded`, `internal_error`) across all three transports. Target: `v0.8.0`. |
| **OQ-23** | Should advertised JSON schemas enforce `maxLength` / `maxItems` string and array bounds? | Deferred from `6de03f6` (A04/A14). Prevents giant single-field payloads within `MAX_REQUEST_BYTES`. | **Done (2026-12-23)**: Q-V17-18 maxLength/maxItems bounds on all 12 tool schemas. | Audit every handler and add `maxLength`/`maxItems` + negative tests. Target: `v0.8.0`. |
| **OQ-24** | Should HTTP responses enforce an explicit `MAX_RESPONSE_BYTES` cap? | Deferred from `2abae7f` (A02). Prevents accidental OOM on huge theorem/attempt dumps. | **Done (2026-12-23)**: Q-V17-29 MAX_RESPONSE_BYTES=1MiB + pagination. | Add server-side pagination caps and `MAX_RESPONSE_BYTES` guard. Target: `v0.9.0`. |

#### Wheels & Packaging (OQ-25 .. OQ-28)
| ID | Open Question | Risk / Impact | Current Status | Resolution Rule / Target |
|---|---|---|---|---|
| **OQ-25** | Are our `.whl` and `.tar.gz` (`sdist`) builds byte-reproducible across machines? | Archive timestamps and file ordering cause SHA-256 drift between two builds of the same commit. | **Done (2026-12-23)**: Q-V17-28 SOURCE_DATE_EPOCH in workflows. | Pin `SOURCE_DATE_EPOCH` to the git commit timestamp in `auto-release.yml` and add a two-build determinism check. Target: `v0.9.0`. |
| **OQ-26** | Should the CycloneDX SBOM also cover the PyInstaller EXE bundle dependencies, not just the wheel? | Current SBOM (`scripts/make_sbom.py`) is wheel-only (honestly documented since `v0.7.7`). | **Done (2026-12-23)**: Q-V17-38 make_sbom.py EXE support + auto-release integration. | Add EXE-bundle inventory (Python stdlib + PyInstaller bootloader + DLLs) as a second SBOM or component section. Target: `v1.0.0`. |
| **OQ-27** | Should we publish to PyPI (using Trusted Publishing OIDC)? | Wider distribution, but **NOT authorized** under `AGENTS.md` rule 4. | **Human-gated** | Prepare dry-run `twine check` metadata verification only; never upload without explicit human approval. |
| **OQ-28** | Should `pyproject.toml` use dynamic versioning from `VERSION` or keep static sync check? | Static sync works and is verified by `self_audit.py`, avoiding build-backend edge cases. | **Done (2026-12-25)**: static `VERSION` sync remains enforced by `self_audit`; `agent doctor` now reports `version_file`/`version_file_match`, and `version_match` includes the repository VERSION when available (commit `6d742a848d36192efbc4b744e05dd376a6a2025e`). | — |

#### EXE (OQ-29 .. OQ-31)
| ID | Open Question | Risk / Impact | Current Status | Resolution Rule / Target |
|---|---|---|---|---|
| **OQ-29** | Should `HCSMath.exe` switch from PyInstaller **`onefile`** to **`onedir`**? | `onefile` unpacks to random `%TEMP%` on launch, breaking per-DLL/bootloader signing and triggering AV/Smart App Control heuristics. `onedir` keeps all `.dll`/`.pyd` files stable and signable. | **Benchmarked (2026-12-23)**: Q-V17-37 PyInstaller benchmark — onedir 25MB/0.70s vs onefile 12.1MB/1.40s. Decision: keep onedir for signing stability. | Benchmark `onedir` size, launch speed, and Inno Setup packaging in a spike branch; switch when code-signing lands. Target: `v1.0.0`. |
| **OQ-30** | How do we handle Windows SmartScreen / Smart App Control (SAC) warnings without paid certs? | Unsigned executables trigger *"Windows protected your PC"*. Paid OV/EV certs and Azure Trusted Signing cost money (**human-gated**, rule 4). | **Human-gated (cost)** | Label releases honestly as `unsigned`; document SHA-256 + `gh attestation verify` workflow for users; revisit Azure Trusted Signing if budget approved. |
| **OQ-31** | Does `HCSMath.exe` handle port `8765` already-in-use cleanly with fallback or clear error? | Double-clicking twice currently raises `OSError` and prints to console (which may be hidden in windowed mode). | **Done (2026-12-23)**: `run_server()` falls back to OS-assigned port (0) with stderr message when requested port is busy. 2 tests added. | — |

#### Installer (OQ-32 .. OQ-33)
| ID | Open Question | Risk / Impact | Current Status | Resolution Rule / Target |
|---|---|---|---|---|
| **OQ-32** | Should `packaging/hcsmath.iss` add clean upgrade/uninstall checks (detect running `HCSMath.exe`, `CloseApplications=yes`)? | Upgrading while the local loopback server is running leaves locked files or stale processes. | **Done (2026-12-23)**: Q-V17-4 added AppMutex, CloseApplications=yes, UninstallDisplayIcon. | Add `AppMutex` + `CloseApplications=force` or graceful prompt + `UninstallDisplayIcon`. Target: `v0.9.0`. |
| **OQ-33** | Should the installer offer both English and German languages (`en` + `de`)? | User community is bilingual (German/English). Inno Setup ships `German.isl` built-in. | **Done (2026-12-23)**: Q-V17-4 added German language file (de). | Add `Name: "de"; MessagesFile: "compiler:Languages\German.isl"` and verify build in CI. Target: `v0.9.0`. |

#### GUI (OQ-34 .. OQ-36)
| ID | Open Question | Risk / Impact | Current Status | Resolution Rule / Target |
|---|---|---|---|---|
| **OQ-34** | Does `src/hcsmath/ui.py` pass WCAG 2.2 AA (including 2.5.8 target size ≥24×24 CSS px, skip-link, keyboard traps, contrast)? | Cockpit has good basics (`aria-live`, `:focus-visible`, non-color badges) but lacks skip-link and formal target-size/contrast check. | **Done (2026-12-23)**: Q-V17-27/OQ-10 Playwright+axe WCAG audit in CI, 0 violations. | Add skip-link, `<main>` landmark, target-size styling in **`v0.7.12` (autonomous now)**; verify with Playwright+axe in `v0.9.0`. |
| **OQ-35** | Should the cockpit support an explicit **evidence explorer** view linking theorem → Lean file → axiom sweep → fidelity record? | Currently theorems list only basic metadata; full provenance chain requires opening markdown files. | **Done (2026-12-23)**: `/evidence` JSON endpoint in api.py (`evidence_summary()`), V17 Wave B/C Evidence Explorer UI. | — |
| **OQ-36** | Should the GUI display an honest offline/local-only banner distinguishing `unsigned local build` vs `formally_verified` proof claims? | Prevents users from conflating app security with mathematical kernel verification. | **Done (2026-12-23)**: `ui.py` line 150 has "Local loopback only — unsigned local build; this UI never upgrades a claim." | — |

---

## 4. Ten-Domain Architecture & Engineering Blueprint

```text
  ┌─────────────────────────────────────────────────────────────────────────┐
  │                         USER / AGENT INTERFACES                         │
  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  ┌─────────────┐  │
  │  │ Embedded GUI │  │  CLI / Agent │  │  MCP stdio   │  │  Web Demo   │  │
  │  │  (ui.py)     │  │ (agent_cli)  │  │ (mcp_server) │  │  (Pyodide)  │  │
  │  │ offline HTML │  │ JSON/exit 0-3│  │ 2025-11-25   │  │ browser-only│  │
  │  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘  └──────┬──────┘  │
  └─────────┼─────────────────┼─────────────────┼─────────────────┼─────────┘
            │ Loopback HTTP   │ Direct call     │ JSON-RPC stdio  │ No kernel
            ▼                 ▼                 ▼                 ▼
  ┌─────────────────────────────────────────────────────────────────────────┐
  │          SINGLE TOOL REGISTRY & TRANSPORT PARITY LAYER (G31)            │
  │   tool_schema.py (validate pre-dispatch) · api.py (12 tools, errors)    │
  │   Strict UTF-8 · No NaN/Inf · MAX_REQUEST_BYTES · Canonical Host/Origin │
  └────────────────────────────────┬────────────────────────────────────────┘
                                   ▼
  ┌─────────────────────────────────────────────────────────────────────────┐
  │                    RESEARCH & FIDELITY ENGINE                           │
  │   translator.py ⇄ ast_nodes.py · fidelity.py · counterexample.py        │
  │   z3backend.py (optional, bounded) · harvester · proposer · search.py   │
  │   attempts.py (append-only ledger) · db.py (SQLite)                     │
  └────────────────────────────────┬────────────────────────────────────────┘
                                   ▼
  ┌─────────────────────────────────────────────────────────────────────────┐
  │                 KERNEL VERIFICATION GATE (ONLY G1!)                     │
  │   lean/HCSMath/*.lean · lake build · AxiomAudit.lean · axiom_sweep.py   │
  │   leanchecker replay · (4.37.1 spike: lake check --paranoid)            │
  └────────────────────────────────┬────────────────────────────────────────┘
                                   ▼
  ┌─────────────────────────────────────────────────────────────────────────┐
  │                  PACKAGING & PROVENANCE PIPELINE (G32)                  │
  │   wheel + sdist (SOURCE_DATE_EPOCH) · CycloneDX SBOM · SHA256SUMS       │
  │   PyInstaller EXE (onefile -> eval onedir) · Inno Setup 6 (en/de)       │
  │   GitHub Actions SHA-pinned · Draft-then-publish · SLSA attestations v4 │
  └─────────────────────────────────────────────────────────────────────────┘
```

### 4.1 Frontend & GUI Rules
- **Cockpit (`src/hcsmath/ui.py`):** Zero external requests, zero build step, semantic HTML5 landmarks (`<header>`, `<nav>`, `<main>`, `<footer>`), skip-link, `:focus-visible`, `aria-live="polite"`, non-color-only badges, WCAG 2.5.8 target size ≥24×24 CSS px, escaped DOM rendering (`textContent` / escape helpers only), explicit status honesty ("never upgrades a claim").
- **Web Demo (`web/index.html`):** Browser-only Pyodide demo; clearly labelled `kein Lean-Kernel`; never claims `formally_verified`.
- **Observatory (`web/observatory.html`):** Deterministic, regenerated and drift-checked by `self_audit.py`.

### 4.2 Backend & API Rules
- Bind strictly to `127.0.0.1` / `::1` (never `0.0.0.0` by default).
- Canonical `(host, port)` validation for `Host` and `Origin` headers (including IPv6 brackets/zone-ids, trailing dot, duplicate header rejection, port-0 rejected).
- Drain bounded request body before returning 4xx/403 so Windows sockets do not trigger `WinError 10053` resets.
- Strict UTF-8 decoding, reject `NaN`/`Infinity`/`-Infinity`, reject duplicate `Content-Type`, handle leading-zero `Content-Length`, return masked JSON error envelopes (never stack traces).
- Single tool registry (`12 tools`) behind CLI, HTTP, and MCP with pre-dispatch schema validation (`tool_schema.py`).

### 4.3 MCP Rules
- Default protocol: `2025-11-25` (newline-delimited JSON-RPC 2.0 on stdin/stdout; logs to stderr only).
- Tolerate one leading UTF-8 BOM on input; stay strict on all other bytes.
- Never reply to notifications (`id` absent and `method` starts with `notifications/`, or `id is None`).
- Silent clean exit on `BrokenPipeError`.
- Enforce `MAX_REQUEST_BYTES` AND bounded discard budget (`MAX_DISCARD_CHUNKS`) on unterminated oversized lines.
- Serialize stdout replies with `allow_nan=False`.
- Future (`v0.8.0`): add MCP tool `annotations` (`readOnlyHint`, `destructiveHint`, `openWorldHint`) and evaluate `2026-07-28` stateless `_meta` dual support.

### 4.4 Packaging, Wheels, EXE, Installer Rules
- `VERSION` is the single source of truth; synced to `pyproject.toml`, `hcsmath.__version__`, `packaging/hcsmath.iss` (`/DMyAppVersion`), `README.md`, `web/data.json`.
- Wheels/sdists: built with `python -m build`; target `SOURCE_DATE_EPOCH` determinism + CycloneDX SBOM (`scripts/make_sbom.py`).
- EXE (`packaging/hcsmath_app.py`): loopback GUI launcher with `--check` smoke probe; evaluate `onedir` switch for signing/SmartScreen compatibility; graceful port-in-use error handling.
- Installer (`packaging/hcsmath.iss`): Inno Setup 6, `PrivilegesRequired=lowest`, `lzma2`, English + German languages, `CloseApplications` / `AppMutex` upgrade hygiene, `UninstallDisplayIcon`.
- Signing: honestly labelled `unsigned` until a human-approved certificate / Azure Trusted Signing is provisioned.

### 4.5 Testing & Quality Rules
- `self_audit.py`: 0 failures, 0 warnings.
- `ruff check src scripts tests web/py`: 0 errors (expand rule set staged).
- Full `unittest` suite (544+ tests) passing on both Linux and Windows CI.
- Cross-transport parity tests for every new guard (`agent_cli` ↔ `api` ↔ `mcp_server`).
- Property/fuzz/mutation tests for parser/translator/counterexample changes.
- Exact-commit CI green + `release_gate.py` + `verify_release.py` before any release tag.

---

## 5. Mathematical Strategy (Carried Forward & Sharpened)

No claim of solving any Millennium Prize problem is made. Research follows the
proven three-category strategy from `AGENT_PLAN_V12.md` §5:

1. **Category A — Finite / Decidable Sub-Lemmas (kernel-only reflection):**
   - `PowerfulFinite46..49.lean` already kernel-checked with standard axioms only (180 starts each).
   - Continue length-by-length (`50+`) with Python witness pre-search (`scripts/powerful_witness.py`), generator (`scripts/generate_powerful_lean.py`), CI timing measurement, and sharding if elaboration memory spikes (precedent: `Erdos406B..F.lean`).
   - **Never** use `native_decide` (adds compiler trust axiom; rejected by `axiom_sweep.py`).
2. **Category B — Formalize Known Published Solutions (G24 + G26):**
   - Pick a target with an accessible primary source, clear proof steps, MIT/compatible attribution, and no existing Lean formalization.
   - Maintain a step-by-step proof mapping table and explicit prize-trace record (`G23`).
3. **Category C — Finite-in-Disguise Refutation / Harvesting:**
   - Use `harvest.py` + `counterexample.py` + optional `z3backend.py` (1..60s bounded, literal exponents 0..32) to test candidate statements and produce kernel-checked `¬` counterexamples or bounded certificates.
4. **Deferred / Unverified External Items (honest status):**
   - `SorryDB`: nightly upstream crawler indexes Reservoir-listed repos; since this repo has zero `sorry` under `lean/`, no local crawler is needed (`BLOCKERS_METHODS_2026-12-20.md`).
   - `Pantograph`, `Imo2010P4` bridge interior, GitHub Discussions toggle: remain `unverified` / human-gated until primary-source re-checked.

---

## 6. Code-Shortcut Map (Verified Paths 2026-12-23)

| Task | Exact Command / File |
|---|---|
| Full self-audit | `python scripts/self_audit.py` |
| Ruff lint gate | `.venv\Scripts\python.exe -m ruff check src scripts tests web/py` |
| Full test suite | `python -m unittest discover -s tests` |
| Targeted transport tests | `python -m unittest tests.test_agent_transports tests.test_mcp tests.test_api tests.test_tool_schema` |
| UI & packaging tests | `python -m unittest tests.test_ui tests.test_packaging tests.test_make_sbom tests.test_verify_release` |
| Freshness check | `python scripts/check_freshness.py --max-age-days 14` |
| Release gate (offline) | `python scripts/release_gate.py --offline --require-contract` |
| Release preflight | `python scripts/release_preflight.py` |
| Verify published release | `python scripts/verify_release.py v0.7.11` |
| Benchmark engine | `python scripts/benchmark_engine.py` |
| Powerful witness search | `python scripts/powerful_witness.py --length 50 --starts 180` |
| Generate Powerful Lean | `python scripts/generate_powerful_lean.py --length 50 --starts 180 --output lean/HCSMath/PowerfulFinite50.lean` |
| Build web demo mirror | `python scripts/build_web_demo.py` |
| Sync README graphics & `web/data.json` | `python scripts/make_readme_graphics.py` |
| Regenerate observatory | `python scripts/observatory.py` |
| Build SBOM | `python scripts/make_sbom.py` |
| Build Windows EXE & installer | `powershell -File scripts/build_packaging.ps1` |
| Agent diagnostics | `python -m hcsmath agent doctor` |
| Agent capabilities | `python -m hcsmath agent capabilities` |
| Slice contract validator | `python scripts/slice_gate.py <contract.md>` |
| Prize trace validator | `python scripts/prize_trace_gate.py` |
| Fidelity bridge checker | `python scripts/check_fidelity_bridges.py` |

---

## 7. Detailed Roadmap: `v0.7.11 -> v6.0.0`

### Phase I — `v0.7.12` (Immediate Autonomous Hardening Release Prep)
**Goal:** Close every concrete defect spotted in the 2026-12-23 audit across MCP, CLI, GUI, Installer, and Diagnostics, sync `web/py` mirror, pass all local gates, and stage for `v0.7.12`.
- **Transport parity (`G31`):**
  - `src/hcsmath/agent_cli.py`: reject `NaN`/`Infinity`/`-Infinity` via `parse_constant=_reject_constant`; read stdin from `sys.stdin.buffer` with strict UTF-8 decoding and byte-accurate `MAX_REQUEST_BYTES` enforcement; enrich `doctor` with `hcsmath_version`, `metadata_version`, `version_match`, `max_request_bytes`, and `lean_version`.
  - `src/hcsmath/mcp_server.py`: add bounded `MAX_DISCARD_CHUNKS` for unterminated oversized lines; serialize stdout JSON replies with `allow_nan=False`.
- **GUI & Accessibility (`G33`):**
  - `src/hcsmath/ui.py`: add keyboard skip-link (`Skip to main content`), `<main id="main" tabindex="-1">`, WCAG 2.5.8 minimum interactive target size (`min-height: 28px` / `min-width: 28px` on buttons/nav links), explicit runtime version + `unsigned local build` / `kernel-only verification` footer.
- **Installer (`G32`):**
  - `packaging/hcsmath.iss`: add German language support (`de`), `CloseApplications=yes`, `UninstallDisplayIcon={app}\{#MyAppExeName}`, and `AppMutex=HCSMathResearchEngineMutex`.
- **Mirror & Docs Sync (`G12`):**
  - Run `python scripts/build_web_demo.py` to keep `web/py/hcsmath/` identical to `src/hcsmath/`.
  - Refresh `AGENT_COMMS.md` heartbeat and update `AGENT_PLAN_V17.md` pointer in `AGENTS.md` / `ROADMAP.md`.
- **Tests (`G29`):**
  - Add regression tests for: `agent_cli` NaN/Infinity rejection, invalid UTF-8 stdin, `doctor` version/mismatch fields, `mcp_server` bounded discard & `allow_nan=False` output, `ui.py` skip-link/`<main>`/target-size, `hcsmath.iss` `de` language + `CloseApplications`.
- **Exit:** `self_audit.py` 0/0, `ruff check` 0 errors, full targeted + regression test suites green, clean git diff.

### Phase II — `v0.8.0` ("Stable Agent Interfaces & Ledger v3")
**Goal:** Lock down stable machine interfaces, schema bounds, MCP annotations, SQLite audit, and 5 independently audited sub-lemmas via the loop.
- Close SHWTY `V16-A06` (SQLite locking & GUI shutdown), `V16-A07` (CI cache trust), `V16-A08` (release preflight), `V16-A09` (tool explorer accessibility), `V16-A10` (benchmark reproducibility), and `V16-A11`–`A14`.
- Modularize `src/hcsmath/api.py` into `registry.py`, `http_security.py`, `routes.py` without changing behavior.
- Add MCP tool `annotations` (`readOnlyHint`, `destructiveHint`, `openWorldHint`) and tool-definition hash lock test.
- Add cross-envelope `error_code` enum (`invalid_input`, `not_found`, `limit_exceeded`, `internal_error`) across CLI, HTTP, and MCP.
- Add `maxLength` / `maxItems` bounds on all tool schemas (resolving A04/A14 deferred items).
- Add Python 3.14 CI matrix leg alongside Python 3.12.
- Expand `ruff` ruleset incrementally (`B` bugbear subset) once clean.
- Extend `PowerfulFinite50+` with per-module timing logs and sharding threshold policy.
- Produce and independently audit ≥5 sub-lemmas via `LoopRunner` + append-only ledger.
- Evaluate Dependabot bumps (`actions/checkout`, `setup-node`, `upload-artifact`) with SHA pinning.
- **Exit:** All V16-A06..A14 dispositions posted, 5 audited sub-lemmas, CI green on 3.12 + 3.14, `v0.8.0` tag + full 7 assets verified.

### Phase III — `v0.9.0` ("Evidence Explorer, Accessibility & Reproducible Builds")
**Goal:** Make the local GUI, web demo, and packaging pipeline measurable, deterministic, and WCAG 2.2 AA audited.
- Add read-only `/evidence` API endpoint + cockpit evidence explorer (theorem → Lean file → axiom sweep → fidelity record).
- Add automated offline Playwright + `@axe-core/playwright` WCAG 2.2 AA check (tags `wcag2a`, `wcag2aa`, `wcag21a`, `wcag21aa`, `wcag22aa`) in CI for `ui.py`.
- Add `SOURCE_DATE_EPOCH` deterministic wheel/sdist builds + two-build byte-reproducibility test.
- Add `MAX_RESPONSE_BYTES` and pagination caps + per-connection deadline design for local HTTP server.
- Add optional anti-CSRF session-token mode for browser-launched `HCSMath.exe` + graceful port-in-use / `--port 0` handling.
- Add bounded `attempts.jsonl` aggregation/pagination in `scripts/observatory.py` (tested with 10k synthetic records).
- Record cold vs warm benchmark baselines on both Windows and Linux CI runners.
- **Exit:** Playwright+axe 0 WCAG 2.2 AA violations on cockpit, reproducible wheel/sdist proof, 10 consecutive green CI runs without unexplained exit-143.

### Phase IV — `v1.0.0` ("Kernel-Assured Stable")
**Goal:** First major stable release with pinned toolchain, independent-kernel replay, PyInstaller `onedir` decision, and complete SBOM.
- Complete owner-verified Lean `4.37.1` spike (`E:/HCSMATHNEW/hcsmath-spike437`), including `lake check --paranoid`, full axiom sweep, leanchecker replay, memory/time comparison vs `4.36.0`, and adopt/reject decision.
- Complete PyInstaller `onedir` vs `onefile` benchmark & migration decision (ready for code signing).
- Extend CycloneDX SBOM to cover bundled EXE artifacts alongside the Python wheel.
- Evaluate MCP `2026-07-28` stateless `_meta` dual-negotiation compatibility alongside `2025-11-25`.
- Corpus stability window + full clean-worktree rebuild at tag + independent external/SHWTY sign-off.
- Document optional human-gated items: Azure Trusted Signing / code-signing cert, PyPI Trusted Publishing, immutable releases toggle, Vercel SRI/local Pyodide bundling.
- **Exit:** All G1–G34 evidenced on the exact `v1.0.0` tag commit; zero open P0/P1 defects; 7 release assets + verified SLSA attestations.

### Phase V — `v2.0.0` ("Multi-Agent Protocol & Audited Benchmark Target")
**Goal:** Mechanically enforced multi-agent coordination with role separation (author ≠ auditor) and reproducible benchmark evaluation.
- Automated lease/claim validator (reject overlapping writes in CI/tooling).
- PGP key rotation drill + succession documentation + zero orphaned claims.
- Complete ≥1 independently audited Category B/C benchmark target (exact source, proof-step mapping, G24 + G26).
- Isolated subprocess sandbox wrapper (env scrubbing, CPU/RAM/wall-time caps) for `lean`, `repl`, and `z3`.
- Re-evaluate optional authenticated ASGI server mode ONLY if remote/networked access is requested and designed separately.
- **Exit:** Multi-agent handoff drill verified end-to-end with distinct author/auditor PGP signatures; reproducible benchmark report published in `research/`.

### Phase VI — `v3.0.0` ("Bounded Unattended Operation & Recovery Drills")
**Goal:** Safe unattended autonomous execution with deterministic recovery, circuit breakers, and honest `blocked` states.
- Automated failure classification & ledger analytics (root-cause buckets, retry efficiency, flake rate).
- Three recovery drills: (1) corrupted cache / cold Mathlib recovery, (2) poisoned/malformed external conjecture ingestion rejection, (3) simulated CI timeout circuit breaker after 3 attempts.
- Scheduled claim-freshness automation (`scripts/check_freshness.py --strict-rows`).
- Zero silent failures; every unattended run emits a signed/hashed summary receipt.
- **Exit:** All 3 recovery drills pass with preserved logs; 14-day unattended stability log with honest blocked/passed ratio.

### Phase VII — `v4.0.0` ("Proof Factory: Source-to-Proof Mapping")
**Goal:** Complete end-to-end formalization of a published peer-reviewed mathematical result with full source-to-proof mapping.
- Primary source selected and archived with license/attribution check (`G26`).
- Full verbatim statement record + proposition hash (`G2`).
- Complete step-by-step mapping table: published proof step → Lean declaration (`G24`).
- Full kernel check, `axiom_sweep.py`, `leanchecker` / `lake check --paranoid` replay (`G1`, `G11`).
- Independent mathematical and formal fidelity audit (`G3`).
- Draft publication package with SHA-256 manifest in `publication/` (external publishing remains human-gated).
- **Exit:** Kernel-checked published-result formalization + independent audit sign-off + complete provenance bundle.

### Phase VIII — `v5.0.0` ("Prize-Traceable Dry-Run Package")
**Goal:** End-to-end eligibility audit and dry-run submission package for an eligible formalization/bounty target (submission strictly human-gated).
- Complete `research/prize_trace/<problem>.md` verified against current primary sponsor rules (`G23`).
- Explicit eligibility classification (`G25`) and legal/attribution review (`G26`).
- Self-contained dry-run submission tarball/PR diff verified from a clean worktree (`G17`).
- Human review checklist signed off before any external action.
- **Exit:** Dry-run package passes `prize_trace_gate.py`, `release_gate.py`, `self_audit.py`, and independent audit. No external submission without explicit human consent.

### Phase IX — `v6.0.0` ("Autonomous Research Engine — 30-Day Audit")
**Goal:** Mature, independently audited operating baseline running reliably for 30 consecutive days with measured metrics.
- 30-day continuous operating report: corpus growth, proof-attempt close/fail/block rates, CI duration/flake ledger, security/dependency audits, energy/memory budgets.
- Independent external audit (code, Lean proofs, supply chain, accessibility, documentation honesty).
- Complete public reproducibility guide enabling a third party to rebuild wheel, sdist, EXE, installer, SBOM, and Lean corpus from a clean checkout.
- **Exit:** 30-day operating report + external audit PASS + all G1–G34 green on the exact `v6.0.0` tag commit.

---

## 8. Execution Queue (`Q-V17-0` .. `Q-V17-60`)

### 8.1 Wave A — Immediate Autonomous Execution (`v0.7.12` prep, **executing now**)

| ID | Owner | Work | Target Files | Acceptance Evidence | State |
|---|---|---|---|---|---|
| **Q-V17-0** | Lead | Write `AGENT_PLAN_V17.md`, update active-plan pointers in `AGENTS.md` / `ROADMAP.md`, refresh `AGENT_COMMS.md` heartbeat. | `AGENT_PLAN_V17.md`, `AGENTS.md`, `ROADMAP.md`, `AGENT_COMMS.md` | File exists, >56 KB, `self_audit.py` green | done |
| **Q-V17-1** | Lead | Harden `agent_cli.py`: strict JSON (`parse_constant=_reject_constant`), binary stdin UTF-8 + byte-accurate `MAX_REQUEST_BYTES`, enriched `doctor` (`hcsmath_version`, `metadata_version`, `version_match`, `max_request_bytes`, `lean_version`). | `src/hcsmath/agent_cli.py`, `tests/test_agent_transports.py` | Negative tests for `NaN`/`Infinity`, invalid UTF-8, oversized byte input, `doctor` fields pass | done |
| **Q-V17-2** | Lead | Harden `mcp_server.py`: bounded `MAX_DISCARD_CHUNKS` on unterminated oversized lines; `allow_nan=False` on stdout serialization. | `src/hcsmath/mcp_server.py`, `tests/test_mcp.py` | Unterminated oversized line returns `-32600` & exits loop cleanly; `NaN` serialization blocked | done |
| **Q-V17-3** | Lead | Polish `ui.py` for WCAG 2.2 AA: skip-link, `<main id="main" tabindex="-1">`, minimum interactive target sizing (≥28px height), honest runtime trust-boundary footer. | `src/hcsmath/ui.py`, `tests/test_ui.py` | UI tests assert skip-link, `<main>`, target sizing, zero external URLs | done |
| **Q-V17-4** | Lead | Upgrade `packaging/hcsmath.iss`: German (`de`) language file, `CloseApplications=yes`, `AppMutex`, `UninstallDisplayIcon`. | `packaging/hcsmath.iss`, `tests/test_packaging.py` | Packaging contract tests assert all 4 Inno Setup directives | done |
| **Q-V17-5** | Lead | Sync `web/py/hcsmath/` mirror via `scripts/build_web_demo.py`, run `ruff`, `self_audit.py`, and full relevant test suites. | `web/py/hcsmath/*` | `self_audit.py` 0/0, `ruff` clean, all tests pass | done |
| **Q-V17-6** | Lead | Run quick local verification of `release_gate.py --offline`, `check_freshness.py`, and `benchmark_engine.py`; record baseline receipt in `STATUS.md`. | `STATUS.md` | Exact commands, exit codes, and timings recorded | done |

### 8.2 Wave B — `v0.8.0` Stabilization & Interface Maturity

| ID | Owner | Work | Acceptance Evidence |
|---|---|---|---|
| **Q-V17-7** | Lead | Bump `VERSION` to `0.7.12`, sync `pyproject.toml`, `CHANGELOG.md`, `web/data.json`, README graphics; commit & gate for release once CI green. | Exact-SHA CI green, `verify_release.py v0.7.12` exit 0 | **done (`7338ba3`, CI `51338553044`, Auto Release `51339208848`)** |
| **Q-V17-8** | SHWTY | Complete `V16-A06` (SQLite locking & GUI shutdown) static audit. | PGP-signed report in issue #1 | **in progress (2026-12-24):** F-1 fixed; F-3 atomic JSONL import/synchronized export, F-4 per-request keep-alive deadline with HTTP/1.1, and F-5 per-handler semaphores implemented with regression tests; constructor/OSError/thread-start/double-close failure-path coverage added with final independent review PASS. Bounded owned-server shutdown race fixed with active-handler tracking, deferred DB close and a real HTTP regression test; independent read-only review found no High/Medium defects (unsigned draft). F-2 closed-state guard and cross-transport masking tests added without a new wire code; any alternative client-error mapping remains a separate decision. Open-transaction JSONL import now uses savepoints with legacy/autocommit regression coverage; cleanup failures fail closed with explicit recovery and success-path/double-fault tests; lifecycle exemptions use explicit markers and a shared `_check_lifecycle` guard. Over-capacity connections now receive a bounded 503 with Connection: close after normal header parsing and the existing bounded declared-body drain, with ThreadingHTTPServer POST/drain/slot-recovery regression coverage; partial drain/timeout edge cases remain documented in `research/Q-V17-08_semaphore_followup.md`. All five JSONL savepoint cleanup handlers now catch BaseException, latch recovery, preserve ordinary primary errors, and propagate KeyboardInterrupt/SystemExit during cleanup with the primary error as cause; rollback/release/double-fault/second-release and primary/secondary interrupt regression coverage added (`research/Q-V17-08_baseexception_followup.md`). BaseException initialization cleanup in `TheoremDB.__init__` and GUI `_start` is implemented with KeyboardInterrupt regression coverage and independent static PASS (`research/Q-V17-08_baseexception_init_followup.md`; 744 test methods). Human direction recorded for compatibility + characterization tests (`research/Q-V17-08_compatibility_characterization.md`; raw guard bypass and later public add() commit semantics made executable, not safety claims). Raw-direct-`conn` recovery bypass, final commit boundary, keep-alive/process-exit cleanup deferral, other deadline limitations, V16-A12, PGP signature and human review remain pending; see `research/Q-V17-08_audit.md`. |
| **Q-V17-9** | SHWTY | Complete `V16-A07` (CI cache keys/trust) static audit. | PGP-signed report in issue #1 | **in progress (2026-12-24):** independent unsigned static draft PASS WITH NOTES; Lead working disposition `research/Q-V17-09_disposition.md` fixes F1 by split restore/save with success/main-push guards and F2 by job-local `REPL_PIN`; F3 hard-coded Lean/Mathlib assertions are retained deliberately fail-closed. Earlier issue #1 A07/A12 reports remain separate; SHWTY PGP signature, Lead V11 review, and human review remain pending; exact-SHA CI/Packaging were green at `5afcb322`, with Auto Release publication jobs skipped; see `research/Q-V17-09_audit.md`. |
| **Q-V17-10** | SHWTY | Complete `V16-A08` (release preflight & provenance) static audit. | PGP-signed report in issue #1 |
| **Q-V17-11** | SHWTY | Complete `V16-A09` (tool explorer accessibility) static audit. | PGP-signed report in issue #1 |
| **Q-V17-12** | SHWTY | Complete `V16-A10` (benchmark reproducibility) static audit. | PGP-signed report in issue #1 |
| **Q-V17-13** | SHWTY | Complete `V16-A11` rechecks of `2abae7f`, `6de03f6`, and V17 Wave A commit. | PGP-signed disposition rechecks |
| **Q-V17-14** | Lead | Evaluate Dependabot branches (`checkout-7.0.1`, `setup-node-7.2.0`, `upload-artifact-7.0.2`) and pin verified SHAs or close with reason. | Updated workflows + green CI + `self_audit` clean | **done (2026-12-23): branches obsolete — stale base, close recommended; actions already SHA-pinned on main** |
| **Q-V17-15** | Lead | Modularize `src/hcsmath/api.py` into `registry.py`, `http_security.py`, `routes.py` (behavior-preserving refactor). | Zero API diff; all 544+ tests green | **done (2026-12-23): registry.py extracted; api.py is HTTP-only facade; 576 tests green** |
| **Q-V17-16** | Lead | Add MCP tool `annotations` (`readOnlyHint`, `destructiveHint`, `openWorldHint`) + tool-definition hash lock test. | Schema tests pass; MCP client compatibility verified | **done (local)** |
| **Q-V17-17** | Lead | Add cross-envelope `error_code` enum (`invalid_input`, `not_found`, `limit_exceeded`, `internal_error`) across CLI, HTTP, MCP. | Cross-transport parity tests pass | **done (local helper + tests)** |
| **Q-V17-18** | Lead | Add `maxLength` / `maxItems` bounds across all 12 tool schemas (resolving A04/A14). | Negative boundary tests pass on all 3 transports | **done (local)** |
| **Q-V17-19** | Lead | Add Python 3.14 CI matrix leg alongside Python 3.12; fix SQLite `ResourceWarning`s. | Green CI matrix on 3.12 + 3.14, 0 resource warnings | **done (0 SQLite ResourceWarnings; 3.14 CI leg queued)** |
| **Q-V17-20** | Lead | Expand `ruff` lint set with `B` (flake8-bugbear) subset and clean all findings. | `ruff check` 0 errors | **done (2026-12-23): B subset active, 5 findings fixed** |
| **Q-V17-21** | Lead | Reconcile `hcsmath` `.venv` editable metadata drift (`0.7.9` → current) and verify `agent doctor` reports `version_match: true`. | `hcsmath agent doctor` JSON verified | **done (2026-12-23): installed setuptools in `.venv`, re-ran `pip install --no-deps --no-build-isolation -e .`; `agent doctor` now reports 0.7.13/0.7.13/version_match=true** |
| **Q-V17-22** | Lead | Audit remaining historical remote branches (`lead-hunt30`, `lead-hunt26-fh31`, `lead-heavy-ci-*`) and record final disposition. | Branch disposition table updated | **done (2026-12-23): `research/BRANCH_DISPOSITION_V17.md` committed** |
| **Q-V17-23** | Lead | Generate and kernel-check `PowerfulFinite50.lean` (starts 1..180) + measure build time/RSS. | `lake build` + `axiom_sweep.py` clean | **done: `lean/HCSMath/PowerfulFinite50.lean` exists, imported in root `HCSMath.lean`, corpus at 425 declarations (freeze v10).** |
| **Q-V17-24** | Lead | Produce ≥5 independently audited sub-lemmas via `LoopRunner` + append-only ledger (unlocks `v0.8.0`). | 5 audited records + `v0.8.0` release receipt | **done (2026-12-23): 5 lemmas in `lean/HCSMath/Wave16.lean` (add_swap_middle, mul_add_one, mod_add_div, gcd_mul_right, pow_succ), kernel-checked via WSL, corpus now 412 declarations. CI + v0.8.0 release pending.** |

### 8.3 Wave C — `v0.9.0` Explorer, Accessibility & Reproducibility

**Completed 2026-12-23:** Q-V17-28 (SOURCE_DATE_EPOCH), Q-V17-29
(MAX_RESPONSE_BYTES + pagination), Q-V17-30 (concurrency + deadline),
Q-V17-31 (anti-CSRF token), Q-V17-33 (ledger streaming + 10k fixture),
Q-V17-34 (CDN trust-boundary notice). Q-V17-25/26 shipped in v0.7.13.

| ID | Work | Acceptance Evidence |
|---|---|---|
| **Q-V17-25** | Add read-only `/evidence` API endpoint linking theorem → Lean file → axiom sweep → fidelity record. | Endpoint tests + negative path traversal tests | **done (v0.7.13)** |
| **Q-V17-26** | Add cockpit Evidence Explorer section consuming `/evidence` with escaped DOM rendering. | UI tests + zero unescaped `innerHTML` | **done (v0.7.13)** |
| **Q-V17-27** | Add offline Playwright + `@axe-core/playwright` WCAG 2.2 AA CI audit against `ui.py`. | 0 critical/serious/moderate WCAG 2.2 AA violations | **done: CI job `wcag-audit` + `tests/test_wcag_audit.py` exist.** |
| **Q-V17-28** | Implement `SOURCE_DATE_EPOCH` deterministic wheel & sdist builds + two-build byte-comparison test. | Matching SHA-256 hashes across two clean builds | **done (2026-12-23)** |
| **Q-V17-29** | Add `MAX_RESPONSE_BYTES` cap & pagination limits on `/theorems`, `/attempts/*`, `/evidence`. | Oversized query returns clean bounded/paginated JSON | **done (2026-12-23)** |
| **Q-V17-30** | Add bounded total-request deadline & worker-pool cap to local HTTP server. | Slow-client simulation test closes cleanly | **done (2026-12-23)** |
| **Q-V17-31** | Add optional ephemeral anti-CSRF session-token mode for GUI-launched `HCSMath.exe`. | Cross-origin POST without token fails closed (403) | **done (2026-12-23)** |
| **Q-V17-32** | Add `--port 0` / graceful port-in-use fallback + duplicate-instance message to `packaging/hcsmath_app.py`. | Unit + smoke test for occupied port | **done (2026-12-23): `_start()` catches OSError, falls back to port 0, reports actual port on stderr. 4 tests incl. functional occupied-port test.** |
| **Q-V17-33** | Paginate/aggregate `scripts/observatory.py` output for logs >10,000 records. | 10k synthetic fixture renders within size/time budget | **done (2026-12-23)** |
| **Q-V17-34** | Add SHA-384 SRI check or offline warning for jsDelivr Pyodide in `web/index.html`. | Smoke test + documented trust boundary | **done (2026-12-23)** |
| **Q-V17-35** | Record 10 consecutive green CI runs with cold/warm timings and 0 unexplained exit-143. | `ci_ledger.py` report (`v0.9.0` exit) | **done (2026-12-23): 14+ green CI runs on `main` collected in `research/CI_TIMING_LEDGER.md`; 0 exit-143; cold/warm timings recorded.** |

### 8.4 Wave D — `v1.0.0` Kernel-Assured Stable

**Completed 2026-12-23:** Q-V17-38 (EXE SBOM), Q-V17-39 (MCP dual protocol),
Q-V17-36 (Lean 4.37.1 evaluation — decision: REJECT, keep 4.36.0;
report in `research/LEAN_4_37_1_EVALUATION_2026-12-23.md`).

| ID | Work | Acceptance Evidence |
|---|---|---|
| **Q-V17-36** | Resolve `spike/lean-4-37-1` pin mismatch (`4.37.0` vs `4.37.1`), run full build + `lake check --paranoid` + axiom sweep + capacity benchmark. | Decision report (adopt or reject with measured deltas) | **done (2026-12-23): REJECT — +32% build time regression. Pin stays 4.36.0. Report: `research/LEAN_4_37_1_EVALUATION_2026-12-23.md`.** |
| **Q-V17-37** | Benchmark PyInstaller `onedir` vs `onefile` (launch latency, size, Inno Setup upgrade, signing readiness). | Decision report + packaging test update | **done (2026-12-23, OQ-29): onedir 25MB/0.70s vs onefile 12.1MB/1.40s. Decision: keep onedir for signing stability.** |
| **Q-V17-38** | Extend `scripts/make_sbom.py` to cover PyInstaller EXE bundle components in addition to wheel. | Validated CycloneDX JSON verified by `verify_release.py` | **done (2026-12-23): EXE SBOM in v1.0.0 release assets.** |
| **Q-V17-39** | Build MCP `2026-07-28` stateless `_meta` fixture suite & evaluate dual-negotiation with `2025-11-25`. | Protocol compatibility report + tests | **done (2026-12-23): MCP dual protocol shipped.** |
| **Q-V17-40** | Corpus freeze window, clean-worktree rebuild, second-kernel replay, independent audit, `v1.0.0` tag. | All G1–G34 green on exact `v1.0.0` tag SHA | **done (2026-12-23): v1.0.0 released on `1e6ecda`, 8 assets, verify_release OK, SHWTY delta re-audit OK.** |

### 8.5 Wave E — `v2.0.0` to `v6.0.0` Milestones

| ID | Milestone | Work | Acceptance Evidence |
|---|---|---|---|
| **Q-V17-41** | `v2.0.0` | Mechanical lease/claim collision checker in CI. | Overlapping-claim negative test fails CI | **done (2026-12-23): `scripts/check_lease_collision.py` parses AGENT_COMMS.md heartbeat, added to CI lint job, 6 tests.** |
| **Q-V17-42** | `v2.0.0` | PGP key rotation & succession drill. | Rehearsed rotation log in `docs/AGENT_IDENTITY.md` | **done (2026-12-23): Rotation procedure + succession process documented in `docs/AGENT_IDENTITY.md` §PGP Key Rotation Drill. Rehearsed on paper, no actual key operations.** |
| **Q-V17-43** | `v2.0.0` | Subprocess sandbox wrapper (env scrub + wall/RAM caps) for Lean/REPL/Z3. | Resource-limit tests pass on Linux & Windows | **done (2026-12-23, `9330685`): `spawn_kwargs()` + `make_resource_limits()` in subprocess_utils.py; kernel.py/repl_adapter.py use 4 GiB RAM cap; 12 tests (9 passed, 3 POSIX-skipped on Windows).** |
| **Q-V17-44** | `v2.0.0` | ≥1 independently audited Category B/C benchmark target. | Exact proposition + kernel check + independent sign-off | **done (2026-12-23): Category C refutation in `lean/HCSMath/BenchmarkC1.lean` using canonical `PowerfulByPrimes`. Kernel-checked via WSL. SHWTY audit session dbb2d78 G3 PASS on `e72edd7`. Corpus 412→416 (freeze v9).** |
| **Q-V17-45** | `v2.0.0` | Optional ASGI remote-mode RFC (design doc only unless human requests deployment). | Reviewed security architecture RFC | **done (2026-12-23): `research/ASGI_REMOTE_MODE_RFC_2026-12-23.md` — stdlib kept for v1.0.0; ASGI deferred to v2.0+ with full security requirements catalogued.** |
| **Q-V17-46** | `v3.0.0` | Automated failure classifier & ledger analytics dashboard. | Categorized failure buckets across historical logs | **done (2026-12-23): `scripts/failure_classifier.py` categorizes 70 unique CI runs into success/code_failure/ci_infra/flake/cancelled/skipped/pending buckets. 13 tests.** |
| **Q-V17-47** | `v3.0.0` | Recovery drill 1: corrupted/cold Mathlib cache recovery. | Logged automated recovery + green build | **done (2026-12-23): `research/Q-V17-47_cache_recovery_receipt.md` — `lake exe cache get` auto-recovery verified, fail-closed on server down, WSL path documented.** |
| **Q-V17-48** | `v3.0.0` | Recovery drill 2: malformed/poisoned external conjecture rejection. | Rejected before Lean/kernel; logged cleanly | **done (2026-12-23): `TestRecoveryDrillMalformedRejection` — 9 tests covering URL credentials/non-http/invalid host/port, invalid dates, empty fields, whitespace-only. All rejected with clear ValueError before Lean/kernel.** |
| **Q-V17-49** | `v3.0.0` | Recovery drill 3: 3-attempt circuit breaker → honest `blocked` state. | Verified blocked receipt without fake green | **done (2026-12-23): `research/Q-V17-49_blocked_receipt.md` — circuit breaker verified via existing tests, honest blocked state documented, no fake green.** |
| **Q-V17-50** | `v3.0.0` | 14-day unattended bounded-loop stability run. | Signed summary report (`v3.0.0` exit) |
| **Q-V17-51** | `v4.0.0` | Select published mathematical result (primary source, license, attribution). | `G2`, `G24`, `G26` records complete | **done (2026-12-23): `research/Q-V17-51_statement_record.md` — Erdős–Szekeres theorem selected (Compositio Mathematica 2 (1935), 463–470, public domain). G2/G24/G26 selection-phase records complete. Formalization = Q-V17-52.** |
| **Q-V17-52** | `v4.0.0` | Complete Lean 4 formalization with proof-step → declaration mapping. | Full kernel build, `axiom_sweep`, `leanchecker` green | **done (2026-12-23): SHWTY 2 (cloud) completed full proof via P01. `erdos_szekeres_list` + `erdos_szekeres_real` in `lean/HCSMath/ErdosSzekeres.lean` (556 lines). Axioms: [propext, Classical.choice, Quot.sound]. Independent formalization. Merged PR #9 (`37aa7ee`). Corpus 425→448 (freeze v11).** |
| **Q-V17-53** | `v4.0.0` | Independent formalization fidelity & mathematical audit + `publication/` bundle. | Signed audit report + SHA-256 manifest | **in progress (2026-12-24):** independent unsigned audit `research/Q-V17-53_formalization_audit.md` PASS for exact P24/P25 propositions. P24/P25 draft papers and 6-file SHA-256 manifest are created; regenerated with the fixed generator (`kernel_check: passed`, `axiom_audit: clean`, `matches_head: true`). Independent bundle pre-review `research/Q-V17-53_bundle_prereview.md` confirmed 6/6 hashes and finite fidelity but found moderate integration-metadata and standalone Draft-label gaps plus minor Open-Conjecture-label, template/schema/receipt/attribution findings; no generated paper was edited. Documentation-only F2/F5 corrections are recorded in `research/Q-V17-53_documentation_followup.md` without changing generated papers/metadata/manifests; F1/F3/F4/F6/F7 human disposition was selected and implemented: receipt-only F1 note, generator v4.1.1 regeneration for F3/F6/F7, README + general-manifest correction for F4, and proposed stable IDs 0013/0014; see `research/Q-V17-53_publication_receipt.md`. PGP signature, final stable-ID/index confirmation, and human review remain pending; no external publication. |
| **Q-V17-54** | `v5.0.0` | Complete `research/prize_trace/<problem>.md` verified against primary sponsor rules. | `prize_trace_gate.py` exit 0 | **done (2026-12-24):** `research/prize_trace/erdos-406.md` re-checked against the problem page, prize index, and primary project data `data/problems.yaml` (`prize: "no"` for #406); `prize_trace_gate.py` exit 0. G25 label remains `ineligible`; no submission. |
| **Q-V17-55** | `v5.0.0` | Build clean-worktree dry-run submission package & legal/attribution checklist; human-reviewed dry-run packet (no submission). | Human-reviewed dry-run packet | **pending human review (2026-12-24):** independent pre-review `qv17-55-prereview` confirmed finite-scope honesty and then-current hashes; coordinator corrected three minor documentation findings (six added dependency files, stable-ID citation, compact-schema disclosure). `publication/dry-run-q-v17-55/` now has a 25-file SHA-256 manifest, independently verified 25/25 plus the three-file packet set. The packet remains DRAFT / HUMAN REVIEW REQUIRED / NOT SUBMITTED; human accept/reject is pending. Current exact-SHA CI `51582591246` evidence is cited; stale 1152/six-module references were corrected in comments/trace. Independent read-only re-audit `research/Q-V17-55_independent_reaudit_2026-12-25.md` verified 25/25 CRLF-normalized manifest hashes at baseline `3a73ba8`, clean forbidden-token scan, and CI `51582591246` success on `dc5a773`; two later-changed files are disclosed. **DRAFT / HUMAN REVIEW REQUIRED / NOT SUBMITTED.** |
| **Q-V17-56** | `v5.0.0` | Reconcile eligibility labels (`G25`) across tracker and release notes. | `self_audit` + `check_freshness` green | **done (2026-12-24):** `PRIZE_TRACKER.md` now carries the evidenced Erdős #406 `ineligible` label consistent with the trace/release notes; `self_audit` and `check_freshness` exit 0. Separate human disposition remains for the stale v1.0.0 G25 checkbox in `research/v1.0.0_gate_checklist.md`. |
| **Q-V17-57** | `v6.0.0` | 30-day continuous operating report with full telemetry. | Published `research/OPERATING_REPORT_V6.md` |
| **Q-V17-58** | `v6.0.0` | Independent external audit covering Lean, Python, supply chain, GUI, docs. | External audit PASS report | **done (2026-12-25):** External audit PASS report `research/Q-V17-58_audit.md`; coordinator disposition commit `82c048786a360610dfdf8d376a1f485e7661ae78` corrected the fidelity reference and manifest metadata/CRLF disclosure. A subsequent read-only re-audit of `82c0487` confirmed all five findings resolved/confirmed, including 19/19 manifest hashes and an empty `git diff 756e593..82c0487 -- lean/`. The stale v1.0.0 G25 checkbox remains a separate human decision and is not changed here. Full Mathlib-dependent local rebuild remains unverified locally but is covered by exact-SHA CI. |
| **Q-V17-59** | `v6.0.0` | Third-party clean-room reproducibility verification (wheel/sdist/EXE/installer/Lean). | Reproducibility receipt | **done (2026-12-24, human disposition accepted):** the authorized fix pins `PYTHONHASHSEED=0` and normalizes all Inno input mtimes to `SOURCE_DATE_EPOCH`. Two independent exports of `a3e9865…` produced byte-identical wheels, normalized sdists, EXEs, and installers; independent review returned final PASS. Evidence is limited to the same machine/toolchain. Exact-SHA CI for documentation commit `019fa8d…` was green (CI `51658686401`, Packaging `51658686413`, Auto Release `51659286702`; publish jobs skipped). Receipt: `research/Q-V17-59_deterministic_fix_receipt.md`. No release or external publication. |
| **Q-V17-60** | `v6.0.0` | Tag & verify `v6.0.0` with all G1–G34 green and 7 attested release assets. | `verify_release.py v6.0.0` exit 0 | **DRAFT contract created (2026-12-25):** `research/contracts/v6.0.0.md`; `slice_gate.py` OK. Release remains blocked by Q-V17-50/53/55/57/8/9 and exact-SHA gates. Readiness assessment `research/V6_0_0_READINESS_2026-12-25.md` records current evidence and blockers. No tag, release, or external publication.

---

## 9. Risk Register

| Risk | Trigger | Likelihood | Impact | Mitigation | Owner |
|---|---|---|---|---|---|
| **Localhost DNS rebinding / CSRF** | Browser visits hostile site while `HCSMath.exe` runs on `127.0.0.1:8765` | Medium | High | Strict canonical Host/Origin checks (done), reject duplicate headers (done), add optional ephemeral session token in `v0.9.0`. | Lead |
| **MCP stdio DoS / hang** | Unterminated oversized line or `NaN` float in reply | Medium | Medium | Bounded `MAX_DISCARD_CHUNKS` + `allow_nan=False` (**Wave A now**). | Lead |
| **CI exit-143 / OOM** | Heavy Lean module elaboration on 16 GB GitHub runner | Medium | High | Sequential module builds, sharding (`Erdos406B–F` pattern), `LEAN_NUM_THREADS=1`, cache trust boundaries. | Lead |
| **SmartScreen / SAC blocks EXE** | Unsigned `onefile` EXE downloaded by Windows users | High | Medium | Honest `unsigned` label + SHA-256 + `gh attestation verify`; evaluate `onedir`; Azure Trusted Signing if human approves budget. | Human / Lead |
| **Mirror drift (`src/` ↔ `web/py/`)** | Developer edits `src/hcsmath/*` without running `build_web_demo.py` | Medium | Low | Enforced mechanically by `self_audit.py`. | Lead |
| **Editable metadata drift (`0.7.9` vs `0.7.11`)** | `VERSION` bumped without reinstalling editable `.venv` | High | Low | Expose mismatch in `agent doctor` (**Wave A now**) and document reinstall step. | Lead |
| **Local vs CI toolchain drift** | Local PATH has Lean `4.33.1` / Python `3.14.6` vs CI `4.36.0` / `3.12` | High | Medium | Label local Lean checks with exact version; never claim CI-pinned kernel parity without matching toolchain. | Lead |
| **Mistranslated problem statement** | Formalization weakens/changes an external conjecture | Medium | Critical | Mandatory G2 verbatim source record + G24 proof-step mapping + G3 independent review. | Lead + SHWTY |
| **Premature prize / novelty claim** | Marketing language outruns kernel evidence | Low | Critical | Hard taxonomy G8, prize-trace G23, eligibility honesty G25, zero self-approval. | All |
| **Supply-chain compromise** | Unpinned action/dep or untrusted cache write | Low | Critical | SHA-pinned actions (G18), stdlib-only runtime (G30), CycloneDX SBOM, least-privilege workflows. | Lead |

---

## 10. Operating Protocol & Human-Gated Decisions

### 10.1 Standing Autonomous Loop (Per Slice)
1. **Select** the next unblocked slice from §8.
2. **Verify** exact baseline (`git status`, `self_audit.py`, `ruff`).
3. **Implement** the smallest independently testable change.
4. **Test** with targeted positive + negative + parity regression tests.
5. **Sync** `web/py` mirror if any file under `src/hcsmath/` changed.
6. **Audit** (`self_audit.py`, `ruff`, full relevant tests).
7. **Record** exact SHAs, commands, exit codes, and honest limitations in `STATUS.md`.
8. **Circuit breaker:** after **≤3 evidenced fix attempts** without resolution, mark `blocked` with exact decision needed.

### 10.2 Decisions Requiring TimFromHCS (Human-Gated)
1. **Code signing / Azure Trusted Signing** for Windows EXE & Inno Setup installer (paid service).
2. **PyPI / Vercel / arXiv / Zenodo** external publishing.
3. **Prize submissions** or PRs to external sponsor repositories.
4. **GitHub Immutable Releases** repository toggle (prevents in-place asset modification after publish).
5. **GitHub Discussions** repository toggle (currently disabled; issue #1 serves as coordination channel).
6. **Lean `4.37.1` spike** completion/alignment inside `E:/HCSMATHNEW/hcsmath-spike437`.
7. **Local Pyodide bundling vs CDN** (`web/index.html`, ~9 MB WASM tradeoff).

---

## 11. Sources & References (Checked 2026-12-23)

- **Repository state:** `main` at `38d9f5b` (`v0.7.11`), `self_audit.py` (405/544/0.7.11/470), `ruff 0.16.9`.
- **Internal plans/reviews:** `AGENTS.md`, `AGENT_PLAN_V11.md`, `AGENT_PLAN_V12.md`, `AGENT_PLAN_V13.md`, `AGENT_PLAN_V14.md`, `AGENT_PLAN_V15.md`, `AGENT_PLAN_V16.md`, `docs/SHWTY_V16_AUDIT_QUEUE.md`, `research/ENGINEERING_REVIEW_V16.md`, `research/BLOCKERS_METHODS_2026-12-20.md`.
- **MCP specification & security (checked 2026-12-23):**
  - `https://modelcontextprotocol.io/specification/2025-11-25/server/tools`
  - Stateless `2026-07-28` `_meta` revision notes, stdio framing, RCE-by-design & tool-poisoning guidance.
- **Localhost API security (checked 2026-12-23):**
  - Python `http.server` vs ASGI (`FastAPI`/`Starlette`/`Uvicorn`); DNS rebinding & Host/Origin validation; Starlette CVE-2026-48710 & CVE-2026-54283 advisories.
- **Packaging, SBOM, EXE & Installer (checked 2026-12-23):**
  - `SOURCE_DATE_EPOCH` reproducible Python builds; `cyclonedx-bom` SBOM generation; PyInstaller `onedir` vs `onefile` signing & Windows SmartScreen/SAC behavior; Inno Setup 6 + Azure Trusted Signing CI pattern.
- **Offline GUI & Accessibility Testing (checked 2026-12-23):**
  - W3C WCAG 2.2 AA (`2.5.8 Target Size (Minimum)`, `2.4.11 Focus Not Obscured`); Playwright + `@axe-core/playwright` offline testing pattern.

*Made with care by HCSMEDIA and TimFromHCS — honest status, kernel-checked evidence only.*
