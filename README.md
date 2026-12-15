# HCSMath Research Engine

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
> `conjecture`. We never invent proofs, citations, or novelty.

## Status (honest, 2026-12-15)

Early foundation stage (Wave 2). What exists today:

- Lean 4 foundation in [`lean/`](lean/): pinned toolchain
  `leanprover/lean4:v4.36.0`, Mathlib pinned to `v4.36.0` in
  `lean/lakefile.toml` (pairing to be confirmed by CI — see
  [STATUS.md](STATUS.md)).
- 13 elementary core-Lean theorems in `lean/HCSMath/Basic.lean`,
  kernel-checked locally on 2026-12-15 with Lean 4.36.0 and an axiom
  audit showing no `sorryAx` — see
  [VERIFIED_RESULTS.md](VERIFIED_RESULTS.md). These are pipeline
  smoke tests; **no novelty is claimed**.
- Mathlib-dependent examples in `lean/HCSMath/MathlibExamples.lean`
  are `pending_verification` until CI runs `lake build`.
- Python research engine under `src/hcsmath/` with tests in `tests/`.
- Research data: [research/OPEN_PROBLEMS_DATA.md](research/OPEN_PROBLEMS_DATA.md),
  [research/PRIZE_TRACKER_DATA.md](research/PRIZE_TRACKER_DATA.md)
  (summarized in [OPEN_PROBLEMS.md](OPEN_PROBLEMS.md) and
  [PRIZE_TRACKER.md](PRIZE_TRACKER.md)).
- Publication pipeline scaffolding in [`publication/`](publication/).

What does **not** exist yet: any novel theorem, any prize-problem
progress, any public release. Claims to the contrary anywhere are
wrong until [VERIFIED_RESULTS.md](VERIFIED_RESULTS.md) and
[PUBLICATION_INDEX.md](PUBLICATION_INDEX.md) say otherwise.

## Quickstart

Python engine (tests):

```bash
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

Lean core check (no Mathlib needed; requires
[elan](https://github.com/leanprover/elan)):

```bash
export PATH="$HOME/.elan/bin:$PATH"
lean --version                 # Lean (version 4.36.0, ...)
lean lean/HCSMath/Basic.lean   # exit 0, no output = kernel accepted
```

Full Lean build incl. Mathlib (downloads prebuilt Mathlib oleans):

```bash
cd lean
lake exe cache get
lake build
lake env lean HCSMath/AxiomAudit.lean
```

## Repository map

| Path | Contents |
|---|---|
| `lean/` | Lean 4 library (`HCSMath.Basic`, `HCSMath.MathlibExamples`, `HCSMath.AxiomAudit`) |
| `src/hcsmath/` | Python research engine |
| `tests/` | Python unit tests (`unittest`) |
| `research/` | Sourced research data (open problems, prize tracker, discovery) |
| `publication/` | Timestamped publication artifacts + template |
| `.github/workflows/` | CI (Python, Lean, sorry/admit audit) and manual release template |

Key documents: [STATUS.md](STATUS.md) · [ROADMAP.md](ROADMAP.md) ·
[AGENTS.md](AGENTS.md) · [RESEARCH_LOG.md](RESEARCH_LOG.md) ·
[VERIFIED_RESULTS.md](VERIFIED_RESULTS.md) ·
[FAILED_APPROACHES.md](FAILED_APPROACHES.md) ·
[CONTRIBUTING.md](CONTRIBUTING.md) · [SECURITY.md](SECURITY.md)

## License

MIT — final, decided 2026-12-15 under TimFromHCS endless-work authorization; see
[LICENSE](LICENSE). Until that approval is recorded in
[STATUS.md](STATUS.md), treat the license as not yet granted.

---

Made with love by HCSMEDIA and TimFromHCS.
