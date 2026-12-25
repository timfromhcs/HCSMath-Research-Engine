# AGENT_PLAN_V18 — Multi-Platform, Kernel-Assured & SO-RSI Masterplan (`v3.0.1 -> v6.0.0`)

- **Date:** 2026-12-25 (UTC)
- **Status:** **SUPERSEDED DRAFT (2026-12-25)** — never committed; execution
  order superseded by [AGENT_PLAN_V19.md](AGENT_PLAN_V19.md) (adopted by
  TimFromHCS). Gates G35–G40 and the platform matrix were absorbed into V19
  §6; §4 SOTA claims remain `claimed / unverified` there. Retained as
  historical evidence only. Extends
  and refines [AGENT_PLAN_V17.md](AGENT_PLAN_V17.md) with 2026 cross-platform,
  WebGPU/WASM, Android APK/PWA, PyPI OIDC, coverage-transparency, and
  second-order RSI (SO-RSI) research. **`AGENTS.md` hard rules override this
  document on any conflict.**
- **Current Baseline (2026-12-25):**
  - Latest published GitHub release: **`v3.0.1`** (`2026-12-25T13:19:42Z`).
  - Current working tree (unreleased): **535 Lean declarations** (freeze `v37`,
    `Wave17.lean` & `Wave18.lean` locally kernel-checked on Lean `4.33.1`;
    pinned `4.36.0` / CI verification pending), **831 Python test methods**,
    **23 local tools** (CLI/HTTP/MCP/GUI), **20 browser-safe read-only tools**
    (`node web/check_dom.mjs` OK), **35 synced Pyodide modules**.
  - Measured workbench line coverage (`coverage 7.18.0`, 52 targeted tests):
    `linalg.py` **89%**, `numtheory.py` **86%**, `cas.py` **81%** (**83%**
    combined across 1,066 statements).
  - Benchmarks (Python 3.14.6 / Windows 11): `tool_definitions` `0.0058 ms`,
    `cas_newton_solve_cubic` `0.088 ms`, `linalg_4x4_solve` `0.117 ms`,
    `numtheory_factorize_360360` `0.003 ms`, `numtheory_goldbach_1000` `0.703 ms`.
  - External publishing status: **PyPI**, **Vercel live deploy**, **code
    signing**, **Android APK store publishing**, and **prize submissions** are
    **human-gated** per `AGENTS.md` rule 4.
- **Horizon:** `v3.0.1` → `v3.1.0` → `v3.2.0` → `v4.0.0` → `v5.0.0` → **`v6.0.0`**.

---

## 0. Why V18 Exists (Upgrades over V17)

`AGENT_PLAN_V17.md` successfully took HCSMath from `v0.7.11` through `v1.0.0`,
`v2.0.0`, `v2.1.1`, `v3.0.0`, and `v3.0.1`. V18 addresses the next frontier
requested on 2026-12-25:

1. **Multi-platform delivery matrix** covering Desktop (Windows EXE + Inno
   Setup installer, Linux/macOS wheel), Python Package (PyPI OIDC Trusted
   Publishing), Browser (HTML5 + Pyodide WASM + WebGPU compute roadmap), and
   Mobile (PWA + Android APK options: Flet / Briefcase / Capacitor / Chaquopy).
2. **2026 Clean-Room CAS & Prover SOTA parity** grounded in public docs of
   Wolfram Mathematica 15, Maple 2026, MATLAB R2026b, Magma V2.29/2.30, and AI
   provers (AlphaProof, Aristotle, Seed-Prover, DeepSeek-Prover-V2).
3. **Second-Order RSI (SO-RSI)** diagnostic loops grounded in 2026 arXiv
   literature (`SO-RSI`, `daVinci-Prover`, `ProofCoder`, `ProofGym`, and
   Kleene/Rice computability limits of self-modification).
4. **Honest 100% coverage & proof discipline**: measure real line/branch
   coverage with `coverage.py` and run targeted mutation probes — never fake
   100% or skip missing branches.
5. **Strict copyright & reference hygiene**: external PDFs, vendor handbooks,
   and downloaded papers live ONLY in gitignored `research/references_local/`.

---

## 1. HARD GATES v7 (`G1–G40`)

All gates **`G1–G34`** from [AGENT_PLAN_V17.md](AGENT_PLAN_V17.md) §1 remain
strictly in force without weakening. V18 adds **six new gates (`G35–G40`)**:

| Gate | Requirement | Mandatory Evidence | Scope |
|---|---|---|---|
| **G35 Platform parity matrix** | Every release explicitly declares what works on each platform (`CLI`, `HTTP/GUI`, `Windows EXE`, `Inno Installer`, `PyPI`, `Web WASM`, `WebGPU`, `PWA`, `Android APK`). Never claim a platform is shipped without a verified artifact hash. | Matrix in `README.md` + `verify_release.py` | release |
| **G36 WebGPU & Worker isolation** | Heavy browser compute runs inside a dedicated Web Worker (never freezing the main UI thread). Any WebGPU path MUST feature-detect `navigator.gpu` and fall back gracefully to Pyodide CPU/WASM. Never claim GPU acceleration when running CPU fallback. | Browser smoke test + fallback test | web |
| **G37 Coverage & mutation honesty** | Report real measured `coverage.py` percentages per module (never round up to 100% or exclude failing code to inflate score). Run bounded mutation probes per minor version and record exact survival rate. | Coverage report + `research/MUTATION_PROBE_*.json` | slice / release |
| **G38 SO-RSI bounded self-improvement** | Self-improvement loops follow **second-order diagnostics** (detect repeating loops, opposing edits, expectation mismatches) and respect the **verification hierarchy** (Lean kernel > static checks > tests > heuristics). Max 3 evidenced attempts before `blocked`. | `attempts.jsonl` + diagnostic receipt | autonomous |
| **G39 External reference copyright hygiene** | Downloaded PDFs, vendor manuals, and copyrighted materials stay strictly inside gitignored `research/references_local/`. Tracked docs contain only clean-room summaries, URLs, and ISO dates checked. | `git check-ignore` + `self_audit.py` | all |
| **G40 Multi-channel publish separation** | GitHub Release, PyPI OIDC Trusted Publishing (`id-token: write`, `environment: pypi`), Vercel production deploy, and Android APK distribution are **four independent gates**. Passing one never auto-triggers another. | Separate workflow logs + human approval receipt | publishing |

---

## 2. Verified Local Tooling Inventory (2026-12-25)

| Tool / Runtime | Local Status | Implication |
|---|---|---|
| Python `.venv` | `3.14.6` (CI pins `3.12` + `3.14`) | Primary dev/test runtime |
| Lean (Windows PATH) | **`4.33.1`** (`lean-toolchain` pins **`4.36.0`**) | Local checks must be labelled `4.33.1`; exact `4.36.0` verified in CI |
| `ruff` | `0.16.9` (`.venv`) | Active rules: `E9,F63,F7,F82,F401,W292,E401,B,S*,UP,I` |
| `coverage.py` | **`7.18.0`** (`.venv`) | Real line coverage measurement ready |
| `PyInstaller` | **`6.22.3`** (`.venv`) | Local Windows EXE builds ready |
| `iscc` (Inno Setup 6) | **Not on PATH locally** | Built in Windows CI Packaging workflow |
| `twine` | **`7.0.0`** (`.venv`) | Local wheel/sdist metadata check ready (upload human-gated) |
| `node` | **`v22.23.1`** | `web/check_dom.mjs` & JS tooling ready |
| `vercel` CLI | **Installed** | Deploy remains **human-gated** (`AGENTS.md` rule 4) |
| Android: `adb` + `javac` | **Installed** (JDK 17 + platform-tools) | Device debug ready |
| Android: `gradle` | **Not on PATH locally** | Required before native APK/AAB build |

---

## 3. Multi-Platform Delivery Architecture

| Platform | Stack | Current State (2026-12-25) | Next Concrete Step |
|---|---|---|---|
| **CLI / Python API / MCP** | Stdlib Python 3.11+ (`src/hcsmath/`) | **Released (`v3.0.1`)**; 23 tools on working tree | Tag `v3.1.0` after exact-SHA CI green |
| **Local Web Cockpit (GUI)** | Embedded offline HTML5/CSS/JS/SVG (`ui.py`) | **Working**; CAS workbench + SVG curve + tool presets | Add dedicated Matrix & Number-Theory visualizers |
| **Windows EXE & Installer** | PyInstaller `onedir` + Inno Setup 6 (`en`/`de`) | **Released (`v3.0.1`, unsigned)** via CI | Evaluate Azure Trusted Signing (human-gated cost) |
| **PyPI (`hcsmath`)** | OIDC Trusted Publishing (`pypi-release.yml`) | **Not published** (human-gated) | Human configures PyPI Trusted Publisher + manual dispatch |
| **Web Demo (HTML5 + WASM)** | Zero-build static HTML/JS + Pyodide v314.0.8 | **20 read-only tools**, `check_dom.mjs` OK; live Vercel deploy human-gated | Move Pyodide into a dedicated Web Worker (`G36`) |
| **WebGPU Acceleration** | WGSL compute shaders + `navigator.gpu` fallback | **Planned** (not claimed active yet) | Add optional feature-detected probe + matrix-mul WGSL spike with CPU fallback |
| **Android (PWA)** | Web App Manifest + Service Worker + IndexedDB cache | **Planned** | Fastest zero-store cross-platform mobile path |
| **Android (APK / AAB)** | Compare **Flet** (Flutter+Python), **Briefcase** (Toga), **Capacitor** (WebView), **Chaquopy** (Kotlin+Python) | **Planned** (`gradle` not on local PATH) | Recommended spike: **Capacitor** wrapping the WASM PWA (smallest friction) OR **Flet** for pure-Python native UI |

---

## 4. 2026 Academic & SOTA Reference Synthesis

> **Epistemic note (`AGENTS.md` rule 2):** Items discovered via web search
> summaries carry **`claimed / unverified`** status until the primary PDF/arXiv
> page is read directly. Download PDFs ONLY into gitignored
> `research/references_local/`.

### 4.1 Recursive Self-Improvement (RSI) & Formal Verification
1. **SO-RSI (Second-Order Problem Solving for RSI in Formal Verification, Oct 2026):**
   Monitors Lean 4 / Verus execution traces for repeating loops, opposing edits,
   and expectation mismatches; uses diagnostic probes to eliminate zero-progress loops.
   *Action for HCSMath:* Upgrade `attempts.py` / `failure_classifier.py` to detect
   repeating error hashes and opposing AST edits automatically (`G38`).
2. **daVinci-Prover (Nov 2026):** Agent-native mid-training corpora for
   decomposition, search, self-verification, and revision inside an isolated Lean workspace.
3. **ProofCoder (Nov 2026):** Treats formal proof assistants like coding agents
   (dynamic inspect, backtrack, fragment rewrite instead of rigid tactic-only loops).
4. **ProofGym (NeurIPS 2026):** Unified multi-prover API across Coq/Rocq, Isabelle, Lean.
5. **Theoretical Limits (DFKI / Kleene's Second Recursion Theorem / Rice & Gödel):**
   Automated verifier gates must terminate and be computable; total runtime safety
   for Turing-complete self-modifying code is undecidable.
   *Action for HCSMath:* Keep the Lean kernel as the immutable trusted gate; never
   allow the engine to rewrite `self_audit.py` or `AxiomAudit.lean` without human/CI review.

### 4.2 Browser WASM + WebGPU Math Stack
- **Pyodide + Web Worker:** Offload Python execution from the UI thread to prevent
  freezes; communicate via typed messages / `SharedArrayBuffer` where cross-origin
  isolation headers (`COOP`/`COEP`) are enabled.
- **WebGPU / WGSL (`navigator.gpu`):** Keep WGSL compute kernels modular; enforce
  `vec4` alignment rules; **always** fall back cleanly to CPU/Pyodide (`G36`).
- **Lazy Loading & Caching:** Cache Pyodide/wheels via Cache API / IndexedDB.

### 4.3 Closed-Source CAS SOTA Benchmarks (Clean-Room Only)
- **Wolfram Mathematica 15:** Agentic AI assistants, MCP server parity, multimodal math-to-code.
- **Maple 2026:** Document/PDF-to-live-math pipelines, higher-order recurrence solvers, assumption engine.
- **MATLAB R2026b:** Pattern-based symbolic substitution, Riccati recurrences, TOML project files, high-speed array numerics.
- **Magma V2.29 / V2.30:** 64-bit "Large" architecture, étale algebras, reductive groups, number-theory rigor.

### 4.4 Android APK Packaging Decision Matrix
- **PWA (Recommended Phase 1):** Zero store delay, instant updates, works on Android + iOS + Desktop.
- **Capacitor APK (Recommended Phase 2):** Wraps the offline WASM/PWA shell into a signed `.apk`/`.aab`.
- **Flet APK (Alternative pure-Python):** Rich Flutter UI, larger binary size.
- **BeeWare Briefcase / Chaquopy:** Native Toga widgets (Briefcase) or Kotlin+Python hybrid (Chaquopy; commercial license for closed apps).

---

## 5. Improved Repository Structure Target (2026 PEP 517/621 Standard)

Current `src/` layout already matches modern Python best practices. Planned
incremental refinements (zero breaking moves):

```text
HCSMath-Research-Engine/
├── .github/workflows/       # SHA-pinned CI, Packaging, Auto-Release, PyPI OIDC
├── docs/                    # Architecture, reproducibility, graphics, release guides
├── lean/HCSMath/            # Pinned Lean 4.36.0 + Mathlib corpus (535+ decls)
├── packaging/               # PyInstaller onedir + Inno Setup 6 (en/de)
├── publication/             # Draft papers + SHA-256 manifests (no external auto-publish)
├── research/
│   ├── references_local/    # GITIGNORED: downloaded PDFs, vendor docs, offline notes
│   ├── contracts/           # Slice contracts validated by slice_gate.py
│   └── prize_trace/         # Sponsor-verified prize eligibility traces
├── scripts/                 # Audit, freeze, benchmark, SBOM, release gates
├── src/hcsmath/             # Stdlib-only core (CAS, linalg, numtheory, API, MCP, UI)
├── tests/                   # 831+ unit, property, invariant, parity, WCAG tests
└── web/                     # Zero-build HTML5/JS + Pyodide WASM mirror (35 modules)
```

---

## 6. Execution Queue (`Q-V18-0 .. Q-V18-40`)

### Wave 1 — `v3.1.0` ("Workbench + Core Lean Wave 17–18 Release Prep")
| ID | Work | Gate / Evidence | Status |
|---|---|---|---|
| **Q-V18-0** | Author `AGENT_PLAN_V18.md`, upgrade `README.md` (2026 matrix), update `STATUS.md`/`ROADMAP.md`. | `self_audit.py` + `check_readme_freshness.py` OK | **done (2026-12-25)** |
| **Q-V18-1** | Expand `cas.py` (`symbolic_simplify`, `symbolic_integrate`, `taylor_series`, `polynomial_info`, `numeric_solve`, `expression_equiv`, `render_plot_svg`). | 24 tests in `test_cas_advanced.py` | **done (2026-12-25)** |
| **Q-V18-2** | Add `linalg.py` (`matrix_ops`: 9 exact `Q` operations) + parity across CLI/RPC/MCP/Web. | 8 tests in `test_linalg.py` | **done (2026-12-25)** |
| **Q-V18-3** | Add `numtheory.py` (`number_theory`: 9 bounded operations) + parity across CLI/RPC/MCP/Web. | 8 tests in `test_numtheory.py` | **done (2026-12-25)** |
| **Q-V18-4** | Add offline CAS workbench + SVG plot + tool presets to `ui.py`; sync `web/py/hcsmath/`. | `node web/check_dom.mjs` OK (20 tools) | **done (2026-12-25)** |
| **Q-V18-5** | Add `tests/test_invariants.py` (FTC, Taylor, Rational Roots, det/inv, Euler-φ, Goldbach 4..500). | 6 invariant tests OK | **done (2026-12-25)** |
| **Q-V18-6** | Author & locally kernel-check `Wave17.lean` & `Wave18.lean` (+12 decls, freeze `v37`). | Lean `4.33.1` exit 0, 0 `sorryAx` (`4.36.0` CI pending) | **done locally (CI pending)** |
| **Q-V18-7** | Push & run exact-SHA CI on Lean `4.36.0` + Python `3.12`/`3.14` + Packaging + Release `v3.1.0`. | Green CI + `release_gate.py` + `verify_release.py` | **pending** |
| **Q-V18-8** | Drive `cas.py` / `linalg.py` / `numtheory.py` line coverage from **83%** toward **≥95%** with real branch tests (no fake exclusions). | `coverage.py` report (`G37`) | **pending** |

### Wave 2 — `v3.2.0` ("Web Worker WASM, WebGPU Fallback & PWA")
| ID | Work | Gate / Evidence | Status |
|---|---|---|---|
| **Q-V18-9** | Move Pyodide initialization & tool execution in `web/` into a dedicated **Web Worker** (`G36`). | Zero main-thread freeze; `check_dom.mjs` + `smoke.mjs` | pending |
| **Q-V18-10** | Add `navigator.gpu` capability probe + optional WGSL matrix-mul benchmark with automatic CPU fallback. | Graceful fallback test; honest label | pending |
| **Q-V18-11** | Add `web/manifest.webmanifest` + Service Worker offline cache (PWA installable on Android/Desktop). | Offline reload smoke test | pending |
| **Q-V18-12** | Add Matrix & Number-Theory interactive visual panels in `ui.py` (WCAG 2.2 AA). | `tests/test_wcag_audit.py` 0 violations | pending |
| **Q-V18-13** | Human-gated Vercel production deploy + link recorded in `README.md` (`G40`). | Live HTTPS URL verified + human approval | **human-gated** |

### Wave 3 — `v3.3.0` ("Android Packaging & PyPI Readiness")
| ID | Work | Gate / Evidence | Status |
|---|---|---|---|
| **Q-V18-14** | Add `packaging/android/` Capacitor wrapper project wrapping the offline WASM PWA (needs `gradle` in CI). | Unsigned debug APK built & smoke-tested on `adb`/emulator | pending |
| **Q-V18-15** | Benchmark Flet vs Capacitor APK size, startup latency, and offline reliability. | Decision memo in `research/` | pending |
| **Q-V18-16** | Verify `pyproject.toml` + `twine check` + dry-run OIDC workflow (`pypi-release.yml`). | `twine check` PASS | pending |
| **Q-V18-17** | Human configures PyPI Trusted Publisher (`environment: pypi`) and triggers manual dispatch (`G40`). | Live PyPI package page verified | **human-gated** |

### Wave 4 — `v4.0.0` ("SO-RSI Diagnostic Engine & Second-Order Proofs")
| ID | Work | Gate / Evidence | Status |
|---|---|---|---|
| **Q-V18-18** | Upgrade `attempts.py` + `failure_classifier.py` with **SO-RSI loop detectors** (repeating error hashes, opposing edits, zero-progress alerts) (`G38`). | Unit tests + synthetic trace replay | pending |
| **Q-V18-19** | Enforce immutable verifier boundary (engine cannot edit `self_audit.py` / `AxiomAudit.lean` / freeze hashes automatically). | Self-audit negative test | pending |
| **Q-V18-20** | Complete **Q-V17-53** (P24/P25 bundle PGP signature, final IDs, human review). | Signed audit receipt | pending |
| **Q-V18-21** | Extend `Lean` corpus with verified algebra/number-theory lemmas matching `cas.py` / `numtheory.py` semantics (`Nat`/`Int`/`Rat`). | CI Lean `4.36.0` + `axiom_sweep.py` clean | pending |

### Wave 5 — `v5.0.0` ("Prize-Traceable Dry-Run & Code Signing")
| ID | Work | Gate / Evidence | Status |
|---|---|---|---|
| **Q-V18-22** | Complete **Q-V17-55** human review of Erdős #406 dry-run packet (`DRAFT / NOT SUBMITTED`). | Signed human accept/reject | pending |
| **Q-V18-23** | Primary-source re-check of all `claimed / unverified` Millennium / Erdős rows in `SOTA_PRIZE_AND_REFERENCE_SCAN_2026-12-25.md`. | Dated primary URL checks | pending |
| **Q-V18-24** | Human decision on Windows code signing / Azure Trusted Signing (`OQ-30`). | Signed EXE/Setup or documented unsigned status | **human-gated (cost)** |

### Wave 6 — `v6.0.0` ("30-Day Autonomous Operating Baseline & External Audit")
| ID | Work | Gate / Evidence | Status |
|---|---|---|---|
| **Q-V18-25** | Finish **Q-V17-50** (14-day stability run, disclosing historical nonzero exit). | Signed stability report | running |
| **Q-V18-26** | Finish **Q-V17-57** (30-day operating telemetry -> `research/OPERATING_REPORT_V6.md`). | Signed operating report | running |
| **Q-V18-27** | Close **Q-V17-8/9/10..13** signed SHWTY audits (PGP `ECDE…82D9`). | Signed reports in issue #1 | pending |
| **Q-V18-28** | Independent third-party clean-room rebuild per `docs/REPRODUCIBILITY.md` + exact-SHA `v6.0.0` CI, Packaging, Auto-Release, `release_gate.py`, `verify_release.py`. | All `G1–G40` green on exact `v6.0.0` tag SHA | pending |

---

## 7. Explicit Non-Claims & Honest Boundaries

- No claim of solving any Millennium Prize problem or open Erdős prize problem.
- No claim of 100% test coverage (`83%` measured across the new workbench modules; full coverage target tracked honestly under `G37`).
- No claim of active WebGPU compute, live Vercel production deploy, published PyPI package, or built Android APK until each artifact is actually produced, hashed, and verified.
- No copyrighted PDFs, vendor manuals, or proprietary CAS assets committed to GitHub (`G39`).
