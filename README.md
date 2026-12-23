<div align="center">
  <img src="docs/assets/hcsmath-logo.svg" width="96" alt="HCSMath logo">
  <h1>HCSMath Research Engine</h1>
  <p>Explore mathematical statements, test bounded counterexamples, and verify exact proofs with Lean.</p>
  <a href="https://github.com/timfromhcs/HCSMath-Research-Engine/actions/workflows/ci.yml"><img src="https://github.com/timfromhcs/HCSMath-Research-Engine/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <a href="https://github.com/timfromhcs/HCSMath-Research-Engine/releases/latest"><img src="https://img.shields.io/github/v/release/timfromhcs/HCSMath-Research-Engine?label=release" alt="Latest release"></a>
  <img src="https://img.shields.io/badge/license-MIT-success" alt="MIT license">
  <img src="https://img.shields.io/badge/Python-3.11%2B-blue" alt="Python 3.11+">
  <img src="https://img.shields.io/badge/Lean-4.36.0-8A4FFF" alt="Lean 4.36.0">
  <img src="https://img.shields.io/badge/Tests-565%20passing-success" alt="565 test methods">
  <img src="https://img.shields.io/badge/Lean%20declarations-407-blueviolet" alt="407 Lean declarations">
</div>

## Overview

HCSMath connects statement translation, bounded search, proof attempts and
kernel checks. The Lean kernel and axiom audit establish the exact proposition
that was checked. Search results, model suggestions and matching statement text
remain evidence for further review.

**Version** 0.7.13. The corpus contains 407 Lean declarations and 565
Python test methods. There are **0 claimed solved** prize problems. Most
declarations support the engine or prove finite and structural cases.
See [verified results](VERIFIED_RESULTS.md) for exact statements and
[status](STATUS.md) for evidence and blockers.

## Quickstart

Requires Python 3.11 or newer. From a repository checkout, create an isolated
environment and install the optional Z3 backend.

```bash
python -m venv .venv
```

On Linux or macOS

```bash
.venv/bin/python -m pip install -e '.[z3]'
.venv/bin/python scripts/check_z3.py
.venv/bin/python scripts/hunt.py '∀ n : Nat, n + 1 = n' --lean --z3
```

On Windows PowerShell

```powershell
.\.venv\Scripts\python.exe -m pip install -e '.[z3]'
.\.venv\Scripts\python.exe scripts/check_z3.py
.\.venv\Scripts\python.exe scripts/hunt.py '∀ n : Nat, n + 1 = n' --lean --z3
```

The base package uses the standard library. Z3 is optional and pinned in
`pyproject.toml`. Without it, install `-e .` and omit `--z3`. Z3 models are
rechecked by the Python evaluator. A bounded search without a counterexample
does not prove an unbounded theorem.

## Verify proofs

Install the pinned Lean toolchain using elan. The project pins Lean and
Mathlib in `lean/lean-toolchain` and `lean/lakefile.toml`.

```bash
cd lean
lake exe cache get
lake build
cd ..
python scripts/axiom_sweep.py
```

The full build can require substantial memory and time. CI builds modules
sequentially to limit peak memory. A formal verification claim requires the
exact Lean proposition, a successful kernel check and an acceptable axiom
footprint. The separate `leanchecker` replay currently covers core modules.

## Download and verify releases

The [latest GitHub release](https://github.com/timfromhcs/HCSMath-Research-Engine/releases/latest)
contains the Python wheel and source archive, Windows portable EXE and installer,
checksum manifests and a wheel SBOM. The SBOM covers wheel contents.
There is no PyPI release yet.

To audit a published release from a checkout with GitHub CLI installed

```bash
python scripts/verify_release.py v0.7.11
```

The verifier checks downloaded checksums and GitHub attestations. Older
releases without complete checksum coverage fail the current verifier. See
[release policy](AGENTS.md) for the gates and publication scope.

## How it works

```mermaid
flowchart LR
    A[Statement and source] --> B[Fidelity record]
    B --> C[Bounded search and proof proposals]
    C --> D[Lean kernel]
    D --> E[Axiom audit and evidence]
    E --> F[Verified exact proposition]
```

| Component | Purpose |
| --- | --- |
| `src/hcsmath/` | Translation, bounded evaluation, Z3 adapter, API and agent loop |
| `lean/HCSMath/` | Lean statements and proofs |
| `scripts/` | Audit, replay, release verification and research utilities |
| `research/` | Source records, calibration fixtures, contracts and receipts |
| `web/` | Static explorer; the browser has no Lean kernel |

The CLI also supports `python -m hcsmath translate`, `audit`, `serve`, `mcp`
and `loop-once`. Agents can discover and call the shared tool registry with
machine-readable JSON.

```bash
python -m hcsmath agent capabilities
python -m hcsmath agent doctor
python -m hcsmath agent call verify_statement --input '{"statement":"for all natural n, n + 0 = n"}'
```

Omit `--input` to read JSON from standard input. A successful call exits 0
and emits an `ok` result. Invalid input exits 2 with a JSON error. The optional
`--db` argument selects a local SQLite database. The default is in memory.
The doctor reports availability only. It does not check a proof.

The local cockpit at `python -m hcsmath serve` includes a read-only tool
explorer and an attempt chart. The HTTP server accepts loopback hosts only,
limits request bodies and rejects cross-origin browser requests. It has no
authentication or sandbox for Lean execution. Run it on a trusted machine and
never expose it as a public service. MCP uses local standard input and output.
See [agent checks](docs/AGENT_CHECKS.md) for the optional
Git hook, fidelity records and replay commands. There is no Vulkan/CUDA backend
for the solver in this project.

## Development

```bash
python -m pip install -r requirements-dev.txt
python -m unittest discover -s tests
python scripts/check_change.py
python -m ruff check src scripts tests
python scripts/benchmark_engine.py --runs 100 --startup-runs 5
python scripts/release_preflight.py --next patch
```

Run with the project environment activated or use its Python executable.
For new proofs, record the source and translation choices, run the kernel and
axiom audit, and request independent review. The [contribution guide](CONTRIBUTING.md)
and [agent rules](AGENTS.md) describe the checks. Report security issues through
the private channel described in [SECURITY.md](SECURITY.md).

## Research and roadmap

The active [V17 plan](AGENT_PLAN_V17.md) organizes engineering-first work
through v6.0.0. [V16](AGENT_PLAN_V16.md) retains the previous wave evidence.
Milestones require evidence and have no promised dates. Current open questions
and source checks are in [the research register](research/OPEN_QUESTIONS_V15.md).
See [OPEN_PROBLEMS.md](OPEN_PROBLEMS.md), [FAILED_APPROACHES.md](FAILED_APPROACHES.md)
and [RESEARCH_LOG.md](RESEARCH_LOG.md) for earlier work.

![Lean declarations by file](docs/graphics/readme-corpus.svg)

## Citation and license

Use [CITATION.cff](CITATION.cff) for citation metadata. The project is
licensed under [MIT](LICENSE). Community expectations are in
[CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
