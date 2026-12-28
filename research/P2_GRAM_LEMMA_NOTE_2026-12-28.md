# P2 Gram determinant lemma — correct identity + proof-strategy note (2026-12-28)

Context: `det_gram_disphenoid` in `lean/HCSMath/Usa1972P2.lean` was
reverted to statement-only (blocked after 3 attempts, `6ddbb67` +
reverts `fd58982`/`ec0f0d8`/`f0b7edb`). This note preserves the
diagnosis from the parallel fresh attempts so the next slice does not
re-derive it. It is **not** a proof and claims nothing verified.

## The identity (corrected, numerically verified 2026-12-28)
For the Gram matrix with rows
`[x, (y+z-x)/2, (x+z-y)/2]`, `[(y+z-x)/2, y, (x+y-z)/2]`,
`[(x+z-y)/2, (x+y-z)/2, z]`, the determinant is

```
((x+y-z)*(x+z-y)*(y+z-x) + 4xyz
  - x*(x+y-z)^2 - y*(x+z-y)^2 - z*(y+z-x)^2) / 4
```

equivalently `xyz + pqr/4 - (x*p^2 + y*q^2 + z*r^2)/4` with
`p=x+y-z, q=x+z-y, r=y+z-x` (det expansion:
`xyz + 2*M01*M12*M02 - x*M12^2 - y*M02^2 - z*M01^2`).

The earlier claimed RHS `(x+y-z)*(x+z-y)*(y+z-x)/2` is **false**:
counterexample x=2, y=z=1 gives det = -1 but old RHS = 0 (checked with
exact fractions at 5 integer points; old RHS wrong at all 5, corrected
RHS right at all 5).

## Why `ring`/`ring_nf` failed even with a correct-ish RHS
In Lean/Mathlib 4.37.1, `Matrix.det_fin_three (A : Matrix (Fin 3)
(Fin 3) R)` is the *general* form (no `det_fin_three_of` literal
variant in-file). After `rw [Matrix.det_fin_three]`, entries appear as
`!![...] i j` applications that do **not** reduce automatically, so
`ring`/`ring_nf` see opaque terms and report unsolved goals
(CI 52202371094, 52202807633, 52204984956).

## Recommended next-attempt proof route (fresh slice)
1. State the lemma with the corrected RHS above.
2. Reduce literal entries explicitly before ringing: e.g.
   `simp only [Matrix.det_fin_three, Matrix.of_apply, Matrix.cons_val_zero,
   Matrix.cons_val_one, Matrix.head_cons, Matrix.cons_val_two-like lemmas]`
   — verify exact lemma names against the pinned Mathlib checkout
   first (names differ across versions; do not guess).
   Alternative: `simp [Matrix.det_apply, Fin.sum_univ_three]` followed
   by `ring`, proven locally/CI-spike before committing the attempt.
3. Keep the lemma `private`, keep the public statement unproved, and
   run the full CI Lean job as the only accepting evidence (G1).
