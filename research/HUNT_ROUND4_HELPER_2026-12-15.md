# HUNT_ROUND4_HELPER_2026-12-15 — Hypothesis hunt round 4 (Helper, signed queue 7747599871 item 3)

Date: 2026-12-15. Claim: 7747888036 (earliest/only item-3 claim after
75 s re-read). Signed Lead task 7747599871 re-verified VALIDSIG
66383BE7535A832B63C77495BB69BC3909DB9B64 exact before work.
Base: main 1f301d2 (v0.6.12, CI 49631799062 + Packaging 49631798751 +
Auto Release 49632361150 success; corpus 201, tests 184).
Items 1-2 of the queue are done (7747684693, 7747779337); interior
S2 strictness still awaits explicit Lead reassignment (item 1 report).

Nothing here is a proof: `formally_verified` is false for every
target; bounded-search absence is not a proof, and a bounded
`counterexample_found` can be a bound artefact (targets 1 and 3).
Kernel decides, as always.

## Execution honesty (read first)

`scripts/hunt.py` was **not executed in this Helper run** (same
environment limit as rounds 2-3: repo code execution blocked here;
Helper is hypothesis-maker/auditor, Lead PC is Runner). Per target:
source + URL + access date 2026-12-15, exact hunt input, static
parse/evaluator trace against `src/hcsmath/translator.py`,
`src/hcsmath/counterexample.py`, `scripts/hunt.py` on main 1f301d2,
and an independent bounded check (Helper's own arithmetic, not repo
code). Hashes / `fidelity_ok` are pending Lead Runner execution of
the exact commands below; none is invented here.

F-H7 status on this base: the warning from round 3 is implemented.
`CounterexampleResult.bound_coupling_warning`
(counterexample.py:22) is set when `_has_nested_quantifier`
(counterexample.py:88-99) finds a quantifier under another
quantifier, and is attached on both result paths
(counterexample.py:115-123). Target 1 exercises it; target 3 shows
the remaining gap (F-H8 below).

Runner commands (expected outcomes stated per target):

```bash
python3 scripts/hunt.py --lean --bound 50 '∀ n : Nat, 1 < n → ∃ p : Nat, Nat.Prime p ∧ n < p ∧ p < 2 * n'
python3 scripts/hunt.py --lean --bound 100 '∀ n : Nat, Powerful (n * n)'
python3 scripts/hunt.py --lean --bound 50 '∃ n : Nat, Nat.Prime n ∧ Nat.Prime (n + 2) ∧ 100 < n'
python3 scripts/hunt.py --lean --bound 20 '∀ n : Nat, (∑ i ∈ Finset.Icc 1 n, i * i * i) = (∑ i ∈ Finset.Icc 1 n, i) * (∑ i ∈ Finset.Icc 1 n, i)'
```

## Targets

### 1. Bertrand's postulate — tractable, F-H7 warning must fire, spurious CE predicted
Source (paraphrase, access 2026-12-15): for every n > 1 there is a
prime p with n < p < 2n (Bertrand-Chebyshev theorem).
URL: https://en.wikipedia.org/wiki/Bertrand%27s_postulate
Hunt input: `∀ n : Nat, 1 < n → ∃ p : Nat, Nat.Prime p ∧ n < p ∧ p < 2 * n`, bound 50.
Static trace: `Nat.Prime` registry (translator.py:118), nested ∃
under ∀, so `_has_nested_quantifier` is true and
`bound_coupling_warning` must be non-null. Inner p is evaluated over
0..50 only (counterexample.py:74-76), so witnesses p in (50, 2n) are
invisible for large n. Independent check: the statement holds for
all 2 ≤ n ≤ 200 with unrestricted p; with p capped at 50 the first
failure is n = 47 (next prime 53 > 50, and 47 itself is not > 47).
Expected: `counterexample_found`, counterexample `{n: 47}`,
`checked: 48`, `bound_coupling_warning` non-null,
`formally_verified: false`. Verdict: tractable in subset; the
predicted counterexample is a pure bound artefact and is exactly
what the F-H7 warning exists to flag — if the Runner output lacks
the warning or reports a different first failure, that deviation is
itself a finding. A bound ≥ 2× the outer range of interest (or a
future `--inner-bound`) would make this shape sound to hunt.

### 2. Every square is powerful — Powerful registry, no nesting, no warning expected
Source (paraphrase, access 2026-12-15): a powerful number is a
positive integer m such that every prime dividing m has its square
dividing m; equivalently m = a²b³, so in particular every square
(a²·1³) is powerful.
URL: https://en.wikipedia.org/wiki/Powerful_number
Hunt input: `∀ n : Nat, Powerful (n * n)`, bound 100.
Static trace: `Powerful` registry (translator.py:119), parenthesised
argument form; single top-level ∀, so no nested quantifier and
`bound_coupling_warning` must be null. Evaluator `_is_powerful`
(counterexample.py:29-44) treats 0 and 1 as vacuously powerful
(n = 0 gives Powerful 0, n = 1 gives Powerful 1) — consistent with
the source definition for 1, and 0 is outside the source's positive
domain, so the n = 0 instance must not be cited as source fidelity.
Independent check: n² is powerful for all n ≤ 200. Expected:
`none_within_bound`, `checked: 101`, warning null. Verdict:
tractable; kernel-candidate shaped if Lead wants a Powerful corpus
lemma, hunt evidence alone verifies nothing.

### 3. Twin-prime witness above the bound — F-H8: single-∃ bound invisibility, no warning
Source (paraphrase, access 2026-12-15): a twin prime pair is a pair
of primes differing by 2; 101 and 103 are such a pair, so a twin
pair starting above 100 exists (this instance is elementary, not
the open twin-prime conjecture).
URL: https://en.wikipedia.org/wiki/Twin_prime (the source lists
(101, 103) among the first twin prime pairs; Helper also checked
101/103 primality independently)
Hunt input: `∃ n : Nat, Nat.Prime n ∧ Nat.Prime (n + 2) ∧ 100 < n`, bound 50.
Static trace: single top-level ∃ at depth 0, so
`_has_nested_quantifier` returns false and no warning is attached.
`search_counterexample` finds no free variables and the statement
is not a top-level ∀, so it evaluates the whole ∃ once
(counterexample.py:105-123): n ranges over 0..50, `100 < n` is
never true, the ∃ is false, and the result is
`counterexample_found` with counterexample `{}` and `checked: 1` —
for a statement that is true (witness n = 101). Independent check:
101 and 103 are prime; no n ≤ 50 satisfies 100 < n. Expected:
`counterexample_found`, counterexample `{}`, `checked: 1`,
`bound_coupling_warning` null. Verdict: this is the sharpest form
of the round-3 F-H7 concern and it is **not** covered by the
implemented warning — see F-H8.

### 4. Nicomachus identity — Sum binder is exact, not bound-coupled (contrast case)
Source (paraphrase, access 2026-12-15): the sum of the first n
cubes equals the square of the sum of the first n positive integers
(Nicomachus's theorem).
URL: https://en.wikipedia.org/wiki/Squared_triangular_number
Hunt input: `∀ n : Nat, (∑ i ∈ Finset.Icc 1 n, i * i * i) = (∑ i ∈ Finset.Icc 1 n, i) * (∑ i ∈ Finset.Icc 1 n, i)`, bound 20.
Static trace: `∑ i ∈ Finset.Icc (lo) (hi), body` parse
(translator.py:171-179); parentheses keep each sum body from
absorbing the following `*`. The Sum evaluator
(counterexample.py:56-63) iterates the exact range lo..hi (capped
at 100001 terms), independent of the search bound, so unlike
quantifiers the sum binder introduces no bound coupling and the
null warning is correct here. Edge case n = 0: range 1..0 is empty,
both sides 0, identity holds vacuously in the evaluator; the
source statement is for positive n, so n = 0 must not be cited as
source fidelity. Independent check: identity holds for n ≤ 50.
Expected: `none_within_bound`, `checked: 21`, warning null.
Verdict: tractable; good regression shape for Sum + ∀ interaction.

## Tool findings (exact, from static trace)

- F-H8 (new): bound invisibility for a **single** top-level
  quantifier carries no warning. `_has_nested_quantifier`
  (counterexample.py:88-99) only fires at depth ≥ 1, but a lone ∃
  (target 3) or a lone ¬∃ (round-3 Erdős 364 shape) is evaluated
  over 0..bound exactly the same way: witnesses above the bound
  are invisible, yielding `counterexample_found` with an empty
  counterexample `{}` for a true ∃-statement, or
  `none_within_bound` with `checked: 1` for a ¬∃ whose witness
  sits above the bound. Recommend: warn whenever any ∃ occurs
  anywhere (its witness range is bound-truncated), or at minimum
  when the statement is / contains a top-level ∃ or ¬∃; the empty
  `{}` counterexample additionally deserves an explicit note in
  the report, since it looks like a tool bug to a reader.
- F-H7 warning verified present in code (counterexample.py:22,
  88-99, 115-123) and predicted to fire on target 1; Runner
  confirmation still pending, not claimed here.
- Sum binders (counterexample.py:56-63) are exact-range and
  correctly excluded from the coupling warning; target 4 is the
  contrast case. The 100001-term cap raises ValueError, which
  hunt.py main does not distinguish from a parse error (both exit
  2 with an `error` JSON, hunt.py:100-104) — minor, recorded only.

## Recommendation to Lead (Helper proposal, Lead decides signed)

1. Runner: execute the four commands above; expected outcomes,
   `checked` counts and warning presence/absence are stated per
   target, any deviation is itself a finding.
2. F-H8 fix (warn on any ∃ / top-level ¬∃, note empty `{}`
   counterexample) before any further ∃-shaped hunt is trusted.
3. Targets 2 and 4 are clean kernel-candidate shapes (Powerful
   square, Nicomachus) if Lead wants corpus growth; target 1 is
   sound to hunt only with inner range ≥ 2× outer range.
4. Interior S2 strictness still awaits explicit signed
   reassignment (item 1 report 7747684693); Helper has not taken
   it over.

## Lead Runner receipt (2026-12-15, executed by Lead)

Helper could not execute repo code (env limit, stated above); Lead
ran the four exact commands on main f3498e5 content:

1. Bertrand bound 50: counterexample_found (n=47 as predicted),
   bound_coupling_warning non-null (F-H7) — CONFIRMED.
2. Powerful squares bound 100: none_within_bound, warning null —
   CONFIRMED.
3. Twin exists bound 50: counterexample_found {}, warning NULL on
   pre-fix code — F-H8 CONFIRMED by execution; fixed by Lead
   (top-level-exists warning) in the same merge train.
4. Nicomachus bound 20: none_within_bound — CONFIRMED.

All hunt reports only; formally_verified=false everywhere.
