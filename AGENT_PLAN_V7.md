# AGENT_PLAN_V7 — Autonomous Proof Research Masterplan: Self-Healing Engine, Open Math Portfolio & Roadmap to v2.0.0

- **Date:** 2026-12-16 · **Status:** Active Masterplan (supersedes execution order of PLAN V1–V6; `AGENTS.md` hard rules remain supreme and override this plan on any conflict).
- **Baseline at authoring:** `VERSION 0.6.36`, corpus **209** Lean declarations, **189** Python tests, `scripts/self_audit.py` green (`ok: true`, 0 failures, 0 warnings), web demo live on Vercel.
- **Permanent Roles (unchanged from V5/V6):**
  - **Lead (Runner + Builder):** Executes loops, triages CI, builds engine/Lean/audit tools, merges green slices, manages releases on the standing line.
  - **Helper (Hypothesis Finder + Auditor):** Mines open problems, runs counterexample/hunt probes, files structured error reports, performs independent audits (`author ≠ auditor` per wave).
  - **Problem Former (shared):** Produces verbatim, sourced, dated fidelity records before any target enters proof work.

---

## 0. Non-Negotiable Contracts (from `AGENTS.md`)

1. **Kernel-checked truth:** Only an exact proposition accepted by the Lean kernel, with zero `sorry`/`admit` and zero `sorryAx` in `#print axioms`, is `formally_verified`.
2. **Claim taxonomy:** Every external or internal result is tagged strictly as `claimed_unbuilt` | `built_kernel_checked` | `refereed` | `prize_eligible` (or `formally_verified` | `pending_verification` | `claimed / unverified` | `conjecture` | `blocked` | `unverified`).
3. **Statement fidelity:** Verbatim source statement + URL + date checked + translation notes before formalization.
4. **No fake green:** Never weaken tests, silence audits, or invent citations. After ≤3 failed repair attempts on a slice, circuit-break to `blocked`.
5. **Human gate:** No credentials, paid compute, external pushes/tags/releases, or edits to external repos without explicit TimFromHCS approval (standing `VERSION`-bump auto-release line excepted).

---

## 1. Self-Healing Loop Specification (Upgraded for v1 → v2)

V4–V6 defined the 7-step loop conceptually; V7 binds it to **deterministic detectors**, **typed failure classes**, and **automated regression locking**:

```
  [1. DETECT] ──▶ [2. CLASSIFY] ──▶ [3. BOUNDED REPAIR (≤3)] ──▶ [5. QUARANTINE & MERGE]
       ▲                                    │                              │
       │                              (>3 failures)                        ▼
       │                                    ▼                       [6. RECORD & LOCK]
  (Next slice) ◀── [7. ESCALATE] ◀── [4. CIRCUIT-BREAK]             (Regression test +
                                                                     FAILED_APPROACHES.md)
```

### 1.1 Failure Classification & Deterministic Detectors

| Class | Detector | Owner | Automated Recovery Playbook |
|---|---|---|---|
| `build` | CI / `lake build` / `unittest` | Builder | Reproduce locally with exact seed/command; isolate minimal failing module; fix without relaxing assertions. |
| `kernel` | `lean` / `leanchecker` / `#print axioms` | Formalizer | Check axiom allowlist (`propext`, `Classical.choice`, `Quot.sound` only); eliminate `sorryAx`; split large proofs into lemmas. |
| `pin` | `lakefile.toml` vs `lean-toolchain` / SHA drift | Runner | Align `mathlib` `rev` and `lean-toolchain` to a verified matched pair; never bump one without the other. |
| `stale-docs` | `scripts/self_audit.py` | Runner | Recount theorems/tests, regenerate `web/data.json` via `scripts/build_web_demo.py`, sync `README.md` / `STATUS.md` / `VERIFIED_RESULTS.md`. |
| `bound-artefact` | `src/hcsmath/counterexample.py` (`F-H7`..`F-H11`) | Hypothesis Finder | Never ingest warned bounded results as `closed`; collect all polarity warnings; verify with Z3 or Lean kernel. |
| `tool-bug` | `hunt.py` / `repl_adapter.py` / `audit.py` | Builder + Auditor | Write minimal failing unit test first (TDD), fix root cause, add regression test so the bug class cannot return. |
| `citation` | Literature re-check / dead URL | Discovery / Auditor | Re-verify primary source; downgrade unconfirmed claims to `claimed / unverified` or `unverified`. |

### 1.2 Hard Self-Healing Invariants

- **No blind retries:** Every repair attempt (1, 2, 3) must state a *new hypothesis* and *new evidence*.
- **Quarantine red `main`:** `main` stays releasable at all times; experimental or failing slices remain on branches.
- **Regression lock:** Every resolved `tool-bug` or `audit` finding (`A11-x`, `A12-x`, etc.) must leave behind a permanent unit test in `tests/`.

---

## 2. Open Math Problems Portfolio (Web-Verified 2026-12-16)

### Tier 0 — Prize & Millennium Problems (Track & Formalize Sub-Lemmas Only)

> [!CAUTION]
> High-profile 2026 AI claims exist for several Millennium/prize problems. Per `AGENTS.md`, none are accepted as solved until refereed publication + sponsor award.

| Problem | Prize / Sponsor | Status as of 2026-12-16 | Primary / Checked Source | Realistic HCSMath Scope |
|---|---|---|---|---|
| **Poincaré Conjecture** | Clay ($1M) | **Solved / Closed** (Perelman) | Clay Mathematics Institute | Track only (closed). |
| **Navier–Stokes** | Clay ($1M) | `claimed / unverified` (Sep 2026 OpenAI claimed finite-time singularity proof + Lean formalization; CMI 2+ yr peer review pending) | `claymath.org`, `openai.com` (checked 2026-12-16) | Monitor CMI updates; formalize finite-dimensional / toy PDE energy inequalities. |
| **Riemann Hypothesis** | Clay ($1M) | `claimed / unverified` (Nov 20, 2026 Levent Alpöge + Claude claimed GRH proof in Lean; Dec 4, 2026 CMI statement) | `claymath.org` (checked 2026-12-16) | Monitor independent Lean verification; formalize elementary prime-counting & zeta-free bounds. |
| **Beal Conjecture** | AMS ($1M) | `claimed / unverified` (2026 OpenAI claimed formal proof; not yet refereed/published per AMS rules) | AMS / `bealbankusa.com` (checked 2026-12-16) | Bounded exponent/base verification lemmas in Lean; fidelity audit notes. |
| **P vs NP, Hodge, BSD** | Clay ($1M each) | **Open** | `claymath.org` (checked 2026-12-16) | Statement formalization & barrier/special-case lemmas. |

### Tier 1 — High-Leverage Open Research Targets (Lean 4 + Mathlib + `formal-conjectures`)

| Target | Domain | Status (2026-12-16) | Source | Concrete HCSMath Attack Plan |
|---|---|---|---|---|
| **Erdős #406** | Base-3 digits of $2^n$ (only $\{0,1\}$?) | **Open** | `erdosproblems.com/406` (checked 2026-12-16) | Formalize base-3 digit predicate in Lean, prove exact values for $n \le 16$ ($2^0, 2^2, 2^8$ valid; others have digit 2), prove modular carry/tail obstructions. |
| **Erdős #137** | Powerful products of $k \ge 3$ consecutive integers | **Open** | `erdosproblems.com/137`, `formal-conjectures` (checked 2026-12-16) | Formalize `Nat.Powerful` properties in Lean, prove small-range non-existence and $p$-adic valuation lemmas for $k=3,4$. |
| **Erdős #373** | Factorial products $n! = a_1! \cdots a_k!$ | **Open** (active finiteness work) | `erdosproblems.com/373` (checked 2026-12-16) | Formalize Legendre's $p$-adic valuation formula for $n!$ and prime-gap / greatest-prime-factor obstructions. |
| **Erdős #1004** | Distinct Euler totient runs $\varphi(n+k)$ | **Open** | `erdosproblems.com/1004`, `formal-conjectures` (checked 2026-12-16) | Formalize $\varphi(n)$ parity/divisibility constraints on consecutive runs and bounded search verification. |
| **Ben Green's Open Problems** (e.g. #99) | Additive combinatorics / number theory | **Open** | `ox.ac.uk`, `formal-conjectures` (checked 2026-12-16) | Select 1–2 self-contained statements from `formal-conjectures`, record fidelity, run `hunt.py` bounded checks. |
| **SorryDB (`SorryDB-2601`)** | Real-world Lean 4 proof holes | **Live benchmark** | `sorrydb.org` (checked 2026-12-16) | Build a `SorryDB` task adapter to ingest isolated `sorry` goals and benchmark our tactic ladder + REPL loop. |
| **Compfiles (IMO 2026 & backlog)** | Olympiad formalizations | **Active** | `dwrensha.github.io/compfiles` (checked 2026-12-16) | Complete unformalized olympiad lemmas following the `Imo2010P4` bridge discipline. |

### Tier 2 — Core-Lean & Automated Counterexample Corpus

- Expand `HCSMath` kernel-checked lemma families (number theory, inequalities, combinatorics, base-$b$ arithmetic) with zero `sorry`/`admit`.
- Maintain zero bound-coupling blind spots in `hunt.py` / `counterexample.py` / `z3backend.py` for automated falsification of candidate conjectures.

---

## 3. Roadmap: v0.6.36 → v1.0.0 → v2.0.0

### Milestone 1: `v1.0.0` — Kernel-Assured Foundation (Closing the V6 Gate)
*Exit criteria (all must hold):*
1. **Audit backlog closed:** Resolve remaining open audit findings (`A11-3` REPL incremental/deadline-guarded JSON parse, `A11-4` strict timeout validation order) with regression tests.
2. **Corpus stability & provenance:** 209+ frozen/verified declarations with every theorem in `VERIFIED_RESULTS.md` linked to a green CI run; `self_audit.py` 0 failures, 0 warnings.
3. **Second-kernel & packaging:** `leanchecker` replay green in CI; release assets carry `--strict` SHA256SUMS + SLSA attestations.
4. **Gate review:** `STATUS.md` synchronized → `VERSION` bumped to `1.0.0`.

### Milestone 2: `v1.1.0 – v1.3.0` — Research Ingestion & Multi-Kernel Escalation
1. **`formal-conjectures` & `SorryDB` adapters:** Read-only ingestion of Lean 4 statements (with verbatim URL, date, and proposition hash) into `TheoremDB`.
2. **External checker evaluation:** Evaluate `nanoda` / `lean4lean` / memory-bounded `leanchecker` on Mathlib-importing modules in CI.
3. **Structured `attempts.jsonl` analytics:** Track tactic-ladder vs Z3 vs REPL solve rates per problem family.

### Milestone 3: `v1.4.0 – v1.7.0` — Autonomous Proof & Falsification Engine
1. **Unified `LoopRunner`:** Connect `TheoremDB` → `proposer` (tactic ladder + loopback LLM) → `repl_adapter` (warm isolated sessions) → `counterexample` + `z3backend` → `kernel` → `VERIFIED_RESULTS.md` / `FAILED_APPROACHES.md`.
2. **Automated Erdős / Green / Compfiles sprints:** Autonomous wave execution targeting Tier 1 sub-lemmas (starting with Erdős #406, #137, #373).
3. **Automated `author ≠ auditor` gate:** Every autonomous PR/slice requires an independent audit pass before merge.

### Milestone 4: `v1.8.0 – v2.0.0` — Distributed Multi-Agent Research & Local AI
1. **Local-AI Prover Integration (human-gated):** Implement `LOCAL_AI_TRAINING_GATES_2026-12-15.md` (recipe-hash manifest, atomic checkpoints, silent-wrong audit) for local open-weight provers (e.g. 8B-class premise rankers/proposers) only after TimFromHCS hardware/training approval.
2. **Live Research Observatory (`web/`):** Surface `attempts.jsonl`, Tier 0–2 tracker, claim-taxonomy badges, and kernel-check provenance in the Vercel web UI.
3. **`v2.0.0` Release:** Full end-to-end autonomous research loop demonstrated on ≥10 Tier 1 sub-lemmas + ≥1 `SorryDB`/Compfiles target, all kernel-checked with independent audit.

---

## 4. Immediate Execution Queue (Autonomous Start)

1. **Slice V7-1 (Self-Healing / Tool-Bug Lock):** Fix `A11-3` and `A11-4` in `src/hcsmath/repl_adapter.py` and add regression tests in `tests/test_repl_adapter.py`.
2. **Slice V7-2 (Tier 1 Math Target — Erdős #406 Foundation):** Create `lean/HCSMath/Erdos406.lean` with statement fidelity record and kernel-checked base-3 digit lemmas for powers of 2 ($n \le 10$ exact classification + general base-3 digit soundness).
3. **Slice V7-3 (Verification & Sync):** Run `lean` kernel check + `#print axioms`, `unittest`, `scripts/build_web_demo.py`, `scripts/self_audit.py`, and update `STATUS.md`, `VERIFIED_RESULTS.md`, and `README.md` so the repo remains 100% green.
