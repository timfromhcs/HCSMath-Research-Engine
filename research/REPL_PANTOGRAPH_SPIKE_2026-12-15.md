# Spike: programmatic Lean access — REPL vs Pantograph vs LeanDojo-v2

- Date checked: 2026-12-15 · Author: Lead agent
- Question: which interface should drive interactive proof attempts
  behind our `kernel_check` evidence gate (ADR-001), without ever
  bypassing the clean-kernel re-check?
- Sources: upstream READMEs/LICENSE fetched 2026-12-15 (URLs below).

## Candidates

### 1. Official Lean REPL (`leanprover-community/repl`)
- JSON on stdin/stdout (`lake exe repl`), blank-line separated commands.
- Command mode: whole declarations; environments numbered and
  backtrackable (`env` field); responses carry messages and a list of
  placeholder proofs with goal states.
- Tactic mode: **experimental**. Documented limitation: a completed
  proof state cannot be turned back into an extended environment
  ("at present there is nothing you can do with a completed proof
  state"), so tactic-mode is for exploration, not proof assembly.
- File mode wrapper exists (`{"path": ..., "allTactics": true}`).
- Environment/proof-state pickling to `.olean` supported.
- Licence: check repo LICENSE at pin time (not fetched in this spike —
  recorded as unverified until pinned).
- Fit: simplest, official, version-locked to a Lean release by build.

### 2. Pantograph (`leanprover/pantograph`, Apache-2.0, (c) 2024 Leni Aniva)
- Machine-to-machine Lean 4 interface: REPL executable
  (`pantograph-repl` after `lake build`) or FFI shared library
  (upstream recommends FFI for speed).
- Single-line JSON commands: `goal.start`, `goal.tactic`, `env.catalog`,
  `env.inspect`, `stat`. Catalog over Mathlib ≈90k symbols; upstream
  warns printing it can stack-overflow (raise `ulimit -s`).
- Project use via `LEAN_PATH` from `lake env printenv LEAN_PATH`;
  libraries must be prebuilt.
- Fit: best goal-state control for tactic search/premise experiments;
  heavier integration (native build, LEAN_PATH plumbing) than REPL.

### 3. LeanDojo-v2 (`lean-dojo/LeanDojo-v2`)
- Gym-like tracer/interactor for ML-style proof search.
- Original LeanDojo is deprecated upstream in favour of v2
  (per upstream repo note, checked via search 2026-12-15).
- Fit: attractive if we later do learning-based search; heaviest
  dependency surface today. Not pinned/evaluated further in this spike.

## Pin update (same day, Lead)

Upstream `master` has since moved to v4.37.0-rc2. The commit whose
`lean-toolchain` is exactly our `leanprover/lean4:v4.36.0` is
`1b9fdf8ab81e52ba8651207c07e405129de2ffbe` ("chore: bump toolchain
to v4.36.0 (#179)", verified by fetching `lean-toolchain` at that
SHA on 2026-12-15). CI (`packaging.yml` job `repl-smoke`) checks out
that commit, verifies toolchain equality with this repo, builds it,
and runs `scripts/repl_smoke.py` through `hcsmath.repl_adapter`.

## Recommendation (staged, no adoption yet)

1. **Keep the current subprocess `lake env lean` kernel gate as the
   only authority** (`kernel.py`). Any interactive backend only
   *proposes* tactics; acceptance still requires the clean kernel run
   + axiom audit on the final file.
2. **First adapter candidate: official REPL command mode** — smallest
   step from today's subprocess runs (same toolchain pin, JSON in/out,
   env reuse for multi-declaration files). Tactic mode only for
   goal-state experiments, given its documented completion limit.
3. **Second candidate: Pantograph FFI** if/when tactic-level search
   (many short tries per goal) becomes the bottleneck; Apache-2.0 is
   compatible with our MIT repo as an external tool dependency
   (not vendored code). Budget time for LEAN_PATH/build plumbing.
4. **LeanDojo-v2: defer** until a learning-based proposer exists;
   re-evaluate pins then.

## Risks / open checks before adoption

- Exact version pins vs our `leanprover/lean4:v4.36.0` + Mathlib
  `v4.36.0`: each candidate must be built against that toolchain and
  CI-verified; REPL "use from another project" needs the REPL built
  separately and invoked under `lake env` of *this* project.
- REPL repo licence text (fetch at pin time; do not assume).
- Pantograph catalog memory/stack behaviour on full Mathlib.
- All interfaces run arbitrary Lean tactics = arbitrary code at
  elaboration time: keep the temp-dir/timeout/no-network sandboxing
  of `kernel.py`, and never let a backend write directly to `lean/`.

## Sources (checked 2026-12-15)

- REPL README: https://raw.githubusercontent.com/leanprover-community/repl/master/README.md
- Pantograph README + LICENSE (Apache-2.0): https://github.com/leanprover/pantograph
- LeanDojo deprecation/v2 note: https://github.com/lean-dojo/leandojo (via web search)
- Pantograph paper: arXiv:2410.16429 (found via web search 2026-12-15)
