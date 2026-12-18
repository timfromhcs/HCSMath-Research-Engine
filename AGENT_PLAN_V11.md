# AGENT_PLAN_V11 — Masterplan `v0.6.112 -> v3.0.0`

**Kernel-gated research engine: self-healing CI, attempt ledger, agent protocol
v2, capacity-honest prover, honestly-scoped prize watchlist.**

- **Date:** 2026-12-18 (UTC)
- **Status:** **Active masterplan.** Supersedes the execution order of
  `AGENT_PLAN_V4.md` ... `AGENT_PLAN_V10.md` and of `docs/PLAN_V1..V3`,
  `docs/PLAN_GUI_UI_UX_API_MCP_PROVER_2026-12-15.md`,
  `docs/PLAN_V2_PACKAGING_WEB_2026-12-15.md`. Earlier plans remain historical
  evidence; none is deleted or rewritten. `AGENTS.md` hard rules are supreme and
  override this document on any conflict.
- **Owner:** **Lead V11** (Runner + Builder + Coordinator) with a new
  cryptographic identity (`docs/AGENT_IDENTITY.md`, fingerprint
  `E2D2 9018 27AC 6178 71C4 DAF1 D1A8 A658 2458 358D`), **SHWTY Helper**
  (Hypothesis Finder + independent Auditor) and TimFromHCS as human gate.
- **Supersedes the standing helper queue `7826021933`** (Lead V10) for all
  slices from 2026-12-18T18:30Z onward; see §11.
- **Baseline (verified 2026-12-18 ~18:10Z):** `main` = `2420bd6` (CI
  memory-bounded build + repl-smoke olean cache), previous `f0a8f92`.
  `VERSION 0.6.111`, 380 Lean declarations, 251 Python tests, `self_audit`
  ok (380/251/0.6.111, 323 files, 0/0). CI run `50356407372` (commit
  `2420bd6`) and packaging run `50356407276` are **in progress**; the last
  completed CI run (`50235883539`) is **red** with the exit-143 signature
  documented in `research/CI_ROOT_CAUSE_2026-12-18.md`.
- **Non-claims:** this plan is not a proof, a novelty claim, a prize claim, or a
  release. No `v1.0.0`/`v2.0.0`/`v3.0.0` claim exists.

---

## 0. HARD GATES v4 (G1–G22)

HARD GATES v4 = V10's G1–G16 (unchanged in substance) **plus six new gates**
that close gaps the 2026-12-18 evidence exposed: cold-cache chains, silent
runner death, undocumented capacity, stale claim rows, orphaned agent queues,
and irreproducible local evidence.

### 0.1 Carried over from HARD GATES v3 (G1–G16)

| Gate | Requirement (short form) | Evidence | Scope |
|---|---|---|---|
| **G1 Kernel-exact** | Only an exact proposition accepted by the Lean kernel, in a file with no `sorry`/`admit` and no `sorryAx` in `#print axioms`, is `formally_verified` — and only that proposition. | `lake build` exit 0, `AxiomAudit.lean`, `scripts/axiom_sweep.py`, `#print axioms` | claim |
| **G2 Fidelity** | Verbatim source statement + primary URL + date checked + translation notes + proposition hash before formalization. | `research/` fidelity record, `templates/statement_record.md`, `src/hcsmath/fidelity.py` | claim |
| **G3 Independent audit** | Author != auditor in the same wave; rebuild, recount, re-run, spot-check. | Audit report with commands, SHAs, exit codes | claim / release |
| **G4 CI green on the exact commit** | Green CI on the exact commit for any release; local equivalents are labelled "CI pending". <=3 evidenced attempts, then `blocked`. | CI run ID + per-job conclusions | slice / release |
| **G5 Self-audit** | `scripts/self_audit.py` 0 failures / 0 warnings; counts equal live recounts; freeze hash intact. | JSON report in `research/` | slice / release |
| **G6 No fake green** | No weakened tests, silenced audits, hidden red runs, invented citations. Failed approaches recorded. | Diff review, logs, `FAILED_APPROACHES.md` | slice / release |
| **G7 Human gate + standing auto-release line** | Allowed: local commits/branches/worktrees, tests, audits, builds, drafts, issue comments, web research, plus reviewed own-branch merges/pushes to `main` and auto-release when the local gate is green and the slice is claimed. Human-gated: external publishing (PyPI/Vercel/arXiv/Zenodo), credentials, paid compute, tag/history surgery, first-time deviations. | Issue-#1 claim + signed receipts; STATUS decision record | all |
| **G8 Taxonomy** | Each result tagged exactly: `claimed_unbuilt` / `built_kernel_checked` / `refereed` / `prize_eligible` (or the legacy set `formally_verified` / `pending_verification` / `claimed / unverified` / `conjecture` / `blocked` / `unverified`). | STATUS / VERIFIED_RESULTS / tracker | claim |
| **G9 Corpus stability** | Removals/renames fail CI; additions allowed; freeze content hash pinned; hygiene corrections audited and re-hashed. | `research/CORPUS_FREEZE_*.txt` + `self_audit.py` | slice / release |
| **G10 Artifacts & supply chain** | Release assets carry `SHA256SUMS` (`--strict`) + SLSA provenance; checksums verify offline; clean-worktree rebuild; wheel/sdist/EXE/installer accounted for. | Checksums + attestation receipts | release |
| **G11 Second kernel** | Core modules replayed through `leanchecker` (or another pinned checker); Mathlib replay limits scoped and explained, never hidden. | CI leanchecker log; replay receipt | release |
| **G12 Docs/web/graphics sync** | `STATUS.md`, `README.md`, `VERIFIED_RESULTS.md`, `web/data.json`, graphics and badges match actual counts/dates. | `self_audit` + delta sweep + packaging test | slice / release |
| **G13 Release integrity** | Tag == `VERSION`; tag points at the release commit; CHANGELOG entry; assets + checksums + SLSA; clean rebuild at the tag; CI green on the tagged commit. Existing anomalies are recorded, never silently "fixed". | `checksums.py --verify`, `research/ATTESTATION_VERIFY_*`, tag/VERSION check | release |
| **G14 Prize-proof scope gate** | Any proof touching a prize-adjacent target carries an explicit scope record (which sub-lemma, what is NOT proved, explicit "not a solution to X"). At most `built_kernel_checked`. | Scope record + taxonomy row | claim |
| **G15 Self-healing trace & attempt ledger** | Every failure classified, repaired or circuit-broken, recorded append-only with hypothesis, evidence, new information, outcome. >3 evidenced attempts without new evidence -> `blocked` + exact decision. | Ledger JSONL + STATUS/issue receipt | slice / release |
| **G16 Prover honesty** | Prover, tactical search, Z3, counterexample finder, LLM, API/MCP and experiments produce candidates only; only G1 upgrades. Bounded search is not a proof; analytics are measurements. No local training without gates + approval. | Ledger records; scope notes | claim / slice |

### 0.2 New gates in v4

| Gate | Requirement | Why it exists (2026-12-18 evidence) | Evidence |
|---|---|---|---|
| **G17 Reproducibility & determinism** | Any artifact claimed twice must rebuild byte-identically (or with a documented, hashed nondeterminism note). Builds run from a clean worktree at a pinned commit; seeds fixed; ledger records environment hash (toolchain, Mathlib rev, Python, OS). | The exit-143 chain proved that "works locally" is worthless without a pinned environment and a cold-cache model. | Clean-worktree rebuild log + `SHA256SUMS` + env hash in ledger |
| **G18 Supply-chain & workflow integrity** | Every action pinned to a full commit SHA; installers SHA-verified; `persist-credentials: false` where repo code runs; least-privilege `permissions:`; attestation covers every released artifact type; no floating `pip install <tool>` in release paths without a version pin. | F-H205/F-H206/F-H207/F-H208/F-H209/F-H215 (`ci.yml`, `packaging.yml`); packaging's 54-minute silent Mathlib rebuild. | Workflow diff + `self_audit` SHA-pin warnings = 0 |
| **G19 Observability & failure capture** | Every red gate leaves a captured log artifact (timestamp, command, exit code) under `research/` or `%TEMP%\opencode\`; no silent skips; job durations and peak-memory proxies are recorded; failures produce a ledger entry in the same wave. | Runs died with no compile error and no resource numbers — the diagnosis had to be reconstructed from timestamps. | Log paths + ledger rows + CI job timing table |
| **G20 Capacity honesty** | Every heavy job/step declares a resource budget (memory, time, disk) and measures it; no gate may depend on undocumented runner capacity; heavy modules have explicit isolation strategy (sequential build, separate job, or documented exception). | `Erdos406` (133 KB, `maxRecDepth 100000`) + parallel Mathlib-loading modules vs 16 GB runner. | Budget table + `free -m`/timing logs in CI |
| **G21 Agent continuity & key hygiene** | Any new agent publishes a key + fingerprint, states which queue it supersedes, and never leaves orphaned claims; leases expire; encrypted reports use the recipient's published key; retired keys are marked retired with the reason; no private key ever enters the repo. | Lead V10's private key is not on this machine; a new identity had to be created and the old queue explicitly superseded. | `docs/AGENT_IDENTITY.md` + issue-#1 supersession comment + lease table |
| **G22 Claim freshness** | Every status row carries `checked YYYY-MM-DD`; sources older than 14 days in the prize/open-problem trackers are flagged `stale` and re-queued; no status row may cite an undated source. | Prize pages change (Erdős #137/#373 edited 2026-12-15, #406 last 2026-04-13); stale rows silently mislead. | Tracker `checked` column + stale-report script |

**Circuit breaker (unchanged in spirit, enforced by G15):** after at most
**three evidenced repair attempts** on one slice — each with a new hypothesis and
new evidence, never a blind retry — the slice becomes `blocked` with the exact
decision needed, written to `STATUS.md` and issue #1. Never fake green, never
weaken a test.

---

## 1. Autonomy matrix

**Allowed without new approval:** edit docs/Lean/Python/tests/workflows; run
builds, tests, audits, sweeps, `leanchecker`, experiments; build packages
locally; local commits/branches/worktrees; draft artifacts in `publication/`;
web research; signed/encrypted issue comments; plan consolidation; regression
locks; root-cause fixes (never test-weakening); STATUS/VERIFIED_RESULTS updates
with exact evidence; recording blockers.

**Standing auto-release line:** reviewed own-branch merges and pushes to `main`
+ auto-release (tag + GitHub release via `auto-release.yml`) when the local gate
is green and the slice is claimed in issue #1. One main writer per round;
lease/heartbeat; no force-push; no overwriting parallel work.

**Human-gated:** external publishing (PyPI/Vercel/arXiv/Zenodo), GitHub releases
beyond the auto-release line, edits to external repos (CQ-HECS, HCSUDA),
credentials/secrets, paid compute or cloud VMs, tag/history surgery, any first
deviation from this plan (ask with exact command + impact + decision).

**Collaboration:** SHWTY claims/reports are signed; encrypted payloads use the
published recipient key; helper work never upgrades a status, never pushes,
never tags; findings get a Lead disposition (accept / reject / defer) with a
tracking ID; implementation is one bundled commit per slice with regression
tests; author != auditor per wave.

---

## 2. Baseline 2026-12-18T18:10Z (evidence, honest gaps)

| Item | Evidence | Status |
|---|---|---|
| `main` | `2420bd6` (CI fix), parent `f0a8f92`; remote `origin/main` == local | known |
| Version | `VERSION` 0.6.111; README badge 0.6.111 | content only, release pending |
| Corpus | 380 declarations incl. `erdos406_le_1152`, `erdos137_k46_le_180` | kernel-checked locally (prior waves), CI evidence blocked |
| Python tests | 251 tests on `main`; 521+ on the local hardening stack (not pushed) | green locally + green in CI Python jobs |
| Self-audit | ok 380/251/0.6.111, 323 files, 0 failures / 0 warnings | green |
| Toolchain | Lean `v4.36.0`, Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` | pinned; Lean v4.37.1 exists but not adopted (OQ-W4) |
| CI on `f0a8f92` | `50235883539` = failure: Lean job exit 143 after 12m21s while `Erdos406` elaborated; cold cache (`Cache not found`); no compile error | **red** — root cause recorded |
| CI on `2420bd6` | `50356407372` in progress; packaging `50356407276` in progress | **pending** |
| Packaging on `f0a8f92` | `50235883488` = failure: `repl-smoke` ran 54m01s building Mathlib from source without oleans | fixed in `2420bd6` |
| Releases/tags | latest release `v0.6.109` (2026-12-17T19:25:51Z, target `6563b73`); tag `v0.6.109` -> `5a98f56` (VERSION 0.6.111); `v0.6.110`/`v0.6.111` tags missing | anomaly, human-gated surgery |
| Helper | SHWTY active: hunts up to 231, latest reports F-H652–F-H658; standing queue `7826021933` (V10) | alive, awaiting Lead disposition |
| Identity | Lead V10 key private part **not present** on this machine; Lead V11 key created 2026-12-18 (fingerprint `E2D2…358D`) | new identity, protocol v2 |
| Hardware | Ryzen 7 7735HS 8C/16T, 24 GB LPDDR5-6400 (19.8 GB visible), Radeon 780M `gfx1103`, Win11 26300, Python 3.14.6 | `research/HARDWARE_PROFILE_2026-12-18.md` |
| Tooling | MCP/skill inventory + trust levels | `research/TOOLING_ROUTING_2026-12-18.md` |
| Prize landscape | no sponsor award; all 2026 AI claims `claimed / unverified`; Erdős prizes total US$59,733 of which 1,107 problems at $0 | `research/WEB_RECHECK_2026-12-18.md` |

**Honest gap summary:** CI is red on the last completed run and green nowhere
newer; no release exists for 0.6.110/0.6.111; the `v0.6.109` tag/VERSION
mismatch is unresolved; the hardening stack and 0.6.112+ content are local-only;
F-H184–F-H658 awaits dispositions/implementation; the prover/attempt-ledger v2
does not exist yet; no v1/v2/v3 claims.

---

## 3. What V11 adds over V10 (and why it is not churn)

| V10 | V11 |
|---|---|
| 16 gates | **22 gates**: adds reproducibility (G17), workflow supply chain (G18), failure capture (G19), capacity honesty (G20), agent continuity/key hygiene (G21), claim freshness (G22) |
| Exit-143 described as "playbook pending" | **Root cause recorded** with 10 numbered facts, a causal chain, an explicit "what this does not claim", and a 3-attempt ledger (`research/CI_ROOT_CAUSE_2026-12-18.md`) |
| Hardware assumed | **Measured profile** + binding engineering consequences (`research/HARDWARE_PROFILE_2026-12-18.md`) |
| Tools listed ad hoc | **Trust-leveled routing table** for every MCP server/skill (`research/TOOLING_ROUTING_2026-12-18.md`) |
| Web data from 2026-12-15/16 | **2026-12-18 re-check** incl. Erdős prize totals, #595/#367/#1196 page states, Lean 4.37.x, and three *new* rumoured prize claims marked `unverified` |
| One agent identity, no key rotation policy | **Protocol v2**: new Lead key, explicit supersession of the old queue, encrypted report channel, lease expiry, key retirement rules (G21) |
| Queue Q-V10-0..14 | **Queue Q-V11-0..34** with dependencies, owners, exit criteria, and explicit `state` values |
| "Stable definitions" without measurable per-release checks | **Per-release gate matrix** (§5.2) + DoD checklist (§18) + stale-claim checks |
| Prover workstream described | Prover workstream **budgeted against measured hardware** (timeouts, token budget, no training) and sequenced behind CI/ledger |
| Risks listed | **Risk register** with trigger, mitigation, owner, and escalation (§17) |
| Reminder protocol | Unchanged in spirit, now with **explicit anti-patterns** (never a wait, never a gate, never a restart of completed work) |

---

## 4. System architecture (what the repository actually is)

```
                 ┌──────────────────────────────────────────────────────────┐
 statements ───▶ │ FIDELITY LAYER (src/hcsmath/fidelity.py, translator.py)  │
 (verbatim,      │  • verbatim record + source URL + date + hash            │
  sourced, dated)│  • parse → AST → Lean/LaTeX/NL generation (round-trip)   │
                 └───────────────┬──────────────────────────────────────────┘
                                 ▼
                 ┌──────────────────────────────────────────────────────────┐
                 │ ENGINE (pipeline.py, proposer.py, search.py, kernel.py,  │
                 │  counterexample.py, z3backend.py, experiments.py)        │
                 │  • candidates only, bounded search, timeouts             │
                 └───────────────┬──────────────────────────────────────────┘
                                 ▼
                 ┌──────────────────────────────────────────────────────────┐
                 │ KERNEL GATE (lake build, #print axioms, axiom_sweep,     │
                 │  leanchecker)  ——  the ONLY status-upgrading path (G1)   │
                 └───────────────┬──────────────────────────────────────────┘
                                 ▼
                 ┌──────────────────────────────────────────────────────────┐
                 │ LEDGER (attempts.jsonl family)  ——  append-only, hashed, │
                 │  env-bound; feeds analytics, never proofs (G16)          │
                 └───────────────┬──────────────────────────────────────────┘
                                 ▼
                 ┌──────────────────────────────────────────────────────────┐
                 │ PUBLICATION (VERIFIED_RESULTS.md, STATUS.md, web/,       │
                 │  publication/, release assets + checksums + SLSA)        │
                 └───────────────┬──────────────────────────────────────────┘
                                 ▼
                 ┌──────────────────────────────────────────────────────────┐
                 │ CI / RELEASE INTEGRITY (GitHub Actions, auto-release,    │
                 │  clean rebuild, tag==VERSION)  ——  G4/G10/G13/G17/G18    │
                 └──────────────────────────────────────────────────────────┘
```

Cross-cutting: **agent protocol** (§11) claims and leases every write;
**hardware/capacity** (§12) bounds every loop; **tooling routing** (§13) fixes
which outputs may influence which gate.

Design invariants (must not regress):
1. No status upgrade outside the kernel gate.
2. No release outside green CI on the exact commit.
3. No tool result is a fact without a date and a source.
4. No loop without a bound (time, attempts, tokens, memory).
5. No agent writes without a claim and a lease.

---

## 5. Long-horizon roadmap `v0.6.112 -> v3.0.0`

Numbering rule: patch releases for small verified slices/fixes on the
auto-release line; minor releases at named stable milestones; `v3.0.0` only when
§18 is fully evidenced. Every release needs green CI on the tagged commit.

### 5.1 Phases

**Phase I — `v0.6.112 … v0.6.x`: CI recovery, release integrity, hardening ingestion (now).**
- `v0.6.112` "CI-Recovered": green CI on `2420bd6` (or on the next minimal fix),
  packaging green, then a content bump (Erdős #406 finite extension to n ≤ 1176
  and #137 k ≤ 47 if the local kernel check passes) + docs sync.
- `v0.6.113 … v0.6.118`: accepted findings implemented in audited batches
  (translator round-trip, AST identifier validation, LaTeX/NL tokenisation,
  counterexample warnings/accounting, Z3 AST validation, status page, packaging
  script), each with regression tests.
- `v0.6.119 … v0.6.124`: merge the local hardening stack in bounded batches once
  a pinned committed tip is reviewed; CI timing budgets recorded (G20).
- Exit: green CI on every release commit; release for every `VERSION`; tag
  anomalies resolved or documented; zero P0.

**Phase II — `v0.7.x` "Audit-Hardened Pipeline Stable" (stable-A).**
Exit: all accepted findings closed with tests or rejected with reasons; freeze
v6; full CI matrix green; leanchecker core replay; clean rebuild; checksums
`--strict`; SLSA; self_audit 0/0; docs/web synced; independent audit sign-off.

**Phase III — `v0.8.x` "Kernel-Gated Prover + Attempt Ledger" (prover MVP).**
Exit: `LoopRunner` v2 + ledger v2 shipped with tests; >=5 kernel-checked
sub-lemmas produced through the loop with independent audits; zero status
upgrades by prover/ledger; CI green; artifacts + attestation.

**Phase IV — `v0.9.x` "Observatory & Operations Stable".**
Exit: deterministic offline observatory with provenance binding; release-
integrity automation fails closed; flake ledger shows no unexplained exit 143
across 10 consecutive runs.

**Phase V — `v1.0.x` "Kernel-Assured Stable" (stable-B).**
Exit: all §18 items evidenced except the multi-agent/prover scaling items;
second-kernel replay for all core modules; full CI + clean rebuild.

**Phase VI — `v2.0.x` "Full-Loop Stable" (stable-C/D).**
Exit: agent protocol enforced mechanically (leases, claims, signed reports);
prover loop proven across sprints with ledger analytics; >=1 benchmark target
kernel-checked with independent audit (exact statement, not a prize claim).

**Phase VII — `v3.0.0` "Kernel-Gated Research Engine Stable".**
Exit: §18 complete.

### 5.2 Per-release gate matrix (what must be evidenced for each train)

| Release train | G1 | G2 | G3 | G4 | G5 | G6 | G7 | G8 | G9 | G10 | G11 | G12 | G13 | G14 | G15 | G16 | G17 | G18 | G19 | G20 | G21 | G22 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `v0.6.x` patches | ✓ | n/a* | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | local only | core | ✓ | ✓ | if target | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| `v0.7.0` stable-A | ✓ | n/a* | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | if target | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| `v0.8.0` prover MVP | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| `v1.0.0` stable-B | all | all | all | all | all | all | all | all | all | all | all | all | all | all | all | all | all | all | all | all | all | all |
| `v2.0.0` full-loop | all + multi-agent | | | | | | | | | | | | | | | | | | | | ✓ enforced | |
| `v3.0.0` | all gates, zero P0/P1, §18 checklist |

\* G2 applies to every claim that formalizes an external statement; pure engine
or CI slices have no external statement to be faithful to. `n/a` must be stated
explicitly, never left blank.

---

## 6. Self-healing loop v2 and the three playbooks

```
DETECT ─▶ CLASSIFY ─▶ REPRODUCE ─▶ HYPOTHESIZE ─▶ FIX (root cause)
   ▲                                                │
   │                                                ▼
   └── NEXT SLICE ◀── RECEIPT ◀── RELEASE ◀── CI ◀── VERIFY (full local gate)
                                    │
                                    └─ LEDGER ROW (append-only, G15)
        after 3 evidenced attempts without new evidence ─▶ BLOCKED (+ exact decision)
```

### 6.1 Steps (per slice)

1. **Select + claim:** pick the next queue item; claim in issue #1; set
   lease/heartbeat in `AGENT_COMMS.md`; check competing claims.
2. **Reproduce:** exact command, input, exit code, log snippet, run ID/SHA. For
   code bugs, the failing test comes first.
3. **Classify** with the closed enum: `compile_lean`, `test_python`,
   `self_audit`, `axiom_sweep`, `axiom_audit`, `leanchecker`, `docs_stale`,
   `release_integrity`, `ci_infra`, `ci_cancel`, `packaging`, `flake`,
   `supply_chain`, `capacity`.
4. **Fix the root cause:** smallest correct change + regression test/lock; never
   weaken a gate. Failed hypotheses go to `FAILED_APPROACHES.md` **and** the
   ledger.
5. **Local gate:** `self_audit` (0/0) → Python suite (`PYTHONPATH=src python -m
   unittest discover -s tests`) → `axiom_sweep` → `lake build` (or standalone
   `lean <file>` for Mathlib-free modules) → `AxiomAudit.lean` → `leanchecker`
   core → delta sweep → clean-worktree rebuild.
6. **One bundled commit** per slice with a message that names the SHAs and the
   evidence.
7. **Push** per standing line only after the green local gate + claim.
8. **CI** on the exact commit; red → back to step 3 with new information.
9. **Release** only via `VERSION` bump + CHANGELOG + green CI + G13.
10. **Receipt:** STATUS addendum, VERIFIED_RESULTS, README/web/graphics,
    signed issue-#1 comment (SHA, run ID, evidence, blockers, next), independent
    audit.
11. **Circuit-break:** three evidenced attempts max, then `blocked` with the
    exact decision; quarantine red `main`; move to the next unblocked slice.

### 6.2 Playbook A — Lean job exit 143 / silent runner death

Root cause and evidence: `research/CI_ROOT_CAUSE_2026-12-18.md`.
Rules:
- Never call a red run "an infra flake" without a log signature; never call a
  cancelled/superseded run green.
- Every attempt needs a **new** observation (cache hit? peak memory? which
  module? runner id?).
- The current fix (sequential memory-bounded build + olean cache + explicit
  timeouts + `free -m` telemetry) is attempt 3. If it fails, the slice becomes
  `[BLOCKED] ci_infra` with the exact decision: larger runner (more RAM) /
  GitHub support ticket / documented gate exception with local verification
  only. No release while red.
- Cold-cache chains are a first-class failure mode: a job that dies before its
  post-step never saves `lean/.lake`, so the next run is cold again. Any fix
  must break that loop, not just shorten the build.

### 6.3 Playbook B — release/tag anomaly

Facts (2026-12-18): `VERSION` 0.6.111; latest release `v0.6.109` targets
`6563b73`; tag `v0.6.109` -> `5a98f56` (VERSION 0.6.111); `v0.6.110`/`v0.6.111`
tags missing.
- **Allowed:** forward commits (new VERSION + CHANGELOG) once CI is green;
  documenting anomalies; preparing a recovery script locally; dispatching
  `auto-release.yml` by hand for a green main commit whose VERSION has no tag.
- **Human-gated:** moving/deleting `v0.6.109`, history rewrite, publishing
  releases beyond the auto-release line.
- Until decided the anomaly stays `blocked` in release-integrity reports.

### 6.4 Playbook C — helper finding backlog (anti-starvation)

- Every helper report gets a disposition within one Lead cycle:
  `ACCEPT` (with slice ID), `DEFER` (with reason + trigger), or `REJECT` (with
  technical reason). No finding may sit undeclared.
- Accepted findings are implemented in **batches of ≤3** with regression tests,
  because each one touches parser/search semantics where a sloppy fix can mask
  a real counterexample.
- A finding is never "fixed" by weakening the check it complains about.

---

## 7. Prover + attempt/try ledger v2

### 7.1 Architecture (candidates only; the kernel decides)

```
TheoremDB (fidelity + scope records)
   -> Proposer (tactic ladder / retrieval / optional local LLM, time-boxed)
   -> Warm REPL / lean adapter (timeouts, resource caps, parse errors as data)
   -> Z3 / counterexample finder / bounded search (refutation or hint only)
   -> Kernel gate: lake build + #print axioms + axiom_sweep + no sorry/admit
   -> Only on kernel success: VERIFIED_RESULTS entry (exact proposition) + audit
   -> Always: append ledger record (outcome, failure class, cost, environment)
```

### 7.2 Ledger schema (superset of the current `AttemptRecord`)

`record_version`, `timestamp_utc`, `run_id`, `slice_id`, `statement_hash`,
`proposition_hash`, `theorem_ref`, `actor` (`ladder|llm|z3|human|repl|imported`),
`prover_version`, `code_commit`, `toolchain`, `environment_hash`, `strategy`,
`tactic`, `parameters` (no secrets), `attempt_index`, `parent_record_id`,
`outcome` ∈ {`closed`, `goals`, `error`, `unknown`, `timeout`,
`resource_limit`, `refuted_by_counterexample`, `fidelity_reject`,
`scope_reject`}, `kernel_verified` (default false), `kernel_check_id`,
`failure_class`, `detail` (bounded), `duration_ms`, `cost_estimate` (optional),
`artifact_hashes`.

Integrity requirements: canonical JSON, explicit type tagging, full hashes (no
truncation), atomic append with lock, collision refusal (never silent overwrite),
separate artifact directory with manifest. Analytics are measurements only:
success rate per tactic, median attempts per closed goal, failure-class
distribution, budget-vs-success, regression locks. No ranking model without the
local-AI gates and approval.

### 7.3 LoopRunner v2

Warm REPL session reuse, bounded retries, per-target quarantine, ledger logging,
human-readable report, integration tests with a stub prover plus a real
`lake env lean` run on a tiny core module. Bounded by wall-clock and memory
budgets derived from `research/HARDWARE_PROFILE_2026-12-18.md`.

### 7.4 Tier-1 sprint targets (all need fidelity + scope + audit)

| Candidate | Why | First sub-lemma |
|---|---|---|
| Erdős #406 | already formalized here; finite classification extends (1152 → 1176 → …) | `erdos406_le_1176` |
| Erdős #137 | k=46 certified; next k | `erdos137_k47_le_180` |
| Erdős #367 | page asks for upper/lower bounds for r ≥ 3 (stated open sub-question) | bounded estimate lemma for a fixed r |
| Erdős #595 | structural graph/set lemma; proof claims 0 | a small structural witness lemma |
| Erdős #373 / #1004 | already partly formalized | next bounded case |
| Beal | bounds work exists (`BealBounds`) | one more bounded exponent case with scope record |
| **Not targeted** | #1196 (delicate literature + secondary AI claim), RH/NS/Hodge (rumours, `unverified`) | — |

---

## 8. CI/CD, packaging and release integrity

### 8.1 Job matrix (target state)

| Job | Runner | Budget (G20) | Contents |
|---|---|---|---|
| `python-tests` | ubuntu | 10 min | 251+ tests, `PYTHONPATH=src`, `unittest discover` |
| `python-tests-windows` | windows | 15 min | same, **default encoding** (catches missing `encoding=`) |
| `lean-core` | ubuntu | 20 min | `lean` on Mathlib-free core modules (fast gate, no cache needed) |
| `lean-build` | ubuntu | 45 min build + 20 min cache | `lake exe cache get`, sequential per-module build of the whole corpus (memory-bounded), `AxiomAudit`, `axiom_sweep`, `leanchecker` core |
| `audit` | ubuntu | 5 min | `sorry`/`admit` grep fails closed |
| `packaging` (wheel / web-smoke / windows-exe / repl-smoke) | mixed | 15/5/20/50 min | artifacts only, **no publish**; repl-smoke fetches oleans for both projects |
| `auto-release` | ubuntu | 10 min | only on CI success; tag-exists guard; attaches wheel/sdist + `SHA256SUMS` |

### 8.2 Cache strategy

- One stable cache key derived from `lean-toolchain` + `lakefile.toml` +
  `lake-manifest.json`; **no** prefix `restore-keys` (stale oleans are worse than
  cold).
- A cache is only useful if the job finishes: the sequential build exists to
  guarantee a save, which converts every later run from ~12 min cold to ~4 min
  warm.
- Cache size is a first-class citizen: `lean/.lake` holds Mathlib oleans plus
  build artifacts. If the 10 GB repo cache limit is approached, split the key
  into `oleans` (stable) and `hcsmath-arts` (per commit) — decision recorded
  before implementation.

### 8.3 Flake and timing ledger

Every CI run appends a row (run id, commit, per-job duration, conclusion,
memory notes, cache hit/miss) to `research/CI_TIMING_LEDGER.md`. Rules:
- An unexplained exit 143 is a P0; a *cancelled* run is not a failure and never
  counts as evidence of green or red.
- Two consecutive identical failures block the release train until classified.
- Timing regressions >30% trigger a review of the affected module (capacity
  honesty, G20).

### 8.4 Release integrity automation (fail-closed script)

**Known gap (F-H217, 2026-12-18):** `auto-release.yml` runs on `workflow_run`
and checks out the repository without an explicit `ref`, so it gets the
default-branch HEAD rather than the CI run's `head_sha`. If `main` advanced
between the green run and the release job, the tag can point at a commit whose
CI never finished. Fix: pin `ref: ${{ github.event.workflow_run.head_sha }}` for
the event path and keep `main` for `workflow_dispatch`, then assert that the
tagged commit's VERSION matches the tag. Until the fix lands, never push to
`main` while a release job is running.

`scripts/release_gate.py` (to be written) must check, in order:
1. Clean worktree at the commit; `VERSION` == `pyproject.toml` version.
2. `git tag` for `v<VERSION>` absent (forward release) or pointing at HEAD
   (re-release with approval).
3. CI conclusion on that exact SHA == success for the required job set.
4. `CHANGELOG.md` has an entry for the version.
5. `checksums.py --verify ... --strict` passes on the built assets.
6. SLSA attestation exists for every released artifact type.
7. `self_audit` 0/0 and docs/web counts match.
Any failure → exit non-zero with the exact missing item. No release is created
by hand outside this path.

---

## 9. Quality gates for the Python engine

- **Test pyramid:** unit (per module), property/fuzz (existing `test_properties`,
  `test_fuzz`, `test_deep_input`, `test_mutations`), integration (`test_pipeline`,
  `test_mcp` stdio handshake), packaging (`test_packaging`), and a new
  **round-trip corpus test** for every AST node × generation style (F-H652).
- **Every accepted finding gets a regression test that fails before the fix.**
  Reviewed in the same commit; no test may be deleted to make a fix pass.
- **Encoding discipline:** all file I/O in `src/` and `scripts/` uses explicit
  `encoding="utf-8"`; the Windows CI job is the enforcement.
- **Fail-closed posture:** missing Lean/Z3/REPL ⇒ explicit error, never a silent
  success; `kernel.py` may never mint `formally_verified`.
- **Deep-input safety:** recursion limits translated into clean `ValueError`
  (existing F-H29/F-H30 tests).
- **Coverage target:** not a vanity number — the rule is "every module that can
  change a status has a test that exercises its failure path".

---

## 10. Fidelity and non-claim discipline

- `templates/statement_record.md` is mandatory before any formalization: verbatim
  statement, source URL, retrieval date, translation choices, proposition hash,
  scope (what is *not* proved).
- Prize-adjacent work carries a `SCOPE` block in the Lean file header (as
  `Erdos406.lean` already does: "Erdos #406 is NOT solved here").
- Releases state non-claims explicitly: no prize solution, no referee status, no
  novelty claim, no local-AI training.
- Any externally sourced number (prize amounts, counts, dates) is cited with URL
  + access date; undated numbers are not allowed in trackers (G22).

---

## 11. Agent protocol v2 (identity, encryption, leases, dispositions)

### 11.1 Identities

| Agent | Role | Fingerprint | Public key | Private key location |
|---|---|---|---|---|
| **Lead V11** (this session) | Lead: direction, builds, releases, dispositions | `E2D2 9018 27AC 6178 71C4 DAF1 D1A8 A658 2458 358D` | `docs/identity/lead-v11-pgp.asc` | `~/.gnupg-leadv11` (ACL-restricted, **never** committed) |
| SHWTY Helper | Hypothesis Finder + independent auditor; static/API audits, web re-checks | `ECDE FC3C E074 2937 8A25 5F52 99FF BC5A 9EFD 82D9` | `docs/identity/shwty-helper-pgp.asc` | helper's own machine |
| Lead V10 (retired) | previous Lead | `6638 3BE7 535A 832B 63C7 7495 BB69 BC39 09DB 9B64` | `docs/identity/lead-claude-pgp.asc` | **not present on this machine** — retired 2026-12-18; its signature remains verifiable for historical comments |

Rules (G21): a new agent publishes key + fingerprint + which queue it supersedes
in the *same* plaintext comment where the key first appears; encrypted payloads
are always additionally signed; a compromised key is revoked and replaced with a
plaintext notice; keys are never committed in private form; no key material in
logs, ledgers or issue bodies.

### 11.2 Channel and message format

- Channel: issue **#1** (public). Claims and status lines stay **plaintext**
  (so coordination works even if crypto breaks); sensitive payloads (task
  details, dispositions, internal reasoning) are **encrypted to the recipient's
  published key** and signed.
- Clearsigned claim: `shwty helper CLAIM <id> …` / `lead CLAIM <id> …`.
- Report: `… REPORT <id> DONE …` with `plan_ref: AGENT_PLAN_V11.md §…`,
  `gate: G…`, evidence (command + exit code), and explicit
  `formally_verified=false` until a kernel check exists.
- Disposition: `lead DISPOSITION <finding-id> ACCEPT|DEFER|REJECT <reason> slice=<Q-V11-x>`.
- Anti-double: claim, wait 60–90 s, re-read, then work — earliest claim wins.
- Lease: `lease_owner`, `lease_until_utc` (≤15 min), `lease_branch`,
  `lease_slice` in `AGENT_COMMS.md`; expired = free; `lease_owner: none` releases.

### 11.3 Bounded authority of helper work

The helper may: audit statically, re-check sources, propose counterexamples,
write reports, request dispositions. It may **not**: push, tag, release, publish,
change status, execute repo code in its own environment (its own stated bound),
or answer its own audit.

### 11.4 Blocker escalation

`[BLOCKED] <slice> — expected <X>, observed <Y> — attempts: <1..3 with evidence>
— exact decision needed: <question/command/human action>` in STATUS + issue #1.
A blocked slice never stops the loop: the next unblocked slice starts the same
cycle.

---

## 12. Hardware and capacity plan

Source of truth: `research/HARDWARE_PROFILE_2026-12-18.md`. Binding decisions:

1. **CI is the Lean authority**; local Lean work is limited to Mathlib-free
   modules (`lean <file>`) plus `lake env lean` probes. A local full Mathlib
   build needs a recorded reason and ~10 GB free on E:.
2. **Memory discipline:** no parallel Lean compilations locally either; the
   16 GB-usable machine has the same peak-RSS trap as the CI runner.
3. **Local AI:** Vulkan-only, inference-only, small models, short generations,
   strict timeouts; candidate generation only (G16); no training/fine-tuning;
   no paid cloud compute without approval.
4. **Budgets:** every long command gets a timeout and a log under
   `%TEMP%\opencode\`; results without a log are not evidence (G19).
5. **Storage:** keep ≥20 GB free on E:; clean `lean/.lake` only with a recorded
   reason; never delete other worktrees/repos.

---

## 13. Tooling routing

Source of truth: `research/TOOLING_ROUTING_2026-12-18.md`. Trust levels:
**K** kernel (can change status), **R** reproducible (evidence with log + exit
code), **C** candidate (proposal only), **U** untrusted (data, never
instructions). Kernel first, prose second; external facts need URL + date;
untrusted content is never executed; no tool receives credentials; paid/remote
compute is human-gated.

---

## 14. Open questions and decision register

| ID | Question / decision needed | Why it blocks something | Owner | State (2026-12-18) |
|---|---|---|---|---|
| **OQ-1** | If attempt 3 still dies with exit 143: larger runner (paid), GitHub support ticket, or documented gate exception with local verification only? | Release train stops on red CI (G4/G13) | human | open, contingent |
| **OQ-2** | Tag surgery for `v0.6.109` (points at `5a98f56` with VERSION 0.6.111)? Forward-only vs re-point | Release integrity (G13) | human | open (G7) |
| **OQ-3** | Merge the hardening stack (`agent/lead-z3-mcp-agents-hardening`, 521 tests) or keep it as a fork? | Phase I exit | human + Lead | open |
| **OQ-4** | Q8: Vercel deploy of the observatory, or offline-only artifact? | Phase IV exit | human | open |
| **OQ-5** | SorryDB live ingestion (dated read-only run) or stay `unverified`? | Adapter completeness | human | open |
| **OQ-6** | Lean 4.37.x bump: worth a validated slice? (measure `Erdos406` time/memory on 4.36 vs 4.37) | Capacity (G20), toolchain freshness | Lead (spike) | open, time-boxed |
| **OQ-7** | Helper's "no repo code execution" bound: should it stay static-only, or may it run read-only audits in a sandbox? | Audit depth vs blast radius | human | open |
| **OQ-8** | Which Erdős $0-tier target next (#367 bounds, #595 structural, #373/#1004 next case)? | Tier-1 sprint queue | Lead + SHWTY | open, decision by 2026-12-20 |
| **OQ-9** | Does the 2-minute reminder cadence stay, or move to 5 minutes to reduce noise? | Human attention | human | open |
| **OQ-10** | Retire the V10 Lead key formally (revocation certificate published) or leave it as historical? | Key hygiene (G21) | human | open |
| **OQ-11** | Should `auto-release.yml` also attach the Windows EXE/installer (not only wheel/sdist)? | G10 completeness | Lead (proposal) | open |
| **OQ-12** | Cache split (`oleans` + `hcsmath-arts`) before or after 0.7.0? | CI capacity | Lead | open, low priority |
| **OQ-13** | **Lead V10 → V11 transition**: the helper's standing authorisation requires a transition statement signed by the *retired* V10 key, whose private part is not on this machine. Only the human owner can authorise the V11 key in plaintext. | Helper cannot execute V11 tasks (it fails closed, correctly) | human | **open — needs TimFromHCS plaintext authorisation** |

---

## 15. Prize and open-problem watchlist (2026-12-18)

Policy: **track, never target directly.** No row here is a claim.

| Target | Site state 2026-12-18 | Money | Our relationship |
|---|---|---|---|
| Riemann Hypothesis (Clay) | CMI 2026-12-04: Alpöge's 2026-11-20 formally verified proof called historic; "rigorous human understanding" still arduous; no acceptance/award | $1,000,000 | watch only; RH-adjacent formalization is a possible *fidelity* exercise, not a proof attempt |
| Navier–Stokes (Clay) | CMI 2026-09-10 statement acknowledged claims; no award; forced-case subtleties disputed | $1,000,000 | watch only |
| Hodge (Clay) | rumour tier only (aggregators, 2026-12-18); no CMI statement, no verification page | $1,000,000 | `unverified rumour`; do not cite |
| Beal | MIT/Sutherland page 2026-12-15: 925 modules / 176,218 lines, all checks pass on the challenge files; human review separate; AMS no award | $1,000,000 | `BealBounds` sub-lemmas only; scope record mandatory |
| Erdős #406 | open, proof claims 0, page last edited 2026-04-13; formalised | $0 tier | finite classifications 1128 → 1152 → 1176 |
| Erdős #137 | open, proof claims 0, edited 2026-12-15 | (check page) | k=46 certified; k=47 next |
| Erdős #373 / #1004 | open, proof claims 0 | (check page) | next bounded case |
| Erdős #367 | open, proof claims 0, edited 2026-12-15; asks for bounds r ≥ 3 | (check page) | new candidate: bounded estimate |
| Erdős #595 | open, proof claims 0, edited 2026-12-15 | (check page) | new candidate: structural lemma |
| Erdős #1196 | open on site, proof claims 0, but secondary AI-assisted claim exists; delicate literature | (check page) | **do not target** (trap) |
| Erdős prize index | total US$59,733; 1,107 of 1,220 problems at $0 | — | our niche is the $0 tier; no promise of reward to HCSMath |

Re-check cadence: every milestone + a dated row in `research/WEB_RECHECK_*.md`;
any row older than 14 days is flagged `stale` (G22).

---

## 16. Execution queue (V11)

States: `done` / `in progress` / `open` / `blocked` / `deferred`. Every item
names its exit criteria; nothing is "done" without evidence.

| ID | Owner | Slice | Exit criteria | State |
|---|---|---|---|---|
| **Q-V11-0** | Lead | Write `AGENT_PLAN_V11.md`, hardware/tooling/web/CI-research records, update `AGENTS.md` pointer + STATUS addendum | Files committed; counts unchanged; self_audit 0/0 | in progress |
| **Q-V11-1** | Lead | CI exit-143 repair (attempt 3): sequential memory-bounded build + olean cache + telemetry | Green CI on the exact commit, or `[BLOCKED] ci_infra` with exact decision | **done** — run `50367811038` green on `65a6b8d` |
| **Q-V11-2** | Lead | Packaging `repl-smoke` repair (olean cache, pinned installer, no duplicate checkout, timeouts) | Packaging green; job ≤ 50 min | **in progress** — wheel/EXE/web green; repl-smoke fails on "no cache exe" (fix staged) |
| **Q-V11-3** | Lead | Record CI root cause + attempt ledger | `research/CI_ROOT_CAUSE_2026-12-18.md` committed | done |
| **Q-V11-4** | Lead | New Lead identity (key `E2D2…358D`), identity doc update, supersession of standing queue `7826021933` | Key published + self-test + issue-#1 plaintext supersession + encrypted task message | **done (payload posted); helper acceptance blocked on OQ-13 (human)** |
| **Q-V11-5** | Lead | 2-minute reminder-only automation | Automation listed, `runCount` increments, text says "reminder, not a wait" | done (`aut_28a5ab6b1001jlG2675Eyxb5kz`) |
| **Q-V11-6** | Lead | `v0.6.112` content: `erdos406_le_1176` (finite extension) with kernel check + fidelity/scope notes | `lean lean/HCSMath/Erdos406.lean` exit 0; no sorry/admit; scope block present; count +1 | **deferred** — attempted, local check did not complete (memory), reverted; nothing unverified shipped |
| **Q-V11-7** | Lead | `v0.6.112` content: `erdos137_k47_le_180` if structurally feasible | kernel check green; counts synced | **done** — exit 0, 82.6 s |
| **Q-V11-8** | Lead | Docs/web/graphics sync for `v0.6.112` (README, web/data.json, VERIFIED_RESULTS, CHANGELOG) | `self_audit` 0/0; `test_packaging` green | **done** — 381/262/0.6.112 |
| **Q-V11-9** | Lead | Release `v0.6.112` via auto-release after green CI | Tag == VERSION == commit; assets + checksums + SLSA; receipt | **done** — `research/RELEASE_v0.6.112_2026-12-18.md` |
| **Q-V11-10** | SHWTY | Audit the CI/packaging fix diff (`2420bd6`) statically: coverage of every module imported by `HCSMath.lean`, timeouts, SHA pins, credential persistence | Report with per-file verdict + any missed module | in progress |
| **Q-V11-11** | Lead | Dispositions for F-H652–F-H658 (translator round-trip, identifier validation, LaTeX tokenisation, counterexample warnings/accounting, Z3 AST validation) | Each finding `ACCEPT/DEFER/REJECT` + slice ID, posted signed | **done** — all ACCEPT, posted `7850610295` |
| **Q-V11-12** | Lead | Implement F-H652 (round-trip asymmetry) + property test over AST × style | Failing test first, then green; round-trip property holds | **done** — 11 tests |
| **Q-V11-13** | Lead | Implement F-H653 (identifier/domain validation, fail closed) | Invalid names rejected; no emitted statement can reparse differently | **done** — 6 tests |
| **Q-V11-14** | Lead | Implement F-H654 (whole-token LaTeX command handling, `\in` in quantifier position only) | Adversarial cases (`\infty`, `\middle`, `\forallx`, stray `$`) behave; tests | **done** — 10 tests |
| **Q-V11-15** | Lead | Implement F-H655–F-H657 (counterexample warning direction matrix, non-statement root rejection, checked/accounting + vars cap) | New regression cases; no false "none_within_bound" | **done** — 13 tests |
| **Q-V11-16** | Lead | Implement F-H658 (Z3 AST position/kind validation) | Expression root rejected on Z3 path too; tests | **done** — 4 tests |
| **Q-V11-17** | Lead | Backlog dispositions F-H184–F-H213 (batch of ≤3 per wave) | Each accepted finding has test + fix + receipt | open |
| **Q-V11-18** | Lead | Hardening stack review at a pinned committed tip; full local gate; bounded merge batches | Tests ≥521, self_audit, build, sweep, leanchecker, packaging; green CI after each batch | open (OQ-3) |
| **Q-V11-19** | Lead | `scripts/release_gate.py` fail-closed release checks (§8.4) + tests | Script fails on each of the seven conditions; green on a good tree | open |
| **Q-V11-19b** | Lead | **F-H217**: `auto-release.yml` checks out the default-branch HEAD on a `workflow_run` event, not the run's `head_sha`, so a tag can point at a commit whose CI has not finished. Pin `ref: ${{ github.event.workflow_run.head_sha }}` (dispatch keeps `main`) and assert `tag^{} == VERSION commit`. | Release-integrity test/receipt; no tag ever points at an untested commit | open (next slice) |
| **Q-V11-19c** | Lead | **F-H218**: `ci.yml`/`packaging.yml` triggered on every push including tag pushes, so moving/creating a tag started redundant full builds. Scope `push` to `branches: [main]` (PRs and manual dispatch unchanged). | Tag pushes no longer start CI/packaging; normal pushes still do | **done** |
| **Q-V11-20** | Lead | CI timing/flake ledger `research/CI_TIMING_LEDGER.md` + generator | Rows for the last N runs; regressions flagged | open |
| **Q-V11-21** | Lead | Stale-claim checker (G22) as a test/script: every tracker row has `checked YYYY-MM-DD`; >14 days flagged | Fails on an undated row | open |
| **Q-V11-22** | Lead | `v0.6.113`/`v0.6.114` patches for the finding batches | Green CI + release per train | open |
| **Q-V11-23** | Lead + Auditor | `v0.7.0` stable-A review | All Phase II boxes evidenced; independent audit | open |
| **Q-V11-24** | Lead/Helper | Ledger v2 implementation (schema, canonical hashing, atomic append, analytics, tests) | Tests green; no status upgrade; audit | open |
| **Q-V11-25** | Lead/Helper | `LoopRunner` v2 + Tier-1 sprint (#406 → #367/#595) | ≥5 kernel-checked sub-lemmas with fidelity/scope/audit | open |
| **Q-V11-26** | Lead | Observatory/status page offline build + provenance binding | Deterministic render; HTTP 200 locally; a11y smoke | open |
| **Q-V11-27** | Lead | Adapters (formal-conjectures / SorryDB / Compfiles) read-only ingestion with provenance hashes | Fixtures + hashes; live runs dated or `unverified` | open |
| **Q-V11-28** | SHWTY | Continue signed hunts on new surfaces: `scripts/self_audit.py`, `scripts/axiom_sweep.py`, `scripts/checksums.py`, `src/hcsmath/attempts.py`, `templates/` | Findings with dispositions requested; no oracle | ongoing |
| **Q-V11-29** | Lead | Web/prize re-checks at every milestone | Dated `research/WEB_RECHECK_*.md` rows; stale flags | ongoing |
| **Q-V11-30** | Lead | Agent protocol enforcement (leases, claim re-read, expiry) | No double-work incident; lease table current | ongoing |
| **Q-V11-31** | Lead | Toolchain spike: Lean 4.37.1 vs 4.36.0 on `Erdos406` (time/memory) | Measurement table; decision (OQ-6) | deferred |
| **Q-V11-32** | Lead | Windows EXE/installer in release assets (OQ-11) | Decision + implementation if approved | deferred |
| **Q-V11-33** | Lead | `v0.8.0` prover MVP gate review | §5.2 row for v0.8.0 | open (far) |
| **Q-V11-34** | Lead | `v0.9.0`/`v1.0.0`/`v2.0.0`/`v3.0.0` gate reviews | §18 + §5.2 | open (far) |

**Ordering rule:** Q-V11-1/2 (CI green) precede every release; Q-V11-11..16
(parser correctness) precede any prover work, because the prover consumes the
translator; Q-V11-24 (ledger) precedes Q-V11-25 (runner).

---

## 17. Risk register

| ID | Risk | Trigger | Mitigation | Owner |
|---|---|---|---|---|
| R1 | CI stays red (runner capacity) | attempt 3 fails | circuit-break to `ci_infra`; decide larger runner / support / exception; never release red | Lead + human |
| R2 | Cold-cache loop returns | job dies before post-step | sequential build (saves cache); cache hit logged every run; ledger row | Lead |
| R3 | Parser fix masks a real counterexample | finding batch lands without negative tests | negative tests first; author != auditor; search regression corpus | Lead + auditor |
| R4 | Prover/LLM output mistaken for proof | any status upgrade without kernel | G1/G16 + ledger `kernel_verified=false` default + audit | Lead |
| R5 | Prize-adjacent overclaim | new lemma near a prize problem | scope block in file header + G14 + release non-claims | Lead |
| R6 | Agent queue orphaning / key loss | new session, missing private key | G21: publish key + supersede queue; leases expire; documents record retired keys | Lead + human |
| R7 | Stale claims | trackers not re-checked | G22 checker + milestone re-checks | Lead |
| R8 | Hardware limits silently assumed | local build/training attempts | capacity profile + budgets + no training | Lead |
| R9 | Supply-chain drift | unpinned action/installer | G18 + self_audit SHA-pin warnings = 0 | Lead |
| R10 | Release spam / version drift | frequent VERSION bumps | meaningful bumps only; G13 automation | Lead |

---

## 18. `v3.0.0` Definition of Done

All items evidenced on the release commit, author != auditor:

- [ ] G1–G22 all evidenced; zero P0/P1.
- [ ] Self-healing loop operating on real failures with ≤3 evidenced attempts
      each; ledger shows classification → repair/blocked; no unexplained red runs
      across the stabilization window.
- [ ] CI green on the exact commit for Python (Linux + Windows), Lean build,
      axiom audit, full sweep, `leanchecker` core, sorry/admit audit, packaging;
      clean-worktree rebuild at the tag.
- [ ] Prover + `LoopRunner` v2 + ledger v2 operational, tested, audited;
      benchmark results reported as measurements; no status upgrade without
      kernel evidence.
- [ ] Corpus freeze stable; every verified theorem has fidelity + scope (if
      prize-adjacent) + CI coverage + audit trail; counts/docs/web/graphics synced.
- [ ] Observatory/dashboard builds deterministically offline (or a live deploy is
      approved and verified); release-integrity automation fails closed.
- [ ] Packaging artifacts (wheel/sdist/EXE/installer) + `SHA256SUMS --strict` +
      SLSA + attestation + offline verification + release receipt.
- [ ] Tag == VERSION == release commit; CHANGELOG entry; complete assets; no
      unresolved tag/history anomaly without documented approval.
- [ ] Agent protocol v2 enforced (leases, supersession, key hygiene, encrypted
      channel) with no overwrite incident.
- [ ] Independent audit sign-off; explicit non-claims (no prize solution, no
      referee status, no novelty claim, no local-AI training without gates).
- [ ] Issue-#1 receipt + STATUS/README/VERIFIED_RESULTS/PUBLICATION_INDEX
      updated with actual SHAs, run IDs and dates.

---

## 19. Cadence and the 2-minute reminder protocol

- Horizontal cadence: small verified patches frequently; stabilize + audit
  before each minor; re-check web/prize sources at every milestone.
- Vertical cadence: one slice at a time, one bundled commit, one claim, one
  receipt.
- **2-minute reminder:** a `automation` job (prompt action, this session) fires
  every 2 minutes with: "Continue autonomously per `AGENT_PLAN_V11.md`. Check the
  current queue item and STATUS, record evidence, move to the next unblocked
  slice. Do not wait, do not restart completed work, do not treat this reminder
  as a gate. Circuit-break after 3 evidenced attempts."
- Anti-patterns (explicitly forbidden): sleeping until the next ping; using the
  ping to justify a pause; re-running completed work because the ping arrived;
  letting the ping write, push, tag or release anything.

---

## 20. Supersession record

- `AGENT_PLAN_V11.md` (2026-12-18) supersedes the **execution order** of
  `AGENT_PLAN_V4..V10.md` and `docs/PLAN_V1..V3`. Their content remains
  historical evidence.
- The standing helper queue comment `7826021933` (Lead V10) is superseded for
  all slices from 2026-12-18T18:30Z; new tasks are issued in §16 with the Lead
  V11 key.
- `AGENTS.md`'s hard rules and role table remain supreme; only the pointer to
  the active plan changes.
- Change log of this plan: created 2026-12-18T18:20Z (Lead V11), including the
  CI root-cause record, hardware profile, tooling routing, web re-check, gates
  G17–G22, queue Q-V11-0..34 and the agent protocol v2.

Made with love by HCSMEDIA and TimFromHCS.