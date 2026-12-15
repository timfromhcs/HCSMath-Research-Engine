# HCSMATH-2026-0012 — Wave15 checkpoint

- Result ID: HCSMATH-2026-0012
- UTC timestamp: 2026-12-15T12:34:39Z
- Statements: 12 exact Wave15 propositions in lean/HCSMath/Wave15.lean
  (Collatz 1..50 + 97, Goldbach even 4..50 + 1000=47+953, twin pairs,
  primeCheck15 traps 91/221 + no-divisor soundness, bounded Beal box
  bases 1..5 exponents 3..4, abc arithmetic 1+8=9, AP spacing,
  prime gap 113..127, Int square expansion)
- Verification status: formally_verified for those exact
  sub-statements only (Lean 4.36.0 kernel, exit 0, axiom audit clean:
  none, or propext/Quot.sound/Classical.choice; no sorryAx).
  Collatz/Goldbach/Twin Prime/Beal/abc are NOT solved; bounded
  absence of counterexamples is not a proof.
- Corpus: 155 core + 4 Mathlib = 159 formally verified
- Python: 79/79 tests (adversarial bounded_counterexample_search added)
- Graphics: docs/graphics/corpus-growth.svg regenerated (W15=159)
- Explanations: docs/proofs/WAVE15_EXPLAINED.md (DE/EN + Gegenprofil)
- Gegenprofil: neutral, no oracle; search output is a proposal only
- VERSION unchanged 0.2.0 (no release spam after v0.2.0 milestone)
- Manifest: publication/manifest-0012.json
