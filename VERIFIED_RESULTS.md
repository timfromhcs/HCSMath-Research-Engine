# VERIFIED_RESULTS.md

## Erdős #153 structural length lemmas (kernel-checked, 2026-12-30)

`HCSMath.Erdos153Struct` (`lean/HCSMath/Erdos153Struct.lean`, imported from
`HCSMath.lean`) contains three structural lemmas for the list helpers in
`HCSMath.Erdos153Gap`:

| Declaration | Exact proposition | Axioms |
|---|---|---|
| `HCSMath.insertNat_length` | `(insertNat x l).length = l.length + 1` | [propext] |
| `HCSMath.sortNat_length` | `(sortNat l).length = l.length` | [propext] |
| `HCSMath.sortedSumset_length` | `(sortedSumset l).length = (pairSums l).length` | [propext] |

- Local kernel check 2026-12-30: `cd lean && lake build HCSMath.Erdos153Struct`
  completed successfully (exit 0). A `lake env lean --stdin` audit with
  `#print axioms` reported `[propext]` for each declaration. Grep found no
  `sorry`, `admit`, or `sorryAx` in the new file or the `HCSMath.lean` import
  change. This was a targeted build, not a claim of a full local corpus build.
- Scope / non-claims: these are structural properties of `insertNat`, `sortNat`,
  and `sortedSumset`; they do not solve Erdős #153. The full conjecture remains
  **OPEN**. Status: `built_kernel_checked` sub-lemmas, not `refereed`, not
  `prize_eligible`. Novelty: none claimed.
- Corpus impact: three new declarations bring the live count to 659; the v37
  freeze remains unchanged.

## P06 Collatz parity/affine package (kernel-checked, 2026-12-26)

`HCSMath.CollatzAffine` (`lean/HCSMath/CollatzAffine.lean`, imported from
`HCSMath.lean`; SHWTY 2 P06, fidelity record
`research/P06_collatz_affine_record.md`, adopted via Q-V20-12 candidate 1):
extends `HCSMath.Collatz.halfStep` / `parityPrefix` with the exact affine
structure of a fixed-length parity prefix.

| Declaration | Exact proposition (informal) | Axioms |
|---|---|---|
| `HCSMath.Collatz.halfStep_of_even` | even `n` → `halfStep n = n / 2` | none |
| `HCSMath.Collatz.halfStep_of_odd` | odd `n` → `halfStep n = (3n+1)/2` | [propext, Quot.sound] |
| `HCSMath.Collatz.halfStep_pos` | `0 < n` → `0 < halfStep n` | [propext, Quot.sound] |
| `HCSMath.Collatz.iter_pos` | `0 < n` → `0 < iter k n` | [propext, Quot.sound] |
| `HCSMath.Collatz.parityPrefix_length` | `(parityPrefix k n).length = k` | [propext] |
| `HCSMath.Collatz.halfStep_shift_pow` | one-step affine shift by `2^(k+1)·m` | [propext, Quot.sound] |
| `HCSMath.Collatz.iter_affine_shift` | `iter k (n + 2^k·m) = iter k n + 3^(oddCount (parityPrefix k n))·m` | [propext, Quot.sound] |
| `HCSMath.Collatz.iter_27_example` | `iter 5 27 = 71` | none |

- Kernel check 2026-12-26: `cd lean && lake build HCSMath.CollatzAffine`
  → exit 0, 33.8 s, pinned Lean 4.36.0; file has no `sorry`/`admit`; the
  `#print axioms` lines in the file show only allowed axioms (or none).
  CI runs the full build + axiom sweep on the commit.
- Freeze: freeze v37 pins the 535 pre-existing declarations; these 8 are
  additions (allowed unpinned under the G9 rule until the next explicit
  re-hash) → corpus count 543.
- Scope / non-claims (G14): this is an affine identity for Collatz parity
  prefixes; it proves **no** orbit termination or descent. The Collatz
  conjecture remains **OPEN**; status `built_kernel_checked` sub-lemma, not
  `refereed`, not `prize_eligible`. Novelty: none claimed.

## P25 Goldbach 1402..1500 + exhaustive Twin Primes 1400..1500 (kernel-checked, 2026-12-24)

`HCSMath.GoldbachExtended1500`: 50 even numbers 1402..1500 verified;
1500=7+1493. The interval 1400..1500 contains exactly the twin-prime
pairs (1427,1429), (1451,1453), (1481,1483), and (1487,1489); every other
start in the interval is excluded. All three declarations are axiom-free.
Full Goldbach and Twin Prime conjectures remain OPEN.

## P24 Goldbach 1302..1400 + exhaustive Twin Primes 1300..1400 (kernel-checked, 2026-12-24)

`HCSMath.GoldbachExtended1400`: 50 even numbers 1302..1400 verified;
1400=19+1381. The interval 1300..1400 contains exactly the twin-prime
pairs (1301,1303) and (1319,1321); every other start in the interval is excluded.
All three declarations are axiom-free. Full Goldbach and Twin Prime
conjectures remain OPEN.

## P23 Goldbach 1202..1300 + Twin Primes 1200..1300 (kernel-checked, 2026-12-24)

`HCSMath.GoldbachExtended1300`: 50 even numbers 1202..1300 verified; 1300=3+1297;
twin primes (1229,1231), (1277,1279), (1289,1291). All axiom-free.

## P22 Goldbach 1102..1200 + Twin Primes 1100..1200 (kernel-checked, 2026-12-24)

`HCSMath.GoldbachExtended1200`: 50 even numbers 1102..1200 verified; 1200=7+1193;
twin prime (1151,1153). All axiom-free. Full conjectures OPEN.

## P21 Goldbach 1002..1100 + Twin Primes 1000..1100 (kernel-checked, 2026-12-23)

`HCSMath.GoldbachExtended1100`: 50 even numbers 1002..1100 verified; 1100=3+1097;
twin primes (1019,1021), (1031,1033), (1049,1051), (1061,1063), (1091,1093). All axiom-free.

## P20 Goldbach 902..1000 (kernel-checked, 2026-12-23)

`HCSMath.GoldbachExtended1000`: 50 even numbers 902..1000 verified; 1000=3+997.
All axiom-free. No Lean twin-prime interval theorem is claimed for 900..1000; Python-only recomputation found no pairs. Full conjectures OPEN.

## P19 Cauchy-Schwarz for 5 terms (kernel-checked, 2026-12-23)

`HCSMath.CauchySchwarz5`: (∑aᵢbᵢ)² ≤ (∑aᵢ²)(∑bᵢ²) for 5 terms.
Lagrange identity proof (10 squares). Axioms: [propext, Classical.choice, Quot.sound].

## P18 Goldbach 802..900 + Twin Primes 800..900 (kernel-checked, 2026-12-23)

`HCSMath.GoldbachExtended900`: 50 even numbers 802..900 verified; 900=13+887;
twin primes (809,811), (821,823), (827,829), (857,859), (881,883). All axiom-free.

## P17 Goldbach 702..800 (kernel-checked, 2026-12-23)

`HCSMath.GoldbachExtended800`: 50 even numbers 702..800 verified; 800=3+797.
All axiom-free. No Lean twin-prime interval theorem is claimed for 700..800; Python-only recomputation found no pairs. Full conjectures OPEN.

## P16 Sum of Squares inequality (kernel-checked, 2026-12-23)

`HCSMath.SumSquares`: a²+b²+c² ≥ ab+bc+ca and a²+b² ≥ 2ab.
Proof via sum-of-squares identity. Axioms: [propext, Classical.choice, Quot.sound].

## P15 Cauchy-Schwarz for 4 terms (kernel-checked, 2026-12-23)

`HCSMath.CauchySchwarz4`: (∑aᵢbᵢ)² ≤ (∑aᵢ²)(∑bᵢ²) for 4 terms.
Lagrange identity proof. Axioms: [propext, Classical.choice, Quot.sound].

## P14 Goldbach 602..700 + Twin Primes 600..700 (kernel-checked, 2026-12-23)

`HCSMath.GoldbachExtended700`: 50 even numbers 602..700 verified; 700=17+683;
twin primes (617,619), (641,643), (659,661). All axiom-free. Full conjectures OPEN.

## P13 Goldbach 502..600 + non-exhaustive Twin Prime witnesses 500..600 (kernel-checked, 2026-12-23)

`HCSMath.GoldbachExtended600`: 50 even numbers 502..600 verified; 600=7+593;
non-exhaustive Lean twin-prime witnesses (521,523), (569,571). The interval is not classified by this theorem; (599,601) is also a twin-prime pair. All axiom-free. Full conjectures OPEN.

## P12 Goldbach finite verification 402..500 + twin primes 400..500 (kernel-checked, 2026-12-23)

`HCSMath.GoldbachExtended500` extends Goldbach finite verification from 4..400 to
402..500, plus twin primes in 400..500. FINITE CHECKS — full conjectures OPEN.

| Declaration | Proposition | Axioms |
|---|---|---|
| `goldbach_even_402_to_500` | 50 even numbers 402..500 = sum of two primes | none |
| `goldbach_500_explicit` | 500 = 13 + 487, both prime | none |
| `twin_primes_400_to_500` | 3 twin prime pairs: (419,421), (431,433), (461,463) | none |


## P11 Goldbach finite verification 302..400 + twin primes 300..400 (kernel-checked, 2026-12-23)

`HCSMath.GoldbachExtended400` in `lean/HCSMath/GoldbachExtended400.lean` extends
the finite verification of the Goldbach conjecture from 4..300 (P05+P07+P09) to
302..400, plus twin prime pairs in 300..400. These are FINITE CHECKS — both
full conjectures remain **OPEN**.

| Declaration | Exact proposition | Axioms |
|---|---|---|
| `goldbach_even_302_to_400` | All 50 even numbers 302..400 are sums of two primes | none (pure `decide`) |
| `goldbach_400_explicit` | 400 = 3 + 397, both prime | none |
| `twin_primes_300_to_400` | All 2 twin prime pairs (p, p+2) with 300 ≤ p ≤ 399 | none |

- Uses `goldbachCheck` and `twinPrimeCheck` from `GoldbachFinite.lean`.
- `primeCheck` = explicit trial division, agrees with `Nat.Prime` for n ≤ 400.
- Kernel-checked via WSL Ubuntu, Lean 4.36.0, `lake build HCSMath.GoldbachExtended400` exit 0.
- Full Goldbach conjecture: **OPEN**. Full Twin Prime conjecture: **OPEN**.

## P10 Chebyshev's Sum Inequality (kernel-checked, 2026-12-23)

`HCSMath.Chebyshev` in `lean/HCSMath/Chebyshev.lean` kernel-checks
Chebyshev's sum inequality for 2 and 3 elements.

| Declaration | Exact proposition | Axioms |
|---|---|---|
| `chebyshev_two` | a₁≤a₂ ∧ b₁≤b₂ → a₁b₁+a₂b₂ ≥ a₁b₂+a₂b₁ | [propext, Classical.choice, Quot.sound] |
| `chebyshev_two_diff` | a₁≤a₂ ∧ b₁≤b₂ → 0 ≤ (a₂-a₁)(b₂-b₁) | [propext, Classical.choice, Quot.sound] |
| `chebyshev_three` | a₁≤a₂≤a₃ ∧ b₁≤b₂≤b₃ → 3∑aᵢbᵢ ≥ (∑aᵢ)(∑bᵢ) | [propext, Classical.choice, Quot.sound] |

- Source: P. L. Chebyshev (1821–1894).
- Proof: algebraic identity — 3∑aᵢbᵢ - (∑aᵢ)(∑bᵢ) = ∑_{i<j} (aⱼ-aᵢ)(bⱼ-bᵢ) ≥ 0.
- Kernel-checked via WSL Ubuntu, Lean 4.36.0, `lake build HCSMath.Chebyshev` exit 0.
- No novelty claimed — classical theorem.

## P09 Goldbach finite verification 202..300 + twin primes 200..300 (kernel-checked, 2026-12-23)

`HCSMath.GoldbachExtended300` in `lean/HCSMath/GoldbachExtended300.lean` extends
the finite verification of the Goldbach conjecture from 4..200 (P05+P07) to
202..300, plus twin prime pairs in 200..300. These are FINITE CHECKS — both
full conjectures remain **OPEN**.

| Declaration | Exact proposition | Axioms |
|---|---|---|
| `goldbach_even_202_to_300` | All 50 even numbers 202..300 are sums of two primes | none (pure `decide`) |
| `goldbach_300_explicit` | 300 = 7 + 293, both prime | none |
| `twin_primes_200_to_300` | All 4 twin prime pairs (p, p+2) with 200 ≤ p ≤ 299 | none |

- Uses `goldbachCheck` and `twinPrimeCheck` from `GoldbachFinite.lean`.
- `primeCheck` = explicit trial division, agrees with `Nat.Prime` for n ≤ 300.
- Kernel-checked via WSL Ubuntu, Lean 4.36.0, `lake build HCSMath.GoldbachExtended300` exit 0.
- Full Goldbach conjecture: **OPEN**. Full Twin Prime conjecture: **OPEN**.

## P08 Bernoulli's Inequality (kernel-checked, 2026-12-23)

`HCSMath.Bernoulli` in `lean/HCSMath/Bernoulli.lean` kernel-checks
Bernoulli's inequality: for real x ≥ -1 and natural n, (1+x)^n ≥ 1 + n*x.

| Declaration | Exact proposition | Axioms |
|---|---|---|
| `bernoulli_inequality` | ∀ x ≥ -1, n : ℕ, (1+x)^n ≥ 1 + n*x | [propext, Classical.choice, Quot.sound] |
| `bernoulli_inequality_nonneg` | ∀ x ≥ 0, n : ℕ, (1+x)^n ≥ 1 + n*x | [propext, Classical.choice, Quot.sound] |
| `bernoulli_square` | ∀ x ≥ -1, (1+x)^2 ≥ 1 + 2x | [propext, Classical.choice, Quot.sound] |
| `bernoulli_cube` | ∀ x ≥ -1, (1+x)^3 ≥ 1 + 3x | [propext, Classical.choice, Quot.sound] |

- Source: Jacob Bernoulli, Ars Conjectandi (1713); also Pascal (1653).
- Proof: induction on n. No `sorry`/`admit`, no `native_decide`.
- Kernel-checked via WSL Ubuntu, Lean 4.36.0, `lake build HCSMath.Bernoulli` exit 0.
- No novelty claimed — classical theorem.

## P07 Goldbach finite verification 102..200 + twin primes 100..200 (kernel-checked, 2026-12-23)

`HCSMath.GoldbachExtended` in `lean/HCSMath/GoldbachExtended.lean` extends the
finite verification of the Goldbach conjecture from 4..100 (P05) to 102..200,
plus twin prime pairs in 100..200. These are FINITE CHECKS — both full
conjectures remain **OPEN**.

| Declaration | Exact proposition | Axioms |
|---|---|---|
| `goldbach_even_102_to_200` | All 50 even numbers 102..200 are sums of two primes | none (pure `decide`) |
| `goldbach_200_explicit` | 200 = 3 + 197, both prime | none |
| `twin_primes_100_to_200` | All 7 twin prime pairs (p, p+2) with 100 ≤ p ≤ 197 | none |

- Uses `goldbachCheck` and `twinPrimeCheck` from `GoldbachFinite.lean`.
- `primeCheck` = explicit trial division, agrees with `Nat.Prime` for n ≤ 200.
- Kernel-checked via WSL Ubuntu, Lean 4.36.0, `lake build HCSMath.GoldbachExtended` exit 0.
- Full Goldbach conjecture: **OPEN**. Full Twin Prime conjecture: **OPEN**.

## P06 Erdős #406 finite checks extended to n ≤ 1200 (kernel-checked, 2026-12-23)

`HCSMath.Erdos406G` in `lean/HCSMath/Erdos406G.lean` extends the finite
classification of powers of two without ternary digit 2 from n ≤ 1152 to
n ≤ 1200. Erdős Problem #406 remains **OPEN** — these are finite checks only.

| Declaration | Exact proposition | Axioms |
|---|---|---|
| `erdos406_le_1176` | ∀ n ≤ 1176, hasDigit2(2^n)=false ↔ n∈{0,2,8} | [propext, Quot.sound] |
| `erdos406_le_1200` | ∀ n ≤ 1200, hasDigit2(2^n)=false ↔ n∈{0,2,8} | [propext, Quot.sound] |

- Build time: 95s in WSL Ubuntu, Lean 4.36.0.
- No `sorry`/`admit`, no `native_decide`.
- Full Erdős #406 conjecture: **OPEN** (finite check 0..1200 done).

## P05 Goldbach finite verification 4..100 (kernel-checked, 2026-12-23)

`HCSMath.GoldbachFinite` in `lean/HCSMath/GoldbachFinite.lean` kernel-checks
finite verification of the Goldbach conjecture for all even numbers 4..100,
plus twin prime pairs up to 100. These are FINITE CHECKS, not proofs of the
full conjectures (both remain OPEN).

| Declaration | Exact proposition | Axioms |
|---|---|---|
| `goldbach_even_4_to_100` | All 49 even numbers 4..100 are sums of two primes | none (pure `decide`) |
| `goldbach_100_explicit` | 100 = 47 + 53, both prime | none |
| `twin_primes_up_to_100` | All 8 twin prime pairs (p, p+2) with p ≤ 97 | none |
| `collatz_reach_27_extends` | Collatz orbit of 27 reaches 1 within 120 steps | none |

- `primeCheck` is explicit trial division (from Wave14), not `Nat.Prime`.
  For numbers ≤ 100, trial division and `Nat.Prime` agree.
- Kernel-checked via WSL Ubuntu, Lean 4.36.0, `lake build HCSMath.GoldbachFinite` exit 0.
- No `sorry`/`admit`, no `native_decide`. All theorems are axiom-free.
- Full Goldbach conjecture: **OPEN**. Full Twin Prime conjecture: **OPEN**.

## P04 Schur S(2) = 5 (kernel-checked, 2026-12-23)

`HCSMath.SchurS2` in `lean/HCSMath/SchurS2.lean` kernel-checks the Schur number
S(2) = 5: every 2-coloring of {1..5} has a monochromatic x+y=z triple, and
there exists a 2-coloring of {1..4} without one (sharpness).

| Declaration | Exact proposition | Axioms |
|---|---|---|
| `schur_s2_lower` | `∀ i : Fin 32, hasMonoSchurTripleBool (decodeColoring5 i)` | [propext, Classical.choice, Quot.sound] |
| `schur_s2_upper` | `∃ c : Coloring 4, ¬ hasMonoSchurTripleBool c` | [propext, Classical.choice, Quot.sound] |
| `schur_s2_eq_5` | conjunction of both bounds | [propext, Classical.choice, Quot.sound] |

- Encoding: all 32 colorings of {1..5} encoded as `Fin 32` via bit manipulation
  (`decodeColoring5`), enabling `decide` computation.
- Kernel-checked via WSL Ubuntu, Lean 4.36.0, `lake build HCSMath.SchurS2` exit 0.
- No `sorry`/`admit`, no `native_decide`.
- Receipt: `research/P04_schur_s2_receipt.md`.

## P01 Erdős–Szekeres theorem (full proof, kernel-checked, 2026-12-23)

`HCSMath.ErdosSzekeres` in `lean/HCSMath/ErdosSzekeres.lean` contains the full
proof of the Erdős–Szekeres theorem on monotone subsequences by SHWTY 2 (cloud),
merged via PR #9.

| Declaration | Exact proposition | Axioms |
|---|---|---|
| `erdos_szekeres_list` | List version: any sequence of ≥ (r−1)(s−1)+1 distinct elements has an increasing subsequence of length r or decreasing of length s | [propext, Classical.choice, Quot.sound] |
| `erdos_szekeres_real` | Real version for `ℝ` | [propext, Classical.choice, Quot.sound] |

- Mathlib duplicate: `Theorems100.erdos_szekeres` exists but this is an
  independent core-Lean proof (no Mathlib Archive import).
- Kernel-checked via WSL Ubuntu, Lean 4.36.0.

## Q-V17-52 Erdős–Szekeres definitions (kernel-checked, 2026-12-23) — SUPERSEDED

> **Superseded 2026-12-25:** this section records the pre-PR #9 state of
> `lean/HCSMath/ErdosSzekeres.lean`. The full proof (`erdos_szekeres_list`,
> `erdos_szekeres_real`) is kernel-checked and verified — see the
> "P01 Erdős–Szekeres theorem (full proof)" section above; both declarations
> are pinned in freeze v37. The `erdos_szekeres_list_statement` def and the
> BLOCKED status below no longer reflect the current file (the def no longer
> exists; both proofs are `theorem`s). Approaches (a)/(b) were formally
> superseded in `FAILED_APPROACHES.md` (2026-12-25 entry). Kept for history
> only — do not read the status lines below as current.

`HCSMath.ErdosSzekeres` in `lean/HCSMath/ErdosSzekeres.lean` kernel-checks
foundational definitions for the Erdős–Szekeres theorem on monotone
subsequences. The full theorem is NOT proved (see FAILED_APPROACHES.md).

| Declaration | Exact proposition | Status |
|---|---|---|
| `StrictlyIncreasing` | `List α → Prop` (strictly increasing predicate) | defined, kernel-checked |
| `StrictlyDecreasing` | `List α → Prop` (strictly decreasing predicate) | defined, kernel-checked |
| `listLength` | `List α → Nat` (equals `List.length`) | defined, kernel-checked |
| `listLength_eq_length` | `∀ l, listLength l = l.length` | proved, kernel-checked |
| `strictlyIncreasing_nil` | `StrictlyIncreasing []` | proved, kernel-checked |
| `strictlyDecreasing_nil` | `StrictlyDecreasing []` | proved, kernel-checked |
| `strictlyIncreasing_singleton` | `∀ a, StrictlyIncreasing [a]` | proved, kernel-checked |
| `strictlyDecreasing_singleton` | `∀ a, StrictlyDecreasing [a]` | proved, kernel-checked |
| `strictlyIncreasing_head_lt` | `StrictlyIncreasing (a::b::l) → a < b` | proved, kernel-checked |
| `strictlyDecreasing_head_lt` | `StrictlyDecreasing (a::b::l) → b < a` | proved, kernel-checked |
| `strictlyIncreasing_tail` | `StrictlyIncreasing (a::l) → StrictlyIncreasing l` | proved, kernel-checked |
| `strictlyDecreasing_tail` | `StrictlyDecreasing (a::l) → StrictlyDecreasing l` | proved, kernel-checked |
| `erdos_szekeres_list_statement` | Statement of Erdős–Szekeres (as `def`, NOT a `theorem`) | statement only, NOT proved |

- Kernel-checked via WSL Ubuntu, Lean 4.36.0, `lean HCSMath/ErdosSzekeres.lean` exit 0.
- No `sorry`/`admit`, no Mathlib imports (core Lean only).
- **Mathlib duplicate**: `Theorems100.erdos_szekeres` already exists in Mathlib
  (`Archive/Wiedijk100Theorems/AscendingDescendingSequences.lean`).
- Full Erdős–Szekeres theorem proof: **BLOCKED** (see FAILED_APPROACHES.md).
  Approach (a) (derive from Mathlib `Theorems100.erdos_szekeres`) attempted:
  core application compiles but full Finset→List conversion chain too complex.
  Approach (b) (independent pigeonhole) not tried.
- Receipt: `research/Q-V17-52_receipt.md`.
- No novelty claimed — formalization of a known published result (Category B).

## Q-V17-44 Category C Benchmark — Refutation of "n²+n+1 never powerful" (2026-12-23)

`HCSMath.BenchmarkC1` in `lean/HCSMath/BenchmarkC1.lean` kernel-checks the
refutation of the agent-formulated conjecture "For all n ≥ 1, n² + n + 1 is
not a powerful number." Counterexample: n = 18, since 18² + 18 + 1 = 343 = 7³,
and 343 is powerful (prime factor 7 with exponent 3 ≥ 2).

| Theorem | Exact proposition | Axioms |
|---|---|---|
| `benchmarkC1_counterexample_val` | `18 * 18 + 18 + 1 = 343` | none |
| `benchmarkC1_343_eq_7_cubed` | `343 = 7 * 7 * 7` | none |
| `benchmarkC1_343_powerful` | `PowerfulByPrimes 343` | `[propext, Classical.choice, Quot.sound]` |
| `benchmarkC1_refutation` | `¬ (∀ n, 1 ≤ n → ¬ PowerfulByPrimes (n*n + n + 1))` | `[propext, Classical.choice, Quot.sound]` |

- Kernel-checked via WSL Ubuntu, Lean 4.36.0, `lake build HCSMath.BenchmarkC1` exit 0.
- No `sorry`/`admit`, no `native_decide` (only `decide`).
- File SHA-256: `c8f11fb457d8fee7ab01cfc6634d8a209a40b946e2b1007e924d6b1658de0e46`
- Receipt: `research/Q-V17-44_receipt.md`
- No novelty claimed — agent-formulated Category C test case.
- Independent audit (G3): **PASS** by SHWTY audit session dbb2d78 on `e72edd7` (2026-12-23).
  CI green, axioms verified, freeze v9 consistent, no name collisions.

## Collatz parity prefix - local kernel check 2026-12-19

`HCSMath.Collatz.parityPrefix_shift` states
`∀ k n m : Nat, parityPrefix k (n + 2 ^ k * m) = parityPrefix k n`.
The definition records the first k parities of the halved Collatz map. Lean
4.36.0 accepted this auxiliary lemma with `[propext, Quot.sound]`. It does
not prove orbit termination or the Collatz conjecture. Full CI and independent
review remain pending. The proof follows SHWTY's R11 sketch.

## Length-46 Powerful certificate - local kernel check 2026-12-19

`HCSMath.not_powerful_length_46` in `lean/HCSMath/PowerfulFinite46.lean`
states `∀ i : Fin 180, ¬ PowerfulByPrimes (consecutiveProduct (i.val + 1) 46)`.
Lean 4.36.0 accepted the file with the project imports. Both
`witness46_valid` and `not_powerful_length_46` report
`[propext, Classical.choice, Quot.sound]`. Full CI and independent review
remain pending for this follow-up. The unrestricted problem is unverified.

## Length-47 Powerful certificate — local kernel check 2026-12-19

`HCSMath.not_powerful_length_47` in `lean/HCSMath/PowerfulFinite47.lean`
states `∀ i : Fin 180, ¬ PowerfulByPrimes (consecutiveProduct (i.val + 1) 47)`.
Lean 4.36.0 accepted the file in 93.6 seconds with the project imports.
`witness47_valid` and `not_powerful_length_47` each report
`[propext, Classical.choice, Quot.sound]`. Full CI and independent review for
this follow-up slice remain pending. The unrestricted problem is unverified.

Only results whose **exact stated proposition** was accepted by the
Lean kernel, in a file with no `sorry`/`admit` and no `sorryAx` in
`#print axioms`, belong in the verified table. Everything else goes
in the pending table and must not be described as verified.

## Interpretation of the #137 finite checks — 2026-12-19

The exact Boolean propositions in `Erdos137.lean` retain their kernel
status. The inference from `!isPowerfulFast` to mathematical
non-powerfulness is `pending_verification` for inputs outside the intended
range. `isPowerfulFast` can return false on budget exhaustion. See
`research/POWERFUL_PREDICATE_AUDIT_2026-12-19.md` for the counterexample
and independent finite checks. No full #137 solution is claimed.

`PowerfulPredicateAudit.lean` was checked with Lean 4.36.0 on 2026-12-19.
`powerfulFast_budget_example` proves `isPowerfulFast (223 ^ 2) = false`
without axioms. `divisors_223` proves the stated divisor classification.
`prime_square_powerful_example` proves its square-divisibility conclusion
under the explicit multiplicative divisibility assumption in the file.
Those two use `propext` and `Quot.sound`. `product_1_48_simple_divisor`
proves that 47 divides `consecutiveProduct 1 48` and its square does not,
using `propext`. `divisors_47` classifies the divisors of 47 and uses
`propext` and `Quot.sound`. Independent review remains pending. The exact
propositions and command are recorded in `RESEARCH_LOG.md` and the file.

`PowerfulCertificates.lean` proves the prime-divisor criterion and the
modular-fold identity. `PowerfulFinite48.lean` proves
`∀ i : Fin 180, ¬ PowerfulByPrimes (consecutiveProduct (i.val + 1) 48)`.
`PowerfulFinite49.lean` proves the same exact statement for length 49
(kernel-checked 2026-12-20, `lake build HCSMath.PowerfulFinite49` exit 0;
axioms only `propext`, `Classical.choice`, `Quot.sound`). Lengths ≥ 50
remain pending; the general Erdős #137 question (all lengths ≥ 3, all
starts) is not proved by either finite certificate.
Lean 4.36.0 accepted both files on 2026-12-19. The latter proof uses
`propext`, `Classical.choice` and `Quot.sound`. Other lengths remain
pending except for the length-46 and length-47 follow-ups recorded above. Independent review
is pending.

## Formally verified (kernel-checked)

Check record (Wave 2):

- Date (UTC): 2026-12-15T11:42:25Z
- Toolchain: `Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)`
  (elan 4.5.0, installed 2026-12-15 into `~/.elan`; Lake 5.0.0-src)
- Command (repository root): `lean lean/HCSMath/Basic.lean`
- Output: *(none)* — exit code 0. No errors, no warnings.
- File SHA256: `lean/HCSMath/Basic.lean` =
  `6acd47254a79182ffba5614c4308a987e0e4db220cfdae30722062cb7eb91400`
- Axiom audit: `HCSMath/AxiomAudit.lean` run against the compiled
  `HCSMath.Basic` olean (`LEAN_PATH` pointing at the olean dir),
  exit code 0. Output summary: 11 theorems depend on no axioms;
  `mul_assoc_nat` depends on `[propext]`;
  `add_self_eq_two_mul_nat` depends on `[propext, Quot.sound]`.
  No `sorryAx` anywhere.
- Novelty: **none claimed.** These are elementary, well-known facts
  about natural numbers, restated to smoke-test the pipeline.

| Theorem | Exact proposition | File |
|---|---|---|
| `HCSMath.add_comm_nat` | `∀ (a b : Nat), a + b = b + a` | `lean/HCSMath/Basic.lean` |
| `HCSMath.add_assoc_nat` | `∀ (a b c : Nat), a + b + c = a + (b + c)` | `lean/HCSMath/Basic.lean` |
| `HCSMath.zero_add_nat` | `∀ (a : Nat), 0 + a = a` | `lean/HCSMath/Basic.lean` |
| `HCSMath.add_zero_nat` | `∀ (a : Nat), a + 0 = a` | `lean/HCSMath/Basic.lean` |
| `HCSMath.mul_comm_nat` | `∀ (a b : Nat), a * b = b * a` | `lean/HCSMath/Basic.lean` |
| `HCSMath.mul_assoc_nat` | `∀ (a b c : Nat), a * b * c = a * (b * c)` | `lean/HCSMath/Basic.lean` |
| `HCSMath.one_mul_nat` | `∀ (a : Nat), 1 * a = a` | `lean/HCSMath/Basic.lean` |
| `HCSMath.mul_one_nat` | `∀ (a : Nat), a * 1 = a` | `lean/HCSMath/Basic.lean` |
| `HCSMath.dvd_refl_nat` | `∀ (a : Nat), a ∣ a` | `lean/HCSMath/Basic.lean` |
| `HCSMath.add_self_eq_two_mul_nat` | `∀ (a : Nat), a + a = 2 * a` | `lean/HCSMath/Basic.lean` |
| `HCSMath.le_refl_nat` | `∀ (a : Nat), a ≤ a` | `lean/HCSMath/Basic.lean` |
| `HCSMath.lt_succ_self_nat` | `∀ (a : Nat), a < a + 1` | `lean/HCSMath/Basic.lean` |
| `HCSMath.add_le_add_nat` | `∀ {a b c d : Nat}, a ≤ b → c ≤ d → a + c ≤ b + d` | `lean/HCSMath/Basic.lean` |

## Wave 5 formally verified (kernel-checked, 2026-12-15)

- Command: `lean lean/HCSMath/Wave5.lean` exit 0, Lean 4.36.0, core Lean only (no Mathlib).
- Axiom audit: 20 theorems, no `sorryAx`; axioms only `propext`, `Quot.sound`, or none.
- File SHA256: `e96cd82488a9f09c21eb641f91e9d1e438c9112638f57536a1ae098998e92048`
- Novelty: **none claimed** — known elementary mathematics (sum formulas, divisibility, inequalities, lists), first real formalization target chosen autonomously under endless-work authorization.
- Total kernel-checked corpus: **33 theorems** (13 Basic + 20 Wave5).

| `HCSMath.two_mul_sumTo` | `∀ n, 2 * sumTo n = n * (n + 1)` | `lean/HCSMath/Wave5.lean` |
| `HCSMath.sumOdd_eq_mul_self` | `∀ n, sumOdd n = n * n` | `lean/HCSMath/Wave5.lean` |
| `HCSMath.fact_pos` | `∀ n, 0 < fact n` | `lean/HCSMath/Wave5.lean` |
| `HCSMath.pow_add_nat` | `∀ a m n, a ^ (m + n) = a ^ m * a ^ n` | `lean/HCSMath/Wave5.lean` |
| `HCSMath.mul_pow_nat` | `∀ a b n, (a * b) ^ n = a ^ n * b ^ n` | `lean/HCSMath/Wave5.lean` |
| `HCSMath.dvd_trans_nat` | `∀ {a b c}, a ∣ b → b ∣ c → a ∣ c` | `lean/HCSMath/Wave5.lean` |
| `HCSMath.dvd_add_nat` | `∀ {a b c}, a ∣ b → a ∣ c → a ∣ b + c` | `lean/HCSMath/Wave5.lean` |
| `HCSMath.dvd_mul_of_dvd_left_nat` | `∀ {a b} (c), a ∣ b → a ∣ b * c` | `lean/HCSMath/Wave5.lean` |
| `HCSMath.gcd_dvd_add_nat` | `∀ a b, Nat.gcd a b ∣ a + b` | `lean/HCSMath/Wave5.lean` |
| `HCSMath.mod_two_eq_zero_or_one` | `∀ n, n % 2 = 0 ∨ n % 2 = 1` | `lean/HCSMath/Wave5.lean` |
| `HCSMath.mul_le_mul_nat` | `∀ {a b c d}, a ≤ b → c ≤ d → a * c ≤ b * d` | `lean/HCSMath/Wave5.lean` |
| `HCSMath.lt_add_of_pos_nat` | `∀ {a b}, 0 < b → a < a + b` | `lean/HCSMath/Wave5.lean` |
| `HCSMath.sub_add_cancel_nat` | `∀ {m n}, m ≤ n → n - m + m = n` | `lean/HCSMath/Wave5.lean` |
| `HCSMath.int_mul_self_nonneg` | `∀ a : Int, 0 ≤ a * a` | `lean/HCSMath/Wave5.lean` |
| `HCSMath.length_append_wave5` | `∀ l₁ l₂, (l₁ ++ l₂).length = l₁.length + l₂.length` | `lean/HCSMath/Wave5.lean` |
| `HCSMath.length_reverse_wave5` | `∀ l, l.reverse.length = l.length` | `lean/HCSMath/Wave5.lean` |
| `HCSMath.reverse_append_wave5` | `∀ l₁ l₂, (l₁ ++ l₂).reverse = l₂.reverse ++ l₁.reverse` | `lean/HCSMath/Wave5.lean` |
| `HCSMath.length_map_wave5` | `∀ f l, (l.map f).length = l.length` | `lean/HCSMath/Wave5.lean` |
| `HCSMath.listSum_append` | `∀ l₁ l₂, listSum (l₁ ++ l₂) = listSum l₁ + listSum l₂` | `lean/HCSMath/Wave5.lean` |
| `HCSMath.listSum_reverse` | `∀ l, listSum l.reverse = listSum l` | `lean/HCSMath/Wave5.lean` |

## Pending verification (NOT verified)

No local Mathlib clone/build was performed in Wave 2. The following
become verified only after CI (or a local `cd lean && lake exe cache
get && lake build`) kernel-checks the file and the axiom audit output
at the end of the file is recorded here.

| Theorem | Exact proposition | File | Status |
|---|---|---|---|
| `HCSMath.prime_two` | `Nat.Prime 2` | `lean/HCSMath/MathlibExamples.lean` | `formally_verified` (CI axiom readout, see Wave 7) |
| `HCSMath.prime_three` | `Nat.Prime 3` | `lean/HCSMath/MathlibExamples.lean` | `formally_verified` (CI axiom readout, see Wave 7) |
| `HCSMath.prime_five` | `Nat.Prime 5` | `lean/HCSMath/MathlibExamples.lean` | `formally_verified` (CI axiom readout, see Wave 7) |
| `HCSMath.even_add_even` | `∀ {a b : Nat}, Even a → Even b → Even (a + b)` | `lean/HCSMath/MathlibExamples.lean` | `formally_verified` (CI axiom readout, see Wave 7) |

## Wave 6 + Mathlib CI (2026-12-15)

- Wave6: 12 core-Lean theorems in `lean/HCSMath/Wave6.lean`
  kernel-checked locally, Lean 4.36.0, exit 0, axiom audit clean
  (only propext/Quot.sound or none, no placeholder axiom).
  Core corpus total: 45 theorems (Basic 13 + Wave5 20 + Wave6 12).
- Mathlib pin verified in CI: GitHub Actions run 49534107621,
  Lean build job success 2026-12-15T11:57:04Z (`lake exe cache get`
  + `lake build`, Mathlib v4.36.0, Lean v4.36.0). The 4
  MathlibExamples theorems were therefore kernel-checked by CI
  lake build; their `#print axioms` output is in the CI log and was
  not independently re-read in this round, so they are recorded as
  CI-built, pending independent axiom-audit readout.

## Wave 7 + Mathlib axiom readout (2026-12-15T12:05:40Z)

- Mathlib axiom readout independently retrieved from CI log:
  run 49534107621, Lean job 152505765848, via
  custom.github-write `ci-log` command (signed log URL fetched
  without credential, URL not recorded). Lines:
  `prime_two/prime_three/prime_five` depend on
  [propext, Classical.choice, Quot.sound];
  `even_add_even` depends on [propext]. No placeholder axiom.
  The 4 MathlibExamples theorems are therefore
  **formally_verified** for their exact propositions.
- Wave7: 14 core-Lean theorems in `lean/HCSMath/Wave7.lean`
  kernel-checked locally, Lean 4.36.0, exit 0, axiom audit clean
  (only propext/Quot.sound or none). Prior art: standard Nat/List
  lemmas; no novelty claimed.
- Corpus total: 59 core theorems (13+20+12+14) + 4 Mathlib =
  63 formally verified exact propositions.
- Python: 69/69 tests (translator >=/> canonicalisation +5).

## Wave 8 (2026-12-15T12:10:14Z)

- Wave8: 12 core-Lean theorems in `lean/HCSMath/Wave8.lean`
  kernel-checked locally, Lean 4.36.0, exit 0, axiom audit clean
  (only propext/Quot.sound or none, no placeholder axiom).
  Prior art: standard Nat/List/Bool/Int lemmas; no novelty claimed.
- Corpus total: 71 core theorems (59+12) + 4 Mathlib =
  75 formally verified exact propositions.
- Wave7 CI run 49536186078 success; v0.1.1 auto-released
  2026-12-15T12:08:17Z.

## Wave 9 (2026-12-15T12:13:02Z)

- Wave9: 12 core-Lean theorems in `lean/HCSMath/Wave9.lean`
  kernel-checked locally, Lean 4.36.0, exit 0, axiom audit clean
  (only propext/Quot.sound or none, no placeholder axiom).
  Prior art: standard Nat/List/Bool/Int lemmas; no novelty claimed.
- Corpus total: 83 core theorems (71+12) + 4 Mathlib =
  87 formally verified exact propositions.

## Wave 10 (2026-12-15T12:17:28Z)

- Wave10: 12 core-Lean theorems in `lean/HCSMath/Wave10.lean`
  kernel-checked locally, Lean 4.36.0, exit 0, axiom audit clean
  (only propext/Quot.sound or none, no placeholder axiom).
  Prior art: standard Nat/List/Bool/Int lemmas; no novelty claimed.
- Corpus total: 95 core theorems (83+12) + 4 Mathlib =
  99 formally verified exact propositions.

## Wave 11 (2026-12-15T12:20:50Z)

- Wave11: 12 core-Lean theorems in `lean/HCSMath/Wave11.lean`
  kernel-checked locally, Lean 4.36.0, exit 0, axiom audit clean
  (only propext/Quot.sound or none, no placeholder axiom).
  Prior art: standard Nat/Bool/Int/Option/Prod lemmas; no novelty claimed.
- Corpus total: 107 core theorems (95+12) + 4 Mathlib =
  111 formally verified exact propositions.

## Wave 12 (2026-12-15T12:24:57Z)

- Wave12: 12 core-Lean theorems in `lean/HCSMath/Wave12.lean`
  kernel-checked locally, Lean 4.36.0, exit 0, axiom audit clean
  (only propext/Quot.sound or none, no placeholder axiom).
  Prior art: standard Nat/Bool/Int/Option lemmas; no novelty claimed.
- Corpus total: 119 core theorems (107+12) + 4 Mathlib =
  123 formally verified exact propositions.

## Wave 13 (2026-12-15T12:28:07Z)

- Wave13: 12 core-Lean theorems in `lean/HCSMath/Wave13.lean`
  kernel-checked locally, Lean 4.36.0, exit 0, axiom audit clean
  (only propext/Quot.sound or none, no placeholder axiom).
  Prior art: standard Nat/Bool/Int/Option/List lemmas; no novelty claimed.
- Corpus total: 131 core theorems (119+12) + 4 Mathlib =
  135 formally verified exact propositions.

## Wave 14 (2026-12-15T12:30:13Z)
- Wave14: 12 core-Lean theorems in lean/HCSMath/Wave14.lean
  kernel-checked locally, Lean 4.36.0, exit 0, axiom audit clean
  (propext/Quot.sound or none, no placeholder axiom).
- Big-problem partials: Collatz even/odd step + orbit 27, Goldbach
  100 and even 4..20 finite check, twin pair 11/13, Beal example.
  Exact sub-statements only; no big problem solved, no novelty.
- Corpus total: 143 core + 4 Mathlib = 147 formally verified.

## Wave 15 (2026-12-15T12:34:39Z)
- Wave15: 12 core-Lean theorems in lean/HCSMath/Wave15.lean
  kernel-checked locally, Lean 4.36.0, exit 0, axiom audit clean
  (none, or propext/Quot.sound/Classical.choice; no placeholder axiom).
- Big-problem partials deepened (Collatz 1..50, Goldbach 4..50 and
  1000, twin pairs, bounded Beal box, prime gap 113..127) plus
  adversarial traps 91/221. Exact sub-statements only; no big
  problem solved, no novelty claimed.
- Corpus total: 155 core + 4 Mathlib = 159 formally verified.

## AM-GM two-variable (Lead, 2026-12-15T13:14Z)
- `HCSMath.four_mul_le_add_sq` and `HCSMath.ratio_add_ratio_ge_two`
  in lean/HCSMath/AmGm.lean, kernel-checked by CI run 49548076915
  (Lean 4.36.0, `lake build` exit 0), axiom audit clean for both:
  [propext, Classical.choice, Quot.sound], no placeholder axiom.
- Classical textbook inequalities (AM-GM corollaries), source
  fidelity recorded in RESEARCH_LOG.md 2026-12-15. No novelty.
- Corpus total: 161 formally verified declarations.

## AM-GM product + reciprocal forms (Lead, 2026-12-15T13:21Z)
- `HCSMath.four_mul_le_one_add_sq_mul` and
  `HCSMath.four_div_le_inv_add_inv` in lean/HCSMath/AmGm.lean,
  kernel-checked by CI run 49549398377 (Lean 4.36.0, lake build
  exit 0), axiom audit clean for both:
  [propext, Classical.choice, Quot.sound], no placeholder axiom.
  (First attempt 49548966943 failed: heq needed ring after
  field_simp — recorded, fixed in faa6109.)
- Sources verbatim in RESEARCH_LOG.md addendum (Brilliant wiki,
  checked 2026-12-15). No novelty claimed.
- Corpus total: 163 formally verified declarations.

## AM-GM product forms (Lead, 2026-12-15T13:26Z)
- `HCSMath.eight_mul_le_prod_add` and
  `HCSMath.add_sq_le_one_add_sq_mul` in lean/HCSMath/AmGm.lean,
  kernel-checked by CI run 49550562043 (Lean 4.36.0, lake build
  exit 0, first attempt), axiom audit clean for both:
  [propext, Classical.choice, Quot.sound], no placeholder axiom.
- Classical inequalities, sources in RESEARCH_LOG.md addendum 2.
  No novelty claimed.
- Corpus total: 165 formally verified declarations.

## Titu's lemma, two terms (Lead, 2026-12-15T13:44Z)
- `HCSMath.sq_div_add_sq_div_ge` in lean/HCSMath/AmGm.lean
  (Engel form of Cauchy-Schwarz, n=2 specialization only),
  kernel-checked by CI run 49554110480 (Lean 4.36.0, lake build
  exit 0, first attempt), axiom audit clean:
  [propext, Classical.choice, Quot.sound], no placeholder axiom.
- General n-term statement recorded in RESEARCH_LOG.md addendum 3
  (Brilliant, checked 2026-12-15) but NOT claimed/formalized.
- Corpus total: 166 formally verified declarations.

## Titu three-term + Nesbitt (Lead, 2026-12-15T13:48Z)
- `HCSMath.sq_div_add_sq_div_add_sq_div_ge` and `HCSMath.nesbitt`
  in lean/HCSMath/AmGm.lean, kernel-checked by CI run 49554698812
  (Lean 4.36.0, lake build exit 0, first attempt), axiom audit
  clean for both: [propext, Classical.choice, Quot.sound].
- Sources verbatim in RESEARCH_LOG.md addendum 4 (Brilliant
  Titu's Lemma page incl. Nesbitt section, checked 2026-12-15).
  No novelty claimed.
- Corpus total: 168 formally verified declarations.

## Imo2010P4 power of point (Helper shwty, reviewed by Lead, 2026-12-15)
- `HCSMath.imo2010P4_power_of_point` in
  lean/HCSMath/Imo2010P4Complex.lean: exact proposition
  `Imo2010P4PowerOfPoint` (tangent-secant power identity in the
  complex unit-circle model), kernel-checked by CI run 49554979408
  Lean build job (exit 0), axiom audit:
  [propext, Classical.choice, Quot.sound], no placeholder axiom.
  Python jobs of that branch run failed only on a stale theorem
  recount (165 vs 166, fixed by the merge recount below).
- This proves ONE algebraic step of the complex-model route.
  It does NOT prove Imo2010P4Statement, Imo2010P4ComplexStatement,
  or IMO 2010 Problem 4. No novelty claimed.
- Corpus total: 169 formally verified declarations.

## AM-GM sqrt form (Lead, 2026-12-15T13:54Z)
- `HCSMath.geom_mean_le_arith_mean_two` in lean/HCSMath/AmGm.lean:
  classical two-variable AM-GM sqrt(a*b) <= (a+b)/2 for a,b >= 0,
  kernel-checked by CI run 49555818177 (Lean 4.36.0, lake build
  exit 0, first attempt), axiom audit clean:
  [propext, Classical.choice, Quot.sound], no placeholder axiom.
- Source in RESEARCH_LOG.md addendum 5 (Brilliant AM-GM page,
  checked 2026-12-15). No novelty claimed.
- Corpus total: 170 formally verified declarations.

## Harmonic-geometric mean inequality (Lead, 2026-12-15T14:05Z)
- `HCSMath.harmonic_mean_le_geom_mean_two` in
  lean/HCSMath/AmGm.lean: 2ab/(a+b) <= sqrt(ab) for positive
  reals, completing the HM-GM-AM chain with
  geom_mean_le_arith_mean_two. Kernel-checked by CI run
  49558228518 (Lean 4.36.0, lake build exit 0, first attempt),
  axiom audit clean: [propext, Classical.choice, Quot.sound].
- Classical inequality, no novelty claimed.
- Corpus total: 171 formally verified declarations.

## Cauchy-Schwarz two terms (Lead, 2026-12-15T14:08Z)
- `HCSMath.cauchy_schwarz_two` in lean/HCSMath/AmGm.lean,
  kernel-checked by CI run 49558878299 (Lean 4.36.0, lake build
  exit 0, first attempt), axiom audit clean:
  [propext, Classical.choice, Quot.sound], no placeholder axiom.
- Classical inequality via Lagrange identity; source verbatim in
  RESEARCH_LOG.md addendum 6 (Brilliant, checked 2026-12-15).
  General finite-sum form NOT claimed. No novelty claimed.
- Corpus total: 172 formally verified declarations.

## Cauchy-Schwarz three terms + AM-GM equality (Lead, 2026-12-15T14:14Z)
- `HCSMath.cauchy_schwarz_three` and
  `HCSMath.geom_mean_eq_arith_iff` in lean/HCSMath/AmGm.lean,
  kernel-checked by CI run 49559965674 (Lean 4.36.0, lake build
  exit 0; first attempt 49559490741 failed on a rewrite pattern in
  the equality reverse direction, fixed by subst in e1bd2b1),
  axiom audit clean for both:
  [propext, Classical.choice, Quot.sound].
- Sources in RESEARCH_LOG.md addenda 6-7 (Brilliant, checked
  2026-12-15). General finite-sum forms NOT claimed.
- Corpus total: 174 formally verified declarations.

## Quadratic-arithmetic mean (Lead, 2026-12-15T14:18Z)
- `HCSMath.arith_le_quadratic_mean_two` in lean/HCSMath/AmGm.lean:
  (a+b)/2 <= sqrt((a^2+b^2)/2) for all reals, kernel-checked by
  CI run 49560710831 (Lean 4.36.0, lake build exit 0, first
  attempt), axiom audit clean:
  [propext, Classical.choice, Quot.sound].
- Classical mean inequality, derivation recorded in
  RESEARCH_LOG.md addendum 8. No novelty claimed.
- Corpus total: 175 formally verified declarations.

## Triangle inequality two terms (Lead, 2026-12-15T14:26Z)
- `HCSMath.sqrt_add_sqrt_ge_sqrt_add_two` in lean/HCSMath/AmGm.lean,
  kernel-checked by CI run 49562537940 (Lean 4.36.0, lake build
  exit 0, first attempt), axiom audit clean:
  [propext, Classical.choice, Quot.sound].
- From cauchy_schwarz_two; source in RESEARCH_LOG.md addendum 9
  (Brilliant Cauchy-Schwarz page, checked 2026-12-15).
  General inner-product form NOT claimed.
- Corpus total: 176 formally verified declarations.

## Imo2010P4 second-intersection formula (Helper, reviewed by Lead)
- `HCSMath.imo2010P4_second_intersection_formula` in
  lean/HCSMath/Imo2010P4Complex.lean, kernel-checked by CI run
  49562036933 Lean job (Lean 4.36.0, lake build), axiom audit
  clean: [propext, Classical.choice, Quot.sound].
- Exact algebraic step only; IMO 2010 Problem 4 itself and the
  Euclidean equivalence bridge remain unproved.
- Corpus total: 177 formally verified declarations.

## Named Nesbitt lemma (Lead, 2026-12-15T14:44Z)
- `HCSMath.sq_sum_three_ge_three_mul_sum_prod` extracted as named
  lemma in lean/HCSMath/AmGm.lean; `nesbitt` refactored to use it.
  Kernel-checked by CI run 49566319170 (Lean 4.36.0, exit 0, first
  attempt), axiom audit clean for both:
  [propext, Classical.choice, Quot.sound].
- Corpus total: 178 formally verified declarations.

## Imo2010P4 step-2(a) transport + signed similarity (Helper)
- `HCSMath.imo2010P4_step2_transport` in
  lean/HCSMath/Imo2010P4Complex.lean: from the power-of-point
  hypotheses plus `||s-c|| = ||s-p||`, `||s-p||^2 =
  -t*(1-t)*||b-a||^2` (exact proposition
  `Imo2010P4Step2Transport`), kernel-checked by CI run
  49566220371 Lean job 152619094466 (Lean 4.36.0, lake build),
  axiom audit clean: [propext, Classical.choice, Quot.sound].
- `HCSMath.imo2010P4_similarity_signed`: separately stated
  corollary `SP^2 = SA*SB` in signed coordinate form
  `||s-p||^2 = (-t*||b-a||)*((1-t)*||b-a||)` (exact proposition
  `Imo2010P4SimilaritySigned`), same CI run/job, axiom audit
  clean: [propext, Classical.choice, Quot.sound].
- Exact algebraic steps only; Imo2010P4ComplexStatement, the
  Euclidean bridge, and IMO 2010 Problem 4 remain unproved.
- Corpus total: 180 formally verified declarations.

## Three-variable equality case (Lead, 2026-12-15T14:53Z)
- `HCSMath.sq_sum_three_eq_iff`: (a+b+c)^2 = 3(ab+bc+ca) iff
  a = b and b = c, in lean/HCSMath/AmGm.lean. Kernel-checked by
  CI run 49568235830 (Lean 4.36.0, lake build exit 0; first
  attempt 49567729731 failed on a pow_eq_zero_iff application,
  fixed via simpa in 45c8b83), axiom audit clean:
  [propext, Classical.choice, Quot.sound].
- Corpus total: 181 formally verified declarations.

## Upper sandwich (Lead, 2026-12-15T14:57Z)
- `HCSMath.sq_sum_le_three_mul_sum_sq` in lean/HCSMath/AmGm.lean:
  (a+b+c)^2 <= 3(a^2+b^2+c^2) for all reals, kernel-checked by
  CI run 49568936291 (Lean 4.36.0, lake build exit 0, first
  attempt), axiom audit clean:
  [propext, Classical.choice, Quot.sound].
- Corpus total: 182 formally verified declarations.

## Brahmagupta-Fibonacci identity (Lead, 2026-12-15T15:01Z)
- `HCSMath.brahmagupta_fibonacci_identity` in lean/HCSMath/AmGm.lean:
  (a^2+b^2)(c^2+d^2) = (ac-bd)^2 + (ad+bc)^2 for all reals,
  kernel-checked by CI run 49569789871 (Lean 4.36.0, lake build
  exit 0, first attempt), axiom audit clean:
  [propext, Classical.choice, Quot.sound].
- Corpus total: 183 formally verified declarations.

## Imo2010P4 chord uniqueness (Helper, reviewed by Lead)
- `HCSMath.imo2010P4_second_intersection_unique` in
  lean/HCSMath/Imo2010P4Complex.lean, kernel-checked by CI run
  49569617451 Lean job (Lean 4.36.0, lake build success), axiom
  audit clean: [propext, Classical.choice, Quot.sound].
  Python jobs of that run failed only on the stale recount on the
  helper branch base, fixed by this merge recount (184).
- Chord-uniqueness bridge step only; Imo2010P4ComplexStatement,
  the Euclidean bridge, and IMO 2010 Problem 4 remain unproved.
- Corpus total: 184 formally verified declarations.

## AM-GM three cubes (Lead, 2026-12-15T15:05Z)
- `HCSMath.three_mul_le_sum_cubes` in lean/HCSMath/AmGm.lean:
  3abc <= a^3+b^3+c^3 for nonnegative reals, via the factorization
  (a+b+c)(a^2+b^2+c^2-ab-bc-ca) >= 0. Kernel-checked by CI run
  49570670164 (Lean 4.36.0, lake build exit 0, first attempt),
  axiom audit clean: [propext, Classical.choice, Quot.sound].
- Corpus total: 185 formally verified declarations.

## Squared arithmetic mean (Lead, 2026-12-15T15:23Z)
- `HCSMath.sq_arith_mean_le_mean_sq_two` in lean/HCSMath/AmGm.lean:
  ((a+b)/2)^2 <= (a^2+b^2)/2 for all reals, kernel-checked by
  CI run 49574690371 (Lean 4.36.0, lake build exit 0, first
  attempt), axiom audit clean:
  [propext, Classical.choice, Quot.sound].
- Corpus total: 186 formally verified declarations.

## Imo2010P4 SC=SP condition (Helper, reviewed by Lead)
- `HCSMath.imo2010P4_sc_sp_condition` in
  lean/HCSMath/Imo2010P4Complex.lean: the polynomial C=0 condition
  derived from SC=SP + tangency in the complex model,
  kernel-checked by CI run 49574739489 Lean job (Lean 4.36.0,
  lake build success), axiom audit clean:
  [propext, Classical.choice, Quot.sound]. Python jobs of that
  run failed only on the stale recount, fixed by this merge.
- Exact intermediate step only; the full identity
  norm(m-k)=norm(m-l), Imo2010P4ComplexStatement, the bridge and
  IMO 2010 Problem 4 remain unproved.
- Corpus total: 187 formally verified declarations.

## Imo2010P4 norm identity from C=0 (Helper, reviewed by Lead)
- `HCSMath.imo2010P4_norm_identity_from_condition` in
  lean/HCSMath/Imo2010P4Complex.lean: the norm identity
  ||m-k|| = ||m-l|| reduced to the C=0 condition, kernel-checked
  by CI run 49578294361 Lean job (Lean 4.36.0, lake build
  success), axiom audit clean:
  [propext, Classical.choice, Quot.sound].
- Exact intermediate step only; deriving C=0 from the full
  complex hypotheses, the Euclidean bridge, and IMO 2010
  Problem 4 itself remain unproved.
- Corpus total: 188 formally verified declarations.

## Imo2010P4 complex statement (Helper, reviewed by Lead)
- `HCSMath.imo2010P4_complex_statement` and
  `HCSMath.imo2010P4_interior_ne_vertex` in
  lean/HCSMath/Imo2010P4Complex.lean, kernel-checked by CI run
  49580795183 Lean job (Lean 4.36.0, lake build success), axiom
  audit clean for both: [propext, Classical.choice, Quot.sound].
- This proves the complex unit-circle model statement. It does
  NOT prove the Euclidean Imo2010P4Statement, the bridge between
  them, or IMO 2010 Problem 4 itself.
- Corpus total: 190 formally verified declarations.

## Imo2010P4 bridge normalization slice 1 (Helper, reviewed by Lead)
- 11 theorems in lean/HCSMath/Imo2010P4Bridge.lean:
  `imo2010P4_norm_toComplex_sub`, `imo2010P4_normalize_sub`,
  `imo2010P4_norm_normalize_sub`,
  `imo2010P4_dist_eq_mul_norm_normalize_sub`,
  `imo2010P4_norm_normalize_of_dist_eq`,
  `imo2010P4_normalize_ne_of_ne`,
  `imo2010P4_collinear_normalize_param`, `imo2010P4_bridge_tangent`,
  `imo2010P4_ne_of_not_collinear`, `imo2010P4_radius_pos`, and the
  conditional assembly `imo2010P4_bridge_normalization_of_interior`.
  Kernel-checked by CI run 49587253656 (Lean 4.36.0, lake build
  success on head 74e4684); additionally re-built locally by Lead
  2026-12-15 (`lake build HCSMath.Imo2010P4Bridge`, 18255 jobs,
  success) with `#print axioms` readout for all 11 lemmas:
  [propext, Classical.choice, Quot.sound] each, no `sorryAx`.
- Exact scope: transport lemmas + assembly **modulo** the single
  remaining sub-lemma `Imo2010P4BridgeInterior` (strict interior =
  strict barycentric coordinates after normalization), which is
  stated but NOT proved. The Euclidean `Imo2010P4Statement` and
  IMO 2010 Problem 4 itself remain unproved.
- Corpus total: 201 formally verified declarations.

## Imo2010P4 bridge interior + normalization proved (Helper, reviewed by Lead)
- 7 new theorems in lean/HCSMath/Imo2010P4Bridge.lean:
  `imo2010P4_affineIndependent_of_not_collinear`,
  `imo2010P4_barycentric_unique`,
  `imo2010P4_barycentric_nonneg_of_mem_convexHull`,
  `imo2010P4_barycentric_pos_of_mem_interior` (strict positivity via
  perturbation + uniqueness),
  `imo2010P4_normalize_affine_combination`,
  `imo2010P4_bridge_interior` (proves the named proposition
  `Imo2010P4BridgeInterior`), and `imo2010P4_bridge_normalization`
  (proves `Imo2010P4BridgeNormalization` by composition with the
  conditional assembly). Kernel-checked by CI run 49640989099
  (Lean 4.36.0, lake build success); `#print axioms` readout from
  the CI log: all 7 depend only on
  [propext, Classical.choice, Quot.sound], no `sorryAx`.
  Independently re-built locally by Lead 2026-12-15 with the same
  clean axiom readout.
- Scope EXACTLY: the bridge normalization proposition. The final
  implication (Euclidean IMO 2010 Problem 4 conclusion from the
  complex theorem via the normalization) is the NEXT slice and is
  NOT proved here; IMO 2010 Problem 4 itself remains unsolved.
- Corpus total: 208 formally verified declarations.

## Imo2010P4 final implication: Euclidean statement proved (Helper, reviewed by Lead)
- `HCSMath.imo2010P4_statement : Imo2010P4Statement` in
  lean/HCSMath/Imo2010P4Bridge.lean, kernel-checked by the Lean job
  of CI run 49643662261 on the slice commit (lake build success;
  that run's Python jobs failed only on the stale 208 recount,
  fixed in d36a0e4; green main CI 49645298856 thereafter);
  `#print axioms`
  readout from the CI log: [propext, Classical.choice, Quot.sound],
  no `sorryAx`.
- Exact scope: the formalized proposition `Imo2010P4Statement` in
  lean/HCSMath/Imo2010P4.lean (fidelity record there), proved by
  composition: bridge normalization (proved v0.6.15) feeding the
  complex-model theorem, transporting dist M K / dist M L back
  through the normalization identities. This is the complete
  formalized Euclidean statement as recorded in the repository.
- Corpus total: 209 formally verified declarations.

## V7-2 Erdős #406 base-3 digit foundation (2026-12-16)
- 15 new theorems in [lean/HCSMath/Erdos406.lean](lean/HCSMath/Erdos406.lean):
  `HCSMath.hasDigit2Fuel_zero_left`, `HCSMath.hasDigit2Fuel_zero_right`,
  `HCSMath.hasDigit2Fuel_succ_ge`, `HCSMath.hasDigit2Fuel_ge`,
  `HCSMath.hasDigit2_zero`, `HCSMath.hasDigit2_one`, `HCSMath.hasDigit2_two`,
  `HCSMath.hasDigit2_mod3_eq_two`, `HCSMath.hasDigit2_mul_three_add_two`,
  `HCSMath.hasDigit2_mul_three`, `HCSMath.hasDigit2_mul_three_add_one`,
  `HCSMath.pow2_0_no_digit2`, `HCSMath.pow2_2_no_digit2`,
  `HCSMath.pow2_8_no_digit2`, and `HCSMath.erdos406_le_16`
  (`∀ n, n ≤ 16 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8)`).
- Kernel-checked locally 2026-12-16 with Lean 4.36.0
  (`lean lean/HCSMath/Erdos406.lean` exit 0; `lake build HCSMath.Erdos406`
  exit 0); `#print axioms` readout via `lake env lean` shows zero `sorryAx`
  (only standard axioms `propext`, `Classical.choice`, `Quot.sound`, or none).
- Exact scope: finite classification for $n \le 16$ and structural base-3
  shift lemmas ONLY. Erdős Problem #406 itself remains OPEN.
- Corpus total: 224 formally verified declarations.

## V7-4 Erdős #137 powerful-product sub-lemmas (2026-12-16)
- 10 new theorems in [lean/HCSMath/Erdos137.lean](lean/HCSMath/Erdos137.lean):
  `HCSMath.isPowerfulFast_zero`, `HCSMath.isPowerfulFast_one`,
  `HCSMath.isPowerfulFast_four`, `HCSMath.isPowerfulFast_eight`,
  `HCSMath.isPowerfulFast_nine`, `HCSMath.isPowerfulFast_24`,
  `HCSMath.gcd_succ_self_one`, `HCSMath.gcd_add_two_of_odd`,
  `HCSMath.erdos137_k3_le_30`, and `HCSMath.erdos137_k4_le_12`.
- Kernel-checked locally 2026-12-16 with Lean 4.36.0
  (`lean lean/HCSMath/Erdos137.lean` exit 0; `lake build HCSMath.Erdos137`
  exit 0); `#print axioms` readout via `lake env lean` shows zero `sorryAx`
  (only standard axioms `propext`, `Quot.sound` on the GCD lemmas, and no
  axioms on the remaining 8).
- Exact scope: finite non-existence for $k=3$ ($1 \le n \le 30$) and $k=4$
  ($1 \le n \le 12$) plus coprimality lemmas ONLY. Erdős Problem #137
  itself remains OPEN.
- Corpus total: 234 formally verified declarations.

## V7-5 Erdős #373 factorial-product sub-lemmas (2026-12-16)
- 10 new theorems in [lean/HCSMath/Erdos373.lean](lean/HCSMath/Erdos373.lean):
  `HCSMath.fact373_pos`, `HCSMath.fact373_dvd_succ`,
  `HCSMath.fact373_dvd_of_le`, `HCSMath.dvd_fact373_of_le`,
  `HCSMath.fact373_strict_mono`, `HCSMath.erdos373_trivial_family`,
  `HCSMath.erdos373_example_10`, `HCSMath.erdos373_example_9`,
  `HCSMath.erdos373_example_16`, and `HCSMath.erdos373_no_two_factor_le_5`.
- Kernel-checked locally 2026-12-16 with Lean 4.36.0
  (`lean lean/HCSMath/Erdos373.lean` exit 0; `lake build HCSMath.Erdos373`
  exit 0); `#print axioms` readout via `lake env lean` shows zero `sorryAx`
  (only standard axioms `propext`, `Quot.sound`, or none).
- Exact scope: factorial divisibility/monotonicity, the infinite trivial
  family `(k!)! = k! * (k! - 1)!`, known non-trivial examples (`n=9, 10, 16`),
  and non-existence of 2-factor solutions for `2 ≤ n ≤ 5` ONLY (note `6! = 5! * 3!`
  is the `k=3` trivial solution). Erdős Problem #373 itself remains OPEN.
- Corpus total: 244 formally verified declarations.

## V7-6 Erdős #1004 totient-run sub-lemmas (2026-12-16)
- 10 new theorems in [lean/HCSMath/Erdos1004.lean](lean/HCSMath/Erdos1004.lean):
  `HCSMath.phi1004_zero`, `HCSMath.phi1004_one`, `HCSMath.phi1004_two`,
  `HCSMath.phi1004_three`, `HCSMath.phi1004_four`, `HCSMath.phi1004_five`,
  `HCSMath.phi1004_le`, `HCSMath.phi1004_pos`,
  `HCSMath.erdos1004_run_k3_n4`, and `HCSMath.erdos1004_run_k5_n10`.
- Kernel-checked locally 2026-12-16 with Lean 4.36.0
  (`lean lean/HCSMath/Erdos1004.lean` exit 0; `lake build HCSMath.Erdos1004`
  exit 0); `#print axioms` readout via `lake env lean` shows zero `sorryAx`
  (only standard axioms `propext`, `Classical.choice`, `Quot.sound`, or none).
- Exact scope: standalone Euler totient `phi1004`, bounds (`phi1004 n ≤ n`,
  `0 < n → 0 < phi1004 n`), and distinct-totient run witnesses up to `K=5`
  ONLY. Erdős Problem #1004 itself remains OPEN.
- Corpus total: 254 formally verified declarations.

## V7-7 Sidon set sub-lemmas (Erdős #707 context, 2026-12-16)
- 7 new theorems in [lean/HCSMath/Sidon.lean](lean/HCSMath/Sidon.lean):
  `HCSMath.allDistinctSidon_append_right`, `HCSMath.isSidonList_nil`,
  `HCSMath.isSidonList_singleton`, `HCSMath.isSidonList_tail`,
  `HCSMath.sidon_1_2_4_8_13`, `HCSMath.not_sidon_1_2_3_4`, and
  `HCSMath.sidon_1_2_5_10`.
- Kernel-checked locally 2026-12-16 with Lean 4.36.0
  (`lean lean/HCSMath/Sidon.lean` exit 0; `lake build HCSMath.Sidon`
  exit 0); `#print axioms` readout via `lake env lean` shows zero `sorryAx`
  (only standard axioms `propext`, `Classical.choice`, `Quot.sound`, or none).
- Exact scope: standalone Sidon predicate `isSidonList`, tail monotonicity,
  and kernel-checked finite witnesses (`[1, 2, 4, 8, 13]`, `[1, 2, 5, 10]`,
  `[1, 2, 3, 4]`) ONLY.
- Corpus total: 261 formally verified declarations.

## V7-8 Additive combinatorics sub-lemmas (Ben Green context, 2026-12-16)
- 7 new theorems in [lean/HCSMath/GreenAdditive.lean](lean/HCSMath/GreenAdditive.lean):
  `HCSMath.odd_add_odd_ne_odd`, `HCSMath.schur_odd_list_sum_free`,
  `HCSMath.schur_1_4_5`, `HCSMath.schur_1_3_sum_free`,
  `HCSMath.squareDiff_1_5`, `HCSMath.squareDiff_1_2_5`, and
  `HCSMath.squareDiff_1_3`.
- Kernel-checked locally 2026-12-16 with Lean 4.36.0
  (`lean lean/HCSMath/GreenAdditive.lean` exit 0; `lake build HCSMath.GreenAdditive`
  exit 0); `#print axioms` readout via `lake env lean` shows zero `sorryAx`
  (only standard axioms `propext`, `Classical.choice`, `Quot.sound`, or none).
- Exact scope: standalone `hasSchurTriple` / `hasSquareDiff` predicates,
  universal sum-freeness of odd-only lists (`schur_odd_list_sum_free`), and
  finite witnesses ONLY.
- Corpus total: 268 formally verified declarations.

## V7-9 Beal structural & bounded lemmas (Tier 0 track-only, 2026-12-16)
- 7 new theorems in [lean/HCSMath/BealBounds.lean](lean/HCSMath/BealBounds.lean):
  `HCSMath.dvd_pow_pos`, `HCSMath.beal_common_factor_dvd_sum`,
  `HCSMath.odd_pow_odd`, `HCSMath.beal_odd_plus_odd_even`,
  `HCSMath.beal_example_3_6_3`, `HCSMath.beal_example_2_2_2`, and
  `HCSMath.beal_no_coprime_le_10`.
- Kernel-checked locally 2026-12-16 with Lean 4.36.0
  (`lean lean/HCSMath/BealBounds.lean` exit 0; `lake build HCSMath.BealBounds`
  exit 0); `#print axioms` readout via `lake env lean` shows zero `sorryAx`.
- Exact scope: common-divisor propagation, parity constraints, and bounded
  coprime non-existence (`1 ≤ A,B,C ≤ 10`, `3 ≤ x,y,z ≤ 5`) ONLY. The Beal
  Conjecture itself remains `claimed / unverified` (not solved here).
- Corpus total: 275 formally verified declarations.

## V7-3 verification receipt + corpus hygiene (2026-12-16)
- Full Lean build: `lake build` in `lean/` → exit 0, 18300 jobs; all 275
  declarations replayed; Mathlib-dependent modules built from the local cache.
- Full axiom sweep: new `scripts/axiom_sweep.py` → OK (275 declarations,
  275 printed); only `propext`, `Classical.choice`, `Quot.sound` or none;
  zero `sorryAx`. The sweep fails on duplicate qualified names, missing
  declarations, non-allowlisted axioms, and a partial print.
- Python: `PYTHONPATH=src python -m unittest discover -s tests` → 203 tests
  OK (1 skipped, optional Z3 absent).
- Self-audit: `python scripts/self_audit.py` → `ok: true`, 0 failures/0
  warnings, counts 275/203/v0.6.36, 262 files scanned.
- Corpus hygiene: `Wave6.lean` redeclared `HCSMath.dvd_add_nat`, shadowing
  Wave5's theorem under the same full name. Wave6's declaration was renamed
  to `HCSMath.dvd_add_nat_wave6` (statement text identical apart from the
  name; new statement hash `fd534058a52426dedbbf68fc58500b8ea33a934ec53de3cc01abf37c87464b64`;
  freeze entry and the pinned freeze hash in `self_audit.py` were updated).
  The old name still resolves to Wave5's theorem. Regression tests for
  duplicate detection were added to `tests/test_axiom_sweep.py`.
- CI: this V7 work is local/uncommitted at this receipt; no push was made
  under AGENTS.md hard rule 4, so there is no GitHub Actions run for this
  exact commit. The workflow now includes the new core modules in the
  leanchecker replay and the full axiom sweep; both were verified locally
  above (leanchecker for all seven new modules, full build, sweep, tests,
  self-audit).
- Scope: verification/hygiene receipt, not a new mathematical result.
  Erdős #406/#137/#373/#1004 remain OPEN; Beal/RH/NS remain
  `claimed / unverified` (Poincaré closed) per `PRIZE_TRACKER_DATA.md`.

## V7-10 Erdős #406 n≤20 extension (2026-12-16)
- 5 new theorems in [lean/HCSMath/Erdos406.lean](lean/HCSMath/Erdos406.lean):
  `pow2_17_has_digit2`, `pow2_18_has_digit2`, `pow2_19_has_digit2`,
  `pow2_20_has_digit2` (all `= true`) and
  `erdos406_le_20` (`∀ n, n ≤ 20 → (hasDigit2 (2 ^ n) = false ↔
  n = 0 ∨ n = 2 ∨ n = 8)`).
- Kernel-checked locally 2026-12-16 with Lean 4.36.0
  (`lake build HCSMath.Erdos406` and full `lake build` exit 0, 18300
  jobs); `scripts/axiom_sweep.py` → OK 280/280, allowed axioms only,
  zero `sorryAx`; self-audit green 280/206.
- Exact scope: extends the finite classification from n ≤ 16 to n ≤ 20.
  Erdős #406 itself remains OPEN; the external Saye bound
  (16 ≤ n ≤ 5.9×10²¹) is not formalized.
- Corpus total: 280 formally verified declarations.

## C3 Erdős #406 n≤32 extension (2026-12-17)
- 13 new theorems in [lean/HCSMath/Erdos406.lean](lean/HCSMath/Erdos406.lean):
  `pow2_21_has_digit2` … `pow2_32_has_digit2` (all `= true`) and
  `erdos406_le_32` (`∀ n, n ≤ 32 → (hasDigit2 (2 ^ n) = false ↔
  n = 0 ∨ n = 2 ∨ n = 8)`). Candidate C3 of
  `research/V2_CANDIDATES_2026-12-16.md`; fidelity scope in the file
  header (erdosproblems.com/406, checked 2026-12-16) unchanged.
- Kernel-checked locally 2026-12-17 with Lean 4.36.0
  (`lake env lean lean/HCSMath/Erdos406.lean` exit 0);
  `#print axioms`: `pow2_21/32_has_digit2` depend on no axioms,
  `erdos406_le_32` on `[propext, Quot.sound]` — no `sorryAx`.
  Independent pre-check (own arithmetic, not a proof): no
  digit-2-free power beyond 0/2/8 for n ≤ 60. Full local
  `lake build` exit 0 (18300 jobs) 2026-12-17; self-audit green
  298/215. CI re-verification on the push recorded after the run.
- Exact scope: extends the finite classification from n ≤ 20 to
  n ≤ 32. Erdős #406 itself remains OPEN; the external Saye bound
  is not formalized.
- Corpus total: 298 formally verified declarations.

## V7-11 Windows cp1252 CLI fix + regression tests (2026-12-16)
- Found by packaging Q3 smoke: wheel build/install OK, but
  `hcsmath translate` with an implication crashed under Windows cp1252
  (`UnicodeEncodeError` on `→`, exit 1).
- Fix: `src/hcsmath/__main__.py` adds `_cli_safe` (ASCII fallback for
  arrows/operators/quantifiers when the stdout codec cannot encode) and
  uses it for `translate`/`audit`/help output; library/API output keeps
  canonical Unicode. Web copy `web/py/hcsmath/__main__.py` synced.
- Tests: new `tests/test_cli_encoding.py` (3 tests: UTF-8 passthrough,
  cp1252 arrow, cp1252 quantifiers/bounds). Full suite 206 OK (1 skipped).
- Post-fix packaging smoke: rebuilt wheel, installed in clean venv,
  `hcsmath translate "n equals n implies n equals 0"` → exit 0 with
  ASCII fallback `(n = n) -> (n = 0)`.
- Corpus total unchanged: 280 formally verified declarations; tests 206.

## V7-12 Erdős #373 third-factor example + 281/206 docs sync (2026-12-16)
- New theorem in `lean/HCSMath/Erdos373.lean`:
  `erdos373_example_10_three_factor : fact373 10 = fact373 7 * fact373 5 * fact373 3 := by decide`
  (10! = 7!·5!·3!), alongside the existing `erdos373_example_10`
  (10! = 7!·6!).
- Kernel-checked: `lake build HCSMath.Erdos373` exit 0 (2.2 s) and full
  `lake build` exit 0 (18300 jobs).
- Evidence: `scripts/axiom_sweep.py` → OK 281/281 (allowed axioms only,
  zero `sorryAx`); `scripts/self_audit.py` → 281/206/265 green;
  full Python suite 206 OK (1 skipped).
- Exact scope: a finite factorial-decomposition example; Erdős #373 itself
  remains open and no prize/full-conjecture claim is made.

## V7-13 Erdos137 k=5, Erdos1004 K=6, fuzz + offline fixture suites (2026-12-16)
- `lean/HCSMath/Erdos137.lean`: new
  `erdos137_k5_le_20` (products of 5 consecutive integers, n ≤ 20, all
  non-powerful; `by decide`); header corrected to k=3 n≤30, k=4 n≤12,
  k=5 n≤20 (the old header's 100/30 did not match the file).
- `lean/HCSMath/Erdos1004.lean`: new
  `erdos1004_run_k6_n16` (`distinctPhiRun 16 6 = true`; K=6 witness);
  header updated to K=6 (n=16).
- Kernel-checked: both modules and full `lake build` exit 0
  (18300 jobs); `scripts/axiom_sweep.py` → OK 283/283 (allowed axioms
  only, zero `sorryAx`); `scripts/self_audit.py` → 283/214/268 green.
- Engine: new `tests/test_fuzz.py` (seeded 400-case parse→print→parse
  fixpoint, 300-case JSON round-trip, 200-case acceptance; 3 tests) and
  offline fixtures `tests/fixtures/{formal_conjectures,sorrydb,compfiles}.json`
  plus `tests/test_fixtures.py` (5 tests: CONJECTURE status, provenance
  hashes, no kernel check, determinism, origin rejection). Full suite
  214 OK (1 skipped).
- Exact scope: finite/structural sub-lemmas and engine tests only;
  Erdős #137/#1004 full conjectures remain OPEN; no prize claim.

## V7-14 Erdos137 k=6 + Erdos1004 K=7 (2026-12-16)
- `lean/HCSMath/Erdos137.lean`: new
  `erdos137_k6_le_50` (products of 6 consecutive integers, n ≤ 50, all
  non-powerful; `by decide`); header extended to k=6 (1 ≤ n ≤ 50).
- `lean/HCSMath/Erdos1004.lean`: new
  `erdos1004_run_k7_n16` (`distinctPhiRun 16 7 = true`; K=7 witness);
  header extended to K=7 (n=16).
- Kernel-checked: both modules and full `lake build` exit 0
  (18300 jobs); `scripts/axiom_sweep.py` → OK 285/285 (allowed axioms
  only, zero `sorryAx`); full Python suite 214 OK (1 skipped).
- Exact scope: finite/structural sub-lemmas only; Erdős #137/#1004 full
  conjectures remain OPEN; no prize claim.

## 2026-12-17 Q1/Q3: Erdos373 n=6 exception + Erdos1004 K=8 witness

- `lean/HCSMath/Erdos373.lean`: new `erdos373_six_factor_two :
  fact373 6 = fact373 5 * fact373 3 := by decide` (6! = 5!·3!); header
  corrected to 2 ≤ n ≤ 5 only, with n=6 explicit exception (the ≤6
  non-existence claim is false).
- `lean/HCSMath/Erdos1004.lean`: new `erdos1004_run_k8_n36 :
  distinctPhiRun 36 8 = true := by decide` (K=8 witness; φ(37)..φ(44) =
  36,18,24,16,40,12,42,20 pairwise distinct); header extended to K=8
  (n=36).
- Kernel-checked: pipeline full lake build 18300 green + leanchecker
  HCSMath.Erdos373/HCSMath.Erdos1004 exit 0 (v0.6.50/v0.6.51 releases,
  2026-12-17); Helper independent recomputation of φ(37..44) matches
  (7796569741); `scripts/axiom_sweep.py` OK 301/301 (allowed axioms only,
  zero sorryAx); `scripts/self_audit.py` OK 301/237/0.6.52 (clean
  worktree @ `605b06b`); no sorry/admit under `lean/`. Local full
  re-build not re-run in the audit session (no `.lake` cache).
- Exact scope: finite/structural sub-lemmas only; Erdős #373/#1004 full
  conjectures remain OPEN; no prize claim.

## V7-15 Offline trust/provenance badges (web-only, 2026-12-16)
- `web/index.html`: new "Trust boundary / provenance" section with
  data-driven badges (285 Lean declarations, 214 tests, external
  ingestion = conjecture only, no `sorryAx`/axiom sweep). No Lean
  change; no deploy.
- Full suite 214 OK (1 skipped, 236 s); `self_audit` 285/214/268;
  `axiom_sweep` OK 285 (Lean unchanged at `e1bb45f`).
- Scope: UI badges only, explicitly not a kernel verdict; Q8 draft
  deploy remains decision-pending (Vercel account/approval).

## V7-16 /attempts/tracker endpoint + test (2026-12-16)
- `src/hcsmath/attempts.py`: new `summarize_tracker` (totals, statements,
  closed_statements, by_outcome, by_source, corrupt_lines, log_present,
  note "closed != kernel-verified").
- `src/hcsmath/api.py`: new `attempts_tracker` and GET
  `/attempts/tracker`; `web/py/hcsmath` copies synced.
- `tests/test_attempts.py`: new tracker test (3 records / 2 statements /
  1 closed, sources ladder/llm/z3, missing file).
- Suite 215 OK (1 skipped, 317 s under concurrent load); self_audit
  285/215/269 (working; 268 clean archive, 260 clean worktree); sweep OK 285; no Lean change; no deploy.
- Scope: measurement on logged attempts; closed != kernel-verified.

## V7-17 Attempts tracker UI in web demo (web-only, 2026-12-16)
- `web/index.html`: new "Attempts tracker (local API)" section with a
  button that fetches `/attempts/tracker` and renders the JSON; graceful
  fallback message to start `python -m hcsmath serve`. The tracker note
  states closed != kernel-verified.
- `tests/test_packaging.py`: assertion for `/attempts/tracker` in the
  web demo page. No Lean change, no deploy.
- Suite 215 OK (1 skipped, 209 s); self_audit 285/215/269 working (268 clean archive, 260 clean worktree); sweep OK 285.
- Scope: UI for the local measurement endpoint; not a kernel verdict.

## Final V8 receipts 2026-12-16 (docs-only; no code/Lean change)
- Independent final sign-off: PASS at `a8c6564` (docs-only on top of
  `10ae85d`); code HEAD `10ae85d` (V7-17 tracker UI; Lean `e1bb45f`,
  285 declarations / 215 tests, 1 skipped). Audit session
  `ses_d7f972fffffeivl91YC9QzUemD`; author != auditor.
- Final clean-tree verification at `5582916` (docs-only Q2 addendum):
  full `lake build` 18300 jobs green; sweep 285/285; `self_audit`
  285/215/260 clean; full suite 215 OK (1 skipped, 223 s).
- Q2 final: SorryDB static `data/leaderboard.json` HTTP 200 (13
  approaches; Aleph Prover pass@1 57.2; combined 63.2) and Cloud Run
  API reachable with a 60 s timeout (`/leaderboard?limit=5`); task
  endpoint `/sorries/` verified (total 3139; schema captured,
  `/sorries/{id}` routed). No live task ingested (goal -> declaration
  mapping not performed), so task ingestion remains `unverified`.
- Docs addenda (research-only, no code/Lean): `f12cade` (root HTTP
  200), `0ee4aa0` (static leaderboard), `f4c7562` (API 60 s),
  `d607648` (`/sorries/` schema), `5582916` (plan/STATUS/Q2 final).
- No push/CI/publish/deploy; no v1.0.0/v2.0.0/prize claims.
  Remaining human-gated: Q5 (push/merge + one CI run), Q8 (draft
  deploy vs. offline-only), Q9 (v2.0.0 gate), SorryDB live ingestion.

## Q3 dedicated mutation/property/fuzz/packaging smoke 2026-12-16
- At final docs HEAD `c588149` (code `10ae85d`, Lean `e1bb45f`):
  `python -m unittest tests.test_mutations tests.test_properties
  tests.test_fuzz tests.test_packaging` → **30 tests OK in 3.2 s,
  exit 0** (working tree; 16 mutation/property + 14 fuzz/packaging).
- Covers mutation detection, hash/kernel guards, translator round-trip,
  fuzz/fixture paths and packaging smoke; no new failures, no
  regression needed. Full suite remains 215 OK (1 skipped; 5 green
  runs at 84–236 s). Q3's dedicated smoke item is closed; the full
  suite and clean build/sweep/self_audit remain green.

## Q5 packaging gate review 2026-12-16 (no v1.0.0 claim)
- 0.6.36 wheel `dist-test/q3-final/hcsmath-0.6.36-py3-none-any.whl`
  (69394 B, SHA256 `35474973E9A819BB30770D80FC0A44DE3E60B4ABA145B8D9FF5E9720CC8238C6`)
  installs in a clean venv; `python -m hcsmath translate "n equals n implies n equals 0"`
  prints `(n = n) -> (n = 0)`, exit 0.
- `dist-installer/HCSMath-Setup.exe` (13161576 B) and
  `dist-exe/HCSMath.exe` (11334333 B) with SHA256SUMS;
  `python scripts/checksums.py --strict --verify dist-installer/SHA256SUMS.txt`
  → `CHECKSUMS OK`.
- Remaining for v1.0.0 (human-gated): CI run/push, freeze window,
  SLSA attestations, coverage-by-CI. Local packaging is therefore
  partially evidenced, but v1.0.0 is not claimable.
## 60f6a87 re-audit16 / v0.6.43+ (2026-12-17)
- HEAD `60f6a87` on `agent/lead-a16-fixes` (1 commit after attestation
  #17 `079d2d0`): re-audit16 A16-1..A16-5 residuals fixed — freeze-scan
  failures recorded (no crash, duplicate/non-hex explicit), ingest
  source_url/date_checked validation, attempts UTF-8/validation,
  bounded-closed `bounded_refutation:` labelling, semantics tests
  (Divides-by-zero, truncated Nat subtraction); generator depth≤2
  documented as subset-only; `research/REAUDIT16_LEAD_2026-12-17.md`.
- Local gates: build 18300 green (Lean unchanged); suite 220 OK
  (1 skipped, 80.4 s, exit 0); sweep OK 298/298; self_audit
  298/220/277 ok. leanchecker 19/19 replay at `441cc8d` (Lean
  unchanged) running; CI 49961840337 green for v0.6.43, tag `v0.6.43`
  at `4f7256f`, attestation #17 at `079d2d0`.
- Earlier 285/215/f5a4ed2 receipts are historical/superseded.

## 0040299 v0.6.44 / attestation #18 / clean-tree (2026-12-17)
- HEAD `0040299` on main (1 commit after `c545a6b`, v0.6.44 prep/merge,
  CI 49963472620 green; tag `v0.6.44` at `0040299`): attestation #18
  docs-only (0.6.44 CI wheel exit 0).
- Clean-tree gates: build 18300 green; self_audit 298/220/269 clean;
  sweep OK 298/298; suite 220 OK (1 skipped, 121.6 s, exit 0).
  leanchecker 19/19 replay at `441cc8d` (Lean unchanged) completed
  FAILED empty. Working-tree self_audit 298/220/277 ok.
- Earlier 285/215/f5a4ed2/60f6a87 receipts are historical/superseded.

## d91a899 v0.6.45 — hunt19 F-H15 + re-audit17 + D43 (2026-12-17)
- Merge `975a274`+`8af7d02` → `d91a899` (v0.6.45), branch CI
  49966839124 green; attestation #19 at `a45515e` (docs-only).
- Code `7f00e13`: F-H15 e1 (Sum-cap message no huge int→str),
  e2 (exponent bit-length cap), s4 (`search_counterexample` returns
  `evaluation_limit` with warning+checked; hunt.py exit 3 payload);
  A17-1 hostname/strict YYYY-MM-DD/negative SorryDB line dropped;
  A17-2 `closed_bounded`/`closed_other` split, identity fields required
  in tolerant reader, append validation; A17-3 per-line UTF-8/OSError;
  A17-4 duplicate first hash; A17-5 malformed ctx goals +
  fidelity_mismatch (DB-refutation-by-design noted).
- Tests: 222 (suite OK, 1 skipped); self_audit 298/222/278 ok;
  build 18300/sweep 298 carry (Lean unchanged).
- Docs: CHANGELOG v0.6.41–43 assets/receipts, README CI through
  v0.6.44, STATUS checkpoint,
  `research/HUNT19_REAUDIT17_LEAD_2026-12-17.md`.

## 5691dfc A17-4 unreadable Lean follow-up (2026-12-17, local)
- `_scan_current_theorems` reads each Lean file explicitly; unreadable/
  undecodable files record "unreadable Lean source for freeze scan"
  instead of frozen-missing; duplicate key keeps first hash.
- Regression `test_freeze_scan_unreadable_and_duplicate_keys`; README/web
  counts 223; self_audit 298/223/279 ok; suite 223 OK (1 skipped,
  88.1 s, exit 0); build 18300/sweep carry (Lean unchanged).
- Local-only commit (not pushed); v0.6.45 release content remains the
  222-test patch until the pipeline picks this up.

## ff7d69c re-audit18 A18-1/2/3/5 fixes (2026-12-17, local branch)
- A18-1 ingest: reject credentials/out-of-range ports/invalid hostname
  labels; valid port/IPv6/localhost pass; SorryDB `line=0` dropped (1-based).
- A18-2 attempts: `append_attempts`/`_valid_record` require complete typed
  records (non-empty identity/source, closed outcome enum, required
  non-negative depth); partial/whitespace/`"verified"` records corrupt;
  unreadable log returns `([], 0, False)` not `corrupt=1`.
- A18-3: OSError accounting fixed as above; directory/vanishing paths
  remain `present=False` by the `is_file` guard (documented); strict
  `read_attempts` whole-file decode stays audit-only.
- A18-5 pipeline: non-dict ctx/sel/ce, non-str lean/warning/status and
  bool ids degrade/skip; only explicit `warned is False` and int
  (non-bool) ids close/refute.
- Evidence: suite 233 OK (1 skipped, 91.1 s, exit 0); self_audit
  298/233/282 ok; sweep OK 298; web/py mirrors synced; README/web 233.
- Branch `agent/lead-a18-fixes` `ff7d69c`, ahead 1 of main `4742cc0`
  (attestation #20); not pushed/released; CI/clean release pending.
  A18-4 fixed in `5691dfc` (v0.6.46).

## Final clean-tree verification (docs-only receipts through 5768517; final closeout 814b2a5; code HEAD 10ae85d, 2026-12-16)
- Clean worktree at `055a295` (parent; full build/sweep/suite): full
  `lake build` 18300 jobs green; `self_audit` 285/215/260 clean;
  axiom sweep OK 285/285; full suite 215 OK (1 skipped, 218.9 s,
  exit 0).
- Clean worktree at `8b7bbcb` (docs-only receipt): full `lake build`
  18300 jobs green; `self_audit` 285/215/260 clean (`ok: true`,
  0 failures/warnings); suite/sweep carry from `055a295` (docs-only
  delta).
- Clean worktree at `6a3c24d` (docs-only Q5 receipt): build/self_audit
  carry from `8b7bbcb` (docs-only delta); suite/sweep carry from
  `055a295`.
- Clean worktree at `5768517`/`814b2a5` (adds tracked
  `research/V2_CANDIDATES_2026-12-16.md`): full `lake build` 18300
  jobs green at `814b2a5`; `self_audit` 285/215/261 clean (`ok: true`,
  0 failures/warnings; 261 includes the candidate research file,
  260 before it). Suite 215 OK, sweep 285/285 and leanchecker 19/19
  carry from `9ddbd98` (docs-only/research-only deltas).
- Working tree at `055a295`/`8b7bbcb`/`6a3c24d`/`5768517`/`814b2a5`:
  `self_audit` ok 285/215 (files_scanned 268–269 depending on the
  ignored build/tool artifact set; 260 clean worktree before the
  candidate research file, 261 at `814b2a5`), sweep OK 285; Lean
  unchanged since `e1bb45f`; sign-off PASS at `a8c6564`; no
  push/CI/publish/deploy.
- Final clean-HEAD leanchecker replay at `9ddbd98` (clean worktree,
  LEAN_NUM_THREADS=1): **19/19 modules, FAILED: empty**;
  `5768517` adds only research/V2_CANDIDATES_2026-12-16.md (no Lean
  changes), so the 19/19 carries.

## V11 wave 2026-12-18 (v0.6.112 prep): Erdos137 k=47, Erdos406 memory rewrite

Check record (Lead V11, local, pinned toolchain):

- Date (UTC): 2026-12-18
- Toolchain: `leanprover/lean4:v4.36.0` (elan on Windows, x86_64-w64-mingw32)
- Commands and results (from the repository root, `cd lean`):
  - `lean HCSMath/Erdos137.lean` -> **exit 0**, 82.6 s
    (adds `erdos137_k47_le_180`; the file has no Mathlib import)
  - `lean HCSMath/Erdos406.lean` (incremental rewrite, n ≤ 384 part) -> **exit 0**, 15.9 s
  - `lean -o HCSMath/Erdos406.olean HCSMath/Erdos406.lean` -> **exit 0**
  - `lean -o HCSMath/Erdos406B.olean HCSMath/Erdos406B.lean` -> **exit 0**
  - `lean -o HCSMath/Erdos406C.olean HCSMath/Erdos406C.lean` -> exit status recorded in
    `research/ERDOS406_MEMORY_2026-12-18.md`
- No `sorry`/`admit`; the axiom audit and the full-pipeline sweep require the
  complete corpus build and are CI-gated (see STATUS: exit-143 capacity blocker).
- Statements: unchanged by the rewrite. `erdos137_k47_le_180` is the exact
  finite claim "no powerful product of 47 consecutive integers for 1 ≤ n ≤ 180"
  and nothing more.

| Theorem | Exact proposition | File |
|---|---|---|
| `HCSMath.erdos137_k47_le_180` | `(List.range 180).all (fun i => !isPowerfulFast ((i+1) * ... * (i+47))) = true` | `lean/HCSMath/Erdos137.lean` |

Scope / non-claims (G14): Erdős #137 (can the product of k ≥ 3 consecutive
integers be powerful?) and Erdős #406 (finitely many powers of 2 with only base-3
digits 0/1?) are **OPEN**. Nothing here solves either problem; these are finite
decidable checks and structural lemmas only. Status: `built_kernel_checked`
(finite sub-lemma), not `refereed`, not `prize_eligible`.

Novelty: **none claimed.** The finite checks are mechanical; the value is in the
auditable pipeline, not in mathematical novelty.

## V12 wave 2026-12-19 (v0.7.1 prep): Erdos137 k=48

Check record (Lead V11, local, pinned toolchain):

- Date (UTC): 2026-12-19
- Toolchain: `leanprover/lean4:v4.36.0` (elan on Windows)
- Command: `cd lean && lean HCSMath/Erdos137.lean` -> **exit 0**, 63.8 s
  (log: `%TEMP%\opencode\erdos137_k48.log`); the file has no Mathlib import.
- Adds `erdos137_k48_le_180`: no powerful product of 48 consecutive integers for
  1 <= n <= 180 (decidable finite check; the k=47 block copied with one more
  factor). No existing statement changed.
- Statements of all existing Erdos137 theorems remain frozen (freeze v7 pins the
  k=47 statement hash; additions are allowed and stay unpinned until the next
  explicit re-hash).

| Theorem | Exact proposition | File |
|---|---|---|
| `HCSMath.erdos137_k48_le_180` | `(List.range 180).all (fun i => !isPowerfulFast ((i+1) * ... * (i+48))) = true` | `lean/HCSMath/Erdos137.lean` |

Scope / non-claims (G14): Erdos #137 (can the product of k >= 3 consecutive
integers be powerful?) is **OPEN**; this is a finite decidable check and solves
nothing. Status: `built_kernel_checked` (finite sub-lemma), not `refereed`, not
`prize_eligible`. Novelty: none claimed.
