# Changelog

Release line: v0.1.0 foundation, v0.1.x patches for fixes, v0.2.0
next research wave, v1.0.0 only after Mathlib CI green plus a stable
theorem corpus. Pre-releases are used while CI/Mathlib verification
is pending. Auto-release: `.github/workflows/auto-release.yml` plus
`scripts/auto_release.py` (dry-run by default). A release is created
only when the version in `VERSION` has no existing tag and CI is
green; no release spam per commit.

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
