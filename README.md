<div align="center">
  <img src="docs/assets/hcsmath-logo.svg" width="96" alt="HCSMath logo">
  <h1>HCSMath Research Engine</h1>
  <p><b>Autonomous mathematical research engine</b> — translate statements, search for counterexamples, and verify exact proofs with the Lean 4 kernel.</p>
  <a href="https://github.com/timfromhcs/HCSMath-Research-Engine/actions/workflows/ci.yml"><img src="https://github.com/timfromhcs/HCSMath-Research-Engine/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <a href="https://github.com/timfromhcs/HCSMath-Research-Engine/releases/latest"><img src="https://img.shields.io/github/v/release/timfromhcs/HCSMath-Research-Engine?label=release" alt="Latest release"></a>
  <img src="https://img.shields.io/badge/license-MIT-success" alt="MIT license">
  <img src="https://img.shields.io/badge/Python-3.11%2B-blue" alt="Python 3.11+">
  <img src="https://img.shields.io/badge/Lean-4.37.1-8A4FFF" alt="Lean 4.37.1">
  <img src="https://img.shields.io/badge/Tests-1178%20collected-success" alt="1178 test methods">
  <img src="https://img.shields.io/badge/Lean%20declarations-659-blueviolet" alt="659 Lean declarations">
</div>

<picture>
  <source srcset="docs/assets/cockpit-dark.jpg" media="(prefers-color-scheme: dark)" type="image/jpeg">
  <img src="docs/assets/cockpit-light.jpg" alt="Screenshot of the offline HCSMath local cockpit: header with section navigation and Commands button, dashboard health and status cards, theorem search, and the tool explorer (light theme; a dark theme variant is served via prefers-color-scheme)" width="1200">
</picture>

---

## Status & Claims (2026-12-31)

- **Published version:** **v3.18.1** (2026-12-30T16:08:35Z) — latest published release = current version.
- **Open problems:** Collatz, Goldbach, twin primes, and all prize-tracked problems remain **OPEN** unless a Lean-kernel-checked proof says otherwise. Erdős #153 is **OPEN** (a 2026-05-16 proof was withdrawn; a 2026-12-20 submission is **PARTIAL**).
- **No benchmark-competitiveness claims:** frontier provers operate at compute budgets this project does not have and does not imitate; our value is an auditable, kernel-gated corpus at zero marginal cost.
- **Compfiles:** live dashboard re-check 2026-12-31: IMO 404/404/404; USAMO 306 total, 219 formalized, 217 solved. PR #234 remains `claimed / unverified`; never quote `404+306` as solved.

---

## 🚀 Quick Start

```bash
# 1. Clone and setup
python -m venv .venv
. .venv/bin/activate          # Linux/macOS
# .\.venv\Scripts\Activate.ps1  # Windows PowerShell

# 2. Install (pip or uv)
pip install -e '.[z3]'
# or: uv pip install -e '.[z3]'

# 3. Verify a statement
python scripts/hunt.py '∀ n : Nat, n + 0 = n' --lean --z3
```

Requires **Python 3.11+**. The base package uses only the standard library;
Z3 is optional. Without Z3, install `-e .` and omit `--z3`.

---

## 📊 Repository health

| Check | Current status |
|---|---|
| Latest published release | **v3.18.1** (2026-12-30T16:08:35Z, per GitHub release; GitHub and local tag `v3.18.1` -> `0ad9668`, verified via `git ls-remote --tags origin` and `git tag -l`); current version **v3.18.1** (`VERSION` == `pyproject.toml` == published release) |
| Version sync | `VERSION` == `pyproject.toml` == release version (enforced) |
| Working tree | Includes unreleased `HCSMath.Erdos153Struct` lemmas (3 declarations); the next release requires a new `VERSION` and green CI on the exact commit |
| Corpus / tests | 659 Lean declarations (freeze v37 pins 535; v38 candidate 656 not active) / 1178 test methods |
| `self_audit` | ok, 0 failures, 0 warnings |
| Lean toolchain | 4.37.1 adopted and verified by main CI (`52009573138`); paranoid lane budget-blocked, no checker rejection |
| CI / Pages | Exact-SHA CI and GitHub Pages deploy green on `e8f1734` (`52095285595`, `52095285591`) |
| Release assets | 8 release asset files for v3.18.1: wheel, sdist, EXE, installer, 2x SBOM (cdx.json), 2x SHA256SUMS. GitHub Attestations (SLSA) are stored separately from release asset files and are not among the 8 assets; `verify_release.py v3.18.1 --repo timfromhcs/HCSMath-Research-Engine --source-digest 0ad9668d569bc5fe9d6825b484872b70d434b39a` passed exit 0 on 2026-12-30 (checksums ok; `gh attestation verify` ok for the 4 binary assets; RELEASER_LOG cycle 3 + local re-run, failures=[], skipped=[]) |
| GitHub hardening | Secret scanning + push protection ON; Dependabot alerts/security updates OFF (owner action); CodeQL/rulesets/branch protection not configured (owner action) |
| External channels | PyPI, Vercel live, arXiv/Zenodo and prize submissions: not published; human-gated |

Verify locally:

```bash
python scripts/self_audit.py
python scripts/check_change.py
python scripts/check_errors.py
python scripts/dark_pattern_scan.py
python scripts/lease_audit.py
python scripts/release_gate.py --offline --require-contract
```

---

## 🗂️ Documentation

- [AGENTS.md](AGENTS.md) — roles, hard rules, and the verification loop.
- [AGENT_PLAN_V26.md](AGENT_PLAN_V26.md) — active masterplan since 2026-12-31 (open-problem claim policy, continuous SOTA/MoE research, bounded builder, independent verifier, README agent, gated releaser; supersedes [AGENT_PLAN_V25.md](AGENT_PLAN_V25.md)).
- [AGENT_PLAN_V25.md](AGENT_PLAN_V25.md) — previous masterplan (Tree-of-Waves, 16 agents + orchestrator, adopted 2026-12-30; superseded by V26).
- [SOTA & MoE agent-methods research (2026-12-31)](research/SOTA_MOE_AGENT_METHODS_2026-12-31.md) — consolidated, sourced research report.
- [README & release best-practices research (2026-12-30)](research/README_RELEASE_BEST_PRACTICES_2026-12-30.md) — README/MCP/SKILL/release guidance report.
- [AGENT_PLAN_V22.md](AGENT_PLAN_V22.md) — historical enhanced plan (G1–G72, Q-V22).
- [OPEN_PROBLEMS.md](OPEN_PROBLEMS.md) / [VERIFIED_RESULTS.md](VERIFIED_RESULTS.md) — open targets and kernel-checked results.
- [STATUS.md](STATUS.md) — dated evidence, blockers, queue state.
- [Reproducibility guide](docs/REPRODUCIBILITY.md) / [SPEC 8 checklist](docs/SPEC8_PYPI_CHECKLIST.md) / [PyPI release](docs/PYPI_RELEASE.md).
- [Publication README](publication/README.md) — paper/bundle manifest conventions.

---

## 🛡️ Security

- Loopback-only local cockpit/HTTP; never expose as a public service.
- Secret scanning and push protection are enabled; Dependabot is configured.
  CodeQL, rulesets and branch protection are **not** enabled yet — the repository
  owner must enable them (see [SECURITY.md](SECURITY.md)).
- No credentials, tokens, or private keys are committed; releases use OIDC/
  attestations where available.
- Report vulnerabilities privately; see [SECURITY.md](SECURITY.md).

---

## ✨ Features

| Component | What it does |
|---|---|
| **Statement Translation** | Parse natural language / Lean statements |
| **Bounded Search** | Find counterexamples within bounded ranges |
| **Lean Kernel Verification** | Kernel-checked proofs, axiom audit |
| **Proof Paper Generator** | Generate AMS LaTeX papers from Lean theorems |
| **CAS, Linear Algebra & Number Theory** | Exact `Q` polynomials, integration, Taylor series, root solving, equivalence check, `matrix_ops`, `number_theory` (Goldbach, Powerful, Collatz, prime/factor/totient) — computational only, not proofs |
| **MCP Server** | Machine-readable JSON tool registry (24 local tools, 21 browser-safe read-only tools) |
| **HTTP API + GUI** | Local cockpit with read-only explorer |
| **Release Verification** | Download, checksum, attestation audit |

**Corpus:** 659 Lean declarations (freeze v37 pins 535; additions since, re-hash deferred to v3.3.0 per PR #13 decision), 1178 Python test methods.

**0 claimed solved** prize problems. **Solved problems:** 7 (AM-GM, Category C, Erdős-Szekeres, Schur S(2)=5, Bernoulli, Chebyshev, Cauchy-Schwarz + Sum of Squares).

**Partial:** 9 (Erdős #406/#137/#373/#1004, Collatz, IMO 2010 P4, Green-Tao, Goldbach 4..1500, Twin Prime finite checks; latest exhaustive interval 1400..1500).

See [verified results](VERIFIED_RESULTS.md) for exact statements,
[status](STATUS.md) for evidence and blockers,
[AGENT_PLAN_V25.md](AGENT_PLAN_V25.md) for the active masterplan (adopted 2026-12-30), and
[SOTA_PRIZE_AND_REFERENCE_SCAN_2026-12-25.md](research/SOTA_PRIZE_AND_REFERENCE_SCAN_2026-12-25.md) for the clean-room SOTA & prize-problem scan. For independent clean-room rebuild instructions, see the [reproducibility guide](docs/REPRODUCIBILITY.md) (Q-V17-59 preparation; third-party verification remains pending).

### Platform & Delivery Matrix (honest status, 2026-12-30)

| Platform / Channel | Status | Notes |
|---|---|---|
| **CLI / Python API / MCP** | Released (`v3.18.1`) | Stdlib-only base; 24 local tools on working tree |
| **Local Web Cockpit (GUI)** | Working | Offline HTML5/CSS/JS/SVG CAS workbench + presets |
| **Windows EXE & Installer** | Released (`v3.18.1`, unsigned) | PyInstaller `onedir` + Inno Setup 6 (`en`/`de`) via CI |
| **Web Demo (HTML5 + Pyodide WASM)** | Ready locally (`check_dom.mjs` OK) | 21 browser-safe read-only tools; Vercel deploy human-gated |
| **WebGPU Acceleration** | Probe implemented locally (Q-V20-7) | Feature-detected `navigator.gpu` demo + CPU fallback; no performance claim |
| **Android PWA / APK** | Not started | No implementation or release evidence; PWA first, then Capacitor/Flet APK (`gradle` needed) |
| **PyPI (`hcsmath`)** | Not published (human-gated) | OIDC Trusted Publishing workflow ready (`pypi-release.yml`) |

---

## 📖 Usage

### Verify a proof

```bash
cd lean
lake exe cache get
lake build
cd ..
python scripts/axiom_sweep.py
```

A formal verification claim requires: exact Lean proposition + successful
kernel check + acceptable axiom footprint (no `sorryAx`).

### Agent CLI

```bash
python -m hcsmath agent capabilities
python -m hcsmath agent doctor
python -m hcsmath agent call verify_statement --input '{"statement":"∀ n, n + 0 = n"}'
python -m hcsmath agent call symbolic_diff --input '{"expression":"x^3 + 2*x","variable":"x"}'
python -m hcsmath agent call numeric_eval --input '{"expression":"x^2 + 1","assignments":["x=2"]}'
python -m hcsmath agent call plot_samples --input '{"expression":"x^2","variable":"x","start":0,"stop":1,"samples":3}'
```

CAS tools use real decimal semantics over the documented expression subset.
Their results are computational output, **not** Lean-kernel proofs.

### Local Cockpit (GUI)

```bash
python -m hcsmath serve
# Open http://localhost:8000 in your browser
```

Loopback-only, request body limits, cross-origin rejection. **Never expose
as a public service.** There is no Vulkan/CUDA backend for the solver in
this project.

### Generate a Proof Paper

```bash
python scripts/generate_proof_paper.py lean/HCSMath/Bernoulli.lean
# Output: publication/papers/Bernoulli.tex + .json
```

---

## 🏗️ How it works

```mermaid
flowchart LR
    A[Statement + source] --> B[Fidelity record]
    B --> C[Bounded search + proof proposals]
    C --> D[Lean kernel]
    D --> E[Axiom audit + evidence]
    E --> F[Verified exact proposition]
```

| Directory | Purpose |
|---|---|
| `src/hcsmath/` | Translation, evaluation, Z3 adapter, API, agent loop |
| `lean/HCSMath/` | Lean statements and proofs |
| `scripts/` | Audit, replay, release verification, paper generator |
| `research/` | Source records, contracts, receipts, roadmaps |
| `web/` | Static explorer (the browser has no Lean kernel) |
| `publication/papers/` | Generated AMS LaTeX papers |

---

## 🛠️ Development

```bash
pip install -r requirements-dev.txt
python -m unittest discover -s tests
python scripts/check_change.py
python -m ruff check src scripts tests
python scripts/benchmark_engine.py --runs 100 --startup-runs 5
python scripts/release_preflight.py --next patch
```

Verify the deterministic wave router locally (V26 §4):

```bash
python scripts/wave_router.py "research the SOTA MoE landscape"   # prints: research
python -m pytest tests/test_wave_router.py -v                     # 14 passed
```

For new proofs: record source + translation choices, run kernel + axiom
audit, request independent review. See [CONTRIBUTING.md](CONTRIBUTING.md)
and [AGENTS.md](AGENTS.md).

---

## 📜 Roadmap

Active plan: **[AGENT_PLAN_V26.md](AGENT_PLAN_V26.md)** — HCS Orchestration Standard V26 (open-problem claim policy, continuous SOTA/MoE research, bounded builder, independent verifier, README agent, gated releaser), ACTIVE by user directive 2026-12-31 (supersedes V25; 2-minute coordinator ping reminder-only).
[AGENT_PLAN_V22.md](AGENT_PLAN_V22.md) is historical (enhanced draft, G1–G72); V21/V17/V19/V20 and the V23 addendum ([AGENT_PLAN_V23_ADDENDUM_2026-12-27.md](AGENT_PLAN_V23_ADDENDUM_2026-12-27.md)) remain prior execution orders.

Current release: **v3.18.1** — published 2026-12-30T16:08:35Z (tag `v3.18.1`, target commit `0ad9668`; 8 assets: wheel, sdist, EXE, installer, checksums, SBOMs — verified via `gh release view` 2026-12-30; source-digest verification exit 0 per releaser log). Latest published release = current version = **v3.18.1** (`VERSION` == `pyproject.toml`). PyPI upload remains human-gated Trusted Publishing.

--- 

## Limits and non-goals

- **Not a proof oracle:** bounded searches, CAS computation, and SO-RSI
  diagnostics are evidence only (`formally_verified: False`); only
  Lean-kernel-checked exact propositions count as verified.
- **No open-problem solution claims:** Collatz, Goldbach, twin primes and
  all prize-tracked problems remain OPEN unless a kernel-checked proof
  says otherwise. Erdős #153 is OPEN (a 2026-05-16 proof was withdrawn; a
  2026-12-20 submission is PARTIAL); HCSMath has finite zero-axiom lemmas,
  not the limit theorem. Compfiles coverage is re-read from the live
  dashboard: live re-check 2026-12-31 reports IMO 404 total / 404
  formalized / 404 solved and USAMO 306 total / 219 formalized / 217
  solved; PR #234 remains `claimed / unverified`. The earlier 177-solved
  figure is superseded; never quote `404+306` as solved.
- **No benchmark-competitiveness claim:** frontier provers (AlphaProof,
  Seed-Prover class systems) operate at compute budgets this project
  does not have and does not imitate; our value is an auditable,
  kernel-gated corpus at zero marginal cost.
- **No external publication by default:** PyPI/Vercel/arXiv uploads and
  prize submissions are human-gated; GitHub releases are the only
  automated channel, and only with green gates. SMS remains blocked by
  default. No dLLM/diffusion training, no cloud upload/training, and no
  full-model Vulkan run without a bounded memory plan and explicit owner
  approval (B-007). Lean builds are CPU/RAM-bound; a full source build can
  exhaust host memory and is not attempted.
- **No manipulation patterns:** interfaces follow GOV.UK/USWDS-grade
  transparency — no dark patterns, no deceptive consent, status always
  paired icon+text, never colour-only. Guardrails in
  [AGENT_PLAN_V23_ADDENDUM_2026-12-27.md](AGENT_PLAN_V23_ADDENDUM_2026-12-27.md) §3 (G60/G79).
- **2-minute ping** is a reminder-only backup (never a wait); endless work
  proceeds without it. See [AGENT_PLAN_V22.md](AGENT_PLAN_V22.md) §7–§8.

## Design and accessibility

Semantic design tokens (`web/tokens.css`, mirrored in the offline
cockpit), light/dark via system preference or toggle, WCAG 2.2 AA
target (measured contrast, visible focus, keyboard-first, reduced
motion honoured). GitHub Pages is live and auto-deploys green builds;
Vercel remains a human-gated primary target (not enabled). CSP has no
`'unsafe-inline'`. G60/G79 enforce no dark patterns and accessibility
checks in UI copy/prompts.

--- 

## FAQ

**Q: Does a bounded search prove an unbounded theorem?**
A: No. A bounded search without counterexample is evidence, not proof.
Only kernel-checked Lean proofs count as `formally_verified`.

**Q: Is there a PyPI release?**
A: no PyPI release yet. A manual, gate-checked Trusted Publishing workflow
is prepared in `.github/workflows/pypi-release.yml`; see
[docs/PYPI_RELEASE.md](docs/PYPI_RELEASE.md). Releases are on
[GitHub](https://github.com/timfromhcs/HCSMath-Research-Engine/releases/latest)
with wheel, sdist, EXE, installer, checksums, and attestations.

**Q: Can I use this for prize problems?**
A: No prize submissions are made. Prize tracking is informational only
(see [PRIZE_TRACKER.md](PRIZE_TRACKER.md)).

--- 

## License

[MIT](LICENSE). Citation metadata in [CITATION.cff](CITATION.cff).
Community expectations in [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).