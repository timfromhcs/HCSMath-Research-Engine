# AGENT_PLAN_V22 — Clean-room Rust evolution masterplan `v3.2.0 -> v6.0.0` (2026-12-26)

- **Date:** 2026-12-26 (UTC).
- **Status:** **Historical proposed draft — superseded by V23 as the consolidated proposed plan**. V22 was never adopted or active; V21 remains the active masterplan until V23 is adopted.
- **Scope:** HCSMath engine, tools, tests, CI, desktop/web spikes, and an incremental clean-room Rust port.
- **Hard boundary:** `AGENTS.md` hard rules override this plan. No proof, citation, benchmark, license, payment, or authorization claim is invented.
- **Operating mode:** autonomous workflow-level RSI inside approved boundaries. The 2-minute ping is a reminder-only backup, never a wait condition.

## 0. Scope and safety boundary

This plan implements the user's request to use available programs as references and tools while writing the new implementation independently and porting HCSMath functionality to Rust.

The following boundaries are binding:

1. **No third-party decompilation by default.** Proprietary binaries, Ranorex, Diafaan SMS, WebSite Auditor, and other third-party software are not decompiled, disassembled, or reverse engineered without a separate, explicit, verifiable authorization and license review.
2. **Clean-room reference use only.** Public documentation, official specifications, public APIs, black-box behavior on synthetic inputs, and user-owned or explicitly licensed software may be used as references.
3. **No license or protection bypass.** License files, evaluation keys, credentials, DRM, and activation mechanisms are not inspected or circumvented for this plan.
4. **No external SMS action.** A claimed premium/paid SMS subscription is not independently verified here. No SMS is sent, no recipient is contacted, and no SMS credentials are used without a separate concrete human instruction.
5. **No external publishing.** PyPI, Vercel, Pages-live, arXiv, Zenodo, prize submissions, and similar external publication channels remain human-gated under `AGENTS.md` rule 4.
6. **No model-weight self-modification.** RSI in this plan means execution-trace analysis, workflow improvement, tests, and documentation evolution. It does not mean training or modifying model weights autonomously.

## 1. Baseline and inventory

### 1.1 HCSMath repository

- Repository: `E:/HCSPlans/HCSMATH/HCSMath-Research-Engine`.
- Branch at analysis start: `main`, clean working tree.
- Release line recorded by V21: `v3.2.0`.
- V21 records 543 Lean declarations and 861 test methods; other documents contain drifting counts. **Counts must be regenerated from `self_audit` before any new claim (G42).**
- Existing verification stack: Python engine, Lean 4/Mathlib corpus, CI, web demo, local cockpit, packaging, release gates, and SO-RSI detectors.
- Existing SO-RSI implementation: `src/hcsmath/so_rsi.py`, `scripts/so_rsi_report.py`, `tests/test_so_rsi.py`, and `attempts.jsonl`.

### 1.2 Plan history

- V4–V10 introduced roles, kernel gates, attempt ledger, self-healing, and reminder-only ping.
- V11–V16 added CI recovery, release engineering, agent continuity, and engineering-first slices.
- V17–V21 built the append-only gate lineage through G48 and the current V21 queue.
- Recurring documentation debt: stale roadmap headers, drifting counts, queue/header mismatches, and stale status prose.

### 1.3 Other PC folders

- `E:/HCSPlans/Ranorex`: third-party test-automation installation. No HCSMath dependency was found. It may be used through its official CLI/API and samples for authorized HCSMath UI tests within its license; proprietary code is not in the Rust port scope.
- `E:/HCSPlans/SMS`: third-party Diafaan Message Server installation. No HCSMath dependency was found. It is excluded from default porting and SMS execution.
- Desktop shortcut `C:/Users/Public/Desktop/WebSite Auditor.lnk` resolves to `C:/Program Files (x86)/Link-AssistantCom/WebSite Auditor/bin/websiteauditor.exe`; its recorded official URL is https://www.link-assistant.com/website-auditor/. This is the identified SEO suite reference/tool candidate. Only shortcut metadata and a directory listing were inspected; no binary was executed or decompiled.

## 2. Research basis — 10 bounded rounds

All sources below were checked on 2026-12-26 UTC. Search-result claims that were not confirmed by a primary source are treated as `claimed / unverified`.

| Round | Topic | Primary or official source | Result used in this plan |
|---|---|---|---|
| R1 | HCSMath public repository | https://github.com/timfromhcs/HCSMath-Research-Engine | Public repository exists; local repository remains the execution source of truth. Search-index release age is not used as a current-status claim. |
| R2 | Lean toolchain | https://github.com/leanprover/lean4/releases | Official release page lists `v4.37.1` as a release and `v4.38.0-rc2` as pre-release. The earlier search snippet claiming 4.37.0 as latest was rejected. |
| R3 | AI theorem proving | https://www.nature.com/articles/s41586-025-09833-y | AlphaProof has a primary publication source. Unverified 2026 product/SOTA claims are not adopted. |
| R4 | SO-RSI | https://arxiv.org/abs/2610.05701 | Primary abstract confirms recurrence, opposing edits, expectation mismatch, persistent inquiry memory, and reported 21.8/25.8 percentage-point improvements under matched 24-hour budgets. Those results are paper claims, not HCSMath benchmark results. |
| R5 | SEO desktop suite | Local shortcut + https://www.link-assistant.com/website-auditor/ | Product identified as WebSite Auditor by Link-AssistantCom. The official page fetch was refused by the fetch tool network policy; feature claims remain unverified. |
| R6 | MCP | https://modelcontextprotocol.io/specification/2026-07-28 | Official 2026-07-28 specification confirmed: JSON-RPC 2.0, tools/resources/prompts, consent and control requirements. |
| R7 | Pyodide workers | https://pyodide.org/en/stable/usage/webworker.html | Official worker documentation exists. WebGPU-in-worker support was not confirmed by this round and remains a probe item. |
| R8 | GitHub Actions cache | https://github.com/actions/cache#usage | Official cache action documentation retrieved after one search rate limit. PR-scoped Lake cache is a measured experiment, not a guaranteed speedup. |
| R9 | Python attestations | https://peps.python.org/pep-0740/ | PEP 740 is Final and defines digital attestations/provenance. It does not authorize automatic external publishing. |
| R10 | Accessibility | https://www.w3.org/TR/WCAG22/ | WCAG 2.2 is a W3C Recommendation with testable criteria; current accessibility work should target WCAG 2.2. |

## 3. Objectives and measurable acceptance targets

These are **targets to measure**, not current performance claims.

1. **Honest baseline first.** Measure current local test, lint, audit, Lean build, web smoke, and CI durations before optimizing.
2. **Faster edit loop.** Target for a changed Python slice: local edit-to-test p50 at or below 2 minutes after warm cache, with raw timings recorded.
3. **Faster Python CI slices.** Target for Python-only pull-request slices: p50 feedback at or below 15 minutes when cache behavior is demonstrated. Lean builds are reported separately and never hidden inside a Python number.
4. **Rust parity.** Every ported module must pass the same characterization tests as the Python reference plus Rust property tests. Parity is per module, not a big-bang claim.
5. **Zero verification dishonesty.** `self_audit` 0/0, no `sorry`/`admit` in verified Lean files, and no `sorryAx` in audited declarations.
6. **Inspectable autonomy.** Every autonomous slice leaves a ledger entry, command output, test receipt, and blocker if it cannot complete.
7. **No benchmark theatre.** Report baseline, candidate, cache state, hardware/OS, command, and raw duration. Missing measurements are `unverified`.

## 4. Reference and tool policy

### 4.1 Allowed references

- Official documentation and specifications.
- Public APIs and file-format specifications.
- Black-box tests using synthetic, non-sensitive inputs.
- User-owned software or software with an explicit compatible license.
- Existing HCSMath source code as the reference for behavioral parity.
- Ranorex official CLI/API and existing samples for authorized HCSMath UI tests within the applicable license.
- WebSite Auditor official UI/CLI/documentation for SEO reference and benchmarking within license; no binary-derived implementation details.

### 4.2 Not allowed by this plan

- Decompiling every PC program.
- Copying proprietary source or binary-derived implementation details.
- Bypassing activation, license, DRM, or access controls.
- Using paid SMS or other external services without a separate concrete instruction.
- Treating a user statement about payment as a substitute for license verification.

### 4.3 Tool routing

- Local files, tests, and Rust builds: local shell and managed processes.
- Web research: official primary sources first.
- Browser/Desktop automation: only for user-authorized local previews or public pages.
- Third-party binaries: official documentation/API/CLI use only within license; Ranorex is allowed for authorized HCSMath UI tests and WebSite Auditor for SEO reference/benchmarking, with no decompilation.
- External messages or publishing: always outside autonomous scope.

## 5. Target Rust architecture

Proposed workspace layout; creation is a separate queue item after characterization tests exist.

```text
rust/
  Cargo.toml
  crates/
    hcsmath-core/       # pure math, search, data models, property tests
    hcsmath-lean/       # Lean process adapter and axiom-audit integration
    hcsmath-cli/        # CLI compatible with selected Python commands
    hcsmath-server/     # optional bounded local HTTP/MCP adapter
    hcsmath-desktop/    # optional desktop spike; framework decision after research
    hcsmath-wasm/       # optional WebAssembly spike; not a Pyodide claim
```

### 5.1 Porting strategy

1. Inventory Python modules and select the first pure, deterministic module.
2. Write characterization tests for current behavior, including edge cases and errors.
3. Implement the Rust module with minimal dependencies.
4. Run Python-reference and Rust-candidate tests on identical inputs.
5. Compare outputs, errors, and performance with raw records.
6. Only then mark the module `rust_parity_passed`.
7. Repeat incrementally; never replace the whole engine at once.

### 5.2 Dependency policy

- Prefer standard library and minimal dependencies.
- Every new dependency requires license, maintenance, supply-chain, and size review.
- No dependency is adopted solely because it is popular.
- Desktop and WASM frameworks remain spikes until their security and accessibility requirements are verified.

## 6. Gates

**G1–G48 are inherited unchanged from V21 and earlier plans.** No existing gate is renumbered or weakened.

New gates:

| Gate | Requirement | Evidence |
|---|---|---|
| **G49 Clean-room provenance** | Every reference source is public, user-owned, or explicitly licensed; no unauthorized binary derivation. | Source register with URL/license/date and clean-room statement. |
| **G50 Rust parity** | A module is called ported only when characterization and property tests pass on identical inputs. | Per-module parity report with counts and failures. |
| **G51 Dependency supply chain** | New Rust dependencies are reviewed for license, maintenance, and security. | Dependency manifest and review receipt. |
| **G52 Benchmark honesty** | Speed claims require baseline, candidate, cache state, command, and raw timings. | Benchmark report; missing data means no speed claim. |
| **G53 Third-party boundary** | No third-party binary is ported or decompiled without separate authorization. | Scope review and excluded-artifact list. |
| **G54 External action consent** | SMS, publishing, prize submission, and paid services require separate concrete human instruction. | Human approval record or `blocked` status. |
| **G55 Desktop accessibility** | Desktop/web UI changes include keyboard, focus, contrast, and WCAG 2.2 checks. | Automated and manual accessibility receipts. |
| **G56 Rollback and lease** | Every Rust slice has a revert path and branch lease expiry. | Branch/lease record and rollback command. |

## 7. Execution waves

### Wave 0 — Baseline and documentation repair

- Regenerate declaration/test/tool counts from `self_audit`.
- Update stale `ROADMAP.md` header to the actually adopted plan and release only after evidence is available.
- Record current timings for tests, lint, audit, Lean build, and web checks.
- Create the RSI inquiry log and link it from the attempt ledger.

### Wave 1 — Close the SO-RSI detection loop

- Invoke SO-RSI anomaly detection automatically after each RSI iteration.
- Turn recurrence/reversal/expectation-mismatch findings into inspectable blockers.
- Add regression tests for the detector integration without weakening existing tests.

### Wave 2 — Rust foundation

- Create the Rust workspace and minimal core crate.
- Add the first characterization-test adapter.
- Port one pure deterministic module end to end.
- Publish a parity report with exact commands and outputs.

### Wave 3 — Engineering acceleration

- Test PR-scoped Lake cache behavior on a branch; keep main cache behavior unless measurements justify a change.
- Evaluate memory-isolated Lean replay jobs for heavy modules.
- Generate counts from one source.
- Make `sanitize_records` fail closed for non-string scalar values if tests confirm the current coercion risk.
- Evaluate a local parallel test runner as a development-only fast path; CI gates remain unchanged.

### Wave 4 — Optional desktop/web spikes

- Evaluate WebSite Auditor official UI/CLI for SEO reference and benchmarking; keep feature claims unverified until official documentation is accessible.
- Evaluate desktop framework and accessibility requirements.
- Keep real-browser WebGPU and worker tests explicitly separate from DOM-shim tests.

### Wave 5 — Research and release train

- Continue source-faithful Lean research only after engineering slices are stable.
- Preserve the V21 release train until a new measured baseline supports changes.
- Any tag/release requires green CI on the exact commit, `release_gate.py`, `self_audit` 0/0, and the slice contract.

## 8. Queue Q-V22-0..16

| ID | Work | Exit evidence | Initial status |
|---|---|---|---|
| Q-V22-0 | Adopt plan and record baseline | Adoption note + raw baseline file | proposed |
| Q-V22-1 | Repair stale ROADMAP header | Diff + self_audit | ready |
| Q-V22-2 | Wire SO-RSI into RSI loop | integration test + sample receipt | ready |
| Q-V22-3 | Create Rust workspace skeleton | `cargo` check + license review | blocked on Wave 0 |
| Q-V22-4 | Port first pure module with parity tests | G50 report | blocked on Q-V22-3 |
| Q-V22-5 | Add Lean process adapter incrementally | adapter tests + kernel receipts | blocked on Q-V22-4 |
| Q-V22-6 | Measure PR-scoped Lake cache experiment | branch CI timings + cache ids | ready as experiment |
| Q-V22-7 | Evaluate isolated heavy-module Lean replay | job design + resource evidence | blocked on measurement |
| Q-V22-8 | Single-source generated counts | generator + G42 test | ready |
| Q-V22-9 | Fail-closed transport scalar validation | regression tests | ready after test confirmation |
| Q-V22-10 | Evaluate local parallel test fast path | timing comparison | ready as experiment |
| Q-V22-11 | Evaluate WebSite Auditor SEO integration | official UI/CLI/docs receipt + target-site benchmark; no binary inspection | product identified; official docs fetch blocked; target site required |
| Q-V22-12 | Optional SMS integration | separate human instruction + license review | **blocked by default** |
| Q-V22-13 | Benchmark report | raw baseline/candidate data | after Waves 0–3 |
| Q-V22-14 | Independent audit of Rust parity | auditor ≠ author receipt | after Q-V22-4 |
| Q-V22-15 | Release decision | all release gates green | human/gate bound |
| Q-V22-16 | Ranorex UI-test evaluation for HCSMath | official CLI/API help + sample-based test receipt; no binary inspection | ready within license; target app required |

## 9. RSI build-test-fix loop

For every target slice:

```text
SELECT -> CHECKPOINT -> EXECUTE -> CAPTURE -> CLASSIFY -> REPRODUCE
-> HYPOTHESIZE -> MINIMAL_PATCH -> BUILD_TEST -> SO_RSI_SCAN
-> VERIFY -> INDEPENDENT_AUDIT -> RECORD -> NEXT_SLICE
```

Rules:

1. Capture stdout, stderr, exit code, diff, and duration.
2. On failure, extract the exact assertion or compiler error.
3. Form one minimal hypothesis and one minimal patch.
4. Run the affected tests immediately.
5. Run SO-RSI detectors over new attempt records.
6. If recurrence or reversal appears, investigate the mechanism instead of repeatedly patching symptoms.
7. After at most three evidenced fix attempts on one slice, mark it `blocked` with the exact decision needed.
8. Never weaken tests to obtain a green result.
9. Author and auditor are different roles for each completed slice.

## 10. Benchmark and speed model

Each benchmark record contains:

```text
timestamp_utc, slice, command, baseline_ms, candidate_ms, cache_state,
os, rust/python/tool versions, exit_code, raw_log_path
```

Speed is claimed only as:

```text
measured_change = (baseline_ms - candidate_ms) / baseline_ms
```

with sample count and variance. A single fast run is not a trend. A missing baseline is `unverified`.

## 11. Desktop, SEO, Ranorex, and SMS boundaries

- **Desktop:** local HCSMath cockpit and future Rust desktop spike are in scope; third-party desktop programs are not automatically in scope.
- **SEO / WebSite Auditor:** identified from the desktop shortcut as Link-AssistantCom WebSite Auditor; official URL https://www.link-assistant.com/website-auditor/. It may be used as an SEO reference/benchmark tool within license. Decompilation is excluded, and feature claims require accessible official documentation.
- **SMS:** excluded by default. A future integration requires explicit recipient, message content, provider authorization, license review, and a human approval record.
- **Ranorex:** official CLI/API and samples may be used for authorized HCSMath UI tests within license. Decompilation and proprietary implementation porting remain excluded.

## 12. Risks and blockers

| Risk | Mitigation |
|---|---|
| Rust big-bang rewrite | Incremental per-module parity only. |
| Cache pollution or incorrect restore | Branch-scoped experiment with cache ids and rollback. |
| Heavy Lean replay crashes | Memory-isolated jobs; never claim replay coverage that did not run. |
| Dependency supply-chain risk | Minimal dependencies and G51 review. |
| Stale counts | Generate from `self_audit` under G42. |
| Unauthorized third-party use | G49/G53 scope review; excluded artifacts remain untouched. |
| External SMS/publishing without consent | G54; default `blocked`. |
| Autonomy becomes unattended risk | 2-minute reminder-only ping plus inspectable ledger; no wait condition. |

## 13. Definition of Done for this plan

- V22 is adopted or explicitly rejected by TimFromHCS.
- Baseline measurements are recorded.
- ROADMAP and counts are synchronized with evidence.
- SO-RSI runs automatically in the RSI loop with tests.
- Ranorex official CLI/API usage for HCSMath UI tests is evaluated and receipted without binary inspection.
- WebSite Auditor SEO reference/benchmark usage is receipted without binary inspection or unverified feature claims.
- At least one pure Rust module has a complete parity report.
- All new gates have executable checks or an explicit blocker.
- No external publishing, SMS, prize submission, or unauthorized third-party reverse engineering occurred.

## 14. Non-claims

- No claim that all PC programs can or should be ported.
- No claim that a paid SMS subscription was verified.
- No claim that Rust is already faster than Python.
- No claim that WebGPU works in Pyodide workers without a real probe.
- No claim that WebSite Auditor features were verified beyond local product identification while official documentation is inaccessible.
- No claim that SO-RSI paper results transfer automatically to HCSMath.
- No claim of formal verification without Lean kernel evidence.
- No claim of novelty, prize eligibility, or SOTA leadership without primary evidence.

## Appendix A — Core commands

```bash
python -m unittest discover -s tests
python -m ruff check src scripts tests
python scripts/check_change.py
python scripts/self_audit.py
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
- https://www.link-assistant.com/website-auditor/ (URL recorded from the local desktop shortcut; page fetch blocked by tool network policy)
- https://www.w3.org/TR/WCAG22/

All source checks: 2026-12-26 UTC.
