# Changelog

Release line: v0.1.0 foundation, v0.1.x patches for fixes, v0.2.0
next research wave, v1.0.0 only after Mathlib CI green plus a stable
theorem corpus. Pre-releases are used while CI/Mathlib verification
is pending. Auto-release: `.github/workflows/auto-release.yml` plus
`scripts/auto_release.py` (dry-run by default). A release is created
only when the version in `VERSION` has no existing tag and CI is
green; no release spam per commit.

## v0.1.3 — 2026-12-15

- Wave 11: 12 core-Lean theorems kernel-checked locally
  (`lean/HCSMath/Wave11.lean`, Lean 4.36.0, exit 0, axiom audit
  clean); corpus 107 core + 4 Mathlib = 111 formally verified
  (100-corpus milestone crossed).
- Artifact HCSMATH-2026-0008. No novelty claimed.

## v0.1.2 — 2026-12-15

- Wave 8: 12 core-Lean theorems kernel-checked locally
  (`lean/HCSMath/Wave8.lean`, Lean 4.36.0, exit 0, axiom audit
  clean); corpus 71 core + 4 Mathlib = 75 formally verified.
- Artifact HCSMATH-2026-0005. No novelty claimed.

## v0.1.1 — 2026-12-15

- Wave 7: 14 core-Lean theorems kernel-checked locally
  (`lean/HCSMath/Wave7.lean`, Lean 4.36.0, exit 0, axiom audit clean);
  core corpus 59 theorems, plus 4 Mathlib theorems now
  formally_verified with independent CI axiom readout
  (prime_two/three/five: propext, Classical.choice, Quot.sound;
  even_add_even: propext; no placeholder axiom).
- Translator: `>=`/`≥`/`>` relations canonicalised by swapping
  sides to `≤`/`<` (symbolic, LaTeX, NL); Python 69/69 tests.
- CI/auto-release concurrency groups (cancel superseded CI on same
  ref; auto-release queued, never parallel); bundled pushes.
- Artifact HCSMATH-2026-0004. No novelty claimed.

## v0.1.0 — 2026-12-15

- Waves 1-6: discovery audit, Lean 4.36.0 + Mathlib v4.36.0
  foundation, Python engine (AST, translator, statement fidelity,
  sorry/admit/axiom audit, counterexample search, experiments,
  database, agents, API/MCP foundation), prize tracker.
- 33 core-Lean theorems kernel-checked locally (Basic 13 + Wave5 20),
  12 Wave6 core theorems kernel-checked locally, 4 Mathlib theorems
  built in CI (`lake build` green 2026-12-15).
- Python tests green locally and in CI. CI jobs: Python tests,
  Lean build (pinned toolchain + Mathlib), sorry/admit audit.
- Public repo, MIT license. No novelty claimed for elementary
  corpus theorems; only kernel-checked exact propositions are
  formally verified. See VERIFIED_RESULTS.md.
