# PLAN V2 — Packaging, Windows EXE/Installer, Web (Vercel/WASM/WebGPU), Wheels, Rust/Vulkan/CUDA-Migration

- Date: 2026-12-15 · Author: Lead agent · Supersedes nothing in PLAN V1;
  extends its §11 with distribution tracks. Sources checked 2026-12-15
  (web search + sibling repos, see §7). Status words are literal.

## 0. Honest baseline (verified by Lead recount/builds, 2026-12-15)

- Corpus recount: **159** theorem/lemma declarations, 13 lean files;
  tests: **114** methods. Graphics in README regenerate from these counts.
- Built locally and smoke-tested: pure-Python **wheel**
  (`hcsmath-0.2.0-py3-none-any.whl`, `python -m build`), Windows
  **EXE** (`HCSMath.exe`, PyInstaller onefile, `--check` exit 0),
  Inno Setup **installer** (`HCSMath-Setup.exe`, compiles; not run
  during development). Binaries are **not committed**; build via
  `scripts/build_packaging.ps1`.
- **Not done / not claimed:** PyPI upload, Vercel deployment, Rust port,
  Vulkan/CUDA backend, Lean-in-browser, Pyodide packaging, WebGPU code.

## 1. Tracks

### A. Windows GUI program + installer — DONE locally (build-verified)
PyInstaller onefile EXE (windowed, custom Sigma icon) wrapping the
existing loopback server (`packaging/hcsmath_app.py`: starts server,
opens browser; `--check` smoke mode). Inno Setup 6 script
(`packaging/hcsmath.iss`, per-user install, shortcuts, uninstaller,
valid GUID, license page). One-command build: `scripts/build_packaging.ps1`.
Next: CI job that builds EXE+installer on release tags (needs no secrets;
upload artifacts only — publishing stays human-approved).

### B. Python wheel (CPU, pure) — DONE locally (build-verified)
`pyproject.toml` (setuptools, src layout, console script `hcsmath`,
version synced with `VERSION`). `python -m build --wheel` verified;
installed-wheel `loop-once` smoke run verified. Next: build in CI on
tags; PyPI upload only with Tim's explicit approval + token hygiene.

### C. Web version on Vercel — READY TO DEPLOY, not deployed
`web/` is a static, self-contained demo: corpus counts from generated
`data.json`, a text-audit demo and a bounded counterexample mini-parser,
both explicitly labelled "no kernel". `vercel.json` sets clean URLs +
basic security headers. Deploy path: `vercel --prod` from `web/` with
Tim's Vercel account (credentials are his; agents do not hold them).
Hard limit: a static page cannot run the Lean kernel or the MCP server.
Anyone needing kernel checks uses the EXE/source install (Track A/B).

### D. WASM paths — EVALUATED, decision: later, behind the registry
- **Pyodide (CPython→WASM):** the stdlib engine subset (translator,
  fidelity, counterexample, audit, in-memory DB) is Pyodide-compatible
  in principle; it would let the *same Python code* run fidelity/search
  demos in-browser. Cost: vendoring/hosting the Pyodide runtime
  (multi-MB) and excluding subprocess/kernel/http modules. Verdict:
  spike after Vercel deploy proves demand; keep demo JS until then.
- **Lean 4 → WASM:** experimental builds exist (community forks, Lean
  Playground), none is our pinned `v4.36.0` + Mathlib pairing.
  Verdict: do not ship proof claims from browser Lean until a pinned,
  reproducible WASM build of our toolchain exists and is audited.
- **WebGPU:** no current compute kernel benefits (search spaces are
  tiny; kernel checking is CPU/Lean). Revisit only if a real workload
  (e.g. large bounded searches) appears; results would still be
  re-checked by evaluator/kernel.

### E. Rust port / Vulkan / CUDA migration — PLAN ONLY, by design
Sibling patterns: HCScrypt (Rust crates core/cert/api/mcp/ui + wheels),
HCSInfer (C++/Vulkan, single-EXE, ADR-007/008/009/013), HCSUDA
(Vulkan/CUDA-migration runtime). For HCSMath the migration rule is:
**the Lean kernel stays the only authority; any Rust/Vulkan/CUDA part
is a proposer whose output is recomputed.** Concrete future shape if
ever approved: Rust crate mirroring the tool registry (same MCP tool
names/schemas), Vulkan only for bulk counterexample pre-filtering with
CPU re-evaluation, CUDA-source migration via HCSUDA tooling as an
external experiment — none of it started, none of it implied by the
Python wheel/EXE. Starting any of these needs a Lead ADR + Tim approval.

## 2. Alignment with sibling repos (checked 2026-12-15)

- HCScrypt: per-layer crates (core/cert/store/api/mcp/ui/cli) + wheels
  workflow → our registry layers + wheel track.
- HCSInfer: embedded web UI (ADR-009), API/MCP security ADR-007,
  single-EXE ADR-008, web-demo ADR-013 → our EXE + embedded UI + web demo.
- hcs-discovery-studio: versioned API, Playwright+a11y, agent log loop →
  our contract tests, comms log, honest status pages.
- HCSUDA: installer/evidence discipline, CPU-oracle differential testing
  → our "recompute, never trust solver booleans" rule.

## 3. Helper assignment (10 local + 10 web rounds, via issue #1)

Local rounds (review/test/fix on mainline waves): (1) re-run full suite
incl. Windows job, (2) Lean CI evidence spot-check per wave, (3) recount
corpus vs STATUS, (4) verify README graphics vs recount, (5) EXE build
script dry review, (6) installer script review (paths/GUID/license),
(7) wheel contents audit, (8) MCP contract re-run, (9) skills gates
review, (10) comms/heartbeat hygiene + label flip already done — report.
Web rounds (research, dated notes under research/): (1) Vercel static
limits, (2) Pyodide hosting/size, (3) Lean WASM maturity, (4) WebGPU
compute realities, (5) PyPI trusted publishing, (6) Inno Setup signing,
(7) PyInstaller windowed pitfalls, (8) MCP spec deltas 2026, (9) Lean
REPL/Pantograph pins, (10) accessible dashboard patterns (WCAG 2.2).
Each round = one issue comment with sources+date or a fix commit.

## 4. Sources (checked 2026-12-15)

PyInstaller docs (onefile mode, admin warning) — pyinstaller.org;
Inno Setup via winget `JRSoftware.InnoSetup` 6.7.3 (jrsoftware.org);
Pyodide deployment docs — pyodide.org (0.27.6); Lean Playground —
live.lean-lang.org; Lean4-WASM community builds (cauli fork, unverified
pins); Python packaging guide — packaging.python.org / hatchling;
sibling repos via GitHub API (HCScrypt, HCSInfer ADRs, hcs-discovery-studio).

## 5. Exit criteria for V2

Wheel+EXE+installer built in CI on tags (artifacts, human-approved
publish); `web/` deployed by Tim (URL recorded here with date);
Pyodide spike report with size/perf numbers before any WASM claim;
Rust/Vulkan/CUDA stay plan-only until a separate ADR approves them.
