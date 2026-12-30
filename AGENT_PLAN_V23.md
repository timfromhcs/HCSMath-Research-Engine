# AGENT_PLAN_V23 — Consolidated evidence, engineering and clean-room evolution masterplan (2026-12-26)

- **Date:** 2026-12-26 (UTC).
- **Status:** **ADOPTED 2026-12-27 via `AGENT_PLAN_V23_ADDENDUM_2026-12-27.md`** (user directive of TimFromHCS); execution since **superseded by V24** (ACTIVE, user directive 2026-12-30). Created after a new tool-assisted research and full read of the plan/code/test/status areas. Upon adoption, V23 superseded the execution order of V21 and the proposed V22 draft. V22 remains a historical proposed draft and is not retroactively activated.
- **Hard boundary:** `AGENTS.md` hard rules override this plan.
- **Anti-churn rule:** no `AGENT_PLAN_V24.md` may be created until V23 exit criteria are passed or explicitly `blocked`. V23 changes are made as dated addenda. Only TimFromHCS may override this rule.
- **Operating mode:** autonomous workflow-level RSI within approved boundaries. The 2-minute ping is a reminder-only backup, never a wait condition, gate, or release trigger.

## 0. Executive summary

V23 replaces plan churn with one consolidated execution contract:

1. Reconcile the verified baseline and stale documentation before new claims.
2. Close concrete CI/test coverage gaps without weakening existing gates.
3. Wire SO-RSI detection into the autonomous loop.
4. Port HCSMath to Rust incrementally, per module, with byte-exact parity where required.
5. Use Ranorex and WebSite Auditor only through official channels within license and with an authorized target.
6. Preserve all human-gated, key-holder-gated, audit-blocked, and elapsed-time-bound items honestly.

No speed, novelty, prize, SOTA, or formal-verification claim is made without evidence.

## 1. Verified baseline and working-tree separation

| Item | Evidence at analysis | Treatment in V23 |
|---|---|---|
| GitHub release | `v3.2.0`, published `2026-12-26T01:04:02Z`, target `b379207f899bfc66fcec948ecdcb64fa765e061d` (GitHub connector) | Release identity only; do not conflate with local HEAD. |
| Local HEAD | `b6444b87c701a954e5926c7f3acc5c8c87afef58` | Local execution baseline; reconcile with release before any release claim. |
| `VERSION` | `3.2.0` | Must remain synchronized with `pyproject.toml`. |
| Local audit | `self_audit.py` and `check_change.py` OK; 543 theorems, 916 tests, 723 files scanned | Current local audit counts; regenerate after every slice (G42). |
| Lean pin on main | `4.36.0`; 4.37.1 spike is not adopted | Keep spike separate until its gates finish. |
| Active plan before V23 | V21, G1–G48, Q-V21-0..9 | V23 is proposed until adopted. |
| Dirty tree before V23 | `M ROADMAP.md`, `?? AGENT_PLAN_V22.md`; V23 is also new and untracked | Never present dirty-tree work as committed release state. |

### 1.1 Documentation debt to reconcile

- `README.md` contains stale plan pointers and release/platform statements.
- `STATUS.md` and `VERIFIED_RESULTS.md` contain same-day contradictions around Erdős–Szekeres, IMO 2010 P4, test counts, and hashes.
- `research/SOLVED_PROBLEMS.md` has stale counts and an IMO 2010 P4 conflict.
- `AGENTS.md` plan-chain prose is muddled; V22 is only proposed.
- `research/OPEN_PROBLEMS_DATA.md` and `research/PRIZE_TRACKER_DATA.md` were last checked 2026-12-15 and require freshness review.
- `research/` has 222 files without a useful index; old receipts and freeze files need disposition.

These are documentation/evidence tasks, not permission to rewrite verified mathematical claims.

## 2. Scope and safety boundaries

### 2.1 In scope

- HCSMath engine, Lean corpus, tests, CI, packaging, web/desktop spikes, and documentation.
- Incremental clean-room Rust reimplementation of HCSMath modules.
- Official Ranorex UI/API/samples within license for authorized HCSMath UI tests.
- Official WebSite Auditor desktop UI/documentation within license for SEO reference and benchmarking of a user-authorized target site.

### 2.2 Out of scope or separately gated

1. **No third-party decompilation.** Ranorex, Diafaan SMS, WebSite Auditor, and other proprietary binaries are not decompiled, disassembled, or reverse engineered without separate verifiable authorization and license review.
2. **No license/protection bypass.** License files, activation keys, credentials, DRM, and evaluation mechanisms are not inspected or circumvented.
3. **Ranorex boundary:** official UI/API/samples only. CLI/CI usage must be verified in public Ranorex documentation before execution.
4. **WebSite Auditor boundary:** official desktop UI/docs only. No official public CLI/API was found in the research rounds. Do not crawl a target site without the owner's authorization and robots.txt compliance.
5. **SMS boundary:** Diafaan SMS is excluded by default. A claimed premium/paid subscription is unverified. No SMS is sent and no credentials are used without a separate concrete human instruction.
6. **External publishing:** PyPI, Vercel, Pages-live, arXiv, Zenodo, prize submissions, and similar channels remain human-gated under `AGENTS.md` rule 4.
7. **RSI boundary:** workflow and documentation improvement only; no autonomous model-weight modification.

## 3. Research basis — dated tool-assisted rounds

All sources were checked on 2026-12-26 UTC. Secondary claims remain `claimed / unverified` until confirmed by a primary source.

| Round | Topic | Source | Result used |
|---|---|---|---|
| R1 | HCSMath repository | https://github.com/timfromhcs/HCSMath-Research-Engine | Public repository confirmed through GitHub connector. |
| R2 | HCSMath releases | GitHub `list_releases` / `get_latest_release` | Latest release v3.2.0 and target commit confirmed. |
| R3 | Lean toolchain | https://github.com/leanprover/lean4/releases | v4.37.1 stable; v4.38.0-rc2 pre-release. Earlier search snippet was rejected. |
| R4 | AI theorem proving | https://www.nature.com/articles/s41586-025-09833-y | AlphaProof primary publication source; unverified 2026 product claims excluded. |
| R5 | SO-RSI | https://arxiv.org/abs/2610.05701 | Primary abstract confirms recurrence, opposing edits, expectation mismatch, and persistent inquiry memory. Paper results are not HCSMath benchmarks. |
| R6 | MCP | https://modelcontextprotocol.io/specification/2026-07-28 | Official 2026-07-28 specification confirmed. |
| R7 | Pyodide workers | https://pyodide.org/en/stable/usage/webworker.html | Worker documentation confirmed; WebGPU-in-worker remains unprobed. |
| R8 | Actions cache | https://github.com/actions/cache#usage | Official cache action docs retrieved after one search rate limit. |
| R9 | Python attestations | https://peps.python.org/pep-0740/ | PEP 740 Final; no automatic publishing authorization. |
| R10 | Accessibility | https://www.w3.org/TR/WCAG22/ | WCAG 2.2 Recommendation confirmed. |
| R11 | WebSite Auditor product | https://www.link-assistant.com/website-auditor/ | Official page read through web connector; technical/on-page SEO audit confirmed. Browser tab also opened. |
| R12 | SEO PowerSuite Help Center | https://help.link-assistant.com/hc/en-us/sections/4408349053202-WebSite-Auditor | Official help index confirmed SEO Spider, sitemap, robots.txt, Core Web Vitals, reports, and exports. |
| R13 | WebSite Auditor technical audit | https://www.link-assistant.com/help/website-auditor/technical-page-audit.html | Official user-manual navigation confirmed project/crawler/audit/export workflows. |
| R14 | Rust documentation | Context7 `/rust-lang/rust`, `/rust-lang/reference` | High-reputation docs; Cargo workspace members/shared lockfile/target directory confirmed. |
| R15 | Lean documentation | Context7 `/leanprover/lean4` | High-reputation docs; elan reads `lean-toolchain`; Lake integration confirmed. |
| R16 | DeepWiki | `timfromhcs/HCSMath-Research-Engine` | Repository not indexed; no DeepWiki claims used. |
| R17 | WebSite Auditor CLI/API | Web search plus official help | No official public CLI/API found; desktop UI remains the official channel. Third-party Apify wrappers are not Link-Assistant features. |

## 4. Objectives and measurable acceptance targets

These are targets, not current claims.

1. **Baseline honesty:** committed main, local HEAD, dirty tree, and GitHub release are recorded separately.
2. **Faster edit loop:** target p50 ≤2 minutes for a changed Python slice after warm cache, with raw timings.
3. **Faster Python CI slices:** target p50 ≤15 minutes for Python-only pull requests when cache behavior is demonstrated. Lean builds are reported separately.
4. **Rust parity:** every ported module passes characterization and property tests on identical inputs. Hash-sensitive modules require byte-exact `canonical_string` and `proposition_hash` parity.
5. **CI hardening:** freshness, real-Lean tests, workflow YAML parsing, pinned installs, and Pages deployment gating are addressed with tests.
6. **Documentation reconciliation:** stale pointers/counts/contradictions are fixed without changing verified mathematical status without kernel evidence.
7. **Inspectable autonomy:** every slice leaves command output, diff, test receipt, SO-RSI result, and blocker if incomplete.
8. **SEO honesty:** SEO benchmarking requires an authorized target site and official WebSite Auditor workflows; no feature claim is made from binaries.

## 5. Architecture and non-negotiable invariants

### 5.1 Current architecture

```text
CLI / MCP stdio / HTTP :8765 / agent CLI / scripts
                              |
                    shared TOOL_REGISTRY
                              |
        AST/translator/counterexample/kernel/DB/attempts/SO-RSI/CAS/linalg
```

All 37 `src/hcsmath` modules and 16 core scripts were read in the V23 analysis. Remaining packaging/graphics/release scripts are inventoried for later module-specific reading before any port of those surfaces.

### 5.2 Binding invariants

1. `db.py:_guard` is the only path to `formally_verified`; it requires kernel-checked evidence and exact hash match.
2. `kernel.py` and tool wrappers never upgrade themselves to `formally_verified`.
3. Z3 models, LLM proposals, REPL output, and bounded searches are not proofs.
4. `none_within_bound` is not a proof and must retain its label.
5. `canonical_string` and `proposition_hash` are load-bearing; Rust must preserve them byte-exactly where required.
6. Nat semantics, truncated subtraction, `0|0`, and CAS real semantics must not be conflated.
7. HTTP must preserve Host/Origin checks, optional CSRF token, strict JSON, 1 MiB caps, semaphore 8, and 30-second deadline.
8. Subprocess environment allowlisting and secret stripping must remain; POSIX resource limits are documented honestly; REPL does not receive `RLIMIT_AS`.
9. Work budgets and AST caps remain fail-closed.
10. SO-RSI output is heuristic evidence with `formally_verified: False`.

### 5.3 Rust target layout

```text
rust/
  Cargo.toml
  crates/
    hcsmath-core/       # pure math, AST, search, data models
    hcsmath-lean/       # Lean process adapter and axiom audit integration
    hcsmath-cli/        # selected compatible CLI commands
    hcsmath-server/     # optional bounded HTTP/MCP adapter
    hcsmath-desktop/    # optional desktop spike
    hcsmath-wasm/       # optional WASM spike
```

Porting order: pure deterministic modules first; hash-sensitive modules only with parity fixtures; process/transport adapters after their security tests exist. No big-bang rewrite.

## 6. Gates

**G1–G48 are inherited unchanged from V21 and earlier active plans.** V22 was proposed, not active. V23 consolidates its useful proposals and restates them as G49–G56, then adds G57–G60. This does not activate V22 retroactively.

| Gate | Requirement | Evidence |
|---|---|---|
| **G49 Clean-room provenance** | References are public, user-owned, or explicitly licensed; no unauthorized binary derivation. | Source/license register with dates. |
| **G50 Rust parity** | A module is ported only after characterization/property tests pass on identical inputs. | Per-module parity report. |
| **G51 Dependency supply chain** | New Rust dependencies are reviewed for license, maintenance, and security. | Dependency review receipt. |
| **G52 Benchmark honesty** | Speed claims require baseline, candidate, cache state, command, and raw timings. | Benchmark report; missing data means `unverified`. |
| **G53 Third-party boundary** | No third-party binary is ported/decompiled without separate authorization. | Scope review and excluded-artifact list. |
| **G54 External action consent** | SMS, publishing, prize submission, and paid services require separate concrete human instruction. | Human approval or `blocked`. |
| **G55 Accessibility** | UI changes include keyboard, focus, contrast, and WCAG 2.2 checks. | Automated/manual receipts. |
| **G56 Rollback and lease** | Every Rust slice has a revert path and branch lease expiry. | Branch/lease record. |
| **G57 Freshness and real-repo tests** | Freshness checks run against the real repository in CI; RealLean tests execute in a Lean-equipped lane. | CI receipt and test ids. |
| **G58 Single-source build inputs** | Toolchain, Mathlib revision, npm/pip installs, and workflow YAML are generated/validated from canonical files. | CI diff/tests; no hardcoded duplicate pins. |
| **G59 SEO target consent** | WebSite Auditor use requires an authorized target site, robots.txt compliance, and official UI/docs within license. | Target authorization + audit receipt. |
| **G60 Documentation and anti-churn** | Counts/pointers/contradictions are reconciled; no new plan file appears until V23 exit criteria pass or block. | Documentation diff + addendum register. |

## 7. Execution waves

### Wave 0 — Baseline and anti-churn

- Record local HEAD, GitHub release target, and dirty files separately.
- Regenerate counts from `self_audit`.
- Create `research/INDEX.md` and a disposition backlog for old receipts/freeze files.
- Reconcile README/STATUS/VERIFIED_RESULTS/SOLVED_PROBLEMS/AGENTS pointers without inventing mathematical status.

### Wave 1 — CI and test hardening

- Wire `scripts/check_freshness.py` into CI or add a real-repo test.
- Add a RealLean unittest lane with Lean installed.
- YAML-parse all workflows in CI.
- Replace hardcoded Lean/Mathlib greps with reads from `lean/lean-toolchain` and `lean/lake-manifest.json`.
- Use `npm ci`; pin Playwright/pytest/PyInstaller installs; extend Dependabot to pip/npm.
- Gate Pages deployment on CI success.
- Evaluate coverage and type-check jobs without weakening current gates.

### Wave 2 — SO-RSI loop integration

- Invoke SO-RSI detectors after each RSI iteration.
- File recurrence/reversal/expectation-mismatch as inspectable blockers, not proof verdicts.
- Add integration tests and a sample receipt.

### Wave 3 — Incremental Rust foundation

- Create the Rust workspace after characterization fixtures exist.
- Port one pure deterministic module with parity tests.
- Add hash-sensitive modules only with byte-exact fixtures.
- Keep Python as reference until each module passes G50.

### Wave 4 — Authorized third-party tool evaluation

- WebSite Auditor: define an authorized target site, run only official UI workflows within license, and record an SEO audit receipt. No official CLI/API assumption.
- Ranorex: verify public CLI/CI documentation before execution; otherwise use Studio UI/samples for authorized HCSMath UI tests.
- SMS remains blocked by default.

### Wave 5 — Existing research and release blockers

- Lean 4.37.1 paranoid attempt and adoption decision remain separate from main.
- Freeze v38 re-hash remains deferred to v3.3.0 preparation unless evidence changes.
- PGP signatures and human review packets remain key-holder/human-gated.
- Timed finals remain elapsed-time-bound; segmented windows must be disclosed.

### Wave 6 — Release decision

- No tag/release until exact-commit CI green, `release_gate.py` exit 0, `self_audit` 0/0, slice contract, and release identity reconciliation.
- External channels remain separately human-gated.

## 8. Queue Q-V23-0..21

| ID | Work | Exit evidence | Initial status |
|---|---|---|---|
| Q-V23-0 | Adopt V23 and reconcile baseline | Adoption note + baseline file | proposed |
| Q-V23-1 | Reconcile stale docs and mathematical-status contradictions | Reviewed diffs + kernel evidence where needed | ready |
| Q-V23-2 | Create `research/INDEX.md` and disposition backlog | Index + disposition list | ready |
| Q-V23-3 | Enforce real-repo freshness in CI | CI receipt + regression test | ready |
| Q-V23-4 | Add RealLean unittest lane | Lean-equipped CI run | ready |
| Q-V23-5 | YAML-parse all workflows | CI validation receipt | ready |
| Q-V23-6 | Pin npm/pip installs and extend Dependabot | Workflow/dependabot diff + tests | ready |
| Q-V23-7 | Gate Pages deployment on CI success | Workflow diff + test | ready; Pages-live still human-gated |
| Q-V23-8 | Single-source toolchain/Mathlib inputs | CI diff + tests | ready |
| Q-V23-9 | Evaluate coverage and type-check jobs | Measured recommendation | after Wave 1 |
| Q-V23-10 | Wire SO-RSI into RSI loop | Integration test + receipt | ready |
| Q-V23-11 | Create Rust workspace and first pure-module parity | G50 report | blocked on fixtures |
| Q-V23-12 | Measure PR-scoped Lake cache experiment | Branch CI timings + cache ids | ready as experiment |
| Q-V23-13 | Machine-check Lean replay exclusions / isolated replay | CI test + resource evidence | blocked on measurement |
| Q-V23-14 | WebSite Auditor authorized SEO benchmark | Target authorization + official UI receipt | target site required |
| Q-V23-15 | Ranorex authorized UI-test evaluation | Official docs/CLI verification + test receipt | target app required |
| Q-V23-16 | Lean 4.37.1 paranoid/adoption decision | Spike run ids + decision record | in progress externally |
| Q-V23-17 | Freeze v38 re-hash preparation | G9 receipt or defer-with-reason | deferred to v3.3.0 prep |
| Q-V23-18 | PGP signatures and human review packets | Key-holder/human receipts | key-holder/human bound |
| Q-V23-19 | Timed finals Q-V17-50/57 | Signed reports with segmented windows | elapsed-time bound |
| Q-V23-20 | Release decision | All release gates green | gated |
| Q-V23-21 | Optional SMS integration | Separate human instruction + license review | **blocked by default** |

## 9. RSI build-test-fix loop

```text
SELECT -> CHECKPOINT -> EXECUTE -> CAPTURE -> CLASSIFY -> REPRODUCE
-> HYPOTHESIZE -> MINIMAL_PATCH -> BUILD_TEST -> SO_RSI_SCAN
-> VERIFY -> INDEPENDENT_AUDIT -> RECORD -> NEXT_SLICE
```

Rules:

1. Capture stdout, stderr, exit code, diff, and duration.
2. Extract the exact failing assertion/compiler error before patching.
3. Use one minimal hypothesis and one minimal patch per attempt.
4. Run affected tests immediately.
5. Run SO-RSI detectors over new attempt records after every iteration.
6. Recurrence/reversal triggers mechanism investigation, not blind retries.
7. After at most three evidenced fix attempts on one slice, mark it `blocked` with the exact decision needed.
8. Never weaken tests to obtain green.
9. Author and auditor are different roles for each completed slice.
10. The 2-minute ping never writes, pushes, tags, releases, or waits for work.

## 10. Benchmark and speed model

Each record contains:

```text
timestamp_utc, slice, command, baseline_ms, candidate_ms, cache_state,
os, tool_versions, exit_code, raw_log_path
```

```text
measured_change = (baseline_ms - candidate_ms) / baseline_ms
```

Report sample count and variance. A single fast run is not a trend. Missing baseline means `unverified`.

## 11. Roles and autonomy matrix

| Role | Allowed | Not allowed |
|---|---|---|
| Lead | Local read/edit/test/research within scope; release only under `AGENTS.md` rule 4 with all gates | Fake green, unauthorized external publishing/SMS, status upgrade without kernel evidence |
| Auditor | Independent rebuild, grep audit, citation spot-check, status-label review | Approve own work or push/tag/release |
| Human | Adopt plans, approve external channels, provide keys/credentials through approved process | — |

Allowed autonomously: local analysis, tests, documentation fixes, clean-room Rust slices, official-tool evaluation within license.
Human/gated: external publishing, prize submission, SMS, paid compute, credentials, key-holder actions, release without gates.

## 12. Risks and blockers

| Risk | Mitigation |
|---|---|
| Plan churn | V23 anti-churn rule and addendum register. |
| Dirty tree confused with release | Separate baseline table and G60. |
| Rust big-bang rewrite | Incremental G50 parity only. |
| Hash parity regression | Byte-exact fixtures before porting hash-sensitive modules. |
| CI cache staleness | Branch-scoped experiment, cache ids, rollback; no assumed speedup. |
| Heavy Lean replay crashes | Isolated jobs; never claim missing replay coverage. |
| Unauthorized third-party use | G49/G53/G59 scope review. |
| External SMS/publishing without consent | G54; default `blocked`. |
| Stale mathematical documentation | Reconcile with kernel evidence; never rewrite status from prose alone. |
| Timed/key-holder blockers hidden | Explicit status vocabulary in queue. |

## 13. Definition of Done for V23

- V23 is adopted or explicitly rejected by TimFromHCS; anti-churn rule is active.
- Baseline and dirty tree are reconciled without conflation.
- Stale documentation contradictions have reviewed dispositions.
- Freshness, RealLean, YAML, pinned-install, Pages-gate, and single-source toolchain tasks have CI receipts or explicit blockers.
- SO-RSI runs automatically in the RSI loop with tests.
- At least one pure Rust module has a complete parity report.
- WebSite Auditor and Ranorex evaluations have official-channel receipts or remain blocked on an authorized target.
- SMS and external publishing remain blocked absent separate human instruction.
- All release gates remain intact.

## 14. Non-claims

- No claim that all PC programs can or should be ported.
- No claim that a paid SMS subscription was verified.
- No claim that Rust is already faster than Python.
- No claim that WebSite Auditor features were verified from binaries; official documentation is the source.
- No claim that WebSite Auditor has an official public CLI/API.
- No claim that WebGPU works in Pyodide workers without a real probe.
- No claim that SO-RSI paper results transfer automatically to HCSMath.
- No claim of formal verification without Lean kernel evidence.
- No claim of novelty, prize eligibility, or SOTA leadership without primary evidence.

## Appendix A — Core commands

```bash
python -m unittest discover -s tests
python -m ruff check src scripts tests
python scripts/check_change.py
python scripts/self_audit.py
python scripts/check_freshness.py
python scripts/so_rsi_report.py --jsonl attempts.jsonl
cd lean && lake exe cache get && lake build
python scripts/axiom_sweep.py
node web/check_dom.mjs
node web/smoke.mjs
```

Rust commands are added only after the workspace exists:

```bash
cargo fmt --check
cargo clippy --workspace --all-targets -- -D warnings
cargo test --workspace
```

## Appendix B — Source register

- https://github.com/timfromhcs/HCSMath-Research-Engine
- https://github.com/leanprover/lean4/releases
- https://www.nature.com/articles/s41586-025-09833-y
- https://arxiv.org/abs/2610.05701
- https://modelcontextprotocol.io/specification/2026-07-28
- https://pyodide.org/en/stable/usage/webworker.html
- https://github.com/actions/cache#usage
- https://peps.python.org/pep-0740/
- https://www.w3.org/TR/WCAG22/
- https://www.link-assistant.com/website-auditor/
- https://help.link-assistant.com/hc/en-us/sections/4408349053202-WebSite-Auditor
- https://www.link-assistant.com/help/website-auditor/technical-page-audit.html
- Context7 `/rust-lang/rust`, `/rust-lang/reference`, `/leanprover/lean4`

All source checks: 2026-12-26 UTC.
