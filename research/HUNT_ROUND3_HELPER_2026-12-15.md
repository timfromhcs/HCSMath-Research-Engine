# HUNT_ROUND3_HELPER_2026-12-15 — Hypothesis hunt round 3 (Helper, signed queue 7746443485 item 1)

Date: 2026-12-15. Claim: 7746526366 (earliest/only claim after 75 s re-read).
Signed Lead task 7746443485 re-verified VALIDSIG
66383BE7535A832B63C77495BB69BC3909DB9B64 exact before work.
Lead sanity inputs in research/HUNT_ROUND3_RUNNER_2026-12-15.md
(Powerful (n*n), 2 | n*n-n, a<=b -> a*a<=b*b) are NOT duplicated here.

Nothing here is a proof: `formally_verified` is false for every target;
bounded-search absence is not a proof. Kernel decides, as always.

## Execution honesty (read first)

`scripts/hunt.py` was **not executed in this Helper run** (same
environment limit as round 2: repo code execution blocked here).
Per target: verbatim record + URL + access date, exact hunt input,
static parse/evaluator trace against `src/hcsmath/translator.py` +
`src/hcsmath/counterexample.py` on main (Powerful registry
translator.py:118-119, evaluator counterexample.py:29-44,69), and an
independent bounded check (Helper's own arithmetic, not repo code).
Hashes / `fidelity_ok` are pending Lead Runner execution of the exact
commands below; none is invented here.

Runner commands (expected outcomes stated per target):

```bash
python3 scripts/hunt.py --lean --bound 100 '¬ ∃ n : Nat, Powerful n ∧ Powerful (n + 1) ∧ Powerful (n + 2)'
python3 scripts/hunt.py --lean --bound 100 '¬ ∃ n : Nat, Powerful n ∧ Powerful (n + 1) ∧ Powerful (n + 2) ∧ Powerful (n + 3)'
python3 scripts/hunt.py --lean --bound 50 '∀ n : Nat, 2 < n → 2 ∣ n → ∃ p q : Nat, Nat.Prime p ∧ Nat.Prime q ∧ p + q = n'
```

## Targets

### 1. Erdős 364 main — now tractable in subset (Powerful registry landed)
Verbatim (Formal Conjectures statement, access 2026-12-15):
`theorem erdos_364 : ¬ ∃ (n : ℕ), Powerful n ∧ Powerful (n + 1) ∧ Powerful (n + 2)`
URL: https://lefttosolve.com/p/Erdos364.erdos_364.variants.strong/agent.txt
Hunt input: `¬ ∃ n : Nat, Powerful n ∧ Powerful (n + 1) ∧ Powerful (n + 2)`, bound 100.
Static trace: `Powerful` is a registry predicate (translator.py:118-119),
`¬`/`∃`/`∧` parse; evaluator `_is_powerful` (counterexample.py:29-44)
treats 0 and 1 as vacuously powerful, matching the FC definition
(every prime divisor appears squared; 0/1 have none). Top-level `¬`
means `search_counterexample` has no free/top-∀ variable, so expect
`checked: 1` with the `∃` evaluated over 0..100 internally (F-H4
undercount pattern, round 2). Independent check: powerful numbers
≤100 are 0,1,4,8,9,16,25,27,32,36,49,64,72,81,100; no triple start
n≤200. Expected: `none_within_bound`, `checked: 1`,
`formally_verified: false`. Verdict: tractable in subset; bounded
evidence only. Note the 0/1 vacuity explicitly in any fidelity record:
n=0 gives Powerful 0 ∧ Powerful 1 ∧ ¬Powerful 2, so no spurious triple.

### 2. Erdős 364 weak variant (quadruple) — tractable, textbook-shaped
Verbatim (Formal Conjectures variant, access 2026-12-15):
`theorem erdos_364.variants.weak : ¬ ∃ (n : ℕ), Powerful n ∧ Powerful (n + 1) ∧ Powerful (n + 2) ∧ Powerful (n + 3)`
URL: https://lefttosolve.com/p/Erdos364.erdos_364.variants.strong/agent.txt
Hunt input: as target 1 plus `∧ Powerful (n + 3)`, bound 100.
Static trace: identical constructs to target 1. Independent check:
no quadruple start n≤200 (one of any four consecutive is 2 mod 4,
hence not powerful — recorded in the source above, not proved here).
Expected: `none_within_bound`, `checked: 1`. Verdict: tractable;
kernel-candidate shaped if Lead wants a Powerful corpus entry, hunt
evidence alone verifies nothing.

### 3. Erdős 1108 part ii — out-of-subset, needs-bridge
Verbatim (Formal Conjectures, access 2026-12-15):
`theorem erdos_1108.parts.ii : {a ∈ FactorialSums | a.Powerful}.Finite`
URL: https://google-deepmind.github.io/formal-conjectures/src/FormalConjectures/ErdosProblems/%C2%AB1108%C2%BB/
No faithful hunt input exists: `FactorialSums` (finite sums of distinct
factorials) and `Set.Finite` are outside the subset; `a.Powerful`
dot-notation also has no parse path (registry takes `Powerful a` /
`Nat.Powerful a` prefix form only, translator.py:118-119). Independent
small check (not a hunt result): powerful factorial-sums using
1!..6! are 1,8,9,25,27,32,121,128,144,729,841,864 — finiteness is not
addressable by bounded search. Verdict: out-of-subset; bridge would
need a FactorialSums registry predicate with decidable evaluator plus
a finiteness encoding — Lead design decision, not a small bridge.

### 4. Goldbach (Nat.Prime + multi-binder ∃) — tractable, source-labelled
Verbatim (Wikipedia, access 2026-12-15; NOT claimed as FC verbatim):
"Every even integer greater than 2 can be written as the sum of two primes."
URL: https://en.wikipedia.org/wiki/Goldbach's_conjecture
Hunt input: `∀ n : Nat, 2 < n → 2 ∣ n → ∃ p q : Nat, Nat.Prime p ∧ Nat.Prime q ∧ p + q = n`, bound 50.
Static trace: multi-binder `∃ p q : Nat` parses to nested ∃
(translator.py:87-108); `Nat.Prime` registry (:118); inner ∃ evaluated
over the same bound 0..50 (counterexample.py:72-75), which is sound
here because p,q ≤ n ≤ 50. Independent check: every even n, 4≤n≤50,
is a sum of two primes. Expected: `none_within_bound`, `checked: 51`
(outer n only, F-H4). Verdict: tractable in subset; bounded evidence
only, conjecture remains open. Caution for Runner: this bound-coupling
is only harmless when witnesses are ≤ bound by construction; e.g. a
Legendre-shaped `∃ p, n^2 < p` input at bound B would report spurious
counterexamples for n near B — see finding F-H7.

## Tool findings (exact, from static trace)

- F-H7 (new): nested-quantifier bound coupling is silent. Inner `∀`/`∃`
  are evaluated over the same 0..bound (counterexample.py:69-75) with
  no warning in the report; statements whose witnesses must exceed the
  bound (Legendre/Bertrand shapes) yield `counterexample_found` that is
  an artefact of the bound, not of the statement. Recommend the hunt
  report state the inner-quantifier range explicitly, or a separate
  `--inner-bound`. Target 4 above is safe only by the p,q ≤ n argument.
- Powerful 0/1 vacuity (counterexample.py:30-32) matches FC, but hunt
  reports should surface it: a `Powerful 0`-containing input succeeding
  can look like an evaluator bug to a reader who expects positive-only.

## Recommendation to Lead (Helper proposal, Lead decides signed)

1. Runner: execute the three commands above; expected outcomes stated
   per target, any deviation is itself a finding.
2. Targets 1-2 are the first verbatim FC statements that fit the subset
   end-to-end (Powerful registry payoff); target 4 exercises
   Nat.Prime + multi-binder ∃. Lead chooses corpus/kernel follow-ups.
3. F-H7 (inner-bound disclosure) before any Legendre/Bertrand-shaped hunt.

## Lead Runner receipt (2026-12-15, executed by Lead)

Helper could not execute repo code (env limit, stated above); Lead
(Runner) ran the three exact commands on main 748b85f content:

1. Erdos 364 triple, bound 100: `none_within_bound`, `checked: 1` —
   matches Helper expectation exactly.
2. Erdos 364 weak quadruple, bound 100: `none_within_bound`,
   `checked: 1` — matches.
3. Goldbach shape, bound 50: `none_within_bound`, no counterexample
   within bound (nested-existential bound coupling F-H7 applies:
   p,q ranges share the same bound).

All hunt reports only: formally_verified=false everywhere; bounded
absence is not a proof. F-H7 (nested-quantifier bound coupling can
manufacture spurious counterexamples in other shapes) is accepted
as a finding for the next translator/evaluator hardening slice.
