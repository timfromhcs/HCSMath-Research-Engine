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
![Tests](https://img.shields.io/badge/Tests-185%20passing-success)
![Lean declarations](https://img.shields.io/badge/Lean%20declarations-209-blueviolet)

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

- **Kernel-verified Lean corpus** — 209 theorem/lemma declarations in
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

Version **0.6.16** (latest release). Corpus: **209** Lean declarations.
Tests: **185** automated Python tests (1 skipped when the optional Z3
backend is absent). Prize problems: **0 claimed solved** — partial lemmas
only, tracked in [`research/PRIZE_TRACKER_DATA.md`](research/PRIZE_TRACKER_DATA.md).

How to read these numbers:

- **209 declarations** counts every `theorem`/`lemma` line. Most are
  deliberately elementary pipeline proofs; they prove the *machinery*
  works. They are not 209 discoveries, and none solves a prize problem.
- **185 tests** check the *Python engine* (parser, checker, search, API,
  packaging) — they are not proofs. Proof correctness is established
  separately, per theorem, by the Lean kernel.
- The graphics below are **regenerated from the actual files** on every
  run (`python scripts/make_readme_graphics.py`) — the numbers in the
  pictures cannot quietly drift away from the code.

![Lean declarations by file](docs/graphics/readme-corpus.svg)

![Repository counts](docs/graphics/readme-status.svg)

## Proof corpus

All theorems below are kernel-checked in CI with clean axiom audits
(exact propositions, commands, and file hashes:
[`VERIFIED_RESULTS.md`](VERIFIED_RESULTS.md)). No novelty is claimed —
these are well-known results formalized to prove the pipeline end to end.

### Core Lean (no Mathlib dependency)

| File | Highlights |
|---|---|
| `Basic.lean` | Nat arithmetic: commutativity/associativity, `∀ a b, a + b = b + a`, divisibility reflexivity, order lemmas |
| `Wave5.lean` | Sum formulas (`2·Σ = n(n+1)`), odd-sum squares, factorial positivity, power laws, `Nat.gcd` divisibility, list length/sum under append–reverse–map |
| `Wave6.lean`–`Wave15.lean` | Elementary Nat/Int/List/Finset-style lemmas: inequalities, divisibility chains, modulo cases, monotonicity — the corpus-building waves up to 201 declarations |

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

### Research frontier (not proven — explicitly)

| Target | Status |
|---|---|
| IMO 2010 Problem 4 (`Imo2010P4.lean` + `Imo2010P4Bridge.lean`) | The formalized Euclidean statement `Imo2010P4Statement` is **proved** (`imo2010P4_statement`, kernel-checked, axioms clean) via the complex model + bridge; see VERIFIED_RESULTS.md for the exact proposition and fidelity record |
| IMO 2010 P4 complex model (`Imo2010P4Complex.lean`) | Power-of-point identity, second-intersection formula + uniqueness, transport and signed-similarity steps, `SC = SP` condition, norm identity — each kernel-verified separately. The Euclidean bridge back to the original geometry is the remaining step |
| IMO 2010 P4 bridge, slice 1 (`Imo2010P4Bridge.lean`) | Normalization transport lemmas (distance/norm scaling, unit circle, collinearity, tangent form), strict-interior barycentric coordinates (`Imo2010P4BridgeInterior`, perturbation + uniqueness) and the assembled normalization proposition — kernel-verified as exact propositions. The final implication back to the Euclidean conclusion and the IMO problem itself remain unsolved here |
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
# Python engine + full test suite (185 tests, 1 may skip without Z3)
PYTHONPATH=src python3 -m unittest discover -s tests

# Core Lean check (no Mathlib needed): exit 0 = kernel accepted
export PATH="$HOME/.elan/bin:$PATH"   # after installing elan + the pinned toolchain
lean lean/HCSMath/Basic.lean

# Full Mathlib corpus
cd lean && lake exe cache get && lake build
lake env lean HCSMath/AxiomAudit.lean
lake env leanchecker HCSMath.Basic   # independent olean replay (core modules)

# One bounded agent-loop pass, and the hunt tool (fidelity + search + log)
PYTHONPATH=src python3 -m hcsmath loop-once
python3 scripts/hunt.py --help
```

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
`axiom_audit` · `repl_probe` · `repl_search` · `llm_propose`.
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

## Development

```bash
pip install -r requirements-dev.txt
PYTHONPATH=src python3 -m unittest discover -s tests   # must stay green (Ubuntu + Windows)
python3 scripts/self_audit.py                          # recounts + badge/data sync + scans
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
the axiom audit, the `leanchecker` core replay, and the self-audit.
Packaging CI builds the wheel, REPL smoke probe, web smoke test, and the
Windows EXE/installer — artifacts only, no publishing.

## Roadmap

The path to **v1.0.0 stable** is gated, not dated — see
[`AGENT_PLAN_V6.md`](AGENT_PLAN_V6.md) §1 for the checklist: Mathlib CI
green ✓, self-audit green ✓, `leanchecker` replay ✓ (core-scoped),
artifact checksums ✓, corpus stability, an explicit Imo2010P4 bridge
decision (proved or descoped), and a web-demo deploy decision.
Until every gate is evidenced, releases stay on the 0.x line
(current: **0.6.16**). Earlier plans: [`ROADMAP.md`](ROADMAP.md),
[`docs/PLAN_V3_SOTA_AI_PROOFS_2026-12-15.md`](docs/PLAN_V3_SOTA_AI_PROOFS_2026-12-15.md).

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
   `python -m unittest discover -s tests` must pass, and
   `python scripts/self_audit.py` must report `ok: true`.
4. **Honest status words only** — `formally_verified`,
   `pending_verification`, `claimed / unverified`, `conjecture`,
   `blocked` — per the verification policy at the top.
5. **No invented proofs, citations, or novelty.** Unknown means
   `unverified`, with source + date checked written next to every claim.

## License

MIT — see [`LICENSE`](LICENSE). Final, decided 2026-12-15.

---

<div align="center"><sub>Made with love by HCSMEDIA and TimFromHCS.</sub></div>
