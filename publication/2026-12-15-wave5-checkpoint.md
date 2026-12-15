# Wave 5 checkpoint: 20 new kernel-checked theorems, translator sums, bounded experiments

- **Stable ID**: `HCSMATH-2026-0002`
- **Timestamp (UTC, ISO 8601)**: `2026-12-15T11:47:36Z`
- **Git commit**: local Wave 5 commit (hash in PUBLICATION_INDEX after commit; remote snapshot SHA recorded there after push)
- **Source**: Known elementary mathematics; literature scan `research/WAVE5_LITERATURE_2026-12-15.md` (5 entries, all claimed/unverified where applicable); experiments `scripts/wave5_counterexample.py`
- **Statement**: 20 exact Lean propositions in `lean/HCSMath/Wave5.lean` (see VERIFIED_RESULTS.md table)
- **Verification status**: `formally_verified` for the 20 Wave5 propositions only; Collatz/Goldbach bounded results are NOT proofs (`none_within_bound`); Euler n=40 counterexample refutes only ∀n, Prime (n²+n+41)
- **Lean version**: Lean 4.36.0 (commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9)
- **Mathlib version**: pinned v4.36.0, not built locally, `pending_verification`
- **Evidence**: `lean lean/HCSMath/Wave5.lean` exit 0; axiom audit no sorryAx; Python 57/57 tests; audit.py 3/3 clean; loop_once 14 stages exit 0
- **Novelty**: `unverified — no novelty claimed`
- **Provenance**: Autonomous Wave 5 under TimFromHCS endless-work authorization 2026-12-15 ("entscheide alles selber ... ich erlaube alles"); MIT license finalized by that decision; prior artifact HCSMATH-2026-0001
- **SHA256 manifest**: `publication/manifest-0002.json`

## Body
Gauss sum formula and odd-sum square by induction, factorial positivity, power laws, divisibility, inequalities, Int square nonneg, list length/reverse/sum. Translator gained Sum AST node with Lean/LaTeX/NL roundtrips and fidelity diff. Bounded experiments: Collatz 1..100000 none_within_bound (max 350 steps at 77031, peak 1570824736 at 77671), Goldbach evens 4..10000 none_within_bound (4999 evens), Euler polynomial counterexample n=40, 1681=41².

## Limitations
Elementary known results, no novelty, no prize-problem progress claimed. Mathlib build/CI pending first push. Bounded search is not proof.
