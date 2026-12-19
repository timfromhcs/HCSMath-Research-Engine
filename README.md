<div align="center">

<img src="docs/assets/hcsmath-logo.svg" width="112" alt="HCSMath logo">

# HCSMath Research Engine

**Mathematical research with a hard truth boundary: only the Lean kernel decides what is proven.**

Open problems → formal statements → Lean kernel verdicts → timestamped, hash-checked artifacts.
Everything that is not kernel-checked is labelled exactly as what it is — never upgraded.

[![CI](https://github.com/timfromhcs/HCSMath-Research-Engine/actions/workflows/ci.yml/badge.svg)](https://github.com/timfromhcs/HCSMath-Research-Engine/actions/workflows/ci.yml)
[![Latest release](https://img.shields.io/github/v/release/timfromhcs/HCSMath-Research-Engine?label=release)](https://github.com/timfromhcs/HCSMath-Research-Engine/releases)
![License MIT](https://img.shields.io/badge/License-MIT-success)
![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-blue)
![Lean 4.36.0](https://img.shields.io/badge/Lean-4.36.0-8A4FFF)
![Tests](https://img.shields.io/badge/Tests-504%20passing-success)
![Lean declarations](https://img.shields.io/badge/Lean%20declarations-396-blueviolet)

</div>

> **Verification policy (non-negotiable).** A result is *formally verified*
> only for the **exact proposition** stated in Lean, only after the Lean
> kernel has accepted it, in a file with no `sorry`/`admit`, and with no
> `sorryAx` in `#print axioms`. No model, oracle, search tool, or LLM judge
> counts as a verifier — only the kernel. Everything else is
> `pending_verification`, `claimed / unverified`, or `conjecture`.
> We never invent proofs, citations, sources, or novelty.

## Start here (30 seconds)

This project tries to solve math problems **and prove that the answers are
right**, using Lean as the judge.

- A **theorem** is a math claim, e.g. “for every positive number `a`, `a + 1 > a`”.
- A **proof** in Lean is a step-by-step recipe the computer can check.
  If Lean’s **kernel** accepts every step, the claim is certainly true.
- A claim counts as *proven* only after the kernel accepts it **and** an
  axiom audit shows no hidden shortcuts. An AI guessing never counts.
- Everything here — GUI, API, MCP tools, counterexample search, templates —
  exists to *find* good claims and *check* them. Only the kernel decides.

New to Lean? Read [`lean/HCSMath/AmGm.lean`](lean/HCSMath/AmGm.lean) first:
small, fully documented proofs in plain English.
Tour: [`docs/proofs/AMGM_EXPLAINED.md`](docs/proofs/AMGM_EXPLAINED.md).

## Table of contents

- [Start here (30 seconds)](#start-here-30-seconds)
- [Download (Windows EXE / installer)](#download-windows-exe--installer)
- [Install from source](#install-from-source)
- [Quickstart](#quickstart)
- [Why this project exists](#why-this-project-exists)
- [Features](#features)
- [Current status — honest numbers](#current-status--honest-numbers)
- [Proof corpus](#proof-corpus)
- [Architecture](#architecture)
- [Usage: GUI, API, MCP, CLI](#usage-gui-api-mcp-cli)
- [Configuration](#configuration)
- [Verify a claim yourself](#verify-a-claim-yourself)
- [Development](#development)
- [Roadmap to v6.0.0](#roadmap-to-v600)
- [Agents and autonomy](#agents-and-autonomy)
- [Known limitations](#known-limitations)
- [Getting help / security](#getting-help--security)
- [Contributing](#contributing)
- [License](#license)

## Download (Windows EXE / installer)

From the [latest release](https://github.com/timfromhcs/HCSMath-Research-Engine/releases/latest):

| Asset | What it is |
|---|---|
| `HCSMath-Setup.exe` | Windows installer (Inno Setup, x64) |
| `HCSMath.exe` | Portable app (no install needed) |
| `hcsmath-<version>-py3-none-any.whl` / `hcsmath-<version>.tar.gz` | Python wheel / source distribution |
| `SHA256SUMS.txt` / `SHA256SUMS-windows.txt` | SHA-256 manifests for the Python / Windows assets |
| `hcsmath-<version>.sbom.cdx.json` | CycloneDX SBOM: per-file SHA-256 inventory of the wheel (attested like the other assets) |

Verify a download before running it:

```powershell
# 1) Build provenance (GitHub attestation, SLSA): who built it, from which commit
gh attestation verify HCSMath-Setup.exe -R timfromhcs/HCSMath-Research-Engine

# 2) Integrity against the published manifest
python scripts/checksums.py --verify SHA256SUMS-windows.txt
# or: sha256sum -c SHA256SUMS-windows.txt
```

There is no PyPI release yet; install from a GitHub release or from source.

## Install from source

```bash
git clone https://github.com/timfromhcs/HCSMath-Research-Engine.git
cd HCSMath-Research-Engine
pip install -r requirements-dev.txt
```

Requirements: Python ≥ 3.11 (CI uses 3.12) · Lean 4.36.0 (pinned via elan,
see `lean/lean-toolchain`) · Mathlib v4.36.0 (cache via `lake exe cache get`).
Optional: Z3 (one test skips without it), a loopback OpenAI-compatible local
LLM (proposer only), Node ≥ 18 (web-demo smoke test only).
Windows EXE/installer can also be built locally: `scripts/build_packaging.ps1`
(needs PyInstaller + Inno Setup 6; the installer version comes from `VERSION`).

## Quickstart

```bash
# Python engine + full test suite (504 tests, 1 may skip without optional Z3)
PYTHONPATH=src python3 -m unittest discover -s tests

# Self-audit: counts, freeze hash, badges/web data, workflows, secrets
python3 scripts/self_audit.py

# Full axiom sweep (396 declarations; fails on sorryAx / duplicates / stray axioms)
python3 scripts/axiom_sweep.py

# GUI + HTTP API on loopback, and the MCP server (stdio)
PYTHONPATH=src python3 -m hcsmath serve 8765
PYTHONPATH=src python3 -m hcsmath mcp

# Core Lean check without Mathlib (exit 0 = kernel accepted)
lean lean/HCSMath/Basic.lean

# Full Mathlib corpus (from lean/)
cd lean && lake exe cache get && lake build
```

PowerShell: `$env:PYTHONPATH="src"` instead of `PYTHONPATH=src`.

## Why this project exists

AI systems now produce plausible mathematical arguments faster than humans
can check them. Plausible is not proven. HCSMath makes the distinction
mechanical:

| Problem | How this repository answers it |
|---|---|
| Statements get mistranslated when formalized | Verbatim source record + SHA-256 fidelity hash before any proof attempt |
| “Proofs” hide gaps | Kernel check + `#print axioms` audit; `sorry`/`admit` fail CI |
| Counterexamples are missed | Bounded search, mutation suite, optional Z3 backend |
| Counts drift out of sync with code | Badges, graphics, and `web/data.json` are regenerated from the tree by script and enforced by self-audit |
| Release artifacts are unverifiable | SHA-256 manifests + GitHub build attestations on every release asset |

## Features

- **Kernel-verified Lean corpus** — 396 theorem/lemma declarations in pinned
  Lean v4.36.0 / Mathlib v4.36.0, recorded proposition-by-proposition in
  [`VERIFIED_RESULTS.md`](VERIFIED_RESULTS.md).
- **Second kernel replay in CI** — core modules are additionally replayed
  through `leanchecker` (the toolchain’s independent olean replay).
- **Statement fidelity pipeline** — NL / LaTeX / Lean subset parser with a
  proposition-hash guard: a proof of a mistranslated statement verifies
  nothing about the original problem.
- **Counterexample search** — bounded exhaustive search plus a mutation
  suite and optional Z3; a bounded “none found” is reported honestly as
  `none_within_bound`, never as a proof.
- **Statement sprint** — harvested statements become bounded loop targets
  with a tactic ladder and ledger rows (`src/hcsmath/sprint.py`); only the
  injected kernel check may close a target.
- **One tool registry, five surfaces** — GUI, HTTP API, MCP server, CLI and
  a static web demo expose the same tools with the same evidence discipline.
- **Local LLM proposer (optional, loopback only)** — may *suggest* tactics
  or counterexamples; every suggestion is `proposal_unverified` and must
  still pass the kernel. No model is bundled; nothing leaves the machine.
- **Provenance** — releases carry `SHA256SUMS` manifests plus GitHub
  artifact attestations for wheel, sdist, EXE and installer.
- **Mechanical self-audit** — `scripts/self_audit.py` recounts theorems and
  tests, checks badge/data sync and scans for forbidden placeholders; CI runs it.

## Current status — honest numbers

Version **0.7.8** (release candidate). Corpus: **396** Lean declarations.
Tests: **504** automated Python tests (1 skipped when the optional Z3
backend is absent). Prize problems: **0 claimed solved** — partial lemmas
only, tracked in [`research/PRIZE_TRACKER_DATA.md`](research/PRIZE_TRACKER_DATA.md).

- **396 declarations** counts every `theorem`/`lemma` line. Most are
  deliberately elementary pipeline proofs; they prove the *machinery*
  works. They are not 396 discoveries, and none solves a prize problem.
- **504 tests** check the *Python engine* — they are not proofs. Proof
  correctness is established separately, per theorem, by the Lean kernel.
- Graphics below are **regenerated from the actual files**
  (`python scripts/make_readme_graphics.py`) — the numbers cannot quietly
  drift away from the code.

![Lean declarations by file](docs/graphics/readme-corpus.svg)

![Repository counts](docs/graphics/readme-status.svg)

## Proof corpus (summary)

Exact propositions, commands and hashes: [`VERIFIED_RESULTS.md`](VERIFIED_RESULTS.md).
No novelty is claimed — these are well-known results formalized to prove
the pipeline end to end.

- **Core Lean (no Mathlib):** `Basic.lean`, `Wave5.lean`–`Wave15.lean` —
  elementary Nat/Int/List lemmas (sum formulas, divisibility, order).
- **Inequality family:** `AmGm.lean` — AM–GM (and equality case), HM ≤ GM ≤ AM,
  Titu, Nesbitt, Cauchy–Schwarz, Brahmagupta, triangle inequality — each
  explained in plain English above the code.
- **IMO 2010 Problem 4:** `Imo2010P4.lean` + complex model + bridge — the
  formalized Euclidean statement is proved (`imo2010P4_statement`).
- **Finite/structural sub-lemmas for open problems** (full conjectures stay
  open): Erdős #406 (base-3 digit predicate; finite checks to n ≤ 1176 in a
  six-module chain), Erdős #137 (length 48 and starts 1–180 checked using
  prime-divisor certificates; lengths 3–48 and starts 1–180 checked in Python),
  #373, #1004, Sidon/Green additive combinatorics,
  bounded Beal cases. Prize trace per target lives under
  `research/prize_trace/`; **0 prize solutions are claimed**.

## Architecture

| Stage | Tooling | Output |
|---|---|---|
| **Discover** | sourced problem/prize registers in `research/` | dated targets, `unverified` by default |
| **Formalize** | NL/LaTeX/Lean parser + fidelity hash | AST with proposition hash |
| **Prove** | tactic ladder in isolated files, bounded loop + sprint | candidate or honest failure evidence |
| **Refute** | bounded search + mutation suite + Z3 | counterexample or `none_within_bound` |
| **Verify** | Lean kernel + `#print axioms` + `leanchecker` replay | `formally_verified` only with all gates |
| **Publish** | GitHub releases with checksums + attestations | wheel/sdist/EXE/installer, verifiable offline |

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
    G["GUI · API · MCP · CLI · web"]
    A --> B --> D --> E
    A --> C --> E
    E --> F --> G
```

Repository layout:

```
lean/          Lean 4 library — Basic, Waves 5–15, MathlibExamples, AmGm, Imo2010P4*, Erdős sub-lemmas
src/hcsmath/   engine — translator · fidelity · counterexample · audit · runner · sprint · harvest · attempts
tests/         unit + Hypothesis properties + mutations + MCP/UI/packaging contracts
scripts/       self_audit · axiom_sweep · release_gate · auto_release · checksums · observatory · packaging
.github/workflows/  ci · packaging · auto-release (incl. Windows EXE assets)
packaging/     Windows EXE launcher · icon · Inno Setup script
web/           static demo with real engine (Pyodide); browser has NO kernel — explore/search only
skills/        six role skills with hard gates
templates/     proof + statement-record + slice-contract templates
research/      sourced open-problem & prize data, discovery audits, spikes, receipts
docs/          plans · ADRs · graphics · proof explanations
publication/   timestamped artifacts with SHA-256 manifests
```

## Usage: GUI, API, MCP, CLI

```bash
PYTHONPATH=src python3 -m hcsmath serve 8765   # GUI + HTTP API on loopback
PYTHONPATH=src python3 -m hcsmath mcp          # MCP server (stdio, spec 2025-11-25)
hcsmath audit lean/HCSMath/Basic.lean          # textual trust-boundary audit
hcsmath loop-once                              # one bounded agent-loop pass
```

One tool registry behind every surface: `list_theorems` · `verify_statement` ·
`audit_lean` · `search_problems` · `counterexample_search` ·
`counterexample_search_z3` · `kernel_check` · `axiom_audit` · `repl_probe` ·
`repl_search` · `llm_propose` · `ingest_conjecture` · `run_sprint`.
The kernel/REPL/LLM tools return *evidence* — they never mark anything
verified by themselves. MCP client config: command `python`, args
`["-m", "hcsmath.mcp_server"]`, env `PYTHONPATH=<repo>/src`.

## Configuration

| Variable | Default | Meaning |
|---|---|---|
| `HCSMATH_LLM_URL` | `http://127.0.0.1:11434` | Loopback OpenAI-compatible endpoint for the optional proposer |
| `HCSMATH_LLM_MODEL` | *(unset — proposer disabled)* | Model name sent to the local endpoint |
| `PYTHONPATH` | `src` (from source) | Makes the engine importable without installing |

Honest limits: no model is bundled, no traffic leaves the machine by
default, there is no diffusion-model component, and there is no Vulkan/CUDA backend — no GPU training; the CPU kernel is the authority, a GPU could only ever *propose*.

## Verify a claim yourself

“Is X proven?” → check [`VERIFIED_RESULTS.md`](VERIFIED_RESULTS.md): if the
exact proposition is not in the verified table with kernel evidence and a
clean axiom audit, the honest answer is *not yet*. Claim taxonomy:
`formally_verified` · `pending_verification` · `claimed / unverified` ·
`conjecture` · `blocked` · `unverified` (build states:
`claimed_unbuilt` / `built_kernel_checked` / `refereed` / `prize_eligible`).

## Development

```bash
pip install -r requirements-dev.txt
PYTHONPATH=src python3 -m unittest discover -s tests   # stays green (Ubuntu + Windows)
python3 scripts/self_audit.py                          # recounts + badge/data sync + scans
python3 scripts/axiom_sweep.py                         # full-corpus #print axioms; fail closed
python3 scripts/make_readme_graphics.py                # regenerate graphics + web/data.json
python3 scripts/build_web_demo.py                      # refresh the browser bundle
```

New proofs start from a template (`templates/ProofTemplate.lean`,
`templates/statement_record.md`); `scripts/proof_scaffold.py` recomputes
tactic hints from the verified corpus on every run. Every non-trivial slice
starts with a filled slice contract (`templates/slice_contract.md`, gate G27).

CI (`.github/workflows/ci.yml`) runs on Ubuntu + Windows: Python tests, lint
(`ruff` curated set), sorry/admit audit, pinned Lean/Mathlib build, core
axiom audit, full `#print axioms` sweep, `leanchecker` replay, self-audit.
Packaging builds wheel/web/EXE artifacts; `auto-release.yml` publishes a
release **only** when CI is green on the exact commit and the fail-closed
`scripts/release_gate.py` passes — including the Windows EXE/installer assets.

## Roadmap to v6.0.0

Active masterplan: [`AGENT_PLAN_V13.md`](AGENT_PLAN_V13.md) (delta to V12;
earlier plans V4–V12 are historical evidence, never rewritten).

| Milestone | Scope | Exit evidence |
|---|---|---|
| v0.7.x | Audit-hardened pipeline (stable-A done at v0.7.0); EXE as release asset | green CI + release_gate + attested assets |
| v0.8.0 | Prover + ledger v3, statement harvester/triage, LoopRunner | ≥5 loop-produced sub-lemmas, audited |
| v0.9.0 | Observatory & operations stable | deterministic offline dashboard, flake/capacity ledgers |
| v1.0.0 | Kernel-assured stable | external checker replay, read-only adapters with provenance |
| v2.0.0 | Full-loop stable | multi-agent protocol enforced, benchmark target kernel-checked |
| v3.0.0 | Kernel-gated research engine | unattended harvest→prove→verify→release within gates |
| v4.0.0 | Proof factory | ≥1 formalization of a *published* result (G24 step mapping) |
| v5.0.0 | Bounty-ready | prize traces + dry-run submission package (human-gated) |
| v6.0.0 | Autonomous research engine | 30-day unattended report, independent external audit |

No date claims and no prize claims: milestones land when their evidence does.

## Agents and autonomy

Operated by a Lead agent + the SHWTY helper under [`AGENTS.md`](AGENTS.md)
and the active plan. Since 2026-12-19 the Lead holds a **standing release
authorization** (rule 4): it may push, tag and publish GitHub releases —
including the EXE/installer — on its own authority, but only with green CI
on the exact commit, `release_gate` 0 and `self_audit` 0/0; red gates are
never overridden. SHWTY is audit-only (independent hunts and web re-checks,
signed reports in issue #1). The 2-minute ping is a reminder-only backup
watchdog — the endless loop works without waiting for it. Still human-gated:
prize submissions, PyPI/Vercel/arXiv/Zenodo publishing, other repositories,
credentials and costs.

## Known limitations

- **Toolchain:** pinned Lean/Mathlib v4.36.0; a v4.37.1 spike is queued
  (plan V13 Q-V13-5) — not adopted without a full replay.
- **Second kernel:** `leanchecker` replay covers core modules; full Mathlib
  replay stays scoped/documented, never hidden.
- **REPL/Pantograph:** no upstream Pantograph build for v4.36.0; the REPL
  adapter fallback stands.
- **Web demo:** browser has no Lean kernel — it can explore and search,
  never verify. (The web demo deployed on Vercel is served from `web/`.)
- **Scope honesty:** the 396 declarations are mostly machinery plus
  finite/structural sub-lemmas, not 396 discoveries; no prize solution;
  famous open problems (RH, Navier–Stokes, Beal, …) remain
  `claimed / unverified` 2026 claims track record in
  [`research/WEB_RECHECK_2026-12-18.md`](research/WEB_RECHECK_2026-12-18.md).

## Getting help / security

- **Bugs / questions:** open an issue — include the exact command, output,
  and (for proof claims) the axiom audit.
- **Status & blockers:** [`STATUS.md`](STATUS.md) · **Open problems:**
  [`OPEN_PROBLEMS.md`](OPEN_PROBLEMS.md) · **Failed approaches (kept on
  purpose):** [`FAILED_APPROACHES.md`](FAILED_APPROACHES.md)
- **Security:** see [`SECURITY.md`](SECURITY.md).

## Contributing

Issues and pull requests are welcome. The house rules that keep this
repository trustworthy (full text: [`AGENTS.md`](AGENTS.md), [`CONTRIBUTING.md`](CONTRIBUTING.md)):

1. **Kernel first.** A PR claiming a proof must show the exact Lean file,
   the kernel command that accepted it, and a clean `#print axioms` output.
2. **Fidelity first.** New formalizations start from the template and a
   verbatim source record.
3. **Tests stay green** on Ubuntu and Windows; no weakened tests, no
   silenced audits, no fake green.
4. **Honest status words only** — never upgrade a claim beyond its evidence.
5. **No invented proofs, citations, or novelty.** Unknown means
   `unverified`, with source + date checked next to every claim.

## License

MIT — see [`LICENSE`](LICENSE). Final, decided 2026-12-15.

---

<div align="center"><sub>Made with love by HCSMEDIA and TimFromHCS.</sub></div>
