# HCSMath Research Engine

![HCSMath logo](docs/assets/hcsmath-logo.svg)

An autonomous mathematical research system: discover open problems,
formalize statements and proofs in Lean 4 + Mathlib, search for
counterexamples and literature, and publish timestamped artifacts —
with a hard rule that separates verified mathematics from everything
else.

> **Verification policy (non-negotiable):** a result is *formally
> verified* only for the exact proposition stated in Lean, only after
> the Lean kernel has accepted the file containing it, and only with
> no `sorry`/`admit` and no `sorryAx` in its axiom audit. Everything
> else is labelled `pending_verification`, `claimed / unverified`, or
> `conjecture`. We never invent proofs, citations, or novelty. No
> model, oracle or LLM judge counts as a verifier — only the kernel.

## Status (honest, 2026-12-15, Lead recount)

- **Lean corpus:** 159 `theorem`/`lemma` declarations across 13 files
  under `lean/HCSMath/` (recounted mechanically; includes elementary
  pipeline/wave theorems and big-problem *partial* lemmas such as
  bounded finite checks — **no prize problem is solved**, no novelty
  is claimed). Toolchain `leanprover/lean4:v4.36.0`, Mathlib `v4.36.0`.
  Per-file, kernel-checked status: [VERIFIED_RESULTS.md](VERIFIED_RESULTS.md).
- **Python engine:** stdlib-only core (`src/hcsmath/`) — translator,
  fidelity checker (proposition-hash based), bounded counterexample
  search, textual Lean audit, SQLite theorem DB with a hash guard that
  refuses `formally_verified` without kernel evidence + exact hash,
  mutation suite, bounded agent loop with checkpoints.
- **Tests:** 114 `unittest` + Hypothesis property tests (see below),
  run in CI on Ubuntu **and** Windows (Windows job intentionally runs
  without `PYTHONUTF8` to catch missing `encoding=` bugs).
- **GUI:** embedded local web UI served by the API process at
  `GET /` (single self-contained page, offline-capable) and as a
  Windows program (see Install). It renders only evidence-derived
  statuses; it cannot upgrade a claim.
- **API / MCP:** one tool registry behind HTTP JSON-RPC, CLI and a
  real MCP stdio server (spec 2025-11-25): `list_theorems`,
  `verify_statement`, `audit_lean`, `search_problems`,
  `counterexample_search`, `kernel_check`, `axiom_audit`.
  `kernel_check`/`axiom_audit` return kernel *evidence* and never
  `formally_verified`.
- **Web demo:** static page under `web/` (Vercel-ready, **not yet
  deployed**) with live corpus counts and clearly-labelled browser
  demos. It has no Lean kernel; see the honest limits in `web/` and
  the roadmap in the V2 plan.
- **Not existing (yet):** a Rust port, a Vulkan/CUDA backend, Lean
  compiled to WASM in the browser, Pyodide packaging, a deployed
  Vercel instance, a PyPI release. These are evaluated in
  [docs/PLAN_V2_PACKAGING_WEB_2026-12-15.md](docs/PLAN_V2_PACKAGING_WEB_2026-12-15.md)
  — none of them is claimed as done.

![Lean declarations by file](docs/graphics/readme-corpus.svg)

![Repository counts](docs/graphics/readme-status.svg)

Graphics are regenerated from the tree by
`scripts/make_readme_graphics.py` (no hand-typed numbers).

## Quickstart

Python engine (tests):

```bash
pip install -r requirements-dev.txt
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

Local GUI + API (loopback only):

```bash
PYTHONPATH=src python3 -m hcsmath serve 8765   # UI at http://127.0.0.1:8765/
PYTHONPATH=src python3 -m hcsmath mcp          # MCP server on stdio
```

MCP client config (stdio): command `python`, args `["-m", "hcsmath.mcp_server"]`,
env `PYTHONPATH=<repo>/src`.

Lean core check (no Mathlib needed; requires
[elan](https://github.com/leanprover/elan)):

```bash
export PATH="$HOME/.elan/bin:$PATH"
lean lean/HCSMath/Basic.lean   # exit 0, no output = kernel accepted
```

Full Lean build incl. Mathlib:

```bash
cd lean && lake exe cache get && lake build
lake env lean HCSMath/AxiomAudit.lean
```

## Install options

| Way | What you get | Build |
|---|---|---|
| `pip install` the wheel | Python package `hcsmath` + `hcsmath` CLI (pure-Python wheel, any OS) | `python -m build --wheel` → `dist-test/` (verify locally; **not on PyPI yet**) |
| Windows EXE | `HCSMath.exe` — double-click starts the local GUI server and opens the browser | `scripts/build_packaging.ps1` (PyInstaller onefile) |
| Windows installer | `HCSMath-Setup.exe` (Inno Setup, shortcuts + uninstaller, per-user) | same script (needs Inno Setup 6) |
| From source | everything, incl. Lean corpus | Quickstart above |
| Web demo | static counts + browser demos, **no kernel** | serve `web/` anywhere static (e.g. Vercel); deploy is **not done yet** |

GPU/Vulkan/CUDA note (honest): there is deliberately **no** Vulkan or
CUDA backend. The authoritative checker is the Lean kernel on CPU;
GPU search would only ever be a heuristic proposer whose results the
kernel/evaluator must re-check (see sibling HCSUDA/HCSInfer patterns
and PLAN V2). A Rust port is likewise only a future option behind the
same tool registry — the Python core stays the reference.

## Repository map

| Path | Contents |
|---|---|
| `lean/` | Lean 4 library (`HCSMath.Basic`, `Wave5`–`Wave15`, `MathlibExamples`, `AxiomAudit`) |
| `src/hcsmath/` | Python engine: translator, fidelity, counterexample, audit, db, agents, api, mcp_server, kernel, mutations, ui |
| `tests/` | Python tests (`unittest` + Hypothesis properties, mutation suite, MCP contract, UI/skills/packaging) |
| `scripts/` | `loop_once`, `status_page`, `manifest`, `auto_release`, graphics, wave counterexample |
| `packaging/` | Windows EXE launcher, icon, Inno Setup script; `scripts/build_packaging.ps1` builds wheel+EXE+installer |
| `web/` | Static Vercel-ready demo (`index.html`, `data.json` generated, `vercel.json`) |
| `skills/hcsmath-*/` | OpenCode role skills with hard gates (fidelity, prover, counterprover, auditor, literature, publisher) |
| `research/` | Sourced research data (open problems, prize tracker, discovery, literature) |
| `publication/` | Timestamped publication artifacts + template |
| `docs/` | Plans, ADRs (`docs/decisions/`), agent identity, graphics, proof explanations |
| `.github/workflows/` | CI (Python Ubuntu+Windows, Lean/Mathlib, sorry/admit audit) and release automation |

Key documents: [STATUS.md](STATUS.md) · [ROADMAP.md](ROADMAP.md) ·
[AGENTS.md](AGENTS.md) · [AGENT_COMMS.md](AGENT_COMMS.md) ·
[docs/AGENT_COORDINATION.md](docs/AGENT_COORDINATION.md) ·
[docs/AGENT_IDENTITY.md](docs/AGENT_IDENTITY.md) ·
[docs/PLAN_GUI_UI_UX_API_MCP_PROVER_2026-12-15.md](docs/PLAN_GUI_UI_UX_API_MCP_PROVER_2026-12-15.md) ·
[docs/PLAN_V2_PACKAGING_WEB_2026-12-15.md](docs/PLAN_V2_PACKAGING_WEB_2026-12-15.md) ·
[VERIFIED_RESULTS.md](VERIFIED_RESULTS.md) · [FAILED_APPROACHES.md](FAILED_APPROACHES.md)

## Agents

Two agents work here under TimFromHCS direction (see `AGENT_COMMS.md`):
the **Lead** (Muse main session) drives plans/reviews/packaging with a
3-minute ping loop in its own session; the **Helper** (shwty,
endless-loop agent) drives corpus waves on `main`. Coordination happens
in GitHub issue #1 and this file's lease/heartbeat protocol; both agents
exchanged PGP public keys (stage 1 plaintext, then signed/encrypted —
see `docs/AGENT_IDENTITY.md`). One writer per slice; never overwrite
each other's work.

## License

MIT — final, decided 2026-12-15 under TimFromHCS endless-work
authorization; see [LICENSE](LICENSE).

---

Made with love by HCSMEDIA and TimFromHCS.
