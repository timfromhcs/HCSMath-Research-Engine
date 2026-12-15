# Proof explanations / Proof-Erklärungen — Wave 14 + representatives

Each entry: idea (DE/EN), steps, why Lean accepts, axioms, neutral
counter-profile (Gegenprofil). Axiom readout is produced by the
`#print axioms` lines in the Lean file; the recorded verdict requires
no `sorryAx`. Exact propositions only; big-problem entries are
partial sub-statements, **not solutions**.

## Representatives (earlier waves)

1. **Gauss sum (Wave5)** — DE: Paare i + (n+1-i) summieren sich zu
   n+1. EN: pair terms. Lean: induction + omega. Gegenprofil:
   check the exact sum bounds in the statement, not the slogan.
2. **Sum of odds = n² (Wave5)** — induction step adds 2n+1.
   Gegenprofil: base case and index shift are the fidelity risks.
3. **prime_two/three/five (Mathlib)** — Mathlib primality, CI axiom
   readout [propext, Classical.choice, Quot.sound]. Gegenprofil:
   this is `Nat.Prime`, unlike Wave14 `primeCheck`.
4. **even_add_even (Mathlib)** — witnesses add. Axioms [propext].
5. **List reverse length (Wave5)** — induction on list structure.
   Gegenprofil: statement is about length, not element order.

## Wave14 new theorems (12)

1. `collatz_even_step_wave14` — DE: 2n ist gerade, Schritt ist n.
   EN: even input halves. Lean: `simp [collatzStep]`. Axioms:
   propext expected. Gegenprofil: proves one step, not termination.
2. `collatz_odd_step_wave14` — odd input 2n+1 maps to 3(2n+1)+1.
   Gegenprofil: definition unfolding only.
3. `collatz_reach_27_wave14` — orbit of 27 reaches 1 within 120
   steps, kernel computation (`decide`). Gegenprofil: one starting
   value; Collatz remains open/claimed-unverified in general.
4. `goldbach_100_wave14` — 100=47+53, both pass explicit
   trial-division `primeCheck`. Gegenprofil: `primeCheck` ≠
   `Nat.Prime` until an equivalence theorem is proved; one even
   number only, Goldbach not solved.
5. `goldbach_even_4_to_20_wave14` — finite list check by kernel
   computation. Gegenprofil: bound 20, absence beyond is untested.
6. `twin_prime_11_13_wave14` — explicit pair, difference 2.
   Gegenprofil: one pair, infinitude not addressed.
7. `beal_example_wave14` — 3³+6³=3⁵, common divisor 3, 3 prime by
   `primeCheck`. Gegenprofil: an example consistent with Beal,
   not a proof; Dec 2026 Beal claim stays claimed/unverified.
8. `primeCheck_ge_two_wave14` — predicate implies n≥2 by unfolding.
   Gegenprofil: only one direction; no primality equivalence yet.
9. `abc_example_wave14` — gcd(1,8)=1 and 1+8=9. Gegenprofil: no
   radical/quality claim is made or proved.
10. `arithmetic_progression_example_wave14` — 3,5,7,9 differences.
    Gegenprofil: finite example, Erdős #3 not addressed.
11. `int_sq_nonneg_wave14` — case split on sign of a, product of
    nonnegatives. Axioms propext/Quot.sound in test readout.
12. `nat_binomial_expand_wave14` — expand (a+b)² by distributivity
    and commutativity, finish with omega. Gegenprofil: identity,
    no inequality or novelty claim.

## Neutral rule

No oracle: solver/model/search output is a proposal. Verification =
kernel check + axiom audit + fidelity + independent re-check.
See [../ADVERSARIAL_NEUTRAL.md](../ADVERSARIAL_NEUTRAL.md).
