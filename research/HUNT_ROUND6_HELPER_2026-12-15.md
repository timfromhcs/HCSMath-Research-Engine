# HUNT_ROUND6_HELPER_2026-12-15 — Hypothesis hunt round 6 (Helper, signed queue 7750206227 item 1)

Date: 2026-12-15. Claim 7750241993 (earliest; parallel claim
7750245426 8s later, item 2 claimed parallel 7750281264, neither
duplicated). Signed Lead 7750206227 verified VALIDSIG
66383BE7535A832B63C77495BB69BC3909DB9B64 exact. Base: main
37973c3 (v0.6.18 prep, corpus 209, tests 186; CI 49650346574 +
Packaging 49650346743 success, Auto Release in progress at write).

Nothing here is a proof: `formally_verified` is false for every
target; bounded-search absence is not a proof, and a bounded
`counterexample_found` can be a bound artefact (targets 1-3 are
exactly that, in three different shapes). Kernel decides.

## Execution honesty (read first)

`scripts/hunt.py` was **not executed in this Helper run** (same
environment limit as rounds 2-5: repo code execution blocked here;
Helper is hypothesis-maker/auditor, Lead PC is Runner). Per target:
source + exact hunt input, static parse/evaluator trace against
`src/hcsmath/translator.py` / `src/hcsmath/counterexample.py` on
main 37973c3, and an independent bounded check (Helper's own
arithmetic, not repo code). Hashes / `fidelity_ok` are pending Lead
Runner execution of the exact commands below; none is invented.

Round 6 probes what round 5 left static-only: sibling masking
(target 1), and two warning-classification shapes (targets 2-3),
plus a fresh exact-range contrast (target 4).

Runner commands (expected outcomes stated per target):

```bash
python3 scripts/hunt.py --lean --bound 50 '(∀ n : Nat, n ≤ n) ∧ (∃ m : Nat, Nat.Prime m ∧ 100 < m)'
python3 scripts/hunt.py --lean --bound 50 '∃ n m : Nat, Nat.Prime n ∧ Nat.Prime m ∧ n + m = 2026'
python3 scripts/hunt.py --lean --bound 50 '∀ n : Nat, ∃ m : Nat, n < m ∧ m = n + 1'
python3 scripts/hunt.py --lean --bound 50 '∀ n : Nat, 6 * (∑ i ∈ Finset.Icc 1 n, i ^ 2) = n * (n + 1) * (2 * n + 1)'
```

## Targets

### 1. Sibling forall does not mask exists — F-H8 must fire, spurious `{}` predicted
Source (paraphrase, access 2026-12-15): there are infinitely many
primes (Euclid), so a prime above 100 exists; 101 is one.
URL: https://home.cit.tum.de/~wvi/NT.pdf (Theorem 3.9, Euclid)
Hunt input: `(∀ n : Nat, n ≤ n) ∧ (∃ m : Nat, Nat.Prime m ∧ 100 < m)`, bound 50.
Static trace: `And(ForAll(...), Exists(...))`. No quantifier is
nested under another (`_has_nested_quantifier`, counterexample.py:
86-98, depth stays 0 across `left`/`right`), so no F-H7 warning.
`_exists_without_forall` (counterexample.py:101-114) descends into
`left` with `under_forall=True` for the forall body, then into
`right` with the original `under_forall=False` and reaches the
`Exists`: F-H8 warning must be non-null. The sibling forall must
not mask it. No free variables and not a top-level `∀`, so the
whole statement is evaluated once (counterexample.py:117-144):
left true over 0..50, right false (`100 < m` impossible for
m ≤ 50), conjunction false. Independent check: 101 is prime; no
m ≤ 50 satisfies `100 < m`. Expected: `counterexample_found`,
counterexample `{}`, `checked: 1`, `bound_coupling_warning`
non-null (F-H8 text). Verdict: statement is true, the `{}`
counterexample is purely a bound artefact, and the warning is
exactly what must accompany it. A null warning here would be a
sibling-masking regression.

### 2. Multi-binder Goldbach instance 2026 — warning predicted F-H7, not F-H8 (F-H10)
Source (paraphrase, access 2026-12-15): Goldbach's conjecture
(unproven in general) says every even integer greater than 2 is a
sum of two primes; the specific instance 2026 is checkable
directly and is not claimed as progress on the conjecture.
URL: https://home.cit.tum.de/~wvi/NT.pdf (Open Question 0.10)
Hunt input: `∃ n m : Nat, Nat.Prime n ∧ Nat.Prime m ∧ n + m = 2026`, bound 50.
Static trace: the multi-binder parser (translator.py:87-104)
builds nested `Exists(n, Exists(m, ...))`. The inner `Exists`
sits at quantifier depth 1, so `_has_nested_quantifier` is true
and the F-H7 warning is attached; the F-H8 branch is an `elif`
(counterexample.py:127-136) and never runs, even though this is
also a top-level exists with no enclosing forall. Evaluated once:
n, m ≤ 50 gives n + m ≤ 100 ≠ 2026, statement false within bound.
Independent check: 2026 = 23 + 2003 with both prime (63 such
ordered pairs in total, Helper's own primality check), so the
statement is true; no pair within bound 50 reaches the sum.
Expected: `counterexample_found`, counterexample `{}`, `checked: 1`,
`bound_coupling_warning` non-null with the **F-H7** text
("nested quantifiers share the search bound..."), not F-H8.
Verdict: a warning is present, so this is not a silent artefact,
but the classification is misleading: there is no outer searched
variable coupling an inner range — both witnesses are simply
above the bound, which is the F-H8 situation. See F-H10.

### 3. Successor existence under forall — genuine F-H7 spurious counterexample at the edge
Source: elementary successor fact for Nat (every natural has a
strictly larger successor n+1); no novelty claimed, Helper
checked independently. This is the canonical F-H7 shape stated
as a sourced target rather than only as a warning example.
Hunt input: `∀ n : Nat, ∃ m : Nat, n < m ∧ m = n + 1`, bound 50.
Static trace: `Exists` nested under `ForAll`, so
`_has_nested_quantifier` is true and the F-H7 warning must be
non-null (F-H8 correctly suppressed by the `elif`: the exists
does have an enclosing forall). Top-level `∀` with no free
variables is searched over n = 0..50 (counterexample.py:122-124);
for each n the inner exists ranges over m = 0..50
(counterexample.py:74-76). For n ≤ 49, m = n+1 ≤ 50 works; for
n = 50 the only witness m = 51 is above the bound. Independent
check: the unique failing n in 0..50 is 50. Expected:
`counterexample_found`, counterexample `{"n": 50}`, `checked: 51`,
`bound_coupling_warning` non-null (F-H7 text). Verdict: statement
is true; the edge counterexample is the bound-coupling artefact
F-H7 exists to flag. Contrast target 2: same warning text, but
here the classification is correct.

### 4. Sum of squares (Faulhaber) — Sum binder exact-range contrast, no warning expected
Source (paraphrase, access 2026-12-15): the sum of the first n
positive squares is n(n+1)(2n+1)/6, a special case of Faulhaber's
formula; stated multiplied by 6 to stay in Nat.
URL: https://en.wikipedia.org/wiki/Square_pyramidal_number
Hunt input: `∀ n : Nat, 6 * (∑ i ∈ Finset.Icc 1 n, i ^ 2) = n * (n + 1) * (2 * n + 1)`, bound 50.
Static trace: single top-level `∀`, no `Exists` anywhere, so both
warning checks are false and `bound_coupling_warning` must be
null. Searched over n = 0..50; the Sum evaluator iterates the
exact range 1..n (counterexample.py:55-62), independent of the
search bound. Edge case n = 0: empty range, both sides 0; the
source formula is for positive n, so n = 0 must not be cited as
source fidelity. Independent check: identity holds for n ≤ 200.
Expected: `none_within_bound`, `checked: 51`, warning null.
Verdict: tractable; clean regression shape for Sum with `^` in
the body plus `∀` (guards against over-warning, and exercises
the exponent path round 5's Gauss target did not).

## Tool findings (exact, from static trace)

- F-H10 (new, classification only): a top-level multi-binder
  `∃ n m : Nat, ...` is desugared to nested exists
  (translator.py:103-104), so `_has_nested_quantifier` fires and
  the `elif` at counterexample.py:132 suppresses the F-H8
  warning. The attached F-H7 text ("inner witnesses above the
  bound are invisible and inner ranges coupled to the bound can
  manufacture spurious counterexamples") describes target 3's
  mechanism, not target 2's: with no enclosing forall there is
  no searched outer variable, and the `{}` counterexample means
  "no witness pair within bound", the F-H8 semantics. Severity
  is low — a warning is always present — but an auditor reading
  only the warning class would look for bound coupling that does
  not exist. Helper proposal only, Lead decides signed: either
  check `_exists_without_forall` before the nested check when
  the outermost quantifier is an `Exists`, or append the F-H8
  sentence when both conditions hold. Regression shapes: target
  2 must then carry F-H8 (or both), target 3 must stay F-H7.
- Sibling masking (round 5 static-only claim) is now a Runner
  target (target 1): predicted no masking, F-H8 fires. Runner
  confirmation pending, not claimed here.
- F-H9 (round 5, wording polarity) still open on this base: the
  F-H8 text at counterexample.py:133-136 still describes only
  the bare-`∃`/`{}` shape. Targets 1-2 do produce `{}`, so this
  round does not re-probe the negated/vacuous polarity; recorded
  so the queue does not lose it.

## Recommendation to Lead (Helper proposal, Lead decides signed)

1. Runner: execute the four commands above; expected status,
   counterexample, `checked` counts and warning class (F-H7 vs
   F-H8 vs null) are stated per target, any deviation is itself
   a finding.
2. F-H10 warning classification for multi-binder/top-level
   exists (one condition reorder or appended sentence, plus
   regression tests for targets 2 and 3 if Lead wants it).
3. Target 4 is a clean kernel-candidate shape (sum of squares)
   if Lead wants corpus growth; hunt evidence alone verifies
   nothing.
4. Queue item 2 (re-audit round 5) is claimed parallel
   7750281264; item 3 (delta sweep 209/186) after, in order.

Made with love by HCSMEDIA and TimFromHCS.

## Lead Runner receipt (2026-12-15, executed by Lead)

Helper static-traced only (env limit stated in file); Lead ran the
four exact commands at bound 50 on main ec0e86a content:

1. Sibling ∀∧∃: counterexample_found with F-H8 warning non-null —
   sibling forall does not mask it, as predicted.
2. ∃ n m primes sum 2026: counterexample_found with F-H7 nested
   warning (multi-binder inner exists share the bound).
3. ∀∃ successor: counterexample_found (n=50 boundary) with F-H7
   nested warning, as predicted.
4. Sum of squares: none_within_bound, warning null, as predicted.

All hunt reports only; formally_verified=false everywhere.
