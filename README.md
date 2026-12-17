<div align="center">

<img src="docs/assets/hcsmath-logo.svg" width="112" alt="HCSMath logo">

# HCSMath Research Engine

**Mathematical research with a hard truth boundary: only the Lean kernel decides what is proven.**

Open problems → formal statements → Lean kernel verdicts → timestamped, hash-checked artifacts.
Everything that is not kernel-checked is labelled exactly as what it is — never upgraded.

[![CI](https://img.shields.io/github/actions/workflow/status/timfromhcs/HCSMath-Research-Engine/ci.yml?branch=main&label=CI)](https://github.com/timfromhcs/HCSMath-Research-Engine/actions/workflows/ci.yml)
[![Latest release](https://img.shields.io/github/v/release/timfromhcs/HCSMath-Research-Engine?label=release)](https://github.com/timfromhcs/HCSMath-Research-Engine/releases)
![License MIT](https://img.shields.io/badge/License-MIT-success)
![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-blue)
![Lean 4.36.0](https://img.shields.io/badge/Lean-4.36.0-8A4FFF)
![Tests](https://img.shields.io/badge/Tests-234%20passing-success)
![Lean declarations](https://img.shields.io/badge/Lean%20declarations-298-blueviolet)

</div>

> **Verification policy (non-negotiable).** A result is *formally verified*
> only for the **exact proposition** stated in Lean, only after the Lean
> kernel has accepted it, in a file with no `sorry`/`admit`, and with no
> `sorryAx` in `#print axioms`. No model, oracle, search tool, or LLM judge
> counts as a verifier — only the kernel. Everything else is
> `pending_verification`, `claimed / unverified`, or `conjecture`.
> We never invent proofs, citations, sources, or novelty.

## Table of contents

- [Start here (30-second version)](#start-here-30-second-version)
- [Why this project exists](#why-this-project-exists)
- [Features](#features)
- [Current status — honest numbers](#current-status--honest-numbers)
- [Proof corpus](#proof-corpus)
- [Requirements](#requirements)
- [Installation](#installation)
- [Quickstart](#quickstart)
- [Usage](#usage)
- [Architecture](#architecture)
- [Configuration](#configuration)
- [Big problems and AI proposers](#big-problems-and-ai-proposers)
- [Development](#development)
- [Roadmap](#roadmap)
- [Getting help](#getting-help)
- [Contributing](#contributing)
- [License](#license)

## Start here (30-second version)

This project tries to solve math problems **and prove that the answers are
right**, using Lean as the judge.

- A **theorem** is a math claim, e.g. “for every positive number `a`, `a + 1 > a`”.
- A **proof** in Lean is a step-by-step recipe the computer can check.
  If Lean’s **kernel** accepts every step, the claim is certainly true.
- The hard rule above means: a claim counts as *proven* only after the
  kernel accepts it **and** an axiom audit shows no hidden shortcuts.
  An AI guessing an answer never counts.
- Everything here — GUI, API, MCP tools, counterexample search, templates —
  exists to *find* good claims and *check* them. Only the kernel decides.

New to Lean? Read [`lean/HCSMath/AmGm.lean`](lean/HCSMath/AmGm.lean) first:
small, fully documented proofs where every proof idea is written in plain
English above the code. The guided tour is
[`docs/proofs/AMGM_EXPLAINED.md`](docs/proofs/AMGM_EXPLAINED.md).

## Why this project exists

AI systems now produce plausible mathematical arguments faster than humans
can check them. Plausible is not proven. HCSMath exists to make the
distinction mechanical:

| Problem | How this repository answers it |
|---|---|
| Statements get mistranslated when formalized | Verbatim source record + SHA-256 fidelity hash before any proof attempt |
| “Proofs” hide gaps | Kernel check + `#print axioms` audit; `sorry`/`admit` fail CI |
| Counterexamples are missed | Bounded search, mutation suite, and an optional Z3 backend |
| Counts drift out of sync with code | Badges, graphics, and `web/data.json` are regenerated from the tree by script and enforced by self-audit |
| Release artifacts are unverifiable | SHA-256 manifests generated in packaging CI, verifiable offline |

## Features

- **Kernel-verified Lean corpus** — 298 theorem/lemma declarations in
  pinned Lean v4.36.0 / Mathlib v4.36.0, each recorded proposition-by-proposition
  in [`VERIFIED_RESULTS.md`](VERIFIED_RESULTS.md).
- **Second kernel replay in CI** — core modules are additionally replayed
  through `leanchecker` (the toolchain’s independent olean replay).
- **Statement fidelity pipeline** — NL / LaTeX / Lean subset parser with a
  proposition-hash guard: a proof of a mistranslated statement verifies
  nothing about the original problem, so translation is checked first.
- **Counterexample search** — bounded exhaustive search plus a mutation
  suite and optional Z3; a bounded “none found” is reported honestly as
  `none_within_bound`, never as a proof.
- **One tool registry, five surfaces** — GUI, HTTP API, MCP server, CLI,
  and a static web demo all expose the same tools with the same evidence
  discipline.
- **Local LLM proposer (optional, loopback only)** — an OpenAI-compatible
  local model may *suggest* tactics or counterexamples. Every suggestion is
  labelled `proposal_unverified` and must still pass the kernel or the
  independent evaluator. No model is bundled; nothing leaves the machine
  by default.
- **Self-improving proof scaffolds** — new proof files start from a
  template whose tactic hints are recomputed from the verified corpus on
  every run (`scripts/proof_scaffold.py`).
- **Provenance** — packaging CI emits `SHA256SUMS.txt` for the wheel, EXE,
  and installer, verifiable with `scripts/checksums.py --verify`.
- **Mechanical self-audit** — `scripts/self_audit.py` recounts theorems and
  tests, checks badge/data sync, scans for forbidden proof placeholders,
  and verifies web-copy parity. It runs in CI.

## Current status — honest numbers

Version **0.6.47** (latest release). Corpus: **298** Lean declarations.
Tests: **234** automated Python tests (1 skipped when the optional Z3
backend is absent). Prize problems: **0 claimed solved** — partial lemmas
only, tracked in [`research/PRIZE_TRACKER_DATA.md`](research/PRIZE_TRACKER_DATA.md).

How to read these numbers:

- **298 declarations** counts every `theorem`/`lemma` line. Most are
  deliberately elementary pipeline proofs; they prove the *machinery*
  works. They are not 298 discoveries, and none solves a prize problem.
- **234 tests** check the *Python engine* (parser, checker, search, API,
  packaging) — they are not proofs. Proof correctness is established
  separately, per theorem, by the Lean kernel.
- The graphics below are **regenerated from the actual files** on every
  run (`python scripts/make_readme_graphics.py`) — the numbers in the
  pictures cannot quietly drift away from the code.

![Lean declarations by file](docs/graphics/readme-corpus.svg)

![Repository counts](docs/graphics/readme-status.svg)

## Operating model / HARD gates / autonomy

This is the short form of [AGENT_PLAN_V8.md](AGENT_PLAN_V8.md); that plan is authoritative.

**HARD gates (all required for a "verified / merged / released" claim):**
- **G1 Kernel-exact** — no `sorry`/`admit`, no `sorryAx`, exact proposition only.
- **G2 Fidelity** — verbatim source + URL + date checked + translation notes before formalization.
- **G3 Independent audit** — author ≠ auditor; rebuild, recount, re-run, spot-check.
- **G4 CI** — green on the exact commit (or documented local equivalent; mandatory for release).
- **G5 Self-audit** — 0 failures/0 warnings; counts, freeze hash, badges/web data in sync.
- **G6 No fake green** — no weakened tests, silenced audits, or invented citations.
- **G7 Human gate** — no push/tag/release/publish, external-repo edits, credentials, or paid compute/costs without explicit human approval.
- **G8 Taxonomy** — exact claim labels; no "essentially equivalent" claims.
- **G9 Corpus stability** — removals/renames fail CI; additions allowed; freeze hash pinned; hygiene corrections documented and re-hashed.
- **G10 Artifacts** — SHA256SUMS `--strict` + SLSA; clean-worktree reproducibility.
- **G11 Second kernel** — `leanchecker`/pinned checker for core modules; Mathlib replay segfault scoped/explained, not hidden.
- **G12 Docs sync** — STATUS/README/VERIFIED_RESULTS/web/data/graphics match reality.

**Roles:** Lead (coder + Lean verifier + problem solver; integration/commits/branches/audits/plan) · SHWTY (theorem creator + web searcher + bug hunter + replicator) · Problem Former (fidelity records) · Auditor (never the author of the same slice).

**Fully allowed:** local edits/builds/tests/audits, branch commits, draft artifacts, web research, issue comments. **Human-gated:** push/tag/release/publish, external repos, credentials, paid compute/costs. One main writer per round; claim in issue #1; lease/heartbeat; no overwrite; one bundled commit per slice.

**Claim taxonomy:** `claimed_unbuilt` / `built_kernel_checked` / `refereed` / `prize_eligible` (or `formally_verified` / `pending_verification` / `claimed / unverified` / `conjecture` / `blocked` / `unverified`). No prize solution is claimed anywhere in this repo.

## What is verified vs claimed

| Claim | Evidence | Status |
|---|---|---|
| 285 Lean declarations | full local build + `scripts/axiom_sweep.py` green; current V7-13..17 work on local branch `agent/lead-v8-integration` (not merged/CI-verified); earlier v0.6.37/38 release lines historical/merged | `formally_verified` for each exact proposition |
| 215 Python tests | unittest OK (1 skipped, optional Z3 absent) | engine behavior, not proofs |
| Prize solutions | 0 | none claimed |
| 2026 RH / Navier–Stokes / Beal claims | MIT/Sutherland 925 modules/176,218 lines; Lean FRO + Mathlib Initiative certification; CMI 2026-12-04; no expert review/award | `claimed / unverified`; not prize-eligible |
| Erdős #406/#137/#373/#1004 | pages OPEN; partial lemmas only in `lean/HCSMath` | OPEN; our files are finite/structural sub-results |

## Proof corpus

All theorems below are kernel-checked: full local `lake build` plus
`scripts/axiom_sweep.py` (full corpus, allowed axioms only, no `sorryAx`).
The current V7-13..17 work (285 declarations) is on local branch
`agent/lead-v8-integration` and is **not** merged/CI-verified; earlier
V7-2..9 integration was merged/CI-verified on the v0.6.37+ release
lines (historical). Exact
propositions, commands, and file hashes:
[`VERIFIED_RESULTS.md`](VERIFIED_RESULTS.md). No novelty is claimed —
these are well-known results formalized to prove the pipeline end to end.

### Core Lean (no Mathlib dependency)

| File | Highlights |
|---|---|
| `Basic.lean` | Nat arithmetic: commutativity/associativity, `∀ a b, a + b = b + a`, divisibility reflexivity, order lemmas |
| `Wave5.lean` | Sum formulas (`2·Σ = n(n+1)`), odd-sum squares, factorial positivity, power laws, `Nat.gcd` divisibility, list length/sum under append–reverse–map |
| `Wave6.lean`–`Wave15.lean` | Elementary Nat/Int/List/Finset-style lemmas: inequalities, divisibility chains, modulo cases, monotonicity — the corpus-building waves through Wave15 |
| `Erdos406.lean` / `Erdos137.lean` / `Erdos373.lean` / `Erdos1004.lean` / `Sidon.lean` / `GreenAdditive.lean` / `BealBounds.lean` | V7-2..9 finite/structural sub-lemmas for open Erdős problems and additive-combinatorics/Beal contexts; each file states its exact scope and leaves the full conjectures open |

### Mathlib examples

| File | Highlights |
|---|---|
| `MathlibExamples.lean` | `Nat.Prime 2`, `Nat.Prime 3`, `Nat.Prime 5`, `Even a → Even b → Even (a + b)` — axiom readout independently retrieved from CI |

### Inequality family (`AmGm.lean`, plain-English explained)

| Proof | What it says |
|---|---|
| AM–GM squared | `4ab ≤ (a+b)²` for all reals — the difference is a square |
| AM–GM itself | `√(ab) ≤ (a+b)/2` for nonnegative `a, b` |
| AM–GM equality case | `√(ab) = (a+b)/2` exactly when `a = b` |
| Ratio form | `a/b + b/a ≥ 2` for positive `a, b` |
| Product form | `4ab ≤ (1+a²)(1+b²)` for all reals |
| Reciprocal form | `4/(a+b) ≤ 1/a + 1/b` for positives |
| Three-factor product | `8abc ≤ (a+b)(b+c)(c+a)` for positives |
| Square expansion | `(a+b)² ≤ (1+a²)(1+b²)` for all reals |
| HM ≤ GM ≤ AM | `2ab/(a+b) ≤ √(ab) ≤ (a+b)/2` for positives |
| Titu’s lemma (2 terms) | `(a+b)²/(x+y) ≤ a²/x + b²/y` for positive `x, y` |
| Titu’s lemma (3 terms) | the same with three fractions |
| Nesbitt’s inequality | `a/(b+c) + b/(c+a) + c/(a+b) ≥ 3/2` for positives |
| Sum sandwich | `3(ab+bc+ca) ≤ (a+b+c)² ≤ 3(a²+b²+c²)` for all reals |
| Sum equality case | `(a+b+c)² = 3(ab+bc+ca)` exactly when `a = b = c` |
| Cauchy–Schwarz (2 terms) | `(ac+bd)² ≤ (a²+b²)(c²+d²)` for all reals |
| Cauchy–Schwarz (3 terms) | the three-term version |
| Brahmagupta identity | `(a²+b²)(c²+d²) = (ac−bd)² + (ad+bc)²` |
| AM–GM for cubes | `3abc ≤ a³+b³+c³` for nonnegative `a, b, c` |
| Quadratic ≥ arithmetic | `(a+b)/2 ≤ √((a²+b²)/2)` for all reals |
| Triangle inequality (2D) | `√((a+c)²+(b+d)²) ≤ √(a²+b²) + √(c²+d²)` |

### Research frontier (exact scope stated per row)

| Target | Status |
|---|---|
| IMO 2010 Problem 4 (`Imo2010P4.lean` + `Imo2010P4Bridge.lean`) | The formalized Euclidean statement `Imo2010P4Statement` is **proved** (`imo2010P4_statement`, kernel-checked, axioms clean) via the complex model + bridge; see VERIFIED_RESULTS.md for the exact proposition and fidelity record |
| IMO 2010 P4 complex model (`Imo2010P4Complex.lean`) | Power-of-point identity, second-intersection formula + uniqueness, transport and signed-similarity steps, `SC = SP` condition, norm identity — each kernel-verified separately; completed by the bridge below |
| IMO 2010 P4 bridge, slice 1 (`Imo2010P4Bridge.lean`) | Normalization transport lemmas (distance/norm scaling, unit circle, collinearity, tangent form), strict-interior barycentric coordinates (`Imo2010P4BridgeInterior`, perturbation + uniqueness) and the assembled normalization proposition — kernel-verified as exact propositions; the final implication to the Euclidean conclusion is proved in the same file (`imo2010P4_statement`) |
| Erdős #406 (`Erdos406.lean`) | **OPEN**; base-3 digit predicate, shift lemmas, exact classification for n ≤ 16 (0, 2, 8 only) + structural lemmas. The full finitely-many-powers conjecture and the external 5.9×10²¹ computational bound are not formalized here. |
| Erdős #137 / #373 / #1004 (`Erdos137/373/1004.lean`) | **OPEN**; powerful-product/factorial/totient-run finite or structural lemmas only (k=3 ≤ 30, k=4 ≤ 12; trivial family + known examples + no 2-factor ≤ 5; phi bounds/run witnesses K ≤ 5). Full conjectures and the Hickerson/ABC claims are not proved here. |
| Sidon / GreenAdditive (`Sidon.lean` / `GreenAdditive.lean`) | Standalone Sidon/Schur/square-difference predicates and finite witnesses; context only, no open-problem claim. |
| Beal (`BealBounds.lean`) | Bounded structural/non-coprime lemmas (`A,B,C ≤ 10`, exponents 3–5); Beal itself is `claimed / unverified`, not solved. |
| 2026 prize claims (RH / Navier–Stokes / Beal) | Machine-checked/partially checked per MIT/Sutherland (925 modules/176,218 lines), Lean FRO + Mathlib Initiative, CMI 2026-12-04; no expert review/award. `claimed / unverified`; not prize-eligible. |
| Erdős #595, Beal, P vs NP, Riemann, Navier–Stokes, Yang–Mills, Hodge, BSD | Tracked as `claimed / unverified` or open; statement-fidelity and audit work only — see [Big problems](#big-problems-and-ai-proposers) |

## Requirements

| Requirement | Version | Notes |
|---|---|---|
| Python | ≥ 3.11 (CI: 3.12) | Engine, CLI, GUI server, tests |
| Lean | 4.36.0 (pinned via elan) | `lean/lean-toolchain`; `lake exe cache get` fetches Mathlib oleans |
| Mathlib | v4.36.0 | Pinned in `lean/lakefile.toml`; cache, not a from-source build |
| Optional: Z3 | any recent | Enables `counterexample_search_z3`; otherwise that one test skips |
| Optional: local LLM | OpenAI-compatible, loopback | Proposer only; see [Configuration](#configuration) |
| Optional: Node | ≥ 18 | Only for the web-demo smoke test / bundle build |

Operating systems: Ubuntu and Windows are exercised in CI
(Python job on Windows + Ubuntu; EXE/installer build on Windows).

## Installation

**From PyPI:** no PyPI release yet — install from a
[GitHub release](https://github.com/timfromhcs/HCSMath-Research-Engine/releases)
artifact or from source (below). Release artifacts carry `SHA256SUMS.txt`;
verify with:

```bash
python scripts/checksums.py --verify SHA256SUMS.txt   # or: sha256sum -c SHA256SUMS.txt
```

**From source:**

```bash
git clone https://github.com/timfromhcs/HCSMath-Research-Engine.git
cd HCSMath-Research-Engine
pip install -r requirements-dev.txt
```

**Windows desktop app / installer:** build locally with
`scripts/build_packaging.ps1` (produces `HCSMath.exe` and
`HCSMath-Setup.exe`), or take the artifacts from the latest release.

## Quickstart

```bash
# Python engine + full test suite (234 tests, 1 may skip without Z3)
PYTHONPATH=src python3 -m unittest discover -s tests

# Full axiom sweep (298 declarations; fails on sorryAx/duplicates/non-allowlisted axioms)
python scripts/axiom_sweep.py

# Self-audit: counts, freeze hash, badges/web data, workflows, secrets
python scripts/self_audit.py

# Core Lean check (no Mathlib needed): exit 0 = kernel accepted
export PATH="$HOME/.elan/bin:$PATH"   # after installing elan + the pinned toolchain
lean lean/HCSMath/Basic.lean

# Full Mathlib corpus (from lean/)
cd lean && lake exe cache get && lake build
lake env lean HCSMath/AxiomAudit.lean
for m in Basic Wave5 Wave6 Wave7 Wave8 Wave9 Wave10 Wave11 Wave12 Wave13 Wave14 Wave15 Erdos406 Erdos137 Erdos373 Erdos1004 Sidon GreenAdditive BealBounds; do
  lake env leanchecker "HCSMath.$m"
done

# Clean-worktree reproducibility (after a commit/push or locally)
git worktree add ../hcsmath-clean HEAD
cd ../hcsmath-clean/lean && lake exe cache get && lake build

# One bounded agent-loop pass, and the hunt tool (fidelity + search + log)
PYTHONPATH=src python3 -m hcsmath loop-once
python3 scripts/hunt.py --help
```

PowerShell equivalent for the environment variable: `$env:PYTHONPATH="src"` (instead of `PYTHONPATH=src`).

## Usage

```bash
PYTHONPATH=src python3 -m hcsmath serve 8765   # GUI + HTTP API on loopback
PYTHONPATH=src python3 -m hcsmath mcp          # MCP server (stdio, spec 2025-11-25)
hcsmath audit lean/HCSMath/Basic.lean          # textual trust-boundary audit
hcsmath loop-once                              # one bounded agent-loop pass
```

**MCP client config:** command `python`, args `["-m", "hcsmath.mcp_server"]`,
env `PYTHONPATH=<repo>/src`.

One tool registry sits behind every surface: `list_theorems` ·
`verify_statement` · `audit_lean` · `search_problems` ·
`counterexample_search` · `counterexample_search_z3` · `kernel_check` ·
`axiom_audit` · `repl_probe` · `repl_search` · `llm_propose` ·
`ingest_conjecture`.
The kernel/REPL/LLM tools return *evidence* — they never mark anything
verified by themselves.

**Web demo:** serve `web/` statically. It runs the real Python engine in
the browser via Pyodide — but the browser has **no Lean kernel**, so the
demo can explore and search, never verify. (Honest limit:
web demo deployed on Vercel (see Getting help).)

## Architecture

| Stage | Tooling | Output |
|---|---|---|
| **Discover** | sourced problem/prize registers in `research/` | dated targets, `unverified` by default |
| **Formalize** | NL/LaTeX/Lean subset parser + fidelity hash check | AST with proposition hash |
| **Prove** | tactic ladder (`decide`/`omega`/`grind`/`aesop`/`simp`/`exact`) in isolated files | candidate or honest failure evidence |
| **Refute** | bounded search + mutation suite + Z3 backend | counterexample or `none_within_bound` |
| **Verify** | Lean kernel + `#print axioms` + DB hash guard + `leanchecker` replay | `formally_verified` only with all gates |
| **Publish** | SHA-256 manifests, timestamped artifacts | drafts; external publishing needs human approval |

```mermaid
flowchart LR
    subgraph PROPOSE["Proposers (untrusted)"]
        A["Agents / tactics / search / local LLM"]
    end
    subgraph GATES["Gates (deterministic)"]
        B["Fidelity hash"]
        C["Bounded counter-search"]
        D["Text audit + mutation suite"]
    end
    subgraph AUTHORITY["Authority"]
        E[["Lean kernel + axioms"]]
    end
    F[("TheoremDB hash guard")]
    G["GUI · API · MCP · CLI"]
    A --> B --> D --> E
    A --> C --> E
    E --> F --> G
```

Repository layout:

```
lean/          Lean 4 library — Basic, Waves 5–15, MathlibExamples, AmGm, Imo2010P4*
src/hcsmath/   engine — translator · fidelity · counterexample · audit · db
               agents · api · mcp_server · kernel · repl_adapter · search ·
               proposer · mutations · ui · adversarial · z3backend
tests/         unit + Hypothesis properties + mutations + MCP/UI/packaging contracts
scripts/       loop_once · hunt · self_audit · checksums · manifest · auto_release ·
               graphics · packaging · web-demo bundle · proof scaffold
packaging/     Windows EXE launcher · icon · Inno Setup script
web/           static demo with real engine (Pyodide); data.json generated
skills/        six role skills with hard gates (fidelity, prover, counterprover,
               auditor, literature, publisher)
templates/     proof template + statement-record template (self-improving scaffolds)
research/      sourced open-problem & prize data, discovery audits, spikes
docs/          plans · ADRs · graphics · proof explanations (EN/DE)
publication/   timestamped artifacts with SHA-256 manifests
```

## Configuration

| Variable | Default | Meaning |
|---|---|---|
| `HCSMATH_LLM_URL` | `http://127.0.0.1:11434` | Loopback OpenAI-compatible endpoint for the optional proposer (Ollama / llama.cpp / LM Studio) |
| `HCSMATH_LLM_MODEL` | *(unset — proposer disabled)* | Model name sent to the local endpoint |
| `PYTHONPATH` | `src` (from source) | Makes the engine importable without installing |

Honest limits: no model is bundled, no traffic leaves the machine by
default, there is no diffusion-model component (image models do not prove
theorems), and there is no GPU training and no Vulkan/CUDA backend — the CPU
kernel is the authority; a GPU could only ever *propose*.

## Big problems and AI proposers

The famous open problems — P vs NP, the Riemann hypothesis, Navier–Stokes,
Yang–Mills, Hodge, Birch–Swinnerton-Dyer, Beal — are **open**. 2026
AI-assisted proof claims exist for several of them and are treated here as
`claimed / unverified` until the Clay/AMS process or an independent kernel
audit settles them. Our job on those fronts is statement fidelity,
barrier/definition notes, bounded checks, and auditing artifacts
proposition-by-proposition — never headlines. Tracked, sourced, and dated
in [`research/PRIZE_TRACKER_DATA.md`](research/PRIZE_TRACKER_DATA.md) and
[`research/BIG_PROBLEMS_2026-12-15.md`](research/BIG_PROBLEMS_2026-12-15.md);
claim taxonomy: `claimed_unbuilt` / `built_kernel_checked` / `refereed` /
`prize_eligible`.

2026-12-16 recheck: RH (Alpöge/Claude) is machine-checked/certified by
the Lean FRO + Mathlib Initiative, with written accounts/preprints and a
G.R.H. Polymath; CMI's 2026-12-04 statement calls it historically
significant and says evaluation is unhurried — no acceptance/award.
Navier–Stokes (Alpöge/Buckmaster, 2026-11-20) is partly checked; the key
certificate is not released and the interval step is not formalized —
no award. Beal (OpenAI, 2026-12-14) was rebuilt by MIT/Sutherland
(2026-12-15) at 925 modules/176,218 lines with `leanchecker`/comparator
passes, but there is no expert review or AMS award. All remain
`claimed / unverified`; no sponsor award. See
[`research/WEB_RECHECK_2026-12-16.md`](research/WEB_RECHECK_2026-12-16.md).

## Development

```bash
pip install -r requirements-dev.txt
PYTHONPATH=src python3 -m unittest discover -s tests   # must stay green (Ubuntu + Windows)
python3 scripts/self_audit.py                          # recounts + badge/data sync + scans
python3 scripts/axiom_sweep.py                         # full-corpus #print axioms; fail closed
python3 scripts/make_readme_graphics.py                # regenerate graphics + web/data.json
python3 scripts/build_web_demo.py                      # refresh the browser bundle
```

New proofs start from a template, not a blank page:
`templates/ProofTemplate.lean` (complete documented skeleton) and
`templates/statement_record.md` (verbatim source, URL, date checked,
translation choices). `scripts/proof_scaffold.py` fills the template and
recomputes tactic hints from the verified corpus on every run:

```bash
python3 scripts/proof_scaffold.py --name MyTopic --theorem my_theorem \
  --title "My Theorem" --type "∀ x : Nat, x = x" --args "{x : Nat}" \
  --source-url https://example.org --proof-body "rfl"
```

CI (`.github/workflows/ci.yml`) runs, on every push/PR: Python tests
(Windows + Ubuntu), the sorry/admit audit, the pinned Lean/Mathlib build,
the core axiom audit, the full `#print axioms` sweep, the `leanchecker`
replay for core modules (now including the seven V7-2..9 files), and the
self-audit (green on main release commits). Packaging CI
builds the wheel, REPL smoke probe, web smoke test, and the Windows
EXE/installer — artifacts only, no publishing.

## Roadmap (v1.0.0 → v2.0.0)

The active masterplan is [AGENT_PLAN_V8.md](AGENT_PLAN_V8.md), with HARD gates G0–G12, milestones M0–M4, and a measurable v2.0.0 "stable" definition (no date claims).
- **v1.0.0 gate:** all V6 §1 boxes evidenced (Mathlib CI green, self-audit 0 warnings, core `leanchecker` replay including the seven new files, artifact checksums/SLSA, corpus freeze window, coverage). Current state: earlier v0.6.x release lines on main are CI-green (historical); current V7-13..17 is local-only, not merged/CI-verified; self-audit 0 failures/0 warnings; remaining v1.0.0 blockers are freeze-duration/coverage evidence, tracked in STATUS.md.
- **v1.1–v1.3:** formal-conjectures/SorryDB/Compfiles read-only adapters, external checker evaluation, attempts analytics.
- **v1.4–v1.7:** unified `LoopRunner`/autonomous Erdős–Green–Compfiles sprints, author ≠ auditor gate, no fake `formally_verified`.
- **v1.8–v2.0:** human-gated local-AI training/observatory, distributed agents; v2.0.0 requires ≥10 Tier-1 sub-lemmas + ≥1 benchmark target kernel-checked, independent audit, full CI/assets, zero P0 blockers.

Earlier plans: [`AGENT_PLAN_V6.md`](AGENT_PLAN_V6.md) / [`AGENT_PLAN_V7.md`](AGENT_PLAN_V7.md) (history), [`ROADMAP.md`](ROADMAP.md), [`docs/PLAN_V3_SOTA_AI_PROOFS_2026-12-15.md`](docs/PLAN_V3_SOTA_AI_PROOFS_2026-12-15.md).

## Known limitations

- **CI:** green on `main` release commits through v0.6.46 (e.g. 49947664442 … 49969734387; v0.6.45 49967519685/49968164581; incl. the honest encoding-fix round 49954215724); every release requires green CI on the exact commit (PLAN V8 gate G4).
- **Clean-worktree rebuild:** at HEAD `e1bb45f`, after `lake exe cache get` (9117 files), a full clean build succeeded (18300 jobs, 294 s), including `MathlibExamples`, `Imo2010P4`, and `Imo2010P4Complex`; sweep 285/285, self_audit 285/214/260 (clean tree; working tree 268/269 includes ignored build artifacts) and the full suite 214 OK (157 s) at that commit; **leanchecker 19/19 EXIT=0 in the clean tree (lc4)**. Earlier clean at `cd14980`: 18300 jobs, 149 s (historical receipt). The first attempt at `d3a668a` hit a missing `NormLeOne.olean.private` (cache gap); re-fetching 9117 files resolved it. Rerun after dependency/cache changes.
- **Second kernel:** `leanchecker` on Mathlib-importing modules previously segfaulted (exit 139); core replay is the evidence. Mathlib replay stays scoped/explained.
- **REPL/Pantograph:** no upstream Pantograph build for v4.36.0; REPL adapter fallback stands.
- **Packaging smoke:** local EXE smoke can hang intermittently; clean tag worktree builds are reliable. Do not claim a hung smoke as exit 0.
- **External services:** SorryDB direct fetch failed (transport) on 2026-12-16 → unverified; GitHub Discussions disabled; Vercel production demo deployed from `web/` (2026-12-17; browser has no kernel and never marks anything verified).
- **Scope honesty:** the 298 declarations are mostly machinery + finite/structural sub-lemmas, not 298 discoveries; no prize solution; no local-AI training without the gates.

## Getting help

- **Bugs / questions:** open an issue on
  [GitHub](https://github.com/timfromhcs/HCSMath-Research-Engine/issues) —
  include the exact command, output, and (for proof claims) the axiom audit.
- **“Is X proven?”** Check [`VERIFIED_RESULTS.md`](VERIFIED_RESULTS.md):
  if the exact proposition is not in the verified table with a CI record,
  the honest answer is *not yet*.
- **Status & blockers:** [`STATUS.md`](STATUS.md) ·
  **Open problems:** [`OPEN_PROBLEMS.md`](OPEN_PROBLEMS.md) ·
  **Failed approaches (kept on purpose):** [`FAILED_APPROACHES.md`](FAILED_APPROACHES.md)

## Contributing

Issues and pull requests are welcome. The house rules that keep this
repository trustworthy:

1. **Kernel first.** A PR claiming a proof must show the exact Lean file,
   the kernel command that accepted it, and a clean `#print axioms`
   output. Placeholders of any kind are rejected by CI.
2. **Fidelity first.** New formalizations start from the template and a
   verbatim source record (`templates/statement_record.md`).
3. **Tests stay green** on Ubuntu and Windows:
   `python -m unittest discover -s tests` must pass,
   `python scripts/axiom_sweep.py` must report the full corpus total
   with allowed axioms only, and
   `python scripts/self_audit.py` must report `ok: true`.
4. **Honest status words only** — `formally_verified`,
   `pending_verification`, `claimed / unverified`, `conjecture`,
   `blocked` — per the verification policy at the top.
5. **No invented proofs, citations, or novelty.** Unknown means
   `unverified`, with source + date checked written next to every claim.
6. **Human gate:** no push/tag/release/publish, external-repo edits,
   credentials, or paid compute/costs without explicit approval. Local
   branches and draft artifacts are fine.

## License

MIT — see [`LICENSE`](LICENSE). Final, decided 2026-12-15.

---

<div align="center"><sub>Made with love by HCSMEDIA and TimFromHCS.</sub></div>
