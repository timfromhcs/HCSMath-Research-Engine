# AGENT_PLAN_V12 — Masterplan `v0.6.112 -> v6.0.0`

**From a verified-lemma factory to a prize-traceable formalization engine.**

- **Date:** 2026-12-18 (UTC)
- **Status:** **Active masterplan.** Supersedes the execution order of
  `AGENT_PLAN_V4.md` … `AGENT_PLAN_V11.md` and of `docs/PLAN_V1..V3`. Earlier
  plans remain historical evidence; none is deleted or rewritten. `AGENTS.md`
  hard rules are supreme and override this document on any conflict.
- **Owner:** Lead V11 (`E2D2 9018 27AC 6178 71C4 DAF1 D1A8 A658 2458 358D`) +
  SHWTY Helper + human gate (TimFromHCS).
- **Baseline:** `v0.6.112` released (tag → `65a6b8d`), CI **green**
  (`50367811038`), packaging **green** (`50372898074`), corpus **381**,
  tests **295**, `self_audit` 381/295/0.6.112 (0/0).
- **Horizon:** `v0.6.x` → `v0.7` → `v0.8` → `v0.9` → `v1.0` → `v2.0` → `v3.0`
  → `v4.0` → `v5.0` → **`v6.0.0`** (three new major horizons beyond V11's v3).
- **Non-claims:** this plan is not a proof, a novelty claim, or a prize claim.

---

## 0. HARD GATES v5 (G1–G26)

G1–G22 from V11 stay in force (kernel-exact, fidelity, independent audit, CI
green, self-audit, no fake green, human gate, taxonomy, corpus stability,
artifacts, second kernel, docs sync, release integrity, prize-scope, self-healing
ledger, prover honesty, reproducibility, workflow supply chain, failure capture,
capacity honesty, agent continuity, claim freshness).

New in v5:

| Gate | Requirement | Why | Evidence |
|---|---|---|---|
| **G23 Prize-trace** | Any work on a problem that carries money (Clay, Justin Sun, Erdős bounty, MathDB bounty) keeps a **prize trace record**: sponsor, problem id, URL, date checked, eligibility rules, what exactly must be submitted, what our artifact does and does not satisfy. No submission without human approval. | The 2026 prize landscape now includes a *formalization-friendly* bounty program (Justin Sun Prize, est. 2026, USD 1M pinnacle problems, Lean-proof submission path, no human/AI distinction). Working near money without a trace is how false prize claims happen. | `research/prize_trace/<problem>.md` + tracker row |
| **G24 Formalization fidelity for known results** | When formalizing an *existing* published proof (not a new theorem), the record must contain: the source proof (venue, year, link), a step-by-step mapping proof-step → Lean declaration, the exact statement, and an explicit "this is a formalization, not a new result" tag. | The highest-yield honest path is formalizing known solutions. A formalization that silently strengthens/weakens the statement verifies nothing. | fidelity record + mapping table + kernel check |
| **G25 Bounty/eligibility honesty** | Every artifact that could be submitted to a bounty program is labelled with its **eligibility status**: `ineligible`, `potentially_eligible_pending_review`, `submitted_pending`, `rejected`, `awarded`. "Awarded" only with sponsor evidence. | Avoids the classic trap: "we formalized a lemma near a $1M problem" ≠ "prize eligible". | tracker + release notes |
| **G26 Attribution & authorship** | Any artifact derived from another author's proof/statement carries attribution lines (author, venue, year, license) and never presents itself as original. Machine-generated content states the generating pipeline and the human direction. | Both AGENTS.md rule 2 and the prize programs' plagiarism rules require it; also protects the repo. | artifact header + `PUBLICATION_INDEX.md` |
| **G27 Slice contract** | Every non-trivial slice starts with a filled `templates/slice_contract.md` (goal, non-goals, invariants, allowed files/deps, risk lane, required evidence, rollback), validated by `scripts/slice_gate.py` before the diff; the filled contract travels with the receipt. | 2026 guidance: spec-first, small, revertible changes; trust in AI-generated code is falling and review is the bottleneck. | `slice_gate.py` exit 0 + contract in the commit |
| **G28 Deterministic quality gate** | `ruff` with a curated rule set (`E9,F63,F7,F82,F401,W292,E401`) runs in CI (`lint` job) and locally; the set grows only when the repo is clean under it. | Static analysis is baseline 2026 practice; unused imports and undefined names are real defects. | CI `lint` job + `pyproject.toml` config |
| **G29 Test-oracle discipline** | Each test names the requirement it proves; generated/agent-written tests are reviewed like code; weakened, mock-only or implementation-coupled assertions are rejected; property/round-trip tests are preferred for parsers/generators. | "The generated tests pass" is not evidence; 2026 QA guidance warns specifically about weakened assertions. | Review + regression test in the receipt |
| **G30 Dependency/API verification** | External APIs are pinned and identity-verified (name, version, provenance, license) and recorded; runtime stays stdlib-only; dev deps pinned; workflow actions SHA-pinned. | Supply-chain hygiene is baseline; a plausible generated name is not proof that an API exists. | `requirements-dev.txt`, `pyproject.toml`, workflow pins |

**Circuit breaker (unchanged):** ≤3 evidenced attempts per slice, then `blocked`
with the exact decision.

---

## 1. Autonomy matrix (unchanged boundaries)

Allowed: local commits/branches/worktrees, builds, tests, audits, sweeps,
experiments, drafts, web research, signed/encrypted issue comments, plan/docs
updates, the standing auto-release line (merge+push+auto-release when the local
gate is green and the slice is claimed).

Human-gated: external publishing (PyPI/Vercel/arXiv/Zenodo), **any prize
submission form / PR to a sponsor repository**, credentials, paid compute, tag
surgery beyond the 2026-12-18 authorisation, edits to external repos.

---

## 2. Baseline 2026-12-18T20:30Z

| Item | Value |
|---|---|
| Release | `v0.6.112` (tag → `65a6b8d`), assets wheel/sdist/`SHA256SUMS` |
| CI / packaging | green (`50367811038`, `50372898074`) |
| Corpus | 381 declarations; Erdős #406 finite checks split into 6 modules (capacity) |
| Tests | 295 (F-H652..F-H658 covered, 44 new regression tests) |
| Toolchain | Lean `v4.36.0`, Mathlib `fc4f59e…`; Lean `v4.37.1` exists (spike open) |
| Helper | SHWTY active on V11 queue, encrypted reports, T1–T3 done |
| Prize landscape | Clay update 2026-12-04; **Justin Sun Prize** (est. 2026) with USD 1M pinnacle problems + machine-verifiable submission path; Erdős prize index USD 59,733 total, 1,107 problems at $0 → `research/WEB_RECHECK_2026-12-18.md` |
| Open FLT/RH/NS/Hodge claims | all `claimed / unverified`; no sponsor award |

---

## 3. What V12 adds over V11 (and why)

| V11 | V12 |
|---|---|
| Horizon v3.0.0 | **Horizon v6.0.0** with three additional stable milestones (v4: "Proof Factory", v5: "Bounty-Ready", v6: "Autonomous Research Engine") |
| 22 gates | **26 gates**: prize-trace (G23), formalization fidelity (G24), bounty honesty (G25), attribution (G26) |
| "Track prizes, don't target" | **A concrete, honest income-adjacent strategy**: formalize *known* results and finite sub-lemmas where a machine-verifiable artifact is the deliverable — the exact thing the new prize program rewards — with a hard rule that a submission is a human decision |
| Prover described | Prover v3 with **statement harvesting** (scan open formalized statements for decidable/finite ones), **proof-porting** (formalize published proofs), and **bounty triage** |
| No capacity model | **Capacity model per module** (measured: RSS ∝ sum of exponents; 6-way split) baked into the pipeline (G20) |
| Queue Q-V11-0..34 | **Queue Q-V12-0..60** with dependencies, prize traces and acceptance tests |
| Open questions listed | **Open-questions register** with 24 numbered questions and owners |
| — | **Code-shortcut map**: exact files/functions/commands for every workstream |

---

## 4. Architecture and code shortcuts (where the levers are)

```
sources ──▶ fidelity record ──▶ statement AST ──▶ Lean statement ──▶ kernel
 (URL,date)  templates/statement_record.md   translator.py      lake build / axiom_sweep
                                        │
                                        ├─▶ counterexample.py / z3backend.py  (candidates)
                                        ├─▶ proposer.py / search.py / pipeline.py
                                        └─▶ experiments.py / attempts.py (ledger v2)
```

**Shortcut map (verified paths, 2026-12-18):**

| Need | Shortcut |
|---|---|
| Parse/generate statements | `src/hcsmath/translator.py` (`parse_lean`, `parse_latex`, `parse_natural_language`, `to_lean`, `to_latex`, `to_natural_language`), AST in `src/hcsmath/ast_nodes.py` (`canonical_string`, `proposition_hash`) |
| Statement fidelity | `src/hcsmath/fidelity.py`, `templates/statement_record.md` |
| Bounded search / counterexamples | `src/hcsmath/counterexample.py` (`search_counterexample`), `src/hcsmath/z3backend.py` (`z3_counterexample_search`) |
| Kernel evidence only | `src/hcsmath/kernel.py`, `scripts/axiom_sweep.py`, `lean/HCSMath/AxiomAudit.lean` |
| Self-audit (counts, freeze, secrets, workflow perms) | `scripts/self_audit.py` (hard failures list at the top of the file) |
| Counts/graphics/web sync | `scripts/make_readme_graphics.py` → `docs/graphics/*.svg`, `web/data.json` |
| Release artifacts | `scripts/checksums.py`, `scripts/build_packaging.ps1`, `.github/workflows/packaging.yml` |
| Release line | `.github/workflows/auto-release.yml`, `scripts/auto_release.py` |
| Attempt ledger | `src/hcsmath/attempts.py` (`statement_hash`, records), `experiments.py`, `pipeline.py` |
| Corpus freeze | `research/CORPUS_FREEZE_2026-12-15.txt` + `_FREEZE_SHA256` in `self_audit.py` |
| CI gates | `.github/workflows/ci.yml` (python, windows, lean-core, lean-build sequential, audit) |
| Fast local Lean check (no Mathlib) | `cd lean && LEAN_PATH=. lean HCSMath/<Module>.lean` (≈2–45 s per module after the split) |
| Memory measurement | `Start-Process lean ... ; (Get-Process lean).WorkingSet64` (see `research/ERDOS406_MEMORY_2026-12-18.md`) |
| Agent channel | issue #1 + `docs/AGENT_IDENTITY.md` (PGP), `AGENT_COMMS.md` leases |
| Plan gates | `AGENT_PLAN_V12.md` §0 (this file) |

---

## 5. The problem strategy: what is "solvable now" and what is not

Brutal honesty first: **no current or near-term version of this engine will
solve a Millennium Prize problem, and none of the 2026 AI claims is accepted.**
What *is* solvable — and where money and recognition actually exist — are three
narrower categories:

### 5.1 Category A — finite/decidable sub-lemmas (we already ship these)

*Examples:* `erdos406_le_1152` (and now the 6-module chain), `erdos137_k46/k47`,
`erdos373` bounded cases, `erdos1004` witnesses, `BealBounds` cases.
- **Why solvable:** decidable arithmetic; the kernel does the work; the human
  part is choosing the bound and the statement.
- **Deliverable:** kernel-checked lemma + scope record (`this does NOT solve #X`).
- **Prize value:** none directly; it builds the audited pipeline that the other
  categories need, and it is the only category that is 100 % automatable today.
- **Next steps:** extend bounds where compute allows; add `#373`, `#1004`,
  `#367` bounded cases; keep each module under the capacity model (§12).

### 5.2 Category B — formalize a *known* solution (highest honest yield)

The new prize program explicitly recognises **formalizations** as first-class
contributions (Justin Sun Prize: "solutions, formalizations and expositions";
submission path "I have a complete Lean proof"). Several Erdős problems have
recent (2025–2026) published solutions, e.g. **#650, #369, #457, #469, #1044,
#1196** (Justin Sun Prize laureates, 2026-10-05; van Doorn produced Lean proofs
for #369/#457/#469, so those are taken — pick from the rest or from other
catalogues).
- **Why solvable:** the mathematics already exists; the work is faithful
  formalization, which is exactly our pipeline's strength.
- **What counts:** a Lean proof of the *exact* published statement, with a
  proof-step mapping (G24), attribution (G26) and an independent audit.
- **Risk:** statement translation is where formalizations die (G2/G24); the
  "solution" may rely on Mathlib gaps that need their own lemmas.
- **Prize trace:** required before starting (G23); submission is human-gated.

### 5.3 Category C — statements that are open but *finite in disguise*

Scan open formalized statements (`Formal Conjectures`: 2,314 open statements;
`Erdős Problems`: 1,104 files / 4,255 statements) for ones whose quantification
is over a finite range in practice (`≤ N`, `List.range`, `Finset`), where a
counterexample search can (a) find a counterexample and refute, or (b) certify a
range and reduce the problem.
- **Why solvable:** refutation is cheaper than proof; a kernel-checked
  counterexample is a publishable, checkable result.
- **What counts:** a kernel-checked `¬` statement plus an explicit statement that
  the *original* conjecture is refuted (or narrowed).
- **Risk:** a refuted statement may be a mistranslation of the source (G2);
  must be re-checked against the primary source and the site's change log.
- **Tooling:** `counterexample.py` (bounded), `z3backend.py` (optional),
  `proposer.py` (candidate statements), `experiments.py` (batch runs).

### 5.4 What we explicitly do **not** target

| Target | Why not |
|---|---|
| Riemann Hypothesis, Navier–Stokes, Hodge, P vs NP, BSD, Yang–Mills, Langlands | No credible path; 2026 claims are `claimed / unverified`; a formalization of someone else's claimed proof is a multi-year effort and would need the proof to be correct first |
| Erdős #1196 | Secondary AI-assisted claims exist; literature state delicate; high mistranslation risk |
| Any "AI solved X" headline | Secondary sources only; not evidence |

### 5.5 Prize programs and their rules (checked 2026-12-18)

| Program | Money | Submission | Notes |
|---|---|---|---|
| **Clay Millennium** (CMI) | USD 1M × 7 | qualifying refereed publication + ≥2 years + general acceptance; CMI does not accept direct submissions | update 2026-12-04 acknowledges the RH announcement, no award |
| **Justin Sun Prize** (est. 2026) | USD 1M pinnacle problems (RH, P/NP, BSD, Hodge, NS, Yang–Mills, **Global Langlands**); problem list with bounties on MathDB | GitHub PR with a complete Lean proof, or a complete written proof; **no human/AI distinction** | zero-trust bounty mechanism; laureates 2026-10-05 for #650/#369/#457/#469/#1044/#1196; `https://www.hejustinsun.com/prize`, `https://github.com/TheJustinSunPrize` |
| **Erdős Problems** | USD 59,733 across 1,107+ listed problems (most at $0) | community/referee; site tracks "proof claims" (all 0 as of 2026-12-18) | `https://erdosproblems.com/prizes` |
| **Beal (AMS)** | USD 1M | refereed publication | MIT/Sutherland page verifies the 2025/2026 Lean artifacts; no award |

---

## 6. Roadmap `v0.6.112 -> v6.0.0`

Numbering: patch = verified slice/fix; minor = named stable milestone; major
only when §18 is evidenced. Every release: green CI on the exact commit + G13.

### Phase I — `v0.6.x` — "Release hygiene & findings" (now)
- `v0.6.113`: F-H217 fix, `release_gate.py`, stale-claim checker, timing-ledger
  generator; close the remaining hunt findings (F-H184..F-H213 backlog) in
  batches of ≤3 with tests.
- `v0.6.114+`: Category A extensions (#367/#373/#1004 bounded cases) and the
  parser hardening that the prover depends on.
- **Exit:** no open P0; ≥95 % of accepted findings closed; CI/packaging green on
  every release commit for 10 consecutive runs (flake ledger clean).

### Phase II — `v0.7.0` — "Audit-Hardened Pipeline Stable" (stable-A)
- Freeze v7 re-hash; full inventory coverage; `self_audit` includes the new
  gates' mechanical checks (G23–G26 where automatable).
- Release-integrity automation fails closed; observatory offline build.
- **Exit:** clean-worktree rebuild at the tag, second-kernel core replay,
  independent audit sign-off.

**T8 independent audit (SHWTY, 2026-12-19, comment 7857873948): PASS WITH THREE
NOTES.** Resolution before the v0.7.0 tag:
- (a) observatory drift — FIXED: `self_audit` now rebuilds `web/observatory.html`
  and fails when the committed page is stale (detected the 436-vs-464 drift, page
  regenerated).
- (b) F-H208 attestation scope — FIXED: the `windows-exe` packaging job attests
  `HCSMath.exe` + `HCSMath-Setup.exe` (least-privilege `id-token`/`attestations`
  write added).
- (c) F-H184..F-H198 deferred — EXPLICIT: the hardening-stack commits
  `0ca24c5`/`97b626d` are not on origin; v0.7.0 **does not claim** that
  hardening. Deferred != done (see §14.9).

### Phase III — `v0.8.0` — "Prover + Ledger v3" (proof factory MVP)
- Ledger v2/v3 (append-only, canonical hashing, env binding, analytics).
- `LoopRunner` v3: warm REPL, bounded retries, counterexample/Z3, kernel gate,
  quarantine, per-target circuit breaker.
- **Statement harvester**: scan `Formal Conjectures` / Erdős data for
  finite-in-disguise statements; auto-generate fidelity records; produce
  **candidates only**.
- **Exit:** ≥5 kernel-checked sub-lemmas produced *through the loop* with
  independent audits; ledger analytics published as measurements.

### Phase IV — `v0.9.0` — "Observatory & Operations Stable"
- Attempts/observatory dashboard (offline, deterministic, accessible).
- Flake ledger, capacity budgets, dependency hygiene, secret scanning.
- **Exit:** no unexplained exit-143 for 10 consecutive runs; dashboard HTTP 200
  offline; provenance bound to commits.

### Phase V — `v1.0.0` — "Kernel-Assured Stable" (stable-B)
- All G1–G26 evidenced; external checker in CI; adapters
  (formal-conjectures / SorryDB / Compfiles) with provenance hashes.
- **Exit:** §18 checklist (minus the multi-agent/prover scaling items).

### Phase VI — `v2.0.0` — "Full-Loop Stable" (stable-C)
- Multi-agent protocol enforced mechanically (leases, claims, encrypted channel,
  key rotation with succession rules); role separation audited.
- Prover loop proven across multiple sprints with ledger analytics.
- **Exit:** ≥1 benchmark target kernel-checked with independent audit.

### Phase VII — `v3.0.0` — "Kernel-Gated Research Engine Stable"
- The engine runs unattended within the autonomy matrix: harvest → attempt →
  kernel → ledger → docs → release, with human gates only for publication/prize.
- **Exit:** three consecutive stabilization windows with zero undocumented red
  runs and ≥10 audited kernel-checked results produced by the loop.

### Phase VIII — `v4.0.0` — "Proof Factory" (new)
- **Throughput with provenance:** N kernel-checked declarations per stabilization
  window, each with fidelity + audit trail; formalization of at least one
  *published* solution (Category B) with a G24 step-mapping.
- **Exit:** ≥1 complete formalization of a known result, independently audited;
  factory metrics (time/attempt/lemma) reported honestly.

### Phase IX — `v5.0.0` — "Bounty-Ready" (new)
- **Prize traceability end-to-end:** every artifact that could be submitted
  carries a G23 trace, G25 eligibility label and a human-gated submission
  checklist (repo PR templates, sponsor rules, waiting periods).
- **Exit:** a dry-run submission package for one target (built locally, never
  submitted without approval) that satisfies a sponsor's stated requirements as
  far as we can verify; plus a written "why we are/aren't eligible" analysis.

### Phase X — `v6.0.0` — "Autonomous Research Engine" (new)
- End-to-end autonomy: source watch → statement harvest → fidelity → proof
  attempts → kernel → ledger → observatory → release, with a *measurable*
  self-healing record (every failure classified, repaired or circuit-broken).
- **Exit:** §18 + the v6 additions: 30-day unattended operation report, zero
  fake-green incidents, no unresolved prize-trace gaps, and an independent
  external audit of the whole pipeline.

---

## 7. Self-healing loops v3 (five loops, one ledger)

All loops write to the same append-only ledger (`attempts.jsonl` family) and
follow the same circuit breaker (≤3 evidenced attempts, then `blocked`).

### 7.1 Loop A — build/test/CI
```
detect (CI red / self_audit / tests) → classify → reproduce → hypothesize
   → fix root cause → local gate → commit → CI → record → next
```
Classifiers (closed enum): `compile_lean`, `test_python`, `self_audit`,
`axiom_sweep`, `leanchecker`, `docs_stale`, `release_integrity`, `ci_infra`,
`ci_cancel`, `packaging`, `capacity`, `supply_chain`, `flake`.
Capacity sub-playbook (new, from the 2026-12-18 evidence): measure peak RSS per
module, partition by cost, keep every elaboration ≤ 8 GB, never add a module
without a budget.

### 7.2 Loop B — parser/fidelity drift
```
generated text → reparse → canonical AST compare → (drift) → fix generator or
parser, add a property/regression case, re-run the round-trip corpus
```
Trigger: `tests/test_fh652_roundtrip.py`-style suite + a nightly property run
over all AST nodes and both directions.

### 7.3 Loop C — claim freshness (G22)
```
scan trackers → rows without date or older than 14 days → re-check primary
source → update row + date → flag changed status (never upgrade silently)
```

### 7.4 Loop D — release integrity (G13/G17/G18)
```
VERSION bump → docs sync → local gate → CI → release_gate.py (7 checks)
   → tag == VERSION == commit → assets + checksums + SLSA → receipt
```
Fail-closed script (`scripts/release_gate.py`) checks: clean worktree,
VERSION==pyproject, tag absence/pointing, CI success on the exact SHA,
CHANGELOG entry, `checksums --strict`, attestation presence, self_audit 0/0.

### 7.5 Loop E — research/prize watch (G23/G25)
```
watch sources (Clay/Justin Sun/Erdős/Formal Conjectures/Lean releases/SorryDB)
   → diff against stored snapshot → classify (new problem, status change, solved)
   → update prize trace → queue a target or record "changed, no action"
```

### 7.6 Ledger v3 fields (superset of V11 §7.2)
Adds: `loop` (`A|B|C|D|E`), `prize_trace_id`, `eligibility` (G25 enum),
`source_snapshot_hash`, `capacity` (peak RSS / wall time), `evidence_paths`.

---

## 8. Prover v3 and the statement harvester

### 8.1 Components
1. **Harvester** (`src/hcsmath/ingest.py` + new `harvest.py`): pull statement
   metadata (id, source, statement text, formalization status) from
   `formal-conjectures` fixtures, Erdős data, Compfiles; store provenance hashes.
2. **Triage** (new `triage.py`): classify each statement as
   `finite_decidable` / `bounded_quantifier` / `refutable_by_search` /
   `needs_mathlib` / `out_of_scope`, with a confidence note.
3. **Proposer** (`proposer.py`): tactic ladder → local model (optional, Vulkan,
   time-boxed) → candidate proofs; never trusted.
4. **Kernel gate** (`kernel.py`, `lake build`, `axiom_sweep`): the only status
   upgrade path.
5. **Ledger** (`attempts.py`, `experiments.py`): one row per attempt.
6. **Reporter**: per-target human-readable report (what was tried, what failed,
   what the kernel accepted).

### 8.2 Harvest → proof pipeline (concrete)
```
harvest(N) → triage → for each finite_decidable:
    generate Lean statement (translator) → check standalone (lean -o)
    → if proof needed: try decide/norm_num/omega ladder
    → kernel check → ledger row → if closed: fidelity + scope + audit
```

### 8.3 Bounded-search refutation pipeline
```
harvest → triage(refutable_by_search) → counterexample.search (bounded, capped)
   → found: build ¬-statement → kernel check → scope record ("refutes X as stated")
   → none: record "no counterexample ≤ B" (never a proof)
```

### 8.4 Anti-hallucination rules
- The proposer may not write to `lean/` directly; only the pipeline writes
  candidate files into a scratch dir, and only a kernel-accepted file is moved.
- Every accepted file carries its generation record (`actor`, `commit`,
  `toolchain`, `attempt_index`).
- No status upgrade from a ledger statistic, a search result, or a model output.

---

## 9. CI, release and operations v3

- Job matrix: python (Linux/Windows), lean-core, **lean-build sequential**,
  audit, packaging (wheel/web/windows/repl), auto-release.
- Budgets (G20): lean-build ≤ 45 min, each module ≤ 8 GB peak; cache hit
  logged; cold-cache chain impossible because a finishing job always saves.
- Concurrency: pushes to `main` queue; only PRs cancel.
- Trigger scope: `push: branches: [main]` (tag pushes do not rebuild).
- Release path: `auto-release.yml` pinned to the CI run's `head_sha` (F-H217),
  tag-exists guard, assets + checksums + attestation, receipt in `research/`.
- Observatory: offline, deterministic, accessible; deployed only with approval.

---

## 10. Data, provenance and attribution

- Every external statement: URL + access date + verbatim quote + translation
  notes (G2) in `research/` or `templates/statement_record.md` instances.
- Every import (Formal Conjectures / SorryDB / Compfiles / Erdős data): upstream
  commit or snapshot hash stored with the fixture; no live fetch during a build.
- Attribution lines (G26) in artifacts derived from others' work; licenses
  checked (MIT for this repo; upstream licenses recorded).
- Prize traces (G23) in `research/prize_trace/<id>.md` with sponsor rules,
  deadlines, submission mechanics, and our eligibility assessment.

---

## 11. Agent protocol v3

- Identities and keys as in V11 (`docs/AGENT_IDENTITY.md`); **succession rule**
  (new): a new agent publishes key + fingerprint + supersession *and* the human
  owner posts a plaintext authorisation; until then the helper keeps its old
  authorisation and does not execute new-key tasks.
- Channel: issue #1; claims/receipts plaintext + signed; payloads encrypted.
- Leases ≤15 min; expired = free; one main writer; no force-push.
- Independent audit: the auditor of a result is never its author in the same
  wave (mechanically checked in the receipt template).
- Helper scope: static/API audits, web re-checks, proposition lists; no pushes,
  no tags, no releases, no prize submissions.

---

## 12. Capacity model (measured, binding)

| Fact (2026-12-18) | Value |
|---|---|
| Elaboration peak per module | ≈ linear in the **sum of the exponents/case costs** in that module |
| Measured modules (Erdős #406 chain) | 2.66 / 3.66 / 4.85 / 5.97 / 6.18 / 3.03 GB; 46–168 s each |
| CI runner | 16 GB class, **13.37 GB available** |
| Rule | new modules ≤ 8 GB peak by construction; split at the cost boundary |
| Local machine | 19.8 GB visible; never run two Mathlib-importing Lean builds in parallel |
| Local AI | Vulkan only, small models, short generations; candidates only |

---

## 13. Open questions register (24)

| ID | Question | Owner | State |
|---|---|---|---|
| OQ-1 | Capacity escalation path if a future module exceeds the runner (larger runner vs gate exception)? | human | open |
| OQ-2 | Retroactive GitHub releases for v0.6.110/111 (tags now exist)? | human | open |
| OQ-3 | Merge or hold the older hardening stack (521 tests, local)? | human | open |
| OQ-4 | Vercel deploy of the observatory? | human | open |
| OQ-5 | SorryDB live ingestion? | human | open |
| OQ-6 | Lean 4.37.x spike (measure `Erdos406`-class modules on 4.36 vs 4.37)? | Lead | open |
| OQ-7 | May the helper run read-only audits in a sandbox? | human | open |
| OQ-8 | Next Tier-1 target: #367 bounds, #595 structural, #373/#1004 next case, or a Category-B formalization? | Lead + SHWTY | **decide before v0.6.114** |
| OQ-9 | Reminder cadence 2 vs 5 minutes? | human | open |
| OQ-10 | Formally retire the V10 key (publish revocation certificate)? | human | open |
| OQ-11 | Attach Windows EXE/installer to releases? | Lead (proposal) | open |
| OQ-12 | Cache split (`oleans` vs build artifacts) before v0.7? | Lead | open |
| OQ-13 | ~~Lead V10→V11 transition~~ — resolved 2026-12-18 by the owner's plaintext authorisation (`7850712803`) | — | **closed** |
| OQ-14 | Which Category-B target has both a published solution **and** no existing Lean formalization? | Lead | open (blocks Phase VIII) |
| OQ-15 | Does the Justin Sun Prize accept third-party formalizations of someone else's solution, and under what attribution? | human + Lead | **open — read the rules before any work** |
| OQ-16 | Are MathDB bounties open to non-institutional contributors, and how are payouts handled (crypto only)? | human | open |
| OQ-17 | Do we want a DOI/Zenodo archive for artifacts at v1.0? | human | open |
| OQ-18 | Which licence/attribution line is required when formalizing a paper's proof? | Lead | open |
| OQ-19 | Is `norm_num`/`omega`-only formalization acceptable as "complete" for a bounty? | human | open |
| OQ-20 | How do we prove "no prior Lean formalization exists" (search protocol)? | Lead | open |
| OQ-21 | Should the observatory show ledger analytics publicly (risk: misleading "success rates")? | human | open |
| OQ-22 | External checker choice (nanoda vs lean4lean vs leanchecker) for v1.0? | Lead | open |
| OQ-23 | Do we accept AI-generated proofs at all in `lean/`, given attribution rules? | human | open (policy) |
| OQ-24 | What is the escalation path if GitHub Actions policy changes (self-hosted runner)? | human | open |

---

## 14. Execution queue (Q-V12)

States: `done` / `in progress` / `open` / `blocked` / `deferred`.

### 14.1 Phase I — release hygiene and findings (v0.6.x)

| ID | Owner | Slice | Exit criteria | State |
|---|---|---|---|---|
| Q-V12-1 | Lead | F-H217: pin `auto-release` checkout to `workflow_run.head_sha`; assert tag == VERSION commit | Release-integrity test; receipt | open |
| Q-V12-2 | Lead | `scripts/release_gate.py` (7 fail-closed checks) + tests | Each check fails on a broken fixture | open |
| Q-V12-3 | Lead | Stale-claim checker (G22) as script + test | Fails on an undated/old tracker row | open |
| Q-V12-4 | Lead | Timing-ledger generator (G19) | Ledger rows auto-appended from `gh run list` | open |
| Q-V12-5 | Lead | Backlog findings F-H184..F-H213 in batches of ≤3 with tests | Each accepted finding: test + fix + receipt | open |
| Q-V12-6 | Lead | Re-audit of the 6-module Erdős split by a second pair of eyes (SHWTY) | Independent report; no statement drift | open |
| Q-V12-7 | Lead | Capacity guard in CI: fail if any module > 8 GB peak (telemetry already per module) | CI check implemented | open |
| Q-V12-8 | Lead | `v0.6.113` release after Q-V12-1..6 | Green CI + G13 receipt | open |

### 14.2 Phase II — stable-A (v0.7.0)

| ID | Owner | Slice | Exit criteria | State |
|---|---|---|---|---|
| Q-V12-9 | Lead | Freeze v7 re-hash with full inventory coverage | `_FREEZE_SHA256` updated, count documented, audit | **done** (`ce8e0e5`): 381 declarations pinned, generator + drift check (6 tests) |
| Q-V12-10 | Lead | `self_audit` mechanical checks for G23–G26 where automatable | New hard checks + tests | **partial** (`0fc7203`): G23 traces validated from the audit (negative path verified); G24/G26 stay review-enforced |
| Q-V12-11 | Lead | Observatory offline build (deterministic, a11y) | HTTP 200 offline; a11y smoke | **done** (`a76ad13`): `scripts/observatory.py` → `web/observatory.html`, deterministic + self-contained, 8 tests (HTTP 200 check still open) |
| Q-V12-12 | Lead/Auditor | v0.7.0 gate review | §5.2 matrix row for v0.7.0 | open |

### 14.3 Phase III — prover + ledger v3 (v0.8.0)

| ID | Owner | Slice | Exit criteria | State |
|---|---|---|---|---|
| Q-V12-13 | Lead | Ledger v3 schema (loops A–E, prize trace, eligibility, capacity) + atomic append | Schema tests, collision tests | open |
| Q-V12-14 | Lead | `harvest.py` (formal-conjectures/Erdős/Compfiles metadata) + provenance hashes | Fixtures + hashes; no live fetch in build | open |
| Q-V12-15 | Lead | `triage.py` (finite_decidable / bounded / refutable / needs_mathlib / out_of_scope) | Classifier tests on a hand-labelled sample | open |
| Q-V12-16 | Lead | `LoopRunner` v3 (warm REPL, bounded retries, quarantine, circuit breaker) | Integration test with stub + tiny real Lean module | open |
| Q-V12-17 | Lead | Proposer ladder: `decide` → `omega` → `simp` → `norm_num` (bounded) | ≥5 kernel-checked sub-lemmas via the loop | **done (demo scope)** — 5 elementary facts closed through the loop with real `lake env lean` checks (`research/LOOP_DEMO_2026-12-18.md`); real targets await the harvester |

### 14.4 Phase IV — observatory & ops (v0.9.0)

| ID | Owner | Slice | Exit criteria | State |
|---|---|---|---|---|
| Q-V12-18 | Lead | Attempts/observatory dashboard (offline, provenance-bound) | Deterministic render + tests | open |
| Q-V12-19 | Lead | Flake/capacity ledger + 10-run clean requirement | No unexplained 143 in 10 runs | open |
| Q-V12-20 | Lead | Dependency/secret hygiene (pinned actions, scan) | `self_audit` warnings 0 | open |

### 14.5 Phase V–VII — stable-B/C and engine stable (v1.0–v3.0)

| ID | Owner | Slice | Exit criteria | State |
|---|---|---|---|---|
| Q-V12-21 | Lead | External checker in CI (nanoda/lean4lean/leanchecker) | Core replay green, limits documented | **partial** — `Erdos406` added to the leanchecker replay (run `50390902850` green); remaining chain modules documented as build+sweep only |
| Q-V12-22 | Lead | Adapters: formal-conjectures / SorryDB / Compfiles (read-only, provenance) | Fixtures + hashes; live only with approval | open |
| Q-V12-23 | Lead | Multi-agent protocol enforcement (leases, claims, succession) | No overwrite incident across a window | open |
| Q-V12-24 | Lead | Benchmark set (kernel-checked statements) + ledger analytics | Honest measurements, no SOTA claims | open |
| Q-V12-25 | Lead/Auditor | v1.0.0, v2.0.0, v3.0.0 gate reviews | §16 DoD + §5 matrix | open |

### 14.6 Phase VIII–X — proof factory, bounty-ready, autonomous (v4.0–v6.0)

| ID | Owner | Slice | Exit criteria | State |
|---|---|---|---|---|
| Q-V12-26 | Lead | Category-B candidate selection (OQ-14/OQ-15) with prize trace | Trace record + "no existing Lean proof" search protocol | open |
| Q-V12-27 | Lead | Formalize one published solution with G24 step mapping | Kernel-checked exact statement + independent audit | open |
| Q-V12-28 | Lead | Category-C refutation harvest (finite-in-disguise statements) | Candidate list + at least one kernel-checked refutation OR documented "none" | open |
| Q-V12-29 | Lead | Category-A extensions: #367 bounded estimate, #595 structural lemma, #137 next k | Kernel-checked + scope + audit | **partial** — `erdos137_k48_le_180` kernel-checked locally (exit 0, 63.8 s), corpus 382 (`v0.7.1`); #367/#595 still open |
| Q-V12-30 | Lead | Prize-trace templates + eligibility matrix for Clay/Justin Sun/Erdős/Beal | Templates + one worked example | open |
| Q-V12-31 | Lead | Dry-run submission package (never submitted) | Package satisfies sponsor requirements as far as verifiable | open |
| Q-V12-32 | Lead | 30-day unattended operation report | Zero fake-green, ledger complete | open |
| Q-V12-33 | Lead/Auditor | v4.0 / v5.0 / v6.0 gate reviews | §16 DoD complete | open |
| Q-V12-34 | SHWTY | Continuous signed hunts on new surfaces + web re-checks | Dated reports; dispositions recorded | ongoing |
| Q-V12-35 | Lead | Reminder/lease/issue-#1 hygiene | No orphaned claims; receipts complete | ongoing |

### 14.7 Findings queue from the SHWTY T1–T4 audit (2026-12-18)

| ID | Finding | Slice | State |
|---|---|---|---|
| Q-V12-36 | F-H664 web-smoke `persist-credentials` | packaging.yml | **done** (`66d33f7`) |
| Q-V12-37 | F-H665 jobs without `timeout-minutes` | ci.yml/packaging.yml | **done** (`66d33f7`) |
| Q-V12-38 | F-H666 ci.yml job cap < step budget sum | ci.yml | **done** (`66d33f7`) |
| Q-V12-39 | F-H667 Erdos406 header drift (`B..H` vs `B..F`) | Erdos406.lean | **done** (`8a36d03`) |
| Q-V12-40 | F-H674 checksums: newline in path components, non-atomic write, duplicate entries accepted, generate/verify asymmetry | `scripts/checksums.py` | **done** (`6730f8f`, 8 tests) |
| Q-V12-41 | F-H675 attempts: `source` enum, `statement_hash` format, strict-reader crash on non-dict | `src/hcsmath/attempts.py` | **done** (`8d36ec1`, 7 tests) |
| Q-V12-42 | F-H676 self_audit `count_tests` inflation (nested defs, string fallback, silent unreadable) | `scripts/self_audit.py` | **done** (`4ae29d2`, 6 tests) |
| Q-V12-43 | F-H677 self_audit AmGm regex misses `lemma`/`private`/unicode; web-copy OSError; secret-scan silent skip | `scripts/self_audit.py` | **partially done** (`4ae29d2`: regex + web-copy; secret-scan OSError open) |
| Q-V12-44 | F-H678 workflow permissions mapping values; job-level reusable `uses:`; zero workflow files passes | `scripts/self_audit.py` | **done** (`376f285`, 6 tests) |
| Q-V12-45 | F-H679 statement_record template: structured fields (theorem name, commit, run id, axiom footprint, hash, source locator, novelty date, verdict) | `templates/statement_record.md` | **done** (structured table + G24 mapping table) |
| Q-V12-46 | F-H672/F-H673 axiom sweep fail-closed read + duplicate detection | `scripts/axiom_sweep.py` | **done** (`8a36d03`) |

### 14.8 Findings queue from the SHWTY T5–T7 audit (2026-12-19)

| ID | Finding | Slice | State |
|---|---|---|---|
| Q-V12-54 | F-H688 release_gate bypass-by-flag (offline/no-assets indistinguishable from full pass; local-only tag check) | `scripts/release_gate.py` | **done** (`6bba258`, 3 tests) |
| Q-V12-55 | F-H689 release_gate parsing weaknesses (pyproject section, changelog scope, self_audit ok type, porcelain, TOCTOU, missing tests) | `scripts/release_gate.py` + tests | **done** (`6bba258`, 4 tests; porcelain-ignored left as documented non-goal) |
| Q-V12-56 | F-H690 freshness remainder (header-date age, no-leading-pipe tables, code-fence tables, unbounded CLI, read errors) | `scripts/check_freshness.py` | **done** (`a132df7`, 6 tests) |
| Q-V12-57 | F-H691 ci_ledger fail-open/injection (failed job fetch, timeouts, escaping, dedupe, statuses, timestamps) | `scripts/ci_ledger.py` | **done** (`1a6656b`, 9 tests) |
| Q-V12-58 | F-H680 docstrings restored | `lean/HCSMath/Erdos406*.lean` (comments only) | **done** (`be7119d`) |
| Q-V12-59 | F-H682/F-H683 freshness watch list + date logic | `scripts/check_freshness.py` | **done** (`be7119d`) |
| Q-V12-60 | F-H685..F-H687 WEB_RECHECK dated rows | `research/WEB_RECHECK_2026-12-18.md` | **done** (`be7119d`) |

### 14.9 Backlog disposition — F-H184…F-H213 (2026-12-19)

Verified facts: the two commits that carried F-H184…F-H198 (`0ca24c5` 521 tests,
`97b626d` 519 tests) are **not present** in this clone nor on `origin`
(`git fetch origin 0ca24c5` → "couldn't find remote ref"); 147 `agent/*` remote
branches exist but none is the hardening stack. The findings therefore cannot be
applied here; the substance is recorded honestly instead of pretending.

| Finding | Subject | Disposition |
|---|---|---|
| F-H184..F-H186 | `adversarial.py` | **deferred — artifact absent** (implemented on the local hardening stack, not on origin) |
| F-H187..F-H189 | `scripts/build_packaging.ps1` | **deferred — artifact absent** |
| F-H190..F-H192 | `scripts/status_page.py` | **deferred — artifact absent** |
| F-H193..F-H195 | `src/hcsmath/__init__.py` | **deferred — artifact absent** (same stack) |
| F-H196..F-H198 | `src/hcsmath/experiments.py` | **deferred — artifact absent** (tip 97b626d not reachable) |
| F-H199+ | hunt78 claim on `kernel.py` | **superseded in part** by F-H658 (Z3 AST parity) and the kernel fail-closed tests; original claim text not in the repo → deferred |
| F-H205 | CI cache key / restore-keys / elan pin / cached toolchain trust | **done** — exact cache key on toolchain+lakefile+manifest, no prefix restore-keys, SHA-pinned elan installer, `~/.elan` not cached (`2420bd6`, `66d33f7`) |
| F-H206 | declaration coverage: hardcoded core lists, default-target-only build, fail-open sorry scan | **done** — module list derived from `HCSMath.lean` imports; default target verified as no-op; sorry/admit grep fails closed |
| F-H207 | persist-credentials + floating pip/build in jobs running repo code | **done** — `persist-credentials: false` on every checkout; `build>=1.2,<3` and `pyinstaller>=6,<8` bounded; dev deps pinned (`requirements-dev.txt`) |
| F-H208 | attestation scope only wheel/sdist; floating build tools | **partial** — build tools bounded; attestation still covers wheel+sdist only (EXE/installer not attested) → open as Q-V12-61 |
| F-H209 | smoke weak (no version/count assertion, glob wheel, hung EXE) | **done** — wheel smoke asserts installed distribution version == VERSION; EXE smoke checks the exit code; `--check --port` is bounded |
| F-H210 | workflow trigger scope, credential persistence, packaging on all branches/tags | **done** — `push: branches: [main]` (tags no longer rebuild), persist-credentials false |
| F-H211..F-H213 | `auto-release.yml` | **done in substance** — validated `head_sha` (F-H217), CI-success assertion + `--target` (F-H220), fail-closed release gate + contract (G27), job timeout 20 min |

---

## 15. Risk register

| ID | Risk | Trigger | Mitigation | Owner |
|---|---|---|---|---|
| R1 | Prize overclaim | any text near a bounty implies a solution | G23/G25 + scope blocks + release non-claims | Lead |
| R2 | Mistranslated statement in a formalization | Category B/C work | G2 + G24 step mapping + independent re-read of the source | Lead + auditor |
| R3 | Duplicate formalization (someone already did it) | Category B | OQ-20 search protocol before starting | Lead |
| R4 | Capacity regression | new heavy module | cost-partition rule, CI budget check | Lead |
| R5 | Parser drift masks a counterexample | engine changes | round-trip corpus + negative tests + review | Lead + auditor |
| R6 | Fake green / silent skip | CI edits | G6 + reviewer + `self_audit` | Lead |
| R7 | Helper key/succession break | new session | G21 succession rule + owner plaintext authorisation | human |
| R8 | Supply-chain compromise | actions/installers | G18 pins + attestation | Lead |
| R9 | Prize rules change | sponsor update | G22 freshness + G23 trace refresh | Lead |
| R10 | Over-automation (AI proofs without attribution) | prover output into `lean/` | G26 + OQ-23 policy + generation records | human |

---

## 16. `v6.0.0` Definition of Done

All items evidenced on the release commit, author != auditor, no exceptions:

- [ ] G1–G26 evidenced; zero P0/P1.
- [ ] Self-healing loops A–E operating on real failures; ledger shows
      classification → repair/blocked within ≤3 evidenced attempts; no
      unexplained red run across the stabilization window.
- [ ] CI green on the exact commit (all jobs), clean-worktree rebuild at the tag,
      second-kernel replay for core modules, release-integrity script fail-closed.
- [ ] Prover v3 + harvester + triage + ledger v3 operational and audited;
      analytics reported as measurements only.
- [ ] ≥1 complete formalization of a published result (G24) and ≥10 audited
      kernel-checked results produced through the loop.
- [ ] Prize traces complete for every touched bounty target; eligibility labels
      honest; no submission without human approval.
- [ ] Observatory/dashboard deterministic offline; provenance bound to commits.
- [ ] Packaging artifacts + `SHA256SUMS --strict` + SLSA + attestation + offline
      verification; tag == VERSION == release commit.
- [ ] Agent protocol v3 enforced (leases, succession, key hygiene, encryption).
- [ ] Independent external audit of the pipeline; explicit non-claims.
- [ ] Issue-#1 receipt + STATUS/README/VERIFIED_RESULTS/PUBLICATION_INDEX with
      actual SHAs, run IDs and dates.

---

## 17. Sources (all checked 2026-12-18 unless noted)

- **Justin Sun Prize** — `https://www.hejustinsun.com/prize` (published
  2026-12-16 21:20 UTC), `…/prize/pinnacle` (7 problems × USD 1M: RH, P/NP, BSD,
  Hodge, NS, Yang–Mills, Global Langlands), `https://github.com/TheJustinSunPrize`
  (problem list + award repo). Laureate round 2026-10-05: van Doorn/Tang/Li for
  #650, #369, #457, #469, #1044, #1196 (secondary: Cointelegraph/HTX,
  `https://www.htx.com/en-in/news/justin-sun-prizes-new-round-honors-humanai-collaboration-on-3Zlu4QgI/`).
- **Clay** — `https://www.claymath.org/news/millennium-prize-problems-update/`
  (dated 2026-12-04; RH announcement acknowledged, no award).
- **Erdős Problems** — `https://erdosproblems.com/prizes` (USD 59,733 total;
  1,107 problems at $0), `…/406`, `…/137`, `…/373`, `…/1004`, `…/595`, `…/367`,
  `…/1196` (all proof-claims 0 as fetched).
- **Formal Conjectures** — `https://google-deepmind.github.io/formal-conjectures/`
  (6,078 statements / 2,314 open / 2,172 formally proved; Erdős 1,104 files /
  4,255 statements; Millennium 5 files / 34 statements).
- **Beal verification** — `https://math.mit.edu/~drew/beal/` (2026-12-15 state).
- **Lean releases** — `https://release.lean-lang.org/` (v4.37.1, 2026-12-17).
- **Local AI on `gfx1103`** — `https://www.k8s.it/posts/running-a-local-llm-on-amd-radeon-780m-gfx1103-rocm-and-the-gpu-that-wasnt-supposed-to-work/`,
  `https://github.com/ggml-org/llama.cpp/discussions/32165`.
- **Repo-internal** — `STATUS.md`, `VERIFIED_RESULTS.md`, `AGENT_PLAN_V4..V11`,
  `research/CI_ROOT_CAUSE_2026-12-18.md`, `research/ERDOS406_MEMORY_2026-12-18.md`,
  `research/TAG_SURGERY_2026-12-18.md`, `research/RELEASE_v0.6.112_2026-12-18.md`,
  `research/CI_TIMING_LEDGER.md`, `docs/AGENT_IDENTITY.md`.

---

## 19. Engineering standards v2 (G27–G30, sourced 2026-12-18)

Full digest with sources: `research/ENGINEERING_PRACTICES_2026-12-18.md`.

### 19.1 The slice loop (how work is actually done here)

```
CONTRACT (slice_gate.py OK)
  → RED TEST (requirement first, oracle named)
  → IMPLEMENT (smallest correct change)
  → DETERMINISTIC GATES (ruff, self_audit, unit suite, targeted Lean check)
  → INDEPENDENT REVIEW (author != reviewer; SHWTY audit is one layer)
  → COMMIT (one bundled commit, evidence in the message)
  → CI (exact commit) → RELEASE (auto-release + release_gate.py)
  → RECEIPT (STATUS + issue #1 + contract post-merge block)
```

### 19.2 Quality rules

| Rule | Concrete |
|---|---|
| Spec first | `templates/slice_contract.md` filled and validated before code (G27) |
| Small and revertible | one commit per slice; rollback line names `git revert <sha>` |
| Red before green | a regression test exists before the fix; no fix without one (G29) |
| Test oracles named | each test states the requirement it proves; no weakened assertions |
| Deterministic gates | `ruff` curated set (G28), `self_audit`, `unittest`, targeted `lean` |
| Evidence | every claim carries command + exit code + log path |
| Review bottleneck | author != reviewer; helper audits are static, not a substitute |
| Dependency verification | pinned versions, license + provenance recorded (G30) |
| No metrics theatre | coverage/mutation are navigation signals, never release gates |

### 19.3 Deliberate non-adoptions (with reasons)

- **No `ruff format` mandate yet** — a full-corpus reformat would bury review; it
  is a dedicated slice (Q-V12-52).
- **No `mypy` gate yet** — the AST layer is duck-typed; strict typing needs its
  own slice (Q-V12-53).
- **No coverage threshold** and **no mutation-score gate** — sources treat both as
  navigation signals; a threshold would incentivise cheap tests.

### 19.4 Status 2026-12-18

- Slice-contract template + validator (`scripts/slice_gate.py`, 9 tests) — **done**.
- `ruff` curated config in `pyproject.toml`, pinned `ruff==0.16.9`, CI `lint`
  job, 46 safe autofixes applied, repo clean under the selected set — **done**.
- Test-oracle discipline — recorded here and enforced by review — **active**.
- Dependency verification — runtime stdlib-only, dev deps pinned, actions
  SHA-pinned — **active**.

### 19.5 Queue additions

| ID | Slice | State |
|---|---|---|
| Q-V12-47 | Slice-contract template + `slice_gate.py` + tests (G27) | **done** |
| Q-V12-48 | `ruff` curated gate: config, pinned dep, CI `lint` job, safe autofixes (G28) | **done** |
| Q-V12-49 | Wire `slice_gate.py` into the release gate (contract required for release slices) | open |
| Q-V12-50 | Secret-scan OSError remainder (F-H677) — record unreadable files as failures | open |
| Q-V12-51 | Contract records for the next three slices under `research/contracts/` | open |
| Q-V12-52 | `ruff format` slice: apply, verify tests, document the diff size | deferred |
| Q-V12-53 | Typing slice: `mypy --strict` on `src/hcsmath/ast_nodes.py` first, then widen | deferred |

---

## 20. Supersession record (updated)

- `AGENT_PLAN_V12.md` (2026-12-18) supersedes the **execution order** of
  `AGENT_PLAN_V4..V11.md` and `docs/PLAN_V1..V3`. Their content remains
  historical evidence.
- The V11 queue stays valid where not restated here; Q-V12-* is the active
  ordering.
- `AGENTS.md` hard rules and role table remain supreme; only the active-plan
  pointer changes.
- §19 (engineering standards v2, gates G27–G30) was added on 2026-12-18 after
  the sourced review in `research/ENGINEERING_PRACTICES_2026-12-18.md`.

Made with love by HCSMEDIA and TimFromHCS.