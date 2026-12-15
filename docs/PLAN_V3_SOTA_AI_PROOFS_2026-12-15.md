# PLAN V3 — SOTA problems, local-AI proposers, roles, GUI/MCP/skills v2

- Date: 2026-12-15 · Author: Lead agent (research rounds by Lead alone,
  per TimFromHCS instruction; Helper receives assignments after)
- Supersedes/extends: PLAN V1 (GUI/API/MCP/prover), PLAN V2
  (packaging/web). This plan is the current master plan.
- Hard rules unchanged (`AGENTS.md`): kernel-checked exact propositions
  only; no invented citations/novelty; no oracle; human approval for
  publish/release actions beyond the standing auto-release line.

---

## 1. Evidence base: 10 repo rounds (Lead, this date)

R1. Prize/problem registers (`research/PRIZE_TRACKER_DATA.md`,
    `OPEN_PROBLEMS_DATA.md`): Poincaré closed; P vs NP, Hodge, BSD open;
    Riemann/Navier-Stokes/Yang-Mills(partial)/Beal have 2026
    claimed/unverified artifacts, **no sponsor award**.
R2. Big-problems scan (`research/BIG_PROBLEMS_2026-12-15.md`): per-problem
    formalization entry points + fidelity risks already mapped
    (statements, barriers, finite checks) — reused by §2 below.
R3. Engine inventory (`src/hcsmath/`): translator, fidelity, bounded
    counterexample, Z3 backend, textual audit, DB hash guard,
    adversarial Gegenprofil, mutation suite, kernel/REPL adapters,
    MCP server, embedded UI — a complete proposer→gate pipeline
    exists; only the *proposer* slot was empty (now: `proposer.py`).
R4. No-oracle discipline already encoded: `adversarial.py` flag list
    ("oracle says", "model proved", trust-the-solver phrases are
    findings, not evidence), `db.py` hash guard, `kernel.py`
    evidence-only returns.
R5. Skills (`skills/hcsmath-*`): six role skills with hard gates exist;
    V3 adds AI-proposer and problem-former duties to them (§5).
R6. Plans V1/V2 + ADRs: registry/MCP decision (ADR-001), packaging/web
    tracks done locally; Pantograph deferred (no v4.36.0 build);
    REPL smoke green in CI.
R7. STATUS/VERIFIED: corpus 185 declarations, 146+ tests, CI green
    on main; Wave15 helper corpus + Lead AmGm family are the proof base.
R8. Helper state (issue #1 + branches): auditor-grade fixes merged
    (audit bypasses, mutations, derandomize); Imo2010P4 complex route
    in progress (statement/power/formulas/uniqueness merged,
    full identity + bridge open); no local Lean on helper side.
R9. Sibling HCSUDA inspected read-only (`D:\HCSUDA`): skills
    (`hcsuda-core`, `hcsuda-app-shell`, `hcsuda-trainer-teacher`),
    `models/` contains `dQwen3.5-0.8B-Base`, Inno installer tooling
    (`make_installer.ps1`) — local small-model + training-teacher
    patterns exist there; HCSMath must not couple its build to them.
R10. Web demo + packaging: Vercel-ready static demo with real
    Pyodide engine (not deployed), wheel/EXE/installer build-verified,
    CI artifacts-only publishing. GUI/MCP surfaces exist; v2 work is
    depth (tactic-mode REPL UI, proposer panel), not foundations.

## 2. Evidence base: 10 web rounds (Lead, this date)

W1. **P vs NP**: still open/unsolved per Clay + Wikipedia (2026);
    most researchers expect P≠NP (unproven). Our role: barrier &
    definition formalization notes only — never a claimed resolution.
W2. **Riemann hypothesis**: a formal Lean proof was *released*
    2026-11-20 (Alpöge) and amplified by secondary coverage; Clay's
    own list still shows unsolved (SGAI check, 2026). Status for us:
    `claimed / unverified` until CMI award + independent kernel audit
    of the artifact against our gates. This is the template for ALL
    2026 AI-claim artifacts: audit propositions, never headlines.
W3. **Navier-Stokes**: CMI published a 2026 announcement noting a
    claimed counterexample ("apparently settled", OpenAI-attributed,
    unrefereed) — claimed/unverified; our tracker already says so.
W4. **AlphaProof (DeepMind, IMO 2024)**: LLM + RL trained on ~100k
    formal statements, silver-medal IMO score (4/6), outputs Lean
    proofs verified by the kernel. Lesson: train/search *against the
    kernel*, statements formalized first.
W5. **DeepSeek-Prover-V2** (arXiv 2504.21801): 88.9% miniF2F-test,
    49/658 PutnamBench; 7B variant competitive with larger systems;
    subgoal-decomposition RL pipeline. Lesson: subgoal planning is
    the transferable trick for small local models too.
W6. **Goedel-Prover-V2** (arXiv 2508.03613): 8B/32B open models on
    HuggingFace (`Goedel-LM/Goedel-Prover-V2-8B`); 32B flagship
    88.1% pass@32, 90.4% self-correction. Lesson: an 8B-class local
    prover is the realistic local-AI target size (CPU/GPU dependent).
W7. **Formal Conjectures (DeepMind)**: evolving Lean statement corpus
    (~1029 open problems, ~2615 statements; Erdős collection largest).
    Statements only — the right mining source for target selection
    with fidelity records, never a proof oracle.
W8. **SorryDB / real-world open Lean tasks** (OpenReview): benchmarks
    from 78 real GitHub formalization projects — our corpus should
    track *open goals in real projects*, not only contest problems.
W9. **BFS-Prover / expert-iteration search** (ACL 2025): filtered
    beam/best-first search over tactic states beats naive sampling.
    Lesson for our REPL adapter: tactic-mode search with kernel
    feedback, budgeted and logged, is the local-search shape.
W10. **Local inference stacks**: Ollama / llama.cpp-server / LM Studio
    expose OpenAI-compatible loopback APIs; GGUF quantizations make
    7-8B models CPU-runnable (slow) to GPU-fast. Premise selection
    (LeanDojo-style retrieval over Mathlib) is the complementary
    cheap half that needs no LLM at all.

## 3. SOTA problem board (honest statuses, checked 2026-12-15)

| Problem | Status (primary sources) | Our tractable slice |
|---|---|---|
| P vs NP | Open (Clay) | Formalize barrier statements (relativization notes); complexity-class definitions |
| Riemann hypothesis | Claimed 2026 Lean artifact; Clay: unsolved | Independent audit checklist vs our gates; statement fidelity vs Formal Conjectures |
| Navier-Stokes | Claimed counterexample 2026; CMI unhurried, unrefereed | Clause A–D fidelity map; audit any artifact proposition-by-proposition |
| Yang-Mills + mass gap | Existence half claimed (Lean, secondary); mass gap open | Separate existence vs mass-gap statements; track halves |
| Hodge | Open | Special-case definitions/literature map |
| Birch–Swinnerton-Dyer | Open, partial results | Small-curve rank computations + definitions |
| Beal | 2026 claim claimed/unverified; AMS prize needs refereed proof/counterexample | Bounded searches (have), statement audit of claims |
| Collatz / Goldbach / Twin Prime | Open; finite verifications to large bounds (secondary) | Kernel-checked finite ranges (have, extend carefully) |
| Erdős problems (Formal Conjectures corpus) | ~240 statements formalized by eyeball count in secondary sources; most open | Mine statements, fidelity-record 3-5 tractable targets/quarter |
| IMO/olympiad (Compfiles: 292/404 formalized) | 112 IMO problems missing (Helper Runde B, clone-verified) | Imo2010P4 complex route (in flight); next: Imo2006P6 algebra |

Rule for every row: a claimed artifact enters our pipeline as
`claimed / unverified` and is audited proposition-by-proposition
(kernel re-check in CI + axiom audit) before any status upgrade.
Headlines change nothing.

## 4. Roles v3 (who does what)

| Role | Holder | Duty |
|---|---|---|
| **Teacher** | Lead | Sets targets, fidelity standards, gates; reviews everything merged; owns plans/STATUS |
| **Watcher** | Lead (2-min ping) + Helper (3-5-min loop) | Watches CI, claims, branches, literature status changes; stale-status sweeps |
| **Builder** | Both (per-slice ownership) | Implements slices on own branches; author ≠ auditor |
| **Helper/Auditor** | shwty | Independent re-checks, Gegenprofil, web rounds, corpus waves |
| **Problem Former** | Lead + Helper (new duty) | Mines Formal-Conjectures/Compfiles statements, writes fidelity records (templates/statement_record.md), proposes tractable sub-goals — never solutions by fiat |
| **Proposer (AI)** | Local model via `proposer.py` | Suggests tactics/counterexamples/subgoals. Untrusted by construction |
| **Counter-Prover (AI)** | Local model + Z3 + bounded search | Suggests falsifying assignments; evaluator/kernel decide |

The two AI roles are *software* roles in the pipeline, never agents
with merge rights. Teacher/Watcher/Builder stay human-directed agents.

## 5. Local AI architecture (everything local, nothing phoned home)

```
problems ─▶ Problem Former ─▶ fidelity record (templates/)
                                │
        ┌───────────────────────┼────────────────────────┐
        ▼                       ▼                        ▼
  tactic ladder          LLM proposer              counter-prover
  (deterministic)        (local endpoint)          (bounded/Z3/LLM)
        └───────────────────┬────────────────────────┘
                            ▼
              kernel_check + axiom_audit (CI/local Lean)
                            ▼
              TheoremDB hash guard ─▶ GUI/API/MCP evidence views
```

- **Proposer adapter (built, this slice):** `llm_propose` MCP/HTTP
  tool over `src/hcsmath/proposer.py`. Loopback-only (host checked),
  OpenAI-compatible (`/v1/chat/completions`), env-configured
  (`HCSMATH_LLM_URL`, `HCSMATH_LLM_MODEL`), fail-closed evidence.
  Default target shape: Ollama/llama.cpp serving a small GGUF
  (Qwen-class instruct or a prover-tuned 7-8B where available).
  The HCSUDA-local `dQwen3.5-0.8B-Base` is a *base* model — usable
  for experiments only after instruction/prover fine-tuning; we do
  NOT claim it proves anything today.
- **Counter-prover LLM mode:** `mode="counterexample"` returns a
  parsed assignment that MUST pass `counterexample.evaluate`
  re-check (same recompute rule as Z3 models).
- **Neural premise selection (roadmap, honest scope):** a small
  classifier/ranker over Mathlib declaration names+signatures
  trained on our own corpus successes (features -> tactic/premise
  that worked). Pure-Python logistic/perceptron first; HCSUDA
  training (Vulkan) only if a GPU workload materializes and is
  measured — CPU kernel remains authority either way. No GPU
  training is claimed or scheduled before the dataset exists.
- **Diffusion models: explicitly out of scope for proof search.**
  Image diffusion generates pictures, not tactic proofs. Its only
  legitimate local use here would be GUI asset generation, which
  we do not need (hand-made SVG logo/graphics). Saying so plainly
  beats pretending otherwise.
- **Skills v2:** add `hcsmath-proposer` skill (proposer discipline:
  loopback only, unverified labels, kernel decides) and extend
  `hcsmath-counterprover` with the LLM mode; GUI gets a proposer
  panel (statement in → proposals out, badged unverified).

## 6. Execution phases (each with exit criteria)

**Phase A — Proposer foundation (this slice).**
`proposer.py` + `llm_propose` tool + tests; fails closed without a
local server. Exit: tests green, MCP list includes tool, docs honest.

**Phase B — REPL-driven tactic search loop (next).**
Budgeted best-first tactic search over the REPL adapter: node =
goal state, expand with tactic ladder + proposer suggestions,
kernel-check leaves only. Exit: CI smoke shows a nontrivial corpus
theorem re-proved via search (logged attempts incl. failures).

**Phase C — Problem Former mining.**
3-5 Formal-Conjectures/Erdős statements fidelity-recorded and
triaged (tractable now / needs bridge / out of scope), each with a
dated literature note. Exit: `research/FORMAL_TARGETS.md` with
per-target verdicts; at least one new statement formalized.

**Phase D — GUI/UX v2.**
Proposer panel + tactic-search view in embedded UI; status badges
from evidence only; Playwright+axe when GUI scope grows. Exit:
screenshots light/dark/narrow + a11y clean.

**Phase E — Premise-selection dataset.**
Log every kernel attempt (statement hash, tactic, premise used,
outcome) into an exportable JSONL; train/evaluate the smallest
ranker offline. Exit: measured top-k premise accuracy on held-out
corpus slices, reported honestly (even if poor).

**Phase F — Local model evaluation.**
Run the proposer adapter against (i) a small local GGUF instruct
model and (ii) if licensing/hardware allow, an 8B-class prover
model via llama.cpp/Ollama; measure suggestion acceptance rate
(kernel-verified). Exit: dated eval note with numbers; adoption
only if acceptance > 0 on corpus slices.

Explicit non-goals: solving any Millennium problem by assertion,
training foundation models, GPU claims without hardware evidence,
any non-loopback model endpoint by default.

## 7. Safety / truth gates (unchanged, stricter with AI in the loop)

1. Model output = proposal. Kernel + axioms + hash guard = truth.
2. Every AI-suggested proof enters the same CI kernel check;
   failures are logged to FAILED_APPROACHES.md like human failures.
3. Counterexamples from any source are re-evaluated independently.
4. Literature/professional claims (2026 AI artifacts included) are
   `claimed / unverified` until primary-source + kernel audit.
5. Local-only endpoints; no prompts leave the machine by default.

## 8. Sources (checked 2026-12-15)

Clay Mathematics Institute (millennium-problems, Navier-Stokes
announcement); Wikipedia Millennium Prize Problems (secondary,
cross-checked); Brilliant AM-GM / Titu / Cauchy-Schwarz pages;
DeepMind AlphaProof announcement + paper coverage; arXiv:2504.21801
(DeepSeek-Prover-V2); arXiv:2508.03613 (Goedel-Prover-V2) + HF model
cards; DeepMind Formal Conjectures repo/site; SorryDB (OpenReview);
BFS-Prover (ACL 2025); Pyodide deployment docs; repo-local evidence
in §1 (R1–R10). UNVERIFIED until re-checked at slice time: exact
2026 claim artifacts' kernels, GGUF availability for prover models,
HCSUDA model quality for instruction tasks.
