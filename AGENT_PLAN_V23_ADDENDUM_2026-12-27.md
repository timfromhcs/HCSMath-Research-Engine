# AGENT_PLAN_V23 Addendum 2026-12-27 — Complete masterplan `v3.17.0 -> v6.0.0` (adopted)

- **Date:** 2026-12-27 (UTC). **Status:** **ADOPTED** by the user directive of
  2026-12-27 ("complete masterplan ... new release ... README ... autonomous
  endless work"). This addendum is the active execution contract. It supersedes
  the execution order of V21 and V22; V21/V22 remain historical evidence. No
  `AGENT_PLAN_V24.md` is created until this plan's exit criteria pass or are
  explicitly blocked (anti-churn rule).
- **Hard boundary:** `AGENTS.md` hard rules override this plan. Kernel-checked
  exact propositions only; no `sorry`/`admit` in verified files; no invented
  proofs, citations, novelty, or prize terms.
- **Operating mode:** autonomous endless slice loop with a reminder-only 2-minute
  ping. The ping never waits, gates, pushes, tags, or releases.
- **Baseline at adoption:** `main` = `e8f17344b5f98b01e6ef0b84de302c842c03a3d5`
  (2026-12-27T10:27Z), `VERSION` 3.17.0, release **v3.17.0** published
  2026-12-26T16:05:19Z, 656 Lean declarations, 1131 test methods, Lean 4.37.1
  adopted, freeze v37 active (535 pinned) + v38 candidate (656, not active),
  `self_audit` 0 failures / 0 warnings, CI and Pages green on `e8f1734`.
  Local HEAD was 56 commits behind `origin/main`; it was fast-forwarded and the
  uncommitted Q-V22-20 entry was preserved. This commit prepares v3.18.0.

## 0. Executive summary

1. Reconcile the baseline and stale plan pointers before any new claim (done
   in v3.18.0: current release, counts, Lean pin, gate registry, README).
2. Close concrete engineering gaps without weakening gates: error ledger,
   dark-pattern scan, branch lease/rollback, research index, Compfiles
   reselection, Erdős #153 finite sub-lemmas.
3. Keep Lean 4.37.1 as the pinned toolchain; record the paranoid lane as
   budget-blocked (3 attempts, no checker rejection) rather than claiming a
   full paranoid pass.
4. Port Rust incrementally only after characterization/parity fixtures; Python
   remains the reference until each module passes G74.
5. Preserve every human-gated, key-holder-gated, elapsed-time-bound, and
   target-required item honestly.
6. Cut one stable release per coherent batch (v3.18.0 now), verify it on the
   exact commit, and only then continue. No release spam, no external
   publication without a separate human gate.

No speed, novelty, prize, SOTA, or formal-verification claim is made without
evidence. Erdős #153 remains OPEN; Compfiles coverage must be re-read from the
live dashboard, not from an unmerged PR summary.

## 1. Verified baseline and working-tree separation

| Item | Evidence at adoption | Treatment |
|---|---|---|
| GitHub release | `v3.17.0`, published `2026-12-26T16:05:19Z` | Release identity only |
| Local HEAD | `e8f1734` (after fast-forward) | Execution baseline |
| `VERSION` / pyproject | `3.17.0` | Bump to 3.18.0 in the release commit |
| `self_audit` | ok:true, 0 failures, 0 warnings, 656/1131/3.17.0 | Regenerate after every slice |
| Full suite (local) | 1128 run, 5 skipped, 1 environmental failure: `lake env` blocked by a stale/concurrent `.lake/packages/Cli/.git/index.lock`; CI RealLean lane is authoritative | Document, do not weaken or skip the test |
| Lean pin | `v4.37.1`; toolchain + manifest + REPL pin synced | Adoption verified by CI `52009573138` |
| Freeze | v37 active (535 pinned); v38 candidate 656 generated, not active | Re-hash deferred to v3.19.0 prep |
| CI / Pages | `52095285595` / `52095285591` success on `e8f1734`; Pages deploy success | Exact-SHA evidence |
| GitHub hardening | secret scanning + push protection ON; Dependabot alerts/security updates OFF (404/403); CodeQL not configured; rulesets/branch protection none; Actions `all` / `sha_pinning_required:false` | Owner clicks listed honestly; no settings claimed |
| External channels | PyPI, Vercel live, arXiv/Zenodo, prize submissions: not published / human-gated | Never claimed before URLs verify |

## 2. Research basis — bounded, primary, dated (2026-12-27)

| Topic | Source | Result / label |
|---|---|---|
| Erdős #153 | erdosproblems.com/153, Formal Conjectures `ErdosProblems/153.lean`, erdosproblems.ai claims | **OPEN.** Statement: finite Sidon `A`, `A+A={s_1<...<s_t}`, is `(1/t) Σ (s_{i+1}-s_i)^2 -> ∞`? Formal Conjectures carries a `sorry` stub. A 2026-05-16 Liu proof was withdrawn the same day; a 2026-12-20 submission is **PARTIAL** (exact f(n) for n≤10, f(2)-f(4), Erdős–Turan bound 16); a 59-lemma reduction R1 exists in a public repo. HCSMath has 110 zero-axiom `Erdos153Gap` theorems plus the `pairSums_length_mul_two_sidon` cardinality sub-lemma. No limit theorem is claimed. |
| Compfiles | dwrensha.github.io/compfiles, PR #234 | PR #234 (2026-07-27) **claims** IMO 1959–2026 (404) and USAMO 1972–2026 (306) complete/sorry-free, 443 files; this is `claimed / unverified` (PR merge/merge state not re-confirmed). The dashboard `all.html` currently lists **177** solved. Q-V22-19 must **reselect** a target from the live dashboard; do not claim 100% or reuse the stale "awaiting dashboard" note. |
| Lean 4.37.1 | leanprover/lean4 releases | 4.37.1 stable; 4.38.0-rc2 pre-release. Pin and manifest updated; paranoid lane blocked by hosted-runner budget, not by checker rejection. |
| MCP 2026-07-28 | modelcontextprotocol.io | Stateless deltas/spec confirmed; Q-V20-5 compat implemented. |
| Pyodide worker / WebGPU | pyodide.org, browser probes | Worker bridge + fallback implemented; real-browser timing and WebGPU-in-worker remain unmeasured locally. |
| Release hardening | PEP 740, GitHub docs | PEP 740 Final; no automatic publishing authorization. Checksums/SBOM/SLSA/attestations implemented. |
| Accessibility | WCAG 2.2 | Recommendation; target AA, measured contrast/keyboard/focus receipts. |

Labels: `verified-primary` = primary source checked; `claimed / unverified` =
secondary or unmerged claim; `unknown` = not checked. Every external fact keeps
source + date.

## 3. Canonical gates G1–G84

V22's **G1–G72 are authoritative** (idempotent release, solo-agent continuity,
claim freshness, workflow supply chain, PGP attestation v5, branch lease, ping
content/interval, error traceability/cap, corpus re-hash, independent release
audit, dual deploy, no dark patterns, SO-RSI recurrence, Lean 4.37.1 adoption,
publish-not-claimed, version sync, bounded-search transparency, claim-once,
queue restart, claim-to-proof, historical transparency, completion signal).

V23's G49–G60 are folded here as **G73–G84** to avoid duplicate gate numbers:

| Gate | Requirement | Evidence |
|---|---|---|
| G73 Clean-room provenance | Public/user-owned/licensed references only; no third-party decompilation or binary derivation | Source/license register with dates |
| G74 Rust parity | Port only after characterization/property tests on identical inputs; byte-exact hash parity where required | Per-module parity report |
| G75 Dependency supply chain | New Rust/npm/conda deps reviewed for license, maintenance, security | Dependency review receipt |
| G76 Benchmark honesty | Speed claims need baseline, candidate, cache state, command, raw timings, median/dispersion | Benchmark report; missing data = `unverified` |
| G77 Third-party boundary | No decompilation/disassembly/license bypass; official UI/API/docs only within license | Scope review + excluded-artifact list |
| G78 External action consent | SMS, publishing, prize submission, paid services need separate concrete human instruction | Human approval or `blocked` |
| G79 Accessibility | Keyboard, focus, contrast, WCAG 2.2 checks for UI changes | Automated/manual receipts |
| G80 Rollback and lease | Every slice has a revert path and branch-lease expiry; stale branches deleted/refreshed | Branch/lease record + revert check |
| G81 Freshness/real-repo tests | Freshness and RealLean run against the real repo/toolchain in CI; no hardcoded duplicate pins | CI receipt + test ids |
| G82 Single-source build inputs | Toolchain, Mathlib revision, installs, workflow YAML generated/validated from canonical files | CI diff/tests |
| G83 SEO target consent | WebSite Auditor only on an authorized target with robots.txt compliance and official UI/docs | Target authorization + audit receipt |
| G84 Documentation/anti-churn | Counts/pointers/contradictions reconciled; no V24 until V23 exit criteria pass or block | Documentation diff + addendum register |

Rule: a gate is satisfied only by the named evidence, not by prose. New gates
append; they never renumber G1–G84.

## 4. Architecture and invariants

```text
CLI / MCP stdio / HTTP :8765 / agent CLI / scripts
                              |
                    shared TOOL_REGISTRY
                              |
        AST/translator/counterexample/kernel/DB/attempts/SO-RSI/CAS/linalg
```

Binding invariants: `db.py:_guard` is the only path to `formally_verified`;
kernel/tool wrappers never self-upgrade; Z3/LLM/REPL/bounded search are not
proofs; `none_within_bound` keeps its label; `canonical_string` and
`proposition_hash` are load-bearing; Nat/truncated subtraction/`0|0`/CAS real
semantics are not conflated; HTTP keeps Host/Origin checks, optional CSRF,
strict JSON, 1 MiB cap, semaphore 8, 30 s deadline; subprocess env
allowlisting/secret stripping stays; budgets/AST caps fail closed; SO-RSI is
heuristic with `formally_verified: False`.

Rust target (incremental, no big-bang): `hcsmath-core` (pure math/AST/search),
`hcsmath-lean` (process/axiom audit), `hcsmath-cli`, optional
`hcsmath-server`/`wasm`/`desktop`. Port pure deterministic modules first; hash
sensitive modules only with byte-exact fixtures; process/transport adapters only
after security tests.

## 5. Execution waves

| Wave | Scope | Exit evidence | Queue |
|---|---|---|---|
| 0 | Baseline/anti-churn, gate consolidation, README/CHANGELOG/contract, v3.18.0 | Release gate OK, CI exact SHA, `verify_release` | Q-V24-0..2 |
| 1 | CI/test hardening: freshness, RealLean lane, YAML, pins, Pages gate, single-source; coverage/type-check measurement | CI receipts; no weakened gates | Q-V24-14, Q-V24-18 |
| 2 | SO-RSI loop integration, error ledger/cap, dark-pattern scan, branch lease/rollback | Integration tests, `check_errors`/`injection_scan` exit 0 | Q-V24-5..7 |
| 3 | Rust characterization fixtures + first pure-module parity | Parity report; byte-exact fixtures | Q-V24-8 |
| 4 | Authorized WebSite Auditor/Ranorex evaluation (only with target/license) | Official-channel receipt or explicit blocked | Q-V24-15/16 |
| 5 | Research/release blockers: Compfiles reselection, Erdős #153 finite sub-lemmas, paranoid decision, PGP key-holder, timed finals, freeze v38 | Kernel receipts or explicit blocked/key-holder/elapsed | Q-V24-3,4,9,10,11,12 |
| 6 | Release decision: exact-SHA CI, release gate, contract, assets, verification | `verify_release` exit 0 | Q-V24-17 |
| 7 | v6.0.0 finals: signed timed runs, clean-room rebuild, prize-traceable dry-run with human review | Signed reports, clean-room log, human receipt | Q-V24-17/19 |
| 8 | Endless slice loop + completion signal | STATUS state vector per cycle; queue all done/blocked | Q-V24-20 |

## 6. Queue Q-V24-0..20

| ID | Work | Exit evidence | Status |
|---|---|---|---|
| Q-V24-0 | Adopt V23, consolidate gates G73–G84, write this masterplan | This file + gate register | **done in v3.18.0** |
| Q-V24-1 | README/CHANGELOG to current state + GitHub best practices | README review + freshness tests | **done in v3.18.0** |
| Q-V24-2 | v3.18.0 gated release | CI exact SHA, release gate, assets, `verify_release` | **in progress** |
| Q-V24-3 | Reselect Compfiles target; formalize Usa1972P2 | IMO 404/404; USAMO 219/306 (87 missing); Usa1972P2 statement-only in `lean/HCSMath/Usa1972P2.lean` (quantifier corrected ∃→∀ 2026-12-28; still unproved), excluded from leanchecker replay; Usa1972P5 area-only statement-only in `lean/HCSMath/Usa1972P5.lean`; proofs next | **P2 statement corrected (∃→∀), still unproved; P2 lemma proof blocked after 3 attempts (unknown `det_fin_three`, `ring`, `ring_nf` unsolved; reverted to green `6ebc941`); P5 area statement-only done** — `be78927`/CI `52182400935`; P5 `37af167`/CI `52193650670` green |
| Q-V24-4 | Erdős #153 finite sub-lemmas (`isSidonList` equivalence, normalized gap checks) | Lean kernel + `#print axioms`, no sorry; OPEN preserved | in progress |
| Q-V24-5 | Error ledger G56/G68: append-only JSONL, cap 1000, `check_errors` | Script exit 0, tests, CI | **done** — `19a6c4c`, CI `52177548271` green |
| Q-V24-6 | Dark-pattern injection scan G60/G79 end-to-end | `dark_pattern_scan` exit 0, CI, tests | **done** — `af6bcbb`, CI `52179005745` green |
| Q-V24-7 | Branch lease/rollback G54/G80 | `lease_audit` exit 0, lease metadata, revert check | **done** — `36fb250`, CI `52180767494` green |
| Q-V24-8 | Rust characterization fixtures + first pure module parity | G74 parity report; fixtures before port | **done (first module)** — `rust/fixtures/so_rsi/` (basic/duplicates/single/empty), `so_rsi_fixtures.rs` green, Python characterization `test_rust_fixtures.py` green, PARITY.md G74 section; full port not claimed |
| Q-V24-9 | Lean 4.37.1 paranoid/adoption decision record | Run ids + explicit blocked reason | **done (documented)** — adoption CI `52009573138` + v3.18.0 CI `52175849157` green; fallback check `51925843174` green; paranoid **blocked: runner resource envelope** after 3 attempts (`51876186895` cancel / `51876267731` 25-min step timeout / `51921803248` runner cancel); `research/LEAN_4371_PARANOID_ADOPTION_2026-12-28.md` |
| Q-V24-10 | PGP Q-V17-53 bundle / key-holder signatures | Key-holder receipt | key-holder-bound |
| Q-V24-11 | Timed finals Q-V17-50/57 with segmented windows | Signed reports, gap table | elapsed-time-bound |
| Q-V24-12 | Freeze v38 re-hash at v3.19.0 prep | G9 receipt or defer-with-reason | ready |
| Q-V24-13 | Dual-deploy gate: Pages live/green; Vercel enable human decision | Workflow receipts + explicit enable | Pages green; Vercel human-gated |
| Q-V24-14 | Coverage/type-check evaluation (no weakening) | Measured recommendation | ready |
| Q-V24-15 | WebSite Auditor / Ranorex authorized evaluation | Official receipt or target/license blocked | blocked on target/license |
| Q-V24-16 | SMS integration | Separate human instruction + license review | **blocked by default** |
| Q-V24-17 | v6.0.0 readiness/release | All gates green, contract, assets, verify | gated |
| Q-V24-18 | Periodic primary-source research rounds / open-question refresh | Dated source register, no new claims without evidence | ready |
| Q-V24-19 | `research/INDEX.md` + disposition backlog for old receipts/freeze files | Index + disposition list | ready |
| Q-V24-20 | Endless slice loop + completion signal | STATUS state vector/queue table | active |

## 7. Release and README procedure (GitHub best practices)

**v3.18.0 slice:** this masterplan addendum; README/CHANGELOG current-state
and GitHub-best-practice sections; canonical gate registry G73–G84;
`research/contracts/v3.18.0.md`; STATUS entry; version bump 3.17.0 -> 3.18.0.
Non-goals: no external publication, no new math claims, no Rust port, no PGP/
timed-final completion, no toolchain change (4.37.1 already pinned).

Release checklist: clean tree -> VERSION/pyproject sync -> CHANGELOG entry ->
contract -> `self_audit` 0/0 -> `check_change` OK -> full suite (document the
environmental RealLean lock; CI RealLean lane authoritative) -> commit -> CI
exact-SHA green -> `release_gate.py --offline --require-contract` -> tag/auto
Release (draft -> Linux/Windows assets -> asset assertion -> publish) ->
`verify_release.py v3.18.0` -> append receipt. Never move a published tag;
fix forward. No PyPI/Vercel-live/arXiv/Zenodo/prize action without a separate
human gate.

README checklist: one-sentence value prop; badges (CI, latest release, license,
Python, Lean, tests); hero/screenshot; quickstart; features; requirements;
install; usage examples (CLI/agent/MCP/HTTP); development/tests; CI/CD;
security; documentation map; roadmap; limits/non-goals; contributing; code of
conduct; license/citation; no stale plan/release pointers; no unverified claims.

## 8. Autonomous endless loop and 2-minute ping

`SELECT -> CHECKPOINT -> EXECUTE -> TEST -> FIX (max 3 evidenced attempts) ->
SO-RSI -> VERIFY (kernel/#print axioms/sorry grep) -> RECORD -> COMMIT ->
RELEASE ONLY IF ALL GATES -> NEXT`. Failure: capture stdout/stderr/exit/diff,
one minimal hypothesis/patch, re-run affected tests, then `blocked` with the
exact decision. Never weaken tests or hide a red gate.

Ping (reminder-only, every 120 s ±10%, never a wait):

```text
[PING] VERSION=3.18.0 | FREEZE=v37 (535 pinned) / v38 candidate 656 | TESTS=1131/0 | CI_SHA=<exact-SHA> | PENDING=Q-V24-3..20, G73-G84 | STATE=<state-vector-hash>
```

State vector = VERSION + FREEZE + TESTS + CI_SHA + pending gates, hashed and
recorded before each cycle. If a ping is missed, log the anomaly and continue.
When every Q item is `done` or explicitly `blocked` with the exact decision,
emit the completion signal and pause until new targets are selected.

## 9. Definition of Done, risks, non-claims

**DoD:** all Q-V24 items `done` or explicitly `blocked` with the exact decision;
no hidden red build/test/audit/gate; releases verified on exact commits;
documentation/counts current; no unauthorized external action; no `sorry` in
verified files; plan churn controlled by the addendum register.

**Risks:** plan churn; dirty tree confused with release; full-Mathlib source
build OOM on this host (`std::bad_alloc`); CI cache/infra flakes; key-holder
delays; elapsed-time finals; third-party license/target gaps; Rust hash parity;
model/claim inflation; security settings left at default.

**Non-claims:** no Erdős #153 proof or disproof; no Compfiles 100% claim from
PR #234; no Rust speed claim; no dLLM/diffusion training; no cloud upload or
training; no full-model Vulkan run without B-007 approval; no external
publishing/prize/SMS; no SOTA/benchmark claim; no toolchain adoption beyond the
verified 4.37.1 pin.

## 10. Source register (checked 2026-12-27 UTC)

- https://erdosproblems.com/153 and https://erdosproblems.ai/wiki/problems/additive_bases/E0153
- https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/153.lean
- https://github.com/dwrensha/compfiles and https://dwrensha.github.io/compfiles/all.html (PR #234 claimed 404+306; dashboard 177)
- https://github.com/leanprover/lean4/releases (4.37.1 stable, 4.38.0-rc2 pre-release)
- https://modelcontextprotocol.io/specification/2026-07-28
- https://pyodide.org/en/stable/usage/webworker.html
- https://peps.python.org/pep-0740/
- https://www.w3.org/TR/WCAG22/
- Repository: https://github.com/timfromhcs/HCSMath-Research-Engine

All source checks: 2026-12-27 UTC. Secondary/unmerged claims remain
`claimed / unverified`; no result is promoted without the named local evidence.

## 2026-12-27 — Q-V24-5 error trace/ledger cap (G56/G68) done

- Implementation: `scripts/error_ledger.py` (schema v1, required keys, timezone-aware timestamps, append-only, atomic writes), `scripts/check_errors.py` (G56 validator), `scripts/ledger_cap.py` (G68 enforce/check), `tests/test_error_ledger.py` (11 tests), two CI steps in `.github/workflows/ci.yml`, and an empty `research/ERROR_TRACE.jsonl`.
- Semantics: `check_errors.py` exits 1 on malformed JSON/schema/missing required key/naive timestamp/unsupported event; `ledger_cap.py` archives the oldest entries to a timestamped `.archived.jsonl`, keeps the last 1000, and appends a `records_dropped` line to `research/ERROR_TRACE.jsonl.log`; corrupt input fails closed (no rewrite).
- Evidence: commit `19a6c4c`; CI `52177548271` green including the new G56/G68 steps, RealLean, full Lean build/axiom sweep, WCAG, ruff, Python 3.12/3.14/Windows; local full suite 1139 run / 5 skipped / OK; `self_audit` ok 0/0 (656/1142/3.18.0); `check_change` OK; readme-freshness OK.
- No release/version bump; no external action. Next: Q-V24-6 dark-pattern injection scan (G60/G79), then Q-V24-3 Compfiles reselect.

## 2026-12-27 — Q-V24-6 dark-pattern injection scan (G60/G79) done

- Implementation: `scripts/dark_pattern_scan.py` (11 default UI/tool-description files; patterns: false urgency/scarcity, confirmshaming/guilt, pre-checked hidden defaults, absolute deception claims; allowlist `research/dark_pattern_allowlist.txt` keyed `file|line|pattern_id`; missing file/invalid allowlist exit 1; JSON mode), 10 tests, one CI step, README verify command, and regenerated counts (1152).
- Evidence: commit `af6bcbb`; CI `52179005745` green including the new G60 step, RealLean, Lean build/axiom sweep, WCAG, ruff, Python 3.12/3.14/Windows; local full suite 1149 run / 5 skipped / OK; `self_audit` 0/0 (656/1152/3.18.0); `check_change` OK; readme-freshness OK; workflow YAML OK; scanner 0 findings/11 files.
- No release/version bump and no external action. G79 remains the separate WCAG 2.2 axe-core job; this scanner is the copy/prompt gate. Next: Q-V24-3 Compfiles reselect.

## 2026-12-27 — Q-V24-3 Compfiles reselection (target selected)

- Live dashboard: IMO 404 names/404 files/0 missing; USAMO 306 names/219 files/87 missing/0 extras. Shallow clone `4c1009c1d328939f3bb9923ffb62a796356d31da`: 404 `Imo*.lean` + 219 `Usa*.lean`. Full missing list in `research/Q-V24-3_COMPFILES_RESELECT_2026-12-27.md`.
- `COMPFILES_TARGETS.md` is superseded: its 10 candidates are not missing (IMO 404/404); its 292/112 counts are stale. PR #234 remains `claimed / unverified`; `all.html` 177 is not the coverage metric.
- Selected target **Usa1972P2** (earliest missing). Next: verbatim statement from the official 1972 USAMO paper, then a statement-only Lean formalization, kernel/axioms, freeze/receipt. No 100% claim; no release/external action.

## 2026-12-27 — Q-V24-7 branch lease/rollback (G54/G80) done

- `scripts/lease_audit.py` (schema, protected branches, expiry, unique branches, optional revert-commit existence/ancestor-of-HEAD checks), `research/branches/leases.jsonl` (header-only; empty OK), 11 tests, one CI step, README verify command; counts 1163.
- Evidence: commit `36fb250`; CI `52180767494` green including the new G54/G80 step, RealLean, Lean build/axiom sweep, WCAG, ruff, Python 3.12/3.14/Windows; local full suite 1160 run / 5 skipped / OK; `self_audit` 0/0 (656/1163/3.18.0); `check_change` OK; readme-freshness OK; lease audit 0/0; dark-pattern scan 0/11.
- No release/version bump and no external action. Next: Q-V24-3 formalization of Usa1972P2 (official statement fidelity → Lean statement-only → kernel/axioms → freeze/receipt).

## 2026-12-27 — Q-V24-3 Usa1972P2 statement-only formalization

- Added `lean/HCSMath/Usa1972P2.lean` (`AcuteSides` + `Usa1972P2Statement`, statement-only, no proof/placeholder), imported by `lean/HCSMath.lean`, and excluded from the leanchecker replay in `lean/replay_exclusions.txt` with reason. v38 freeze inventory regenerated (656 declarations; the statement `def` is not a theorem key).
- First CI `52181866704` was red only on the naive sorry/admit grep because the header mentioned `sorry`; removed the token in `be78927`. CI `52182400935` green: Lean build, axiom sweep, leanchecker replay, sorry/admit audit, RealLean, Python 3.12/3.14/Windows, WCAG, ruff.
- Local: full suite 1160/5 OK; `self_audit` 0/0 (656/1163/3.18.0); `check_change` OK; replay exclusions consistent (Usa1972P2 excluded).
- Status: statement-only formalization done; proof of the acute-face theorem is next (official 1972 paper fidelity still a caveat). No release/version bump/no external action.

## 2026-12-27 — Q-V24-3 next reselection: Usa1972P5

- Usa1972P2 statement-only remains the current slice (`be78927`/CI `52182400935` green).
- Per the loop prompt, reselected the next missing USAMO target: **Usa1972P5** (the other missing 1972 problem). Same fidelity gate: official 1972 USAMO paper/PDF, then statement-only Lean, kernel/axioms, freeze/receipt.
- No proof claim for either target yet; no release/version bump/no external action.

### P5 statement and fidelity (2026-12-27 research)

AoPS/prase text: convex pentagon `ABCDE`; the five triangles `ABC`, `BCD`, `CDE`, `DEA`, `EAB` each have area 1; prove all such pentagons have the same area, calculate it, and show infinitely many non-congruent pentagons exist. The 1972 USAMO had five problems; the dashboard's `P6` slot is not part of the paper. Substance: area `(5+√5)/2`; infinitely many non-congruent pentagons. Status: statement recorded; Lean statement-only split into (a) area theorem (formalizable) and (b) infinitude/non-congruence (parameterization + congruence quotient). (a) is the next slice; (b) is a separate decision. Official paper/PDF not independently fetched; prase changes wording only.
