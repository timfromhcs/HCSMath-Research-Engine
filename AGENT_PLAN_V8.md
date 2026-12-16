# AGENT_PLAN_V8 — Masterplan v0.6.36 → v2.0.0 stable: autonomous proof engine, SHWTY roles, HARD gates

- **Date:** 2026-12-16 · **Status:** Active Masterplan (supersedes execution order of PLAN V1–V7; `AGENTS.md` hard rules remain supreme and override this plan on any conflict).
- **Baseline at authoring (verified locally):** `VERSION 0.6.36`; corpus **281** Lean declarations; Python tests **206** (1 skipped, optional Z3 absent); `scripts/self_audit.py` green (`ok: true`, 0 failures/0 warnings, 264 files scanned); full `lake build` exit 0 (18300 jobs); new `scripts/axiom_sweep.py` **281/281** with only `propext`/`Classical.choice`/`Quot.sound` or none and zero `sorryAx`; V7-2..11 additions (incl. Erdos406 n≤20 and cp1252 CLI fix) integrated on local branch `agent/lead-v8-integration` (commits `8aecf0a` corpus, `f9a990c` hygiene, `978dcb0` engine, `bd7761d` CI, `d3a668a`/`df18413` docs, `ac4fa34` tests/counts, `cd14980` Erdos406 n≤20 + docs, `987a86a` cp1252 fix/206 tests/docs) but **not pushed/merged to main** at this receipt (commit `16ac557` contains the A11-3/A11-4 fixes only).
- **Web recheck 2026-12-16:** Erdős #406/#137/#373/#1004 re-read from erdosproblems.com (all OPEN; page last-edited 2026-04-13 / 2026-12-15 / 2026-12-15 / 2026-04-12 respectively); 2026 prize claims (RH, Navier–Stokes, Beal) re-read from CMI (2026-12-04), MIT/Sutherland Beal verification page (2026-12-15), Euronews (2026-12-16) and tracker pages — all remain `claimed / unverified`, no sponsor award. See `research/WEB_RECHECK_2026-12-16.md`.
- **Permanent Roles (unchanged from V5/V6/V7):**
  - **Lead (this session: coder + Lean verifier + problem solver):** integration, commits/branches, audits, engine/tool work, release-readiness (no push/publish without human approval), plan maintenance.
  - **SHWTY (cloud helper):** theorem creator (Lean formalization + fidelity records), web searcher (primary-source/prize/literature rechecks), bug hunter (tests/failures/regression), replicator (clean-worktree builds/checksums/attestations).
  - **Problem Former (shared):** verbatim, sourced, dated fidelity records before any target enters proof work.
  - **Auditor:** independent re-check; author ≠ auditor in the same wave.

---

## 0. HARD GATES (G0–G12) — required for every "verified / merged / released" claim

| Gate | Requirement | Evidence |
|---|---|---|
| **G1 Kernel-exact** | Only an exact proposition accepted by the Lean kernel, in a file with no `sorry`/`admit` and no `sorryAx` in `#print axioms`, is `formally_verified` — and only that proposition. | `lake build`; `scripts/axiom_sweep.py`; `#print axioms` |
| **G2 Fidelity** | Verbatim source statement + URL + date checked + translation notes before formalization; a proof of a mistranslated statement verifies nothing. | `research/` fidelity record; `templates/statement_record.md` |
| **G3 Independent audit** | Author ≠ auditor; rebuild, recount, re-run tests/sweep, spot-check citations/diffs. | Audit report with commands/SHAs |
| **G4 CI** | CI green on the exact commit (or a documented local equivalent; CI is mandatory for any release). | CI run ID + job status |
| **G5 Self-audit** | `scripts/self_audit.py` 0 failures/0 warnings; README/web counts equal live recounts; freeze inventory hash intact. | JSON report |
| **G6 No fake green** | No weakened tests, silenced audits, skipped checks without a recorded reason, or invented citations. | Diff review; FAILED_APPROACHES |
| **G7 Human gate** | No push/tag/release/publish, external-repo edits, credentials, paid compute/costs without explicit human approval. Local commits/branches/draft artifacts are allowed. | Issue #1 / STATUS decision record |
| **G8 Taxonomy** | Every result tagged exactly: `claimed_unbuilt` / `built_kernel_checked` / `refereed` / `prize_eligible` (or `formally_verified` / `pending_verification` / `claimed / unverified` / `conjecture` / `blocked` / `unverified`). No "essentially equivalent" claims. | STATUS/VERIFIED_RESULTS/tracker |
| **G9 Corpus stability** | v1.0.0 freeze: removals/renames fail CI; additions allowed; freeze content hash pinned. Any hygiene correction is documented, audited, and re-hashed explicitly. | `research/CORPUS_FREEZE_2026-12-15.txt` + `self_audit.py` |
| **G10 Artifacts** | Release assets carry SHA256SUMS (`--strict`) + SLSA provenance; checksums verified offline; build reproducible from a clean worktree. | Checksums/attestation receipts |
| **G11 Second kernel** | Core modules replayed through `leanchecker` (or another pinned checker); Mathlib replay segfault is scoped/explained, not hidden. | CI leanchecker log |
| **G12 Docs sync** | `STATUS.md`, `README.md`, `VERIFIED_RESULTS.md`, `web/data.json`, graphics match actual counts/dates; no stale "209/189" style numbers. | Self-audit + delta sweep |

**Rule:** if a gate cannot be evidenced, the claim is `blocked` or `unverified` — never "done". After ≤3 evidenced repair attempts on a slice, circuit-break to `blocked` with the exact decision needed.

---

## 1. Autonomy matrix (fully allowed vs human-gated)

**Fully allowed inside the repo, without further approval:**
- Edit docs/Lean/Python/tests/workflows locally; run builds/tests/audits/leanchecker/sweeps; build packages locally; create/local commits on feature branches; open draft artifacts in `publication/`; web research; issue comments; reorganize plan/docs; add tests/regression locks; fix root causes (not weaken tests); update STATUS/VERIFIED_RESULTS with exact evidence.

**Human-gated (AGENTS.md hard rule 4):**
- `git push`, tags, releases, publishing to PyPI/Vercel/arXiv/Zenodo/GitHub, edits to external repos (CQ-HECS/HCSUDA/etc.), credentials/secrets, paid compute/costs, any action that changes a public claim without a kernel/referee trail.
- Standing exception used so far: a reviewed `VERSION` bump on the auto-release line (still requires green CI and the gate checklist).

**Collaboration rules:**
- One main writer per round; claim the slice in issue #1 before a big wave; lease/heartbeat (`AGENT_COMMS.md`); no overwrite/force-push; one bundled commit per slice; author ≠ auditor; record blockers with the exact decision needed.
- SHWTY tasks are explicit and bounded: theorem creation (with fidelity record), web search (primary sources + dates), bug hunting (failing test first), replication (clean worktree/checksums). SHWTY must not claim novelty or a prize solution.

---

## 2. Current state and evidence (2026-12-16)

| Item | Evidence | Status |
|---|---|---|
| Version | `VERSION` = 0.6.36 | Released line; V7 work on local branch, not merged/pushed |
| Corpus | 285 declarations; V7-2..14: Erdos406 (+15), Erdos406 n≤20 (+5), Erdos137 (+12), Erdos373 (+11), Erdos1004 (+12), Sidon (+7), GreenAdditive (+7), BealBounds (+7) | Kernel-checked locally |
| Python tests | 215 (1 skipped, Z3 absent) | Green locally |
| Self-audit | `ok: true`, 0 failures/0 warnings, 262 files | Green locally |
| Full Lean build | `lake build` exit 0, 18300 jobs (main + clean worktree at `d3a668a` after cache refresh) | Green locally/clean |
| Axiom sweep | `scripts/axiom_sweep.py` OK 285/285; allowed axioms only; duplicate names fail closed | Green locally (new) |
| CI workflow | Extended: leanchecker includes seven new core modules; full axiom sweep step added | **Not run on the exact V7 commit** (no push per G7); local steps verified |
| Clean-worktree rebuild | HEAD `e1bb45f`: after `lake exe cache get` (9117 files), clean rebuild 18300 jobs green (294 s incl. re-fetch); sweep 285/285, self_audit 285/214/260 (clean tree; working tree 268/269 includes ignored build artifacts), full tests 214 OK (157 s); **leanchecker 19/19 EXIT=0 in the clean tree (lc4)**. Earlier clean at `987a86a` (cache re-fetch) 18300 jobs green (143 s). First attempt at `d3a668a` had a missing `NormLeOne.olean.private` (cache gap), resolved by re-fetch. Main tree: 19/19 at `6b5f9c6`, V7-14 modules exit 0 individually | Green (clean) |
| Local integration | Branch `agent/lead-v8-integration`: `8aecf0a` corpus, `f9a990c` hygiene, `978dcb0` engine, `bd7761d` CI, `d3a668a` docs, `df18413` README/STATUS/V8 follow-up, `ac4fa34` tests/counts, `cd14980` Erdos406 n≤20 + docs, `987a86a` cp1252 fix/206 tests/docs, `cc8fe92` clean-worktree receipt, `6b5f9c6` V7-13 (Erdos137 k=5/Erdos1004 K=6, fuzz/fixtures, 283/214), `e1bb45f` V7-14 (Erdos137 k=6/Erdos1004 K=7, 285/214), `858d4fb` V7-15 (offline trust/provenance badges), `079b39f` STATUS receipt, V7-16 `/attempts/tracker` + test (285/215), V7-17 tracker UI (web-only) | Local only; not main/remote |
| Web demo | Live on Vercel (project `hcsmediacorp/web`); `web/data.json` 285/215/v0.6.36 | Deployed earlier; data synced locally |
| Releases | v0.6.36 latest; assets/checksums/SLSA receipts through 0.6.36 | Historical |
| Hygiene | Wave6 duplicate `dvd_add_nat` → `dvd_add_nat_wave6`; freeze/hash updated; duplicate detection added | Fixed locally, needs independent audit |
| Known limitations | leanchecker Mathlib replay segfault (scoped core replay); Pantograph no v4.36.0 build; local smoke hangs intermittently; SorryDB static/API reachable (60 s) and `/sorries/` verified (3139 tasks, schema captured) but live task ingestion not run → unverified; Discussions disabled; Vercel deploy account/approval; CI not run on local-only V7 branch; clean-worktree cache gap resolved by re-fetch | Tracked |

**Honest gap:** the V7 work is committed on local branch `agent/lead-v8-integration`, but not merged/pushed to `main`/remote. The full build/tests/sweep prove it locally, but G4 (CI on the exact commit) and G7 (push/merge) require human action or an explicit push approval. Do not claim "CI green on 285/215" until that run exists.

---

## 3. Milestones and exit criteria

### M0 — Integration/hygiene (this slice; locally done, pending commit/CI)
- Exit: V7-2..14 committed on a branch with a coherent message; Wave6 rename + freeze/hash update audited; `axiom_sweep.py` and CI changes reviewed; STATUS/VERIFIED_RESULTS/README/web counts 285/215; clean rebuild at `e1bb45f` (18300, 294 s after cache get) + sweep/self_audit/tests green + **leanchecker 19/19 EXIT=0 clean (lc4)**; issue #1 receipt. Push/merge/CI: human gate.

### M1 — v1.0.0 gate (kernel-assured foundation)
1. Close remaining audit findings with regression tests (A11-3/A11-4 fixed in `16ac557`; A12-1..A12-4 fixed in `7a2d1b9`; re-audit round 13 on v0.6.36).
2. Corpus freeze window elapsed; every verified theorem cited with a CI run (coverage); freeze hash stable; hygiene corrections documented.
3. Second-kernel replay green for all core modules (CI now includes the seven new files); leanchecker Mathlib replay scoped/explained.
4. Packaging assets: wheel/EXE/installer + SHA256SUMS `--strict` + SLSA attestations; clean-worktree rebuild; checksum verify.
5. Gate review: `STATUS.md` synchronized; `VERSION` bump to 1.0.0 only via the standing auto-release line after all boxes evidenced. No date claims.

### M2 — v1.1.0–v1.3.0 research ingestion & multi-kernel escalation
1. Read-only `formal-conjectures`/`SorryDB`/`Compfiles` adapters with provenance (URL, date, proposition hash), offline fixtures, and a hard rule: external artifacts are `claimed_unbuilt` until kernel-checked locally.
2. External checker evaluation (`nanoda`/`lean4lean`/memory-bounded `leanchecker`) on Mathlib-importing modules in CI; adopt only what runs reproducibly with pinned versions.
3. Structured `attempts.jsonl` analytics: tactic ladder vs Z3 vs REPL solve rates per family; dashboards read-only.

### M3 — v1.4.0–v1.7.0 autonomous proof & falsification engine
1. Unified `LoopRunner`: TheoremDB → proposer (tactic ladder + loopback LLM) → REPL adapter (warm isolated sessions) → counterexample/Z3 → kernel → VERIFIED_RESULTS/FAILED_APPROACHES; circuit breaker ≤3, quarantine, regression locks.
2. Autonomous Erdős/Green/Compfiles sprints on Tier-1 sub-lemmas (start with #406/#137/#373/#1004 extensions), each with fidelity record, kernel check, axiom sweep, independent audit.
3. Automated `author ≠ auditor` gate on every autonomous PR/slice; no `formally_verified` from the API/LLM layer.

### M4 — v1.8.0–v2.0.0 distributed multi-agent research & local AI (human-gated)
1. Local-AI prover integration only after `LOCAL_AI_TRAINING_GATES_2026-12-15.md` (recipe-hash manifest, atomic checkpoints, silent-wrong audit, RSS/time benchmark) and TimFromHCS hardware/training approval. No weight downloads/training without approval.
2. Live Research Observatory (`web/`): attempts ledger, Tier 0–2 tracker, claim-taxonomy badges, kernel-check provenance; Vercel deploy only with account/approval.
3. v2.0.0: full end-to-end loop demonstrated on ≥10 Tier-1 sub-lemmas + ≥1 SorryDB/Compfiles target, all kernel-checked with independent audit, release assets/G1–G12 green.

**v2.0.0 "stable" definition (measurable, no date claims):**
- G1–G12 hold on the release commit; full CI green; clean-worktree rebuild; leanchecker core replay; artifact checksums/SLSA; self-audit 0 warnings; independent audit report (author ≠ auditor); ≥10 Tier-1 sub-lemmas + ≥1 benchmark target kernel-checked; observatory live or deploy blocker documented; zero open P0 blockers; explicit non-claims (no prize solution, no local training without gates). "Stable" = freeze window + green CI + reproducible artifacts, not a date.

---

## 4. Execution queue (autonomous order; owners + exit criteria)

| ID | Owner | Slice | Exit criteria | State |
|---|---|---|---|---|
| Q0 | Lead (me) | Integrate V7-2..14; hygiene fix; axiom sweep; CI extension; docs sync | Coherent local commits through the V7-14 commit; self_audit/sweep/build/tests green; issue #1 receipt; push/merge/CI pending human gate | Locally committed through the V7-14 code/docs commit; clean rebuild/leanchecker receipt at `e1bb45f` (18300 green, sweep 285/285, self_audit 285/214/260, suite 214 OK, leanchecker 19/19 EXIT=0 clean) recorded in Q4/VERIFIED_RESULTS; push/merge/CI pending human gate |
| Q1 | SHWTY | Theorem creation: one new Tier-1 sub-lemma per 2-slice (done: Erdos406 n≤20 V7-10; Erdos373 10! = 3!5!7! example V7-12; Erdos137 k=5≤20 and Erdos1004 K=6 n=16 V7-13; Erdos137 k=6≤50 and Erdos1004 K=7 n=16 V7-14; next candidates: none queued) | Fidelity record + Lean file + kernel + sweep 285+N/285+N + self_audit delta + independent audit; no prize/full-conjecture claim | Erdos406 n≤20, Erdos373 k=3, Erdos137 k=5/k=6 and Erdos1004 K=6/K=7 done (285/285); 12 candidates queued in `research/V2_CANDIDATES_2026-12-16.md` (C1–C12, research only, no Lean changes); selection pending |
| Q2 | SHWTY | Web searcher: finish SorryDB access; re-check Formal Conjectures/SorryDB/Compfiles; update `PRIZE_TRACKER_DATA`/`BIG_PROBLEMS` with 2026-12-16 findings | Dated report; primary-source quotes; downgrade unverified claims; no status upgrade without evidence | `research/WEB_RECHECK_2026-12-16.md` + prize addendum done; SorryDB static/API reachable (60 s) and `/sorries/` verified (3139 tasks, schema captured); live task ingestion not run → unverified; docs updated (`f12cade`…`5582916`) |
| Q3 | Lead (bug hunter) | Mutation/property/fuzz/CI-flake audit; packaging smoke; fix root causes with regression tests | 0 new failures; regression locks; ≤3 attempts then blocked; clean build reproducible | Clean-worktree rebuild + 19/19 leanchecker green at `6b5f9c6`; ingest axiom-placeholder tests; wheel/venv + implication CLI smoke after cp1252 fix; fuzz `tests/test_fuzz.py` (3 tests) and offline fixtures `tests/test_fixtures.py` (5 tests) added; full suite 215 OK (1 skipped; 5 green runs at 84–236 s) including test_mutations/test_properties; dedicated mutation/CI-flake smoke at final HEAD `c588149` (docs-only): `tests.test_mutations` + `tests.test_properties` + `tests.test_fuzz` + `tests.test_packaging` → 30 tests OK in 3.2 s, exit 0 (working tree). |
| Q4 | Lead/auditor | Independent Lean audit: hygiene fix, sweep, freeze hash, duplicate names, clean-worktree rebuild, leanchecker all core modules | Audit report; no duplicate/sorryAx/non-allowlisted axioms; G1/G3/G5/G11 evidence | Audit at fa4922d PASS with doc corrections (moving target to e1bb45f; clean 260 vs working 268/269 labeling; README/STATUS wording). At e1bb45f (V7-14): clean rebuild 18300 (294 s after cache get), sweep 285/285, self_audit 285/214/260, tests 214 OK, **leanchecker 19/19 EXIT=0 clean (lc4)**. At 707287b (V7-16): suite 215 OK, self_audit 285/215/269 working; **sign-off PASS by audit session ses_d7fc7e50dffeCT0UM0qpsureOF**, doc-only cef107d. At 10ae85d (V7-17): clean build 18300, sweep 285/285, self_audit 285/215/268 clean (260 clean worktree), suite 215 OK (235 s), leanchecker 19/19; sign-off PASS at `a8c6564` (docs-only correction; audit session `ses_d7f972fffffeivl91YC9QzUemD`, author != auditor). Final clean-tree verification at `5582916` (docs-only): build 18300, sweep 285/285, self_audit 285/215/260, suite 215 OK (223 s). Final clean-HEAD leanchecker replay at `9ddbd98` (clean worktree, LEAN_NUM_THREADS=1): **19/19, FAILED: empty**; `5768517` is research-only (candidate queue) and carries it. Q4 closed (no further Lean changes since `e1bb45f`); push/merge/CI still human-gated. |
| Q5 | Coordinator/Lead | v1.0.0 gate review: freeze window, CI, packaging, coverage, gate matrix | All M1 boxes evidenced; VERSION bump only via standing line | Local gates green (build/sweep/AxiomAudit/tests/self_audit); packaging evidence at 2026-12-16: 0.6.36 wheel in `dist-test/q3-final` (SHA256 `35474973E9A819BB30770D80FC0A44DE3E60B4ABA145B8D9FF5E9720CC8238C6`), clean venv install + implication `translate` exit 0; EXE/installer + SHA256SUMS with `--strict` verify OK. Still human-gated: CI run/push, freeze window, SLSA attestations, coverage-by-CI; v1.0.0 not claimable. Gate matrix: `research/V1_GATE_MATRIX_2026-12-16.md` |
| Q6 | SHWTY/Lead | V1.1 adapters: formal-conjectures/SorryDB/Compfiles read-only ingestion + offline fixtures + tests | Adapter tests; provenance hashes; no external writes; `claimed_unbuilt` default | `ingest.py` adapter + formal_conjectures/SorryDB tests exist; offline Compfiles origin check passed; offline fixture suite added (`tests/fixtures/*.json` + `tests/test_fixtures.py`, 5 tests: CONJECTURE status, provenance hashes, no kernel check, determinism, origin rejection); no external writes |
| Q7 | Lead/Helper | V1.4 unified LoopRunner end-to-end on a known theorem; attempt log; circuit breaker; no fake verified | Reproducible report; failure classes; no `formally_verified` without kernel | Seeded `loop_once.py --research` pass ok (SELECT/COUNTEREXAMPLE/VERIFY, exit 0); full autonomous sprints/CI integration queued |
| Q8 | Lead | V2 observatory: attempts/tracker/provenance UI; draft deploy (no deploy without account/approval) | Build + screenshot/HTTP 200 (or documented blocker) | Offline Trust/Provenance badges added to `web/index.html` (data-driven: 285/215, external=conjecture only, no sorryAx); `/attempts/tracker` endpoint + test added (V7-16); attempts tracker UI button added (V7-17); no Lean change; HTTP smoke green (`/` 200, `/attempts/summary` 200, `/attempts/tracker` 200); draft deploy blocked/decision pending without Vercel account/approval; offline-only, live Vercel data may predate 285/215 |
| Q9 | Coordinator | v2.0.0 gate: M1–M4 + ≥10 sub-lemmas + ≥1 benchmark target + independent audit + assets | G1–G12; v2.0.0 definition; explicit non-claims | Queued; candidate queue C1–C12 in `research/V2_CANDIDATES_2026-12-16.md` (research only, no Lean changes); selection/gate still pending |

**Self-healing:** detect (CI/self-audit/delta/stale docs) → classify → ≤3 evidenced attempts (new hypothesis + new evidence each) → circuit-break to `blocked` with exact decision → quarantine red main → record in `AGENT_COMMS.md`/`FAILED_APPROACHES.md`/STATUS. Never fake green; never weaken tests.

---

## 5. Verification protocol (exact commands/evidence)

From repo root:
- `lake build` (in `lean/`) — full kernel build; exit 0.
- `python scripts/axiom_sweep.py` — 285/285 `#print axioms`; allowed axioms only; duplicate/missing/partial fail closed.
- `$env:PYTHONPATH="src"; python -m unittest discover -s tests` — 215 tests (1 skipped).
- `python scripts/self_audit.py` — invariants, freeze hash, README/web counts, web copies, workflow permissions, secret scan.
- `lake env lean HCSMath/AxiomAudit.lean` — core axiom readout.
- `lake env leanchecker HCSMath.<Module>` for every core module (CI list: Basic, Wave5–15, Erdos406/137/373/1004, Sidon, GreenAdditive, BealBounds).
- Clean-worktree rebuild: `git worktree add` at the integration commit; `lake exe cache get` + `lake build`; tests/self_audit/sweep; compare counts/SHAs.
- Delta sweep: theorem count before/after; list new declarations; ensure no removals/renames except documented hygiene corrections with updated freeze hash.
- CI: only after a push/human dispatch; record run ID/job status; otherwise label "local evidence, no CI run".

**Axiom policy:** allowed `propext`, `Classical.choice`, `Quot.sound` (or none). Any `sorryAx`, `axiom`, `native_decide`/unsafe reliance, or non-allowlisted axiom fails the sweep. `sorry`/`admit` under `lean/` fails CI/audit.

---

## 6. Prize / big-problems track (track-only; no solution claims)

Tier 0 (track, do not target directly): Poincaré closed; P vs NP, Hodge, BSD open; Riemann, Navier–Stokes, Yang–Mills (partial), Beal subject to 2026 `claimed / unverified` claims with no sponsor award. 2026-12-16 recheck:
- **RH:** Alpöge/Claude claim (2026-11-20), machine-checked/certified by Lean FRO + Mathlib Initiative (2026-11-21), written accounts/preprints (Liu 603 pp., Li 665 pp.), G.R.H. Polymath; CMI statement 2026-12-04 calls it historically significant, evaluation unhurried, no acceptance/award. Status: machine-checked, not refereed; `claimed / unverified` for prize purposes.
- **Navier–Stokes:** Alpöge/Buckmaster (2026-11-20) unforced blowup claim, partly checked, key certificate not released/interval step not formalized; OpenAI forced-blowup claim (2026-09-08) disputed. CMI 2026 announcement; no award.
- **Beal:** OpenAI claim (2026-12-14); MIT/Sutherland checks (2026-12-15) rebuilt 925 modules/176,218 lines with Lean 4.34.1/Mathlib d13f23b7; leanchecker + comparator pass; statement-fidelity/referee still open; AMS no award. Our `BealBounds` is bounded structural/non-coprime lemmas only, not the conjecture.
- Erdős #406/#137/#373/#1004: OPEN per erdosproblems.com (last edited 2026-04-13 / 2026-12-15 / 2026-12-15 / 2026-04-12). Website notes that formalizations "claim a proof" of stronger variants; those are not referee solutions and proof claims are 0. Our files prove only the stated finite/structural lemmas; the full conjectures remain open.
- Big problems (Collatz/Goldbach/Twin/abc etc.): finite checks/partial lemmas only; not solutions; barrier/formalization sub-lemmas allowed.
- Rule: every external fact carries source + date; `claimed / unverified` until primary/referee; no sponsor award assumed; no prize claim in README/STATUS without evidence.

---

## 7. Documentation/README improvements (concrete)

- Add an "Operating model / HARD gates / autonomy matrix / SHWTY roles / status vocabulary" section (mirror this plan's §0–§1, condensed).
- Add a "What is verified vs claimed" table: 285 kernel-checked declarations (machinery + finite sub-lemmas), 215 tests, 0 prize solutions, 0 claimed solutions; link VERIFIED_RESULTS/PRIZE_TRACKER.
- Add "How to run": Lake build/test/sweep/self_audit, Python tests with `PYTHONPATH=src`, web demo, packaging, clean-worktree rebuild.
- Add "Roadmap to v2.0.0" with M0–M4 and the v2 stable definition; explicit non-goals (no prize solution, no local training without gates, no fake green).
- Add "Known limitations": leanchecker Mathlib replay, Pantograph, smoke hang, CI-not-yet-on-V7, SorryDB transport, Discussions/Vercel blockers.
- Add "Agent collaboration": issue #1, leases, PGP, author≠auditor, one commit/slice.
- Update graphics from actual 285/215; remove stale 209/189/187 numbers everywhere.
- Keep docs in English; human-facing reports may be German; dates ISO 8601; every external fact source + date.

---

## 8. Risks / blockers / decisions needed

- **Push/merge/CI:** V7 work uncommitted; G4/G7 need human approval or a push. Exact decision: authorize push/merge to `main` + CI, or keep local-only.
- **Corpus hygiene:** Wave6 rename + freeze re-hash is a deliberate correction; independent auditor sign-off requested. If the auditor rejects the rename, fallback: keep the duplicate and treat the axiom sweep as warning-only with a documented blocker (not recommended).
- **leanchecker Mathlib replay:** prior segfault (exit 139) on full-root/Mathlib imports; core replay is the evidence. Decision needed only if a second-kernel Mathlib replay is required for v1.0.0.
- **Pantograph:** no v4.36.0 upstream build; REPL adapter fallback stands.
- **Smoke hang:** local EXE smoke intermittently hangs; clean tag worktree builds are the reliable route; record honestly, do not claim smoke exit 0 for a hung run.
- **SorryDB:** static/API reachable and `/sorries/` verified (3139 tasks, schema) on 2026-12-16; live task ingestion not run → treat task-level as unverified; no adapter claim yet.
- **Vercel/Discussions:** account/settings gates; drafts only.
- **Helper collision:** lease/claim in issue #1; one main writer; SHWTY must not overwrite V7 uncommitted work before Q0 commit.
- **P0 blockers:** any gate failure → STATUS + issue #1 with exact decision; ≤3 attempts then blocked; loop moves on.

---

## 9. Sources (checked 2026-12-16)

- Repo: `AGENTS.md`, `AGENT_PLAN_V4–V7`, `STATUS.md`, `VERIFIED_RESULTS.md`, `research/OPEN_PROBLEMS_DATA.md`, `research/PRIZE_TRACKER_DATA.md`, `research/BIG_PROBLEMS_2026-12-15.md`, `research/WEB_RECHECK_2026-12-16.md`, `research/CORPUS_FREEZE_2026-12-15.txt`, `.github/workflows/ci.yml`, `scripts/self_audit.py`, `scripts/axiom_sweep.py`.
- Erdős: https://erdosproblems.com/406 , /137 , /373 , /1004 (accessed 2026-12-16; page last-edited dates as above).
- CMI: https://www.claymath.org/news/millennium-prize-problems-update/ (2026-12-04).
- Beal verification: https://math.mit.edu/~drew/beal/ (2026-12-15); Euronews 2026-12-16; tracker pages (vibemathlab, Cairn Commons) for claim-status context.
- Formal Conjectures/SorryDB/Compfiles: official repos/sites; SorryDB static/API reachable and `/sorries/` verified (3139 tasks), live ingestion not run → unverified.
- Lean/Mathlib: v4.36.0 / Mathlib v4.36.0 pin; `leanchecker` bundled; comparator docs (as in V4–V7).

---

## 10. Immediate next actions (this session)

1. Verify Q0 local commits on a clean worktree (or after human push/CI); the branch already contains `8aecf0a`, `f9a990c`, `978dcb0`, `bd7761d` + docs. Do **not** push/tag/release without human approval.
2. Post issue #1 receipt: commit SHAs, local evidence (build/sweep/tests/self_audit), hygiene fix, CI workflow changes, blockers (push/CI), and explicit SHWTY assignments (Q1/Q2/Q3 read-only until Q0 merge).
3. Run independent audit (SHWTY or human) of the hygiene/freeze/sweep; clean-worktree rebuild; fix only with new evidence.
4. Start Q1/Q2/Q3 in parallel only after the lease/claim protocol; keep Q0 CI/push as the critical path.
5. Re-run the v2 gate matrix monthly/at milestones; update STATUS/VERIFIED_RESULTS/README with actual counts; never invent dates, awards, or novelty.