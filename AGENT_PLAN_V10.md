# AGENT_PLAN_V10 — Masterplan v0.6.111 -> v3.0.0: self-healing build/test/fix loop, kernel-gated theorem prover + attempt ledger, HARD GATES v3, intermediate releases

- **Date:** 2026-12-18 (UTC)
- **Status:** Active Masterplan. Supersedes the execution order of `AGENT_PLAN_V4.md` ... `AGENT_PLAN_V9.md` and `docs/PLAN_V1` ... `docs/PLAN_V3` (and the GUI/API/MCP/prover plan `docs/PLAN_GUI_UI_UX_API_MCP_PROVER_2026-12-15.md` and `docs/PLAN_V2_PACKAGING_WEB_2026-12-15.md`). `AGENTS.md` hard rules remain supreme and override this plan on any conflict. Previous plans remain historical evidence and must not be deleted or rewritten.
- **Owner:** Lead (Runner + Builder + Coordinator) with SHWTY Helper (Hypothesis Finder + independent Auditor). Roles, claim taxonomy and the "author is not auditor of the same wave" rule from `AGENTS.md` stay in force.
- **Baseline (verified 2026-12-18, see section 2):** `main` = `4ba1860085e917dfcf1147aab14f664f45db5b84` (`v0.6.111`), `VERSION 0.6.111`, 380 Lean declarations, 251 Python tests, `self_audit` ok (380/251/0.6.111, 323 files, 0 failures / 0 warnings). Lean pinned `leanprover/lean4:v4.36.0`, Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` (`v4.36.0`). Main CI run `50218720132` is **RED** (Lean job step "Fetch Mathlib oleans and build" exit 143 after ~11m44s, at `[18294/18300] Built HCSMath.Erdos137`, no compile error). Latest GitHub release is `v0.6.109` (published 2026-12-17T19:25:51Z); tags `v0.6.110` / `v0.6.111` are missing; tag `v0.6.109` points to `5a98f56` whose `VERSION` is `0.6.111` (release mismatch, open anomaly). Local hardening branch `agent/lead-z3-mcp-agents-hardening` tip `0ca24c5` (counts 521) is NOT pushed. No v1.0.0 / v2.0.0 / v3.0.0 or prize claims exist.

---

## 0. HARD GATES v3 (G1-G16) — required for every verified / merged / released claim

Every gate is either evidenced by a linked artifact or the claim is `blocked` / `unverified`. HARD GATES v3 is stricter than V8 (G0-G12) and V9 (G1-G14): it adds a self-healing trace + attempt-ledger gate (G15) and a prover-honesty gate (G16), and it separates **per-claim**, **per-slice** and **per-release** scope.

| Gate | Requirement | Evidence | Scope |
|---|---|---|---|
| **G1 Kernel-exact** | Only an exact proposition accepted by the Lean kernel, in a file with no `sorry`/`admit` and no `sorryAx` in `#print axioms`, is `formally_verified` — and only that proposition. No "essentially equivalent" upgrades without a checked equivalence. | `lake build` exit 0; `scripts/axiom_sweep.py`; `#print axioms`; `AxiomAudit.lean` | claim |
| **G2 Fidelity** | Verbatim source statement + primary-source URL + date checked + translation notes + proposition hash before formalization. A proof of a mistranslated statement verifies nothing. | `research/` fidelity record; `templates/statement_record.md`; `src/hcsmath/fidelity.py` | claim |
| **G3 Independent audit** | Author != auditor in the same wave; rebuild, recount, re-run tests/sweep, spot-check citations and diffs. | Audit report with commands, SHAs, exit codes | claim / release |
| **G4 CI green on the exact commit** | CI green on the exact commit for any release; a local equivalent is allowed only for an intermediate local slice and must be labelled "local equivalent, CI pending", never for a tag/release. Retry discipline per section 5 (<=3 evidenced attempts, else `blocked`). | CI run ID + per-job conclusions | slice / release |
| **G5 Self-audit** | `scripts/self_audit.py` 0 failures / 0 warnings; README/web counts equal live recounts; freeze inventory hash intact. | JSON report stored in `research/` | slice / release |
| **G6 No fake green** | No weakened tests, silenced audits, skipped checks without a recorded reason, invented citations, or hidden red runs. Failed approaches are logged in `FAILED_APPROACHES.md`. | Diff review; run logs; `FAILED_APPROACHES.md` | slice / release |
| **G7 Human gate + standing auto-release line** | Allowed without new approval: local commits/branches/worktrees, tests, audits, builds, drafts, issue comments, web research. Allowed on the **standing auto-release line**: reviewed own-branch merges and pushes to `main`, plus auto-release, only when the local gate is green and the slice is claimed in issue #1. Human-gated: external publishing (PyPI/Vercel/arXiv/Zenodo), edits to external repos, credentials/secrets, paid compute/costs, rewriting/moving existing tags or history, and any first-time deviation (ask with exact command + impact + decision). | Issue #1 claim + signed receipts; STATUS decision record | all |
| **G8 Taxonomy** | Every result tagged exactly: `claimed_unbuilt` / `built_kernel_checked` / `refereed` / `prize_eligible` (or `formally_verified` / `pending_verification` / `claimed / unverified` / `conjecture` / `blocked` / `unverified`). No "essentially equivalent". | STATUS / VERIFIED_RESULTS / tracker | claim |
| **G9 Corpus stability** | Removals/renames fail CI; additions allowed; freeze content hash pinned. Any hygiene correction is documented, audited and re-hashed explicitly. | `research/CORPUS_FREEZE_*.txt` + `self_audit.py` | slice / release |
| **G10 Artifacts and supply chain** | Release assets carry SHA256SUMS (`--strict`) + SLSA provenance; checksums verify offline; build reproducible from a clean worktree; wheel/sdist/EXE/installer all accounted for. | Checksums + attestation receipts in `research/` | release |
| **G11 Second kernel** | Core modules replayed through `leanchecker` (or another pinned checker). Mathlib replay segfault is scoped and explained, never hidden. Full-corpus replay if a gate demands it. | CI leanchecker log; `research/` replay receipt | release |
| **G12 Docs/web/graphics sync** | `STATUS.md`, `README.md`, `VERIFIED_RESULTS.md`, `web/data.json`, graphics and badges match actual counts/dates; no stale numbers; every known limitation listed. | `self_audit` + delta sweep + packaging test | slice / release |
| **G13 Release integrity** | Tag == `VERSION`; tag points to the release commit; CHANGELOG entry; assets + checksums + SLSA + attestation number recorded; clean-worktree rebuild at the tag; CI green on the tagged commit. Existing anomalies are recorded/quarantined; moving/deleting a published tag is human-gated (G7), never silent. | `scripts/checksums.py --verify`, `research/ATTESTATION_VERIFY_*`, tag/VERSION check | release |
| **G14 Prize-proof scope gate** | Any new proof touching a prize-adjacent target (Erdos #*, Beal, RH, NS, etc.) carries an explicit scope record (which sub-lemma, what is NOT proved, explicit "not a solution to X"). Tagged `built_kernel_checked` at most — never `prize_eligible`/`refereed` without referee/publication/2y/acceptance evidence. A kernel-checked sub-lemma upgrades nothing about the prize. | Scope record + taxonomy row | claim |
| **G15 Self-healing trace and attempt ledger** | Every detected failure or red gate is classified, repaired or circuit-broken, and recorded in the append-only attempt/try ledger (`attempts.jsonl` family) with hypothesis, evidence command/output, new information and outcome. More than 3 evidenced attempts on a slice without new evidence -> `blocked` with the exact decision needed. | Ledger JSONL + STATUS/issue #1 receipt | slice / release |
| **G16 Prover honesty** | Prover, tactic search, Z3, counterexample finder, LLM, API/MCP and experiments can only produce candidates; only G1 upgrades a status. Bounded search results are not proofs. Ledger summaries are measurements on logged data, never proof claims. No local AI training/downloads/weights without the local-AI gates + explicit human approval. | Ledger records; scope notes; no status change without G1 evidence | claim / slice |

**Circuit-breaker rule (unchanged in spirit, now enforced by G15):** after at most **three evidenced repair attempts** on one slice (each attempt must bring new hypothesis + new evidence; no blind retries), the slice becomes `blocked` with the exact decision needed, written to `STATUS.md` and issue #1. Never fake green; never weaken tests.

---

## 1. Autonomy matrix (unchanged hard core, explicit boundaries)

**Fully allowed inside the repo without further approval:**
- Edit docs/Lean/Python/tests/workflows locally; run builds, tests, audits, sweeps, `leanchecker`, experiments; build packages locally; local commits/branches/worktrees; draft artifacts in `publication/`; web research; signed issue comments; plan/doc consolidation; add regression locks; fix root causes (not weaken tests); update STATUS/VERIFIED_RESULTS with exact evidence; record blockers.
- **Standing auto-release line (V9 section 1, reaffirmed):** reviewed local commits and own-branch merges/pushes to `main` + auto-release (tag + GitHub release via the existing workflow) are allowed when the local gate is green and the slice is claimed in issue #1. One main writer per round; lease/heartbeat per `AGENT_COMMS.md`; no force-push; no overwrite of other branches/worktrees.

**Human-gated (AGENTS.md hard rule 4):**
- External publishing (PyPI/Vercel/arXiv/Zenodo), GitHub releases beyond the auto-release line, edits to external repos (e.g. CQ-HECS, HCSUDA), credentials/secrets, paid compute/costs, any change to a public claim without kernel/referee trail.
- **Tag/history surgery**: re-pointing, deleting or force-pushing an existing tag (e.g. `v0.6.109` currently on `5a98f56` with `VERSION 0.6.111`) or rewriting `main` history — needs explicit human approval; until then record the anomaly and block the affected release claim.
- First-time actions not covered by the standing line: ask with exact command, impact, and decision needed.

**Collaboration rules:** SHWTY task claims/reports are PGP-cleared and bounded; helper work never upgrades status or pushes/tags/releases; findings get a Lead disposition (accept/reject/defer) with a tracking ID; implementation is one bundled commit per slice with regression tests; every wave has an auditor separate from its author; lease/heartbeat hygiene via `AGENT_COMMS.md`.

---

## 2. Baseline 2026-12-18 (evidence, honest gaps)

| Item | Evidence (2026-12-18) | Status |
|---|---|---|
| Main / remote | `main` = `origin/main` = `4ba1860085e917dfcf1147aab14f664f45db5b84`; working tree clean | Known |
| Version | `VERSION` = `0.6.111`; README badge says 0.6.111 | Content only; release pending |
| Corpus | 380 declarations (incl. `erdos406_le_1152`, `erdos137_k46_le_180`) | Kernel-checked locally |
| Python tests | 251 tests on main | Green locally and in CI Python jobs |
| Self-audit | ok: 380/251/0.6.111, 323 files scanned, 0 failures / 0 warnings | Green |
| Toolchain | `leanprover/lean4:v4.36.0`; Mathlib rev `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` (`v4.36.0`) | Pinned |
| CI on main | Run `50218720132` = failure. Python tests (Linux + Windows) and sorry/admit audit green. Lean job failed in "Fetch Mathlib oleans and build" (exit 143, SIGTERM, ~11m44s after step start 03:40:23Z, at `[18294/18300] Built HCSMath.Erdos137`); Axiom audit, sweep, leanchecker skipped. Auto Release `50220373495` skipped. | **RED (P0)** |
| Prior CI | Run `50200292681` on `84d1b37` also failed (runner stuck/restarted, exit 143); Packaging run `50200292694` on `84d1b37` failed (exit 143) | Recurring infra/flake pattern |
| Releases / tags | Latest GitHub release `v0.6.109` (published 2026-12-17T19:25:51Z, target `6563b73`, VERSION 0.6.109). Local/remote tags: last tag is `v0.6.109` -> `5a98f56` whose VERSION is 0.6.111; `v0.6.110` and `v0.6.111` missing. | Anomaly; release backlog |
| Local hardening stack | Branch `agent/lead-z3-mcp-agents-hardening` (worktree `wt/z3mcaph`) tip `0ca24c5` = F-H193..F-H195 + 7 tests, counts 521 (previous tips `7e3aa45` counts 514 F-H181..F-H183, `89112eb` counts 494). 60+ files / ~9.7k insertions behind main; not pushed. | Local only; merge-vs-hold decision pending |
| Other local branches | ~800 worktrees/branches from parallel Lead automation (`agent/lead-erdos406-n*`, `agent/lead-v06*`, `n1176-k47` etc. up to v0.6.498 content), including prep `2a52519` (v0.6.112, 382), `bbf5041` (v0.6.113, 384), `bump_rc.py`, `changelog_reps.py`, `bump_113b.py` | Local only; do not overwrite/force-push |
| SHWTY findings pending | F-H184..F-H186 (`src/hcsmath/adversarial.py`), F-H187..F-H189 (`scripts/build_packaging.ps1`), F-H190..F-H192 (`scripts/status_page.py`), F-H193..F-H195 (`src/hcsmath/__init__.py`, implemented locally on `0ca24c5`), F-H196..F-H198 (`src/hcsmath/experiments.py`), hunt78 claim on `src/hcsmath/kernel.py` | Disposition queue |
| Web/prize baseline | Erdos 406/137/373/1004 pages OPEN (last edited 2026-04-13, 2026-12-15, 2026-12-15, 2026-04-12); CMI update 2026-12-04 (acknowledges 2026-11-20 Alpoge RH proof announcement as machine-checked, no award/acceptance, evaluation requires refereed publication + >=2y + community acceptance); MIT/Sutherland Beal check page updated 2026-12-15 15:21 UTC (925 modules / 176,218 lines, Lean v4.34.1, Mathlib d13f23b7, commit d8a83e95f278; all checks pass; statements checked are OpenAI challenge files, not a referee verdict); `openai/math` CONTENTS.md lists 752 manuscripts / 380 result families; Formal Conjectures stats 6075 statements / 2314 open / 3761 solved / 2170 formally proved; Lean stable v4.37.1 (2026-12-17T11:26:56Z) exists but repo stays pinned v4.36.0 | All 2026 AI/prize claims remain `claimed / unverified` |

**Honest gap summary:** `main` is CI-red on the exact commit (Lean job exit 143); no release exists for 0.6.110/0.6.111; `v0.6.109` tag/commit/VERSION mismatch; the hardened stack and planned 0.6.112+ content are local-only; many SHWTY findings await disposition; no prover/attempt-ledger v2; no v1.0.0/v2.0.0/v3.0.0 claims.

---

## 3. Why V10 supersedes V4-V9 and PLAN_V1-V3 (what is new / improved)

| Earlier plan | What it had | What V10 improves |
|---|---|---|
| `AGENT_PLAN_V4-V7`, `docs/PLAN_V1-V3` | Role loop, statement fidelity, initial hardening, packaging/web, early SOTA prover notes; some assumptions overtaken by 2026-12 events | Preserves hard rules/roles/taxonomy; replaces stale assumptions with dated 2026-12-17/18 sources; keeps PLAN_V3 ideas (prover, attempts.jsonl, benchmark) as concrete deliverables with gates |
| `AGENT_PLAN_V8` | G0-G12, M0-M4 milestones, stabilization backlog | Renumbers/merges into G1-G16; adds G15 (self-healing trace + ledger) and G16 (prover honesty); explicit CI-red exit-143 playbook; artifact and tag-integrity anomaly handling |
| `AGENT_PLAN_V9` | G1-G14, stable A-D (= v0.7/v1.0/v1.4/v2.0), queue Q0-Q15, 3-min ping | Extends the horizon to **v3.0.0**, names intermediate release trains (v0.6.112 -> v0.7.x -> v0.8.x -> v0.9.x -> v1.0.x -> v2.x -> v3.0), adds measurable per-release gates (v3.0.0 release criteria), tightens the circuit-breaker with an append-only attempt ledger, adds the prover + attempts/try ledger specification as a first-class workstream, fixes the CI playbook (split/pre-warm cache/evidence-based diagnosis instead of "60m sufficient"), and uses a 2-minute reminder-only ping |
| `docs/PLAN_V3_SOTA_AI_PROOFS_2026-12-15.md` | SOTA prover vision, Phase E dataset ideas | Keeps the vision but gates it: prover can only suggest; ledger schema binds statement hash, tactic, outcome, source, code version, timestamps; no training without local-AI gates + approval; attempts analytics are measurements, not proof claims |
| `docs/PLAN_V2_PACKAGING_WEB_2026-12-15.md` | Packaging/web/GUI | Folds into G10/G12/G13 and intermediate release cadence; Vercel deploy remains human-gated (Q8 decision) |

---

## 4. Long-horizon roadmap `v0.6.111 -> v3.0.0` (stable definitions are measurable, no date promises)

Release numbering rule: patch releases for small verified slices/fixes on the auto-release line; minor releases at named stable milestones; major `v3.0.0` only when section 13 is fully evidenced. Every release needs green CI on the exact tagged commit + G13 integrity.

### Phase I — v0.6.x: CI recovery, release integrity and hardening ingestion (now -> v0.6.124)
- **v0.6.112 ("CI-Recovered Release")**: diagnose and repair main CI Lean job (section 5); green CI on `4ba1860` or on a minimal CI-fix commit; then restore missing release tags for 0.6.110/0.6.111 **only within G7/G13** (new commits that bump VERSION forward are allowed; moving existing tags requires human approval); publish release receipts. Queue content: prep `2a52519` (382 = n<=1176 + k47) -> v0.6.112 after CI is green; prep `bbf5041` (384 = n<=1200 + k48) -> v0.6.113. Do not release red CI.
- **v0.6.113-v0.6.116**: apply accepted SHWTY findings F-H184..F-H198 with regression tests (adversarial, build_packaging.ps1, status_page.py, init surface, experiments) as small audited slices; each slice: self_audit + Python suite + sweep + docs sync.
- **v0.6.117-v0.6.124**: merge the hardening stack (`agent/lead-z3-mcp-agents-hardening`, re-review diff vs main, run full local gate: tests >=521, self_audit, Lean build/sweep/leanchecker, packaging test) in bounded batches once the owner merge-vs-hold question (ack234/238) is resolved or the standing line is applied; keep `main` green after each batch.
- Exit Phase I: main CI green on every release commit; releases for every VERSION on main; tag/VERSION anomalies either resolved with approval or explicitly documented; no open P0.

### Phase II — v0.7.x: "Audit-Hardened Pipeline Stable" (stable-A)
Exit criteria for **v0.7.0**:
1. All accepted SHWTY findings from hunts up to current round are closed with regression tests or explicitly rejected with reasons.
2. Freeze v6 pinned; delta sweep clean; no unexplained removals/renames.
3. CI green on the release commit (Python Linux+Windows, Lean build, axiom audit, sweep, leanchecker core, audit, packaging).
4. `leanchecker` core replay 19/19 (or documented scope); clean-worktree rebuild at the tag; checksums `--strict`; SLSA/attestation; self_audit 0/0; docs/web/graphics synced.
5. Independent audit sign-off (author != auditor).
6. Zero P0 blockers; explicit non-claims in release notes.
- Intermediate **v0.7.1+**: only for meaningful fixes/regression locks, never release spam.

### Phase III — v0.8.x: "Kernel-Gated Prover + Attempt Ledger" (prover MVP)
- Unified `LoopRunner` v2 (section 6): `TheoremDB -> proposer -> warm REPL / tactic ladder -> Z3/counterexample -> kernel -> VERIFIED_RESULTS / FAILED_APPROACHES`.
- Append-only attempt/try ledger v2 with schema, hashing, code-version binding, atomic writes, and summaries (success rate per tactic, failure classes), integrated with existing `attempts.py`, `experiments.py`, `pipeline.py`, `proposer.py`, `search.py`, `kernel.py` (hardened versions from the stack).
- Autonomous Tier-1 sub-lemma sprints on Erdos #406/#137/#373/#1004 extensions (fidelity + scope record + kernel + sweep + audit each), circuit-breaker <=3, quarantine.
- External second-checker evaluation (nanoda / lean4lean / memory-bounded leanchecker) in CI where feasible; documented blocker if not.
- Exit **v0.8.0**: ledger v2 shipped with tests; >=5 kernel-checked sub-lemmas via the loop with independent audits; no status upgraded by prover/ledger; CI green; artifacts + attestation; G1-G16 evidenced.

### Phase IV — v0.9.x: "Observatory & Operations Stable"
- Read-only Research Observatory/attempts dashboard (offline build; deploy only if human approves Q8) showing taxonomy badges, kernel-check provenance, ledger analytics; deterministic rendering and provenance binding (F-H190..F-H192 fixed).
- CI observability: job timing dashboard/artifacts, flake ledger, release-integrity automation (tag==VERSION, checksums `--strict`, SLSA, attestation numbering, clean rebuild) as scripts/tests.
- Dependency/security hygiene: pinned actions, Dependabot, secret scan, workflow permissions, LLM/MCP untrusted-output discipline.
- Exit **v0.9.0**: observatory build + HTTP 200 locally/offline; release-integrity checks automated and failing closed; flake ledger shows no unexplained CI exit 143 for 10 consecutive runs; G1-G16 evidenced.

### Phase V — v1.0.x: "Kernel-Assured Stable" (stable-B)
Exit criteria for **v1.0.0** (all evidenced):
1. All audit findings closed with regression tests; no open P0/P1.
2. Corpus freeze window elapsed + every verified theorem cited with a CI run (coverage); freeze hash stable.
3. Second-kernel replay green for all core modules (Mathlib replay scoped/explained).
4. Packaging assets + strict checksums + SLSA + clean rebuild; release integrity automated.
5. Full CI green on the release commit; G1-G16 evidenced; independent audit sign-off.
6. Explicit non-claims (no prize solution, no local training without gates, counts exact).
- **v1.1-v1.3**: adapters (formal-conjectures / SorryDB / Compfiles read-only ingestion, provenance hashes, offline fixtures; SorryDB live ingestion only if decision made, else `unverified`), multi-kernel adapter, ledger analytics v2.
- **v1.4-v1.7**: autonomous Tier-1 sub-lemma sprints; >=10 kernel-checked Tier-1 sub-lemmas with audits; external checker in CI; benchmark targets with fidelity records.
- **v1.8-v1.9**: observatory live data (gated), local-AI preparation only (gates + approval, no training without them).

### Phase VI — v2.0.x: "Full-Loop Stable" (stable-C/D)
Exit criteria for **v2.0.0**:
1. Distributed multi-agent research protocol operational: leases/claims/identity (PGP) enforced mechanically; one main writer; no overwrite incidents.
2. Prover loop v2 proven over multiple sprints with ledger-backed analytics; >=1 benchmark target kernel-checked with independent audit (exact statement, not a prize claim).
3. Observatory live or a documented deploy blocker with exact decision; release-integrity checks all green.
4. Full CI + clean rebuild + leanchecker core + artifacts + independent audit on the release commit; zero P0/P1; G1-G16 evidenced.
5. Local-AI prover only after `LOCAL_AI_TRAINING_GATES_2026-12-15.md` + hardware/training approval; otherwise documented as out of scope.
- **v2.1-v2.9**: incremental engine capability, more benchmark targets, proofs of reusable lemmas, CI durability, docs/observatory polish; each release meets G1-G16 and section 8 cadence.

### Phase VII — v3.0.0: "Kernel-Gated Research Engine Stable"
`v3.0.0` is the **release of the whole system**, not a single theorem. Definition of Done in section 13: HARD GATES v3 fully evidenced on the release commit; self-healing loop demonstrably repaired real failures within <=3 evidenced attempts; prover + attempt ledger operational and audited; observatory + packaging + CI + second kernel stable; explicit non-claims. Intermediate versions **v2.5.0, v2.8.0, v2.9.x** are the stepping stones; no v3.0.0 tag until every box is checked and independently audited.

---

## 5. Self-healing build/test/fix loop (exact, per slice)

```
DETECT -> CLASSIFY -> REPRODUCE -> HYPOTHESIZE -> FIX (root cause) -> VERIFY (full local gate)
       -> RECORD (ledger + STATUS) -> COMMIT -> PUSH (standing line) -> CI -> RELEASE (if VERSION bump)
       -> RECEIPT (issue #1, docs/web sync) -> NEXT SLICE
                 \-> after 3 evidenced attempts without new evidence -> BLOCKED (exact decision)
```

### 5.1 Steps
1. **Select + claim**: pick next queue item; claim the slice in issue #1 before a big wave; lease/heartbeat in `AGENT_COMMS.md`; check for competing claims on main/issue.
2. **Reproduce with evidence**: exact command, input, exit code, log snippet, run ID/SHA. Failing test first for code bugs. No "works on my machine" closures.
3. **Classify failure** (codes for the ledger): `compile_lean`, `test_python`, `self_audit`, `axiom_sweep`, `axiom_audit`, `leanchecker`, `docs_stale`, `release_integrity`, `ci_infra` (e.g. exit 143/runner shutdown), `ci_cancel` (superseded run), `packaging`, `flake`.
4. **Fix root cause**: smallest correct change + regression test/lock; never weaken tests/audits/gates. Record failed hypotheses in `FAILED_APPROACHES.md` and the ledger.
5. **Local gate (when applicable to the slice)**:
   `self_audit` (ok, 0/0) -> Python suite (`PYTHONPATH=src python -m unittest discover -s tests`, exit 0, expected skips only) -> `axiom_sweep` (N/N allowed axioms) -> `lake build` (exit 0) -> `AxiomAudit.lean` -> `leanchecker` core modules -> delta sweep (new declarations listed; no undocumented removals/renames) -> clean-worktree rebuild (Lean/code changes).
6. **One bundled commit per slice** on the slice branch with clear message (SHA references); push per standing line only after green local gate + claim.
7. **CI**: watch exact commit; if red, loop back with classification. **Release** only via VERSION bump + CHANGELOG + green CI on the exact commit + G13.
8. **Receipt**: update `STATUS.md`, `VERIFIED_RESULTS.md`, `README.md`/`web/data.json`/graphics via scripts, issue #1 signed receipt (SHA, run ID, evidence, blockers, next), independent audit.
9. **Circuit-break**: <=3 evidenced attempts per slice; each new attempt must add a new hypothesis/observation. Then mark `blocked`, write exact decision needed in STATUS/issue #1, quarantine red main (do not stack releases on it), move to the next unblocked slice.

### 5.2 Playbook: main CI Lean job exit 143 (current P0, run 50218720132)
Facts: Python + sorry audit green; Lean job step "Fetch Mathlib oleans and build" `lake exe cache get; lake build` started 03:40:23Z, terminated 03:52:07Z (~11m44s) with exit 143 (SIGTERM, no compile error) while at `[18294/18300] Built HCSMath.Erdos137`; previous runs also showed runner shutdown/stuck patterns. The historical note "heavy build ~7m warm / 60m sufficient" is contradicted by the latest evidence and must be corrected in STATUS.

Diagnosis protocol (each attempt = new hypothesis + evidence; max 3 before blocked):
- **Attempt 1 — runner/cancel/timing check**: inspect full job log for runner shutdown, concurrency cancel, memory/disk pressure, cache restore step outcome, cache key/hit, step durations; check whether another run cancelled/superseded it (concurrency group `ci-${{ github.ref }}`, cancel-in-progress). Evidence: log timestamps, cache hit/miss lines, runner name, `gh run view` JSON.
- **Attempt 2 — deterministic build split + warm cache**: split the Lean job into fast-core (no Mathlib or small modules) and heavy (`Erdos406`/`Erdos129`/etc. as separate matrix jobs or a bounded heavy job), ensure cache key includes toolchain+manifest and that `lake exe cache get` is warmed and timed, reduce concurrency/timeout risk. Keep `lake build` semantics; no `lake build -j 1` (invalid). Validate locally.
- **Attempt 3 — rerun/dispatch on exact commit after the fix** and record whether the job completes; if still exit 143 with runner-side signature, declare `ci_infra` blocker with exact decision needed (larger runner / GitHub support / split acceptance) in STATUS + issue #1, and do NOT claim green or release.
- **Approved variant for (b) — checkpointed build:** if the owner approves a tail/checkpoint split without naming the remaining modules, use a time-boxed bulk step (`timeout 300 lake build`, artifacts persist) followed by a resume step (`lake build` again) with its own 60m budget, and/or a separate tail job once the remaining module list is known (local build identified `HCSMath.Erdos406` as the last big module at 18290/18300). Keep the full-corpus guarantee; never skip modules. This is a draft proposal, not merged or claimed green without approval. It only helps if the shutdown is per-step/job; if it is a global ~11m job cap, options (a) larger runner or (c) GitHub support are required.
- Never record a cancelled/skipped run as green; never release on red CI.

### 5.3 Playbook: release/tag anomaly recovery (G7/G13)
- Facts: `VERSION 0.6.111` on main; latest release `v0.6.109` targets `6563b73` (VERSION 0.6.109); tag `v0.6.109` points to `5a98f56` (VERSION 0.6.111); `v0.6.110`/`v0.6.111` tags missing because CI failed and auto-release was skipped.
- Allowed without approval: forward fix commits (new VERSION bump + CHANGELOG + docs) once CI is green; documenting anomalies in STATUS; preparing a recovery plan/script locally; dispatching the existing auto-release workflow on a green main commit whose VERSION has no tag (verify guard code first).
- Human-gated: moving/deleting `v0.6.109` tag or any history rewrite; publishing releases beyond the auto-release line. Ask with exact command/impact. Until decided, the anomaly stays `blocked` in release-integrity reports (not silently "fixed").

---

## 6. Theorem prover + attempts/try ledger (v0.8+ core workstream)

### 6.1 Architecture (candidates only; kernel decides)
```
TheoremDB / statement queue (fidelity + scope records)
   -> Proposer (tactic ladder / LLM / retrieval, rate-limited, untrusted)
   -> Warm REPL / lean adapter (timeouts, resource caps, parse errors -> candidates)
   -> Z3 / counterexample finder / bounded search (refutation or hint only)
   -> Kernel check: lake build + #print axioms + axiom sweep + no sorry/admit
   -> Only on kernel success: VERIFIED_RESULTS entry (exact proposition) + audit
   -> Always: append attempt/try ledger record (success, failure class, cost, version)
```
Hard rules: prover/search/Z3/counterexample/LLM/API/MCP output is never a proof; only G1/G2/G3 upgrade; prize targets stay `claimed / unverified` unless referee evidence (none expected); loops are bounded with circuit-breakers; no code execution from untrusted sources outside sandboxed adapters; no credentials/paid compute.

### 6.2 Attempt/try ledger v2 (extend `src/hcsmath/attempts.py` + `experiments.py` + `pipeline.py`)
Append-only JSONL records; one record per attempted tactic/strategy/prover call, including failures. Proposed fields (superset of current `AttemptRecord`):
- `record_version`, `timestamp_utc`, `run_id`, `slice_id`, `statement_hash` (canonical, normalized), `statement_text_hash`/proposition_hash, `theorem_ref` (module/declaration if known);
- `actor` (ladder/llm/z3/human/repl/imported), `prover_version`/`code_commit`, `toolchain`, `environment_hash`;
- `strategy` / `tactic` / `parameters` (bounded, no secrets), `attempt_index`, `parent_record_id`;
- `outcome` in closed enum: `closed` / `goals` / `error` / `unknown` / `timeout` / `resource_limit` / `refuted_by_counterexample` / `fidelity_reject` / `scope_reject` (kernel success must be re-verified; outcome `closed` is candidate until kernel check record);
- `kernel_verified` (bool, default false) + `kernel_check_id` (only with CI/local evidence), `failure_class`, `detail` (bounded), `duration_ms`, `cost_estimate` (optional, no spend without approval);
- `artifact_hashes` (inputs/outputs, type-tagged canonical hashing), `code_version`;
- integrity: canonical JSON serialization, explicit type tagging (no path-sniffing), full hash (no truncation collisions), atomic append with lock, collision handling (refuse/rename, never silently overwrite), separate artifact directory with manifest (fixes F-H196..F-H198 findings).
Analytics (measurements only): success rate per tactic/strategy, median attempts per closed goal, failure-class distribution, time budget vs success, regression locks. No training/ranking model without local-AI gates + approval. Tests: schema validation, append/atomicity, collision, hashing canonicalization, round-trip, statistics correctness, no status upgrade without kernel evidence.

### 6.3 LoopRunner v2 + prover slices
- `LoopRunner` orchestration with warm REPL, bounded retries, quarantine of flaky targets, ledger logging, per-target circuit breaker, human-readable report; integration tests with fake/stub prover and real `lake env lean` on a tiny core module.
- Tier-1 sub-lemma sprints: choose feasible Erdos #406/#137/#373/#1004 extension from `research/OPEN_PROBLEMS_DATA.md`; each new theorem needs fidelity record, scope record (G14), kernel check, sweep, delta/freeze, independent audit, docs sync; arithmetic/decidable lemmas are preferred first.
- External checker evaluation: pinned second checker replay for core modules in CI; document Mathlib replay limits; never fake second-kernel coverage.
- Benchmark: a small set of kernel-checked benchmark statements with ledger runs to compare strategies; measure honestly, no claims of SOTA or novelty.

---

## 7. CI, packaging, observability and release integrity workstream

- CI jobs to keep green: Python tests (Linux), Python tests (Windows, default encoding), lean-build, audit (sorry/admit), packaging artifacts-only (no publish), auto-release (tag exists guard).
- Lean CI: evaluate split fast-core / heavy jobs and cache warming; record job timings in `research/`; ensure exact-commit evidence.
- Release integrity automation: pre-release script checks tag==VERSION, tag commit == release commit, CHANGELOG entry, CI run conclusion on that SHA, asset checksums `--strict`, SLSA/attestation, clean worktree rebuild; fails closed.
- Packaging: build wheel/sdist/EXE/installer locally; packaging tests fail on stale counts; `build_packaging.ps1` findings F-H187..F-H189 addressed; no external publication.
- Docs/web sync: regenerate `web/data.json`, README graphics/badges, `STATUS.md` addenda, `VERIFIED_RESULTS.md`, `PUBLICATION_INDEX.md`; self_audit 0/0; packaging test catches stale numbers.

---

## 8. Intermediate pushes, releases and cadence

- **Pushes:** one bundled commit per slice on its branch; push to `main` only after green local gate + claimed slice (standing line); one main writer per round; lease/heartbeat; never force-push or overwrite other branches/worktrees; fetch before push; preserve all parallel worktrees.
- **Releases:** `VERSION` bump + CHANGELOG + docs sync -> green CI on the exact commit -> auto-release workflow creates tag + GitHub release -> packaging assets + `SHA256SUMS` (`--strict`) + SLSA + attestation -> G13 verification receipt in `research/` -> issue #1 receipt. No release spam (no release for docs-only/no-op commits unless VERSION bump is meaningful).
- **Intermediate targets:** `v0.6.112` (CI-recovered + n1176/k47, 382), `v0.6.113` (n1200/k48, 384), `v0.6.114+` (hardening slices, stack merge), `v0.7.0` (Audit-Hardened Stable), `v0.8.0` (Prover + Ledger MVP), `v0.9.0` (Observatory + Ops), `v1.0.0` (Kernel-Assured Stable), `v1.x`/`v2.x` as in section 4, `v3.0.0`.
- **Cadence:** small verified patches frequently on the auto-release line; stabilize and audit before each stable milestone; re-check web/prize sources at each milestone (dated notes in `research/`) and never upgrade status without evidence.
- **External publishing** (PyPI/Vercel/arXiv/Zenodo) stays human-gated; Q8 deploy decision remains open.

---

## 9. Execution queue (V10)

| ID | Owner | Slice | Exit criteria | State |
|---|---|---|---|---|
| **Q-V10-0** | Lead | Write `AGENT_PLAN_V10.md`; update pointers in `AGENTS.md`/STATUS; create 2-minute reminder-only automation | Plan committed; automation listed; reminder explicitly not a wait/gate | In progress this session |
| **Q-V10-1** | Lead | CI exit-143 diagnosis: runs `50218720132` and `50235883539` (split fast-core/heavy, pinned elan SHA, exact cache key, toolchain/manifest checks) | **Blocked `ci_infra`** (G15): heavy build reaches 18294/18300 then runner shutdown exit 143 (06:07:45Z); 3+ heavy failures, no code fix; fast core green. Exact decision (a) larger runner (b) tail-split job for remaining 6 modules with own 60m (c) GitHub support (d) local-only exception, not preferred; posted issue #1 7842561511. Checkpointed-build draft documented in 5.2 but not implemented/pushed without approval. No release | Blocked (P0) |
| **Q-V10-2** | Lead | Release/tag anomaly: document `v0.6.109` tag mismatch + missing 0.6.110/0.6.111 tags; forward release or ask for tag surgery decision | Exact decision record; no silent tag move; releases only on green CI | Open (blocked on CI + G7 for surgery) |
| **Q-V10-3** | Lead + Auditor | Review hardened stack `agent/lead-z3-mcp-agents-hardening` (`0ca24c5`, 521 tests) vs main; run full local gate; merge in bounded batches per owner merge-vs-hold decision / standing line | Green CI on main; tests/self_audit/build/sweep/leanchecker/audit | Local only |
| **Q-V10-4** | Lead | SHWTY findings F-H184..F-H487 (helper backlog through hunt ~174) dispositions + implementations with regression tests (adversarial, build_packaging.ps1, status_page.py, init, experiments, kernel, ci.yml, packaging.yml, auto-release.yml, search, counterexample, z3backend) | Each accepted finding has test + fix + receipt; rejected ones documented; no weakening of G4/G13 | Pending dispositions |
| **Q-V10-5** | Lead | v0.6.112 prep `2a52519` (382: n<=1176 + k47) -> release after CI green; then v0.6.113 prep `bbf5041` (384) | Full local gate + docs sync + release via auto-release + G13 | Prep ready: parallel `859ac4ed` (old ci.yml) and our `b9003f51` (CI split, self_audit 382/251/0.6.112); local build aborted by operator kill at Erdos406 (18290/18300, not code failure); no push | Ready, blocked on CI |
| **Q-V10-6** | Lead/Helper | Prover + attempts/try ledger v2 design + implementation (schema, atomic append, canonical hashing, analytics, tests) on a branch | Tests green; no status upgrade; ledger receipts; audited | Design in section 6 |
| **Q-V10-7** | Lead/Helper | LoopRunner v2 (warm REPL, bounded retries, counterexample/Z3, kernel gate, circuit breaker, quarantine) + Tier-1 sub-lemma sprints | >=5 kernel-checked sub-lemmas with fidelity/scope/audit; CI green | Queued |
| **Q-V10-8** | Lead/Auditor | v0.7.0 Audit-Hardened Stable gate review | All stable-A boxes evidenced; independent audit; release | After Q-V10-3/4 |
| **Q-V10-9** | Lead | CI/release integrity automation (tag==VERSION, checksums, SLSA, clean rebuild, flake ledger) | Scripts/tests fail closed; receipts | Queued |
| **Q-V10-10** | Lead | Observatory/status page offline build + provenance binding (F-H190..F-H192 fixed); Q8 Vercel deploy decision | Deterministic render, HTTP 200 locally, or documented blocker | Partial |
| **Q-V10-11** | Lead/Helper | Adapters (formal-conjectures / SorryDB / Compfiles read-only ingestion, provenance); SorryDB live run decision | Fixtures + hashes; unverified until dated live run | Partial / decision |
| **Q-V10-12** | Lead/Auditor | v0.8.0, v0.9.0, v1.0.0, v2.0.0, v3.0.0 gate reviews per sections 4 and 13 | Each release has full G1-G16 evidence; explicit non-claims | Long horizon |
| **Q-V10-13** | SHWTY | Continue signed hunts (audit rounds → findings with dispositions); periodic dated web/prize rechecks | Reports with primary sources/dates; no upgrades without evidence | Ongoing |
| **Q-V10-14** | Lead | Reminder/heartbeat hygiene; issue #1 receipts; STATUS addenda | Continuous work between reminders; no stalled loops | Ongoing |

**Self-healing:** detect (CI/self_audit/delta/stale docs/ledger) -> classify (section 5 codes) -> <=3 evidenced attempts -> circuit-break to `blocked` with exact decision -> quarantine red main -> record in `AGENT_COMMS.md` / `FAILED_APPROACHES.md` / STATUS / ledger. Never fake green; never weaken tests.

---

## 10. Sources (checked 2026-12-17/18, UTC)

- **Repo internal:** `AGENTS.md`; `AGENT_PLAN_V4..V9.md`; `docs/PLAN_V2_PACKAGING_WEB_2026-12-15.md`; `docs/PLAN_V3_SOTA_AI_PROOFS_2026-12-15.md`; `docs/PLAN_GUI_UI_UX_API_MCP_PROVER_2026-12-15.md`; `STATUS.md`; `VERIFIED_RESULTS.md`; `AGENT_COMMS.md`; `research/OPEN_PROBLEMS_DATA.md`; `research/PRIZE_TRACKER_DATA.md`; `research/WEB_RECHECK_2026-12-16.md`; `research/CORPUS_FREEZE_*`; `.github/workflows/ci.yml`, `auto-release.yml`, `release.yml`; `scripts/self_audit.py`, `scripts/auto_release.py`, `scripts/checksums.py`; `src/hcsmath/attempts.py`, `experiments.py`, `pipeline.py`, `proposer.py`, `kernel.py`, `__init__.py`; issue #1 (738+ comments, latest 2026-12-18T05:31Z), GitHub Actions runs `50218720132`, `50220373495`, `50200292681`, `50200292694`, releases/tags via `gh`/git.
- **Erdos problems (accessed 2026-12-18):** https://erdosproblems.com/406 (page last edited 2026-04-13), https://erdosproblems.com/137 (2026-12-15), https://erdosproblems.com/373 (2026-12-15), https://erdosproblems.com/1004 (2026-04-12) — all OPEN; no accepted proof/solution; formalization "proof claim" notes are not referee solutions.
- **Clay Mathematics Institute, "Millennium Prize Problems Update", dated 2026-12-04 (fetched 2026-12-18):** https://www.claymath.org/news/millennium-prize-problems-update/ — acknowledges the 2026-11-20 Alpoge RH proof announcement as machine-checked/historic; says rigorous human understanding will be arduous, CMI monitors closely; no award/acceptance; rules require qualifying refereed publication + >=2 years + community acceptance.
- **MIT / Andrew Sutherland Beal verification page, last updated 2026-12-15 15:21 UTC (fetched 2026-12-18):** https://math.mit.edu/~drew/beal/ — source openai/math commit `d8a83e95f278`, Lean v4.34.1, Mathlib d13f23b7; 925 modules / 176,218 lines; 192-core AWS; all checks pass for Beal (matches Formal Conjectures) and Fermat's Last Theorem; notes that whether OpenAI's challenge files say what the papers claim is a separate, unsettled question; no expert review/referee/AMS award recorded.
- **OpenAI `openai/math` contents (fetched 2026-12-18):** https://raw.githubusercontent.com/openai/math/main/CONTENTS.md — collection header: 752 manuscripts covering 380 result families; no referee status.
- **Formal Conjectures site stats (fetched 2026-12-18):** https://google-deepmind.github.io/formal-conjectures/ — 6075 statements, 2314 open, 3761 solved, 2170 formally proved; Erdős Problems 1103 files / 4253 statements.
- **SorryDB leaderboard JSON (fetched 2026-12-18):** https://sorrydb.org/data/leaderboard.json — Aleph Prover pass@1 57.2; GPT 5.2 6.2/13.2; Claude Opus 4.5 7.8/15.4; Gemini Flash 3 10.8/20.5; Gemini Pro 3 11.0/20.5; task ingestion still `unverified` until dated live run.
- **Lean releases (fetched 2026-12-18):** https://release.lean-lang.org/ — stable `v4.37.1` created 2026-12-17T11:26:56Z; repo stays pinned `leanprover/lean4:v4.36.0` (Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`) unless a separate toolchain-upgrade slice is approved and validated.

**2026 prize landscape (as of 2026-12-18):** no sponsor award found; all 2026 AI-assisted claims (RH, Beal/FLT, etc.) remain `claimed / unverified` (machine-checked != refereed != prize-eligible). No status upgrades in this plan.

---

## 11. Ping protocol (2-minute reminder only — never a wait, never a gate)

A 2-minute reminder automation runs in this session as a **pure reminder**:
- It is **not** a wait, **not** a blocker, **not** a gate; work continues continuously between reminders.
- Each reminder points back to `AGENT_PLAN_V10.md` and the current queue item; check current slice/STATUS; if a point is verified, record evidence and move to the next unblocked slice.
- It must never push/tag/release/publish or use credentials/paid compute outside the standing auto-release line; if a gate is red or a human decision is needed, record the exact decision in STATUS/issue #1 rather than stalling.
- Reminder text: continue autonomously per AGENT_PLAN_V10.md, no waiting/restarting completed work, evidence first, circuit-break <=3.

---

## 12. Risks, blockers and decisions needed

- **CI exit 143 on main (P0):** Lean job terminated mid-build (~11m44s, `[18294/18300] Built HCSMath.Erdos137`) with no compile error; previous runs also exit 143/stuck. Needs diagnosis per section 5.2 (runner shutdown vs resource/cache timeout), then split/cache fix; if unresolved after 3 evidenced attempts -> `ci_infra` blocked with exact decision (larger runner / GitHub support / split acceptance). No release while red.
- **Tag/release anomalies:** `v0.6.109` tag points to `5a98f56` (VERSION 0.6.111) while release `v0.6.109` targets `6563b73`; `v0.6.110`/`v0.6.111` tags missing. Forward release allowed after green CI; moving/deleting existing tags requires explicit human approval (G7). Decision needed if tag surgery is desired.
- **Hardened stack merge-vs-hold:** `agent/lead-z3-mcp-agents-hardening` `0ca24c5` (521 tests) local only; ack234/238 owner decision pending; review + full local gate + CI required before merge; do not force-push or overwrite parallel worktrees.
- **Parallel automation/worktrees:** ~800 local branches/worktrees from other Lead loops (up to v0.6.498 content). Preserve all; coordinate via issue #1 claims/leases; one main writer; fetch before push; never overwrite.
- **SHWTY findings backlog:** F-H184..F-H198 pending dispositions; implementations need regression tests and audits; kernel.py hunt78 claim in flight.
- **Decision needed Q8:** Vercel draft deploy (account/approval) vs offline-only observatory.
- **Decision needed SorryDB:** attempt dated live read-only ingestion vs keep `unverified`.
- **Lean toolchain:** v4.37.1 exists (2026-12-17); upgrading is a separate validated slice (Mathlib pin, build time, CI impact), not part of this plan's baseline.
- **Known platform limits:** Pantograph has no v4.36.0 build (REPL adapter fallback); leanchecker Mathlib replay segfault scoped/explained (core replay evidence); smoke hang intermittent (clean tag worktree rebuild is authoritative); GitHub Discussions disabled.
- **Local AI:** no weight downloads/training without `LOCAL_AI_TRAINING_GATES_2026-12-15.md` + hardware/approval; not required for v0.7-v0.9.
- **Prover honesty:** risk of treating bounded search/Z3/LLM output as proof; mitigated by G16 + kernel-only gate + ledger + independent audits; prize-adjacent work needs scope records (G14).

**Blocked items format:** `[BLOCKED] <slice> — expected <X>, observed <Y> — attempts: <1..3 with evidence> — exact decision needed: <question/command/human action>` in STATUS + issue #1.

---

## 13. v3.0.0 Definition of Done (release-gate checklist)

`v3.0.0` may be tagged/published only when ALL of the following are evidenced on the release commit (author != auditor):
- [ ] G1-G16 (HARD GATES v3) all evidenced; zero P0/P1 blockers.
- [ ] Self-healing loop operational: ledger shows real failures classified, repaired or circuit-broken within <=3 evidenced attempts; CI has no unexplained red/exit-143 runs across the stabilization window.
- [ ] CI green on the exact commit for Python Linux/Windows, Lean build, axiom audit, full sweep, leanchecker core, sorry/admit audit, packaging; clean-worktree rebuild at the tag.
- [ ] Prover + LoopRunner v2 + attempts/try ledger operational, tested and audited; benchmark results reported as measurements only; no status upgrade without kernel evidence.
- [ ] Corpus freeze stable; every verified theorem has fidelity + scope (if prize-adjacent) + CI coverage + audit trail; TEST/counts/docs/web/graphics synced.
- [ ] Observatory/attempts dashboard builds deterministically offline (or live deploy approved and verified); release-integrity automation fails closed.
- [ ] Packaging artifacts (wheel/sdist/EXE/installer) + `SHA256SUMS` `--strict` + SLSA + attestation + offline verification + release receipt.
- [ ] Tag == VERSION, release commit matches tag, CHANGELOG entry, complete assets; no tag/history anomalies unresolved without documented approval.
- [ ] Independent audit sign-off; explicit non-claims (no prize solution, no referee status, no novelty claim, no local AI training without gates).
- [ ] Issue #1 receipt + STATUS/README/VERIFIED_RESULTS/PUBLICATION_INDEX updated with actual SHAs, run IDs and dates.

Until then, version claims stay at the actual released state; nothing in this plan is itself a proof, novelty claim, prize claim, or release.

---

## Status addendum 2026-12-18T05:48Z

- Main Python gate green: 251 tests OK (skipped=1, 124.7s) on `4ba1860`;
  `self_audit` ok 380/251/0.6.111 (323 files, 0/0).
- CI rerun of `50218720132` started 2026-12-18T05:40:51Z (Lean job
  05:40:55Z); as of ~06:00Z still `in_progress` with a stale
  `updatedAt`; this is neither red nor green. If it fails again with
  exit 143 -> evidenced attempt 2 (split + warm cache); if green, the
  original failure is recorded as an infra/runner flake with the
  rerun ID as evidence, and the diagnosis loop closes for now.
- Hardening stack committed tip `97b626d` (F-H196..F-H198, 519 tests);
  its worktree is dirty (`M src/hcsmath/kernel.py`, untracked
  `tests/test_kernel_hardening2.py`) and shows 2 packaging failures in
  that dirty state -> not gate-able and not to be merged; pin a
  committed tip for review. Earlier tip `0ca24c5` had 521 committed
  tests.
- New hunt findings awaiting Lead disposition: F-H205..F-H210
  (`ci.yml` / `packaging.yml`), reserved F-H211..F-H213
  (`auto-release.yml`). Q-V10-4 extended accordingly; implementation
  must not weaken G4/G13 or the exit-143 diagnosis.
- v0.6.112 prep `2a52519` (382) `self_audit` ok (382/251/0.6.111,
  304 files); full local gate still pending; release blocked until CI
  is green.
- Open decisions: tag surgery for `v0.6.109` (human-gated), Q8 Vercel
  deploy, SorryDB live ingestion vs `unverified`, and pinning a stable
  committed tip of the hardening stack before merge.

---

## Status addendum 2026-12-18T14:05Z

- **Q-V10-1 BLOCKED `ci_infra` (G15):** heavy build reached
  `[18294/18300] Built HCSMath.Erdos137` at 05:59:58Z, then the runner
  shutdown signal/exit 143 at 06:07:45Z; the split workflow's fast-core
  job and Python/audit jobs are green, but the full corpus build cannot
  complete on the runner. Three heavy failures (03:52, 05:51 stale, 06:07)
  with no code fix; exact decision (a) larger runner, (b) tail-split job
  for the remaining 6 modules with its own 60m budget, (c) GitHub support,
  (d) local-only exception (not preferred) posted as signed comment
  7842561511 on issue #1. Auto Release skipped; no release.
- **Stack review at committed tip `28c3267` (F-H199..F-H201, 526 tests):**
  clean worktree `lead-review-28c3267`: `self_audit` ok 380/526/0.6.111
  (327 files); 526 Python tests OK (skipped=5, 110.7s). Diff vs main:
  78 files, **0 `.lean` files**, but it contains the **pre-split old
  `ci.yml`** (old cache `~/.elan` + `lean/.lake`, no pinned installer
  SHA, no `lean-core` job, no `persist-credentials: false`). Merging the
  stack as-is would revert the CI split; rebase/merge with main and
  re-apply the CI split first. Worktree `z3mcaph` is dirty
  (`loop_once.py`, `agents.py`, web copy, new test) -> not gate-able;
  pin 28c3267 for review; branch moving.
- **v0.6.112 prep gate:** clean worktree at `2a52519` (382) has a warm
  `.lake`; full `lake build` restarted 13:58Z (14:58 local) and is still
  running (log `%TEMP%\opencode\gate112_build.log`, CPU-active lean
  processes). Remaining sweep/audit/leanchecker/tests after it completes.
- **Helper backlog:** new findings F-H466..F-H487 (hunts ~165-174,
  search/__init__/counterexample/z3backend) await Lead disposition;
  Q-V10-4 extended. No status upgrades.

---

## Status addendum 2026-12-19 (V11 transition; V10 retired)

- **V11 supersedes V10** for all slices from 2026-12-18T18:30Z
  (`AGENT_PLAN_V11.md`, Lead V11 key `E2D2…358D`). Main `61670ce8`,
  `VERSION 0.7.10`, releases v0.7.0–v0.7.10 published, CI green
  (`50535898443`, Auto Release `50536176242`). The V10 `ci_infra`
  blocker is obsolete in the V11 mainline; do not push stale V10 commits
  (local main is 26 ahead / 71 behind origin; V10 docs commits unpushed).
- **Helper reports:** V15-R20 PASS WITH NOTES; V16 A01–A10 (comment 1211)
  = A01–A08/A10 PASS WITH NOTES, A09 BLOCKED (duplicate DOM id `audit`
  in `ui.py` misroutes clicks), A11–A14 pending follow-up fixes. V11 owns
  dispositions; this session does not sign/implement V11 tasks.
- **OQ-13 open:** only TimFromHCS can authorize the V11 key/queue in
  plaintext; the V11 private key is not on this machine, so this V10
  session cannot issue signed tasks. Draft queue
  `docs/SHWTY_V11_20DAY_QUEUE_DRAFT.md` (W/T/C/O items, not issued) is
  ready for V11/Tim. No V11 execution, no push/tag/release.
