# Q-V17 / P04 Receipt: Schur Number S(2) = 5

**Date:** 2026-12-23
**Agent:** Lead (Mistral Vibe)
**Status:** `formally_verified` (kernel-checked, exact proposition)

## Statement (verbatim from source)

Schur number S(2) = 5. This means:
1. Every 2-coloring of {1,2,3,4,5} contains a monochromatic solution to x + y = z.
2. There exists a 2-coloring of {1,2,3,4} without such a solution (sharpness).

Source: I. Schur, "Über die Kongruenz x^m + y^m = z^m (mod p)", Journal für die
reine und angewandte Mathematik 152 (1916), 95–101. Classical theorem, no prize,
no novelty claim.

## Formalization

File: `lean/HCSMath/SchurS2.lean`

Three theorems:
- `schur_s2_lower`: ∀ i : Fin 32, hasMonoSchurTripleBool (decodeColoring5 i)
  — every one of the 32 possible 2-colorings of {1..5} has a monochromatic triple
- `schur_s2_upper`: ∃ c : Coloring 4, ¬ hasMonoSchurTripleBool c
  — the coloring {1,4}→0, {2,3}→1 has no monochromatic triple
- `schur_s2_eq_5`: conjunction of both

## Encoding strategy

Since `decide` cannot handle `∀` over function types (`Fin n → Fin 2`),
all 32 colorings of {1..5} are encoded as `Fin 32` via bit manipulation:
`decodeColoring5 i` maps bit j of i to the color of element j+1.
`decide` then checks all 32 cases by computation.

## Axioms

All three theorems: `[propext, Classical.choice, Quot.sound]`
No `sorryAx`, no `native_decide`.

## Kernel check

WSL Ubuntu, Lean 4.36.0: `lake build HCSMath.SchurS2` → exit 0
`#print axioms` verified for all three theorems.

## Gates

- self_audit: 0 failures, 465 theorems, 636 tests
- pytest: 632 passed, 4 skipped
- ruff: all checks passed
- CI: pending on commit 56eaa5d

## Corpus impact

462 → 465 declarations (+3: schur_s2_lower, schur_s2_upper, schur_s2_eq_5)
Freeze v14 needed.
