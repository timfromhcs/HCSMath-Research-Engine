# HCSMATH-2026-0011 — Wave14 big problems checkpoint

- Result ID: HCSMATH-2026-0011
- UTC timestamp: 2026-12-15T12:30:13Z
- Git commit: recorded after bundled push in STATUS/PUBLICATION_INDEX
- Original problem sources: research/BIG_PROBLEMS_2026-12-15.md
- Statements: 12 exact Wave14 propositions in lean/HCSMath/Wave14.lean
- Verification status: formally_verified for those exact
  sub-statements only (Lean 4.36.0 kernel, exit 0, axiom audit clean,
  no sorryAx). Collatz/Goldbach/Twin Prime/Beal are NOT solved.
- Lean/Mathlib: Lean 4.36.0, Mathlib v4.36.0 (CI-verified pin)
- Corpus: 143 core + 4 Mathlib = 147 formally verified
- Python: 77/77 tests
- Graphics: docs/graphics/*.svg via scripts/make_graphics.py
- Explanations: docs/proofs/WAVE14_EXPLAINED.md
- Gegenprofil: docs/ADVERSARIAL_NEUTRAL.md, no oracle trust
- Manifest: publication/manifest-0011.json
- Provenance: Tim direction 2026-12-15 big problems -> build out ->
  prove, graphics, explanations, neutral counter-profile.
  Wave13/0010 completed by cron first; this is Wave14/0011.
