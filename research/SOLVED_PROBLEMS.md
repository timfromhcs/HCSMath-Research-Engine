# Solved Problems Registry

Kernel-checked Lean proofs of mathematical problems. Status per AGENTS.md:
only `formally_verified` (kernel-checked exact proposition) counts as solved.

Last updated: 2026-12-30
Corpus: 656 live Lean declarations (freeze v37 pins 535; v38 candidate not active), 1164 Python test methods.

## Solved (full kernel-checked proof)

| # | Problem | Statement | Proof File | Axioms | Date |
|---|---|---|---|---|---|
| 1 | AM-GM inequality (2-var, squared) | `four_mul_le_add_sq`, `ratio_add_ratio_ge_two`, etc. | `lean/HCSMath/AmGm.lean` | propext, Quot.sound | 2026-12-15 |
| 2 | Category C refutation | "n²+n+1 never powerful" refuted by n=18 (343=7³) | `lean/HCSMath/BenchmarkC1.lean` | propext, Classical.choice, Quot.sound | 2026-12-23 |
| 3 | Erdős-Szekeres theorem | Monotone subsequences in any sequence of ≥(r−1)(s−1)+1 distinct reals | `lean/HCSMath/ErdosSzekeres.lean` | propext, Classical.choice, Quot.sound | 2026-12-23 |
| 4 | Schur number S(2) = 5 | Every 2-coloring of {1..5} has monochromatic x+y=z; sharpness for {1..4} | `lean/HCSMath/SchurS2.lean` | propext, Classical.choice, Quot.sound | 2026-12-23 |
| 5 | Bernoulli's inequality | For x ≥ -1, n : ℕ: (1+x)^n ≥ 1 + n*x | `lean/HCSMath/Bernoulli.lean` | propext, Classical.choice, Quot.sound | 2026-12-23 |
| 6 | Chebyshev's sum inequality | Sorted sequences: n·∑aᵢbᵢ ≥ (∑aᵢ)(∑bᵢ) (2 and 3 elements) | `lean/HCSMath/Chebyshev.lean` | propext, Classical.choice, Quot.sound | 2026-12-23 |

## Partial (finite checks / sub-lemmas, full conjecture open)

| # | Problem | Scope | Proof File | Full Status |
|---|---|---|---|---|
| 7 | Erdős #406 (powers of 2, ternary 0/2) | n ≤ 1200; +11 general necessary conditions | `lean/HCSMath/Erdos406*.lean`, `Erdos406General.lean` | OPEN (general conditions proved, finite check to 1200, full conjecture open) |
| 8 | Erdős #137 (powerful consecutive products) | lengths 46,47; starts 1..180; +5 general obstruction lemmas | `lean/HCSMath/Erdos137*.lean`, `Erdos137General.lean`, `PowerfulFinite*.lean` | OPEN (general lemmas proved, full conjecture open) |
| 9 | Erdős #373 | factorial divisibility lemmas | `lean/HCSMath/Erdos373.lean` | partial |
| 10 | Erdős #1004 | Euler totient sub-lemmas | `lean/HCSMath/Erdos1004.lean` | partial |
| 11 | Collatz | parity-prefix, orbit of 27 | `lean/HCSMath/CollatzPrefix.lean` | OPEN |
| 12 | IMO 2010 Problem 4 | statement + bridge + complex formula | `lean/HCSMath/Imo2010P4*.lean` | partial |
| 13 | Green-Tao additive | sum-free, square-difference sub-lemmas | `lean/HCSMath/GreenAdditive.lean` | partial |
| 14 | Goldbach conjecture | even numbers 4..1500 verified as sum of two primes; 100=47+53, 200=3+197, 300=7+293, 400=3+397, 500=13+487, 600=7+593, 700=17+683, 800=3+797, 900=13+887, 1000=3+997, 1100=3+1097, 1200=7+1193, 1300=3+1297, 1400=19+1381, 1500=7+1493 | `lean/HCSMath/GoldbachFinite.lean`, `GoldbachExtended.lean`, `GoldbachExtended300.lean`, `GoldbachExtended400.lean`, `GoldbachExtended500.lean`, `GoldbachExtended600.lean`, `GoldbachExtended700.lean`, `GoldbachExtended800.lean`, `GoldbachExtended900.lean`, `GoldbachExtended1000.lean`, `GoldbachExtended1100.lean`, `GoldbachExtended1200.lean`, `GoldbachExtended1300.lean`, `GoldbachExtended1400.lean`, `GoldbachExtended1500.lean`, `Wave14.lean` | OPEN (finite checks through 1500 done, full conjecture open) |
| 15 | Twin Prime conjecture | finite twin-prime checks; latest exhaustive interval 1400..1500 proves exactly (1427,1429), (1451,1453), (1481,1483), and (1487,1489); 500..600 is non-exhaustive in Lean, and 700..800/900..1000 have Python-only observations with no Lean interval theorem | `lean/HCSMath/GoldbachFinite.lean`, `GoldbachExtended.lean`, `GoldbachExtended300.lean`, `GoldbachExtended400.lean`, `GoldbachExtended500.lean`, `GoldbachExtended600.lean`, `GoldbachExtended700.lean`, `GoldbachExtended900.lean`, `GoldbachExtended1100.lean`, `GoldbachExtended1200.lean`, `GoldbachExtended1300.lean`, `GoldbachExtended1400.lean`, `GoldbachExtended1500.lean`, `Wave14.lean` | OPEN (full conjecture open; exhaustive interval 1400..1500 done) |

## In Progress

| # | Problem | Owner | Branch | Status |
|---|---|---|---|---|
| — | (none currently) | — | — | — |

## Open / Not Targeted

| # | Problem | Reason |
|---|---|---|
| — | Millennium Prize Problems | Difficulty 10, not feasible for autonomous system |
| — | Beal Conjecture | Difficulty 9, only finite bounds possible |
| — | Goldbach Conjecture | Difficulty 9, only finite ranges possible |
| — | Twin Prime Conjecture | Difficulty 9, only explicit pairs possible |
| — | abc Conjecture | Difficulty 10, only concrete triples possible |

## Scope Notes

- `solved` = full kernel-checked proof of the EXACT statement, nothing stronger.
- `partial` = finite checks or sub-lemmas. Does NOT solve the full conjecture.
- Finite checks (e.g., Erdős #406 up to n=1152) are honest partial results.
- No novelty claimed — all targets are known published results or open problems
  being partially formalized.
- Statement fidelity records in each Lean file header (per AGENTS.md rule 8).
- P01-P11 (Erdős-Szekeres, Erdos #137 slice, Erdos #406 slice + extension to 1200,
  Schur S(2)=5, Goldbach finite 4..400 + twin primes to 399, Bernoulli's inequality,
  Chebyshev's sum inequality) completed 2026-12-23/24 via Lead + SHWTY 2 (cloud)
  collaboration.
