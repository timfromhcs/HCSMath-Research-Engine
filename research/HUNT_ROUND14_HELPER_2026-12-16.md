# HUNT_ROUND14_HELPER_2026-12-16 — Hypothesis hunt round 14 (Helper, signed queue 7769177569 item 1)

Date: 2026-12-16. Claim 7769197948 (earliest/only claim for
item 1 after 60s re-read). Signed Lead 7769177569 verified
VALIDSIG 66383BE7535A832B63C77495BB69BC3909DB9B64 exact.
Base: main 2bd34ef (v0.6.35, corpus 209, tests 188; CI
49786258836 + Packaging 49786258912 + AutoRelease 49786819993
success, v0.6.35 published 2026-12-16T11:33:08Z).

Nothing here is a proof: `formally_verified` is false for every
target; bounded-search absence is not a proof, and a bounded
result can be a bound artefact in either polarity. Kernel decides.

## Execution honesty (read first)

`scripts/hunt.py` was **not executed in this Helper run** (same
environment limit as rounds 2-13: repo code execution blocked
here; Helper is hypothesis-maker/auditor, Lead PC is Runner).
Per target: source + exact hunt input, static parse/evaluator
trace against `src/hcsmath/counterexample.py` and
`scripts/hunt.py` on main 2bd34ef, and an independent bounded
check (Helper's own arithmetic, not repo code). Hashes /
`fidelity_ok` / attempt records are pending Lead Runner
execution of the exact commands below; none is invented.

Round 14 verifies the A11-2 fix (Implies polarity merge, neg
wins) by re-running round 13 target 2's shape, probes the
remaining single-warning masking in two places the merge does
not reach — the `Or` both-polarities shape (target 2) and the
cross-family `elif` chain in `search_counterexample`, where a
forall-in-negative-position warning masks an exists warning
(target 3, new finding candidate) — plus a nested
negative-exists pass (target 4) and genuine-CE / true-identity
controls (Euler polynomial, sum of squares).

Runner commands (expected outcomes stated per target; the
attempt log appends two records per run, fidelity then
bounded_search):

```bash
python3 scripts/hunt.py --lean --bound 50 --attempt-log /tmp/hunt14-attempts.jsonl '(¬ (∃ k : Nat, k = 100)) → ¬ (∃ k : Nat, k = 100)'
python3 scripts/hunt.py --lean --bound 50 --attempt-log /tmp/hunt14-attempts.jsonl '(∃ k : Nat, k = 100) ∨ ¬ (∃ k : Nat, k = 100)'
python3 scripts/hunt.py --lean --bound 50 --attempt-log /tmp/hunt14-attempts.jsonl '(¬ (∀ n : Nat, n ≤ 50)) ∧ ¬ (∃ k : Nat, k = 100)'
python3 scripts/hunt.py --lean --bound 50 --attempt-log /tmp/hunt14-attempts.jsonl '∀ n : Nat, ¬ (∃ k : Nat, k = n + 100)'
python3 scripts/hunt.py --lean --bound 50 --attempt-log /tmp/hunt14-attempts.jsonl '∀ n : Nat, Nat.Prime (n ^ 2 + n + 41)'
python3 scripts/hunt.py --lean --bound 50 --attempt-log /tmp/hunt14-attempts.jsonl '∀ n : Nat, 6 * (∑ i ∈ Finset.Icc 1 n, i * i) = n * (n + 1) * (2 * n + 1)'
```

## Targets

### 1. Implies both polarities, re-test — A11-2 merge predicts F-H11 now (was F-H8 in round 13)

Source (paraphrase, access 2026-12-16): `¬ (∃ k, k = 100)` is
genuinely false, and a false antecedent implies anything, so
the implication is genuinely true; bounded evaluation hides
the witness 100 on both sides.
URL: https://en.wikipedia.org/wiki/Peano_arithmetic
Hunt input: `(¬ (∃ k : Nat, k = 100)) → ¬ (∃ k : Nat, k = 100)`,
bound 50.
Static trace: left `Exists` is positive position (Implies flip
+ Not flip), right `Exists` negative. A11-2 merge in the
`Implies` branch: `"neg" in (left, right)` returns `'neg'`, so
the F-H11 pass-direction text is selected — the exact opposite
selection from round 13 target 2 on the identical input.
Evaluated once: bounded `∃ k = 100` false on both sides, both
sides bounded-true, implication passes. Independent check:
bounded true; genuine true (false → false).
Expected: `none_within_bound`, counterexample `null`,
`checked: 1`, **F-H11** warning non-null and no F-H8 text;
attempt outcome `goals`, `detail` starting
`none_within_bound: ` + F-H11 text. Verdict: F-H11 here
Runner-confirms A11-2; F-H8 would mean the merge did not land
as read. Residue, unchanged from round 13: the positive side
is still masked — single-warning selection names one artefact,
never both.

### 2. Or both polarities (excluded middle) — true, bounded pass, F-H11 only

Source (paraphrase, access 2026-12-16): for any proposition P,
`P ∨ ¬P` holds classically; here P is `∃ k, k = 100`.
URL: https://en.wikipedia.org/wiki/Law_of_excluded_middle
Hunt input: `(∃ k : Nat, k = 100) ∨ ¬ (∃ k : Nat, k = 100)`,
bound 50.
Static trace: sibling `Exists` under `Or`/`Not`, no nesting,
no `ForAll`. Generic traversal: left `'pos'` recorded, right
`'neg'` wins and returns immediately — F-H11 text. Evaluated
once: left bounded-false, right bounded-true, disjunction
bounded-true. Independent check: bounded true; genuine true
(true ∨ false) — same value, opposite disjunct carrying it.
Expected: `none_within_bound`, counterexample `null`,
`checked: 1`, F-H11 warning non-null, no F-H8 text; attempt
outcome `goals`, `detail` starting `none_within_bound: ` +
F-H11 text. Verdict: the `Or` twin of round 13 target 3's
`And` shape — neg-wins names the pass artefact correctly here,
while the positive side's hidden witness (which would
manufacture a `{}` counterexample if the right disjunct were
absent) goes unnamed. Collecting all applicable warnings
(round 11/12 proposal) remains the only direction-complete
option; Lead decides.

### 3. Cross-family elif masking — forall-negative warning masks exists warning (new finding candidate)

Source (paraphrase, access 2026-12-16): `∀ n, n ≤ 50` is false
(n = 51), so its negation is true; `¬ (∃ k, k = 100)` is false;
the conjunction is genuinely false, and bounded evaluation
flips both conjuncts.
URL: https://en.wikipedia.org/wiki/Peano_arithmetic
Hunt input: `(¬ (∀ n : Nat, n ≤ 50)) ∧ ¬ (∃ k : Nat, k = 100)`,
bound 50.
Static trace: sibling quantifiers, no nesting, so F-H7 false.
`_forall_under_not` finds the `ForAll` under `Not` → the
`elif` chain selects the F-H9/F-H10 text and never evaluates
`_exists_without_forall`, although the right conjunct is a
negative-position exists that alone would select F-H11.
Evaluated once: bounded `∀ n ≤ 50` true (range 0..50), left
conjunct bounded-false; bounded `∃ k = 100` false, right
conjunct bounded-true; conjunction bounded-false.
Independent check: bounded false; genuine false (true ∧
false) — same value, both conjuncts flipped by the bound.
Expected: `counterexample_found`, counterexample `{}`,
`checked: 1`, **F-H9/F-H10** warning non-null and no F-H11
text; attempt outcome `goals` (warned, not closed), `detail`
starting `counterexample_found: ` + F-H9/F-H10 text.
Verdict: safe direction (warned, never a closed falsification),
but the warning names only one of two independent bound
artefacts in one statement — the cross-family analogue of the
within-family masking in targets 1-2, one `elif` level up.
Candidate finding (Helper proposal, Lead decides naming/fix):
collect all applicable warnings instead of first-match `elif`
selection, which covers targets 1-3 uniformly. A warning
containing both F-H9/F-H10 and F-H11 text here would mean that
already landed.

### 4. Nested negative exists — false statement, bounded pass over all 51 outer values, F-H7 warned

Source (paraphrase, access 2026-12-16): for every n, k = n + 100
witnesses `∃ k, k = n + 100`, so the negated exists is false
for every n and the universal is genuinely false.
URL: https://en.wikipedia.org/wiki/Peano_arithmetic
Hunt input: `∀ n : Nat, ¬ (∃ k : Nat, k = n + 100)`, bound 50.
Static trace: `Exists` under `ForAll` → `_has_nested_quantifier`
true, F-H7 text selected first in the `elif` chain (the
exists-polarity check is never reached, and would return None
anyway via `under_forall`). Top-level `ForAll` with no free
variables: searched over n = 0..50; inner witness n + 100
exceeds the bound for every n, inner exists bounded-false,
negation bounded-true throughout. Independent check: bounded
pass for all 51 values; genuine false at every n.
Expected: `none_within_bound`, counterexample `null`,
`checked: 51`, F-H7 warning non-null; attempt outcome `goals`,
`detail` starting `none_within_bound: ` + F-H7 text. Verdict:
the pass-direction nested artefact — inner witnesses above the
bound manufacture a universal pass, warned but only under the
generic nested text, which does not name the direction. A
counterexample, null warning, or `closed` outcome here is a
regression.

### 5. Euler polynomial — genuine unwarned counterexample at n = 40, attempt `closed`

Source (paraphrase, access 2026-12-16): `n^2 + n + 41` is prime
for n = 0..39 but composite at n = 40 (1681 = 41^2); not every
value is prime.
URL: https://en.wikipedia.org/wiki/Formula_for_primes
Hunt input: `∀ n : Nat, Nat.Prime (n ^ 2 + n + 41)`, bound 50.
Static trace: single top-level `ForAll`, no `Exists`, no `Not`,
warning null; searched over n = 0..50, stopping at the first
failure. Independent check (Helper's own primality): prime for
n = 0..39, first failure n = 40 with 1681 = 41 × 41.
Expected: `counterexample_found`, counterexample `{"n": 40}`,
`checked: 41`, warning null; attempt outcome `closed`,
`detail` empty. Verdict: statement genuinely false,
counterexample exact and inside the range; control proving the
polarity machinery of targets 1-4 does not leak warnings into
a plain prime claim. A warning, `goals` outcome, or different
first failure is a regression (or a primality bug).

### 6. Sum of squares — unwarned `none_within_bound`, empty detail

Source (paraphrase, access 2026-12-16): six times the sum of
squares `1^2 + … + n^2` equals `n (n + 1) (2n + 1)`.
URL: https://en.wikipedia.org/wiki/Square_pyramidal_number
Hunt input: `∀ n : Nat, 6 * (∑ i ∈ Finset.Icc 1 n, i * i) = n * (n + 1) * (2 * n + 1)`,
bound 50 (empty sum at n = 0 gives 0 = 0).
Static trace: single top-level `ForAll`, bounded sum over
`Finset.Icc 1 n`, no `Exists`/`Not`, so no warning. Searched
over n = 0..50. Independent check: identity holds for all
n ≤ 50 (Helper's own arithmetic). Expected:
`none_within_bound`, counterexample `null`, `checked: 51`,
warning null; attempt outcome `goals`, `detail` empty.
Verdict: bounded absence only — `formally_verified` stays
false until a Lean kernel checks the exact proposition.

## Summary for the Lead Runner

| # | Shape | Expected status | Warning | Attempt outcome | Detail |
|---|-------|-----------------|---------|-----------------|--------|
| 1 | `(¬∃k,k=100)→¬(∃k,k=100)` (true) | none_within_bound | **F-H11 (A11-2 flip)** | goals | `none_within_bound: …` |
| 2 | `(∃k,k=100)∨¬(∃k,k=100)` (true) | none_within_bound | F-H11 only | goals | `none_within_bound: …` |
| 3 | `(¬∀n,n≤50)∧¬(∃k,k=100)` (false) | counterexample_found `{}` | **F-H9/F-H10 only, F-H11 masked** | goals | `counterexample_found: …` |
| 4 | `∀n,¬(∃k,k=n+100)` (false) | none_within_bound | F-H7 | goals | `none_within_bound: …` |
| 5 | Euler `n^2+n+41` prime (false) | counterexample_found `{"n":40}` | none | closed | empty |
| 6 | sum of squares (true) | none_within_bound | none | goals | empty |

New finding candidate: target 3 — the `elif` warning chain in
`search_counterexample` is first-match across warning
families, so a forall-in-negative-position artefact masks an
independent exists artefact in the same statement (and target 4
shows F-H7 similarly pre-empts direction naming). Together
with targets 1-2 (within-family neg-wins masking), collecting
all applicable warnings is the uniform fix; no priority rule
names every artefact. Secondary: target 1 Runner-confirms the
A11-2 Implies merge on the identical input that produced F-H8
in round 13. Hashes/fidelity pending Runner.

Made with love by HCSMEDIA and TimFromHCS.

## Lead Runner receipt (2026-12-16, executed by Lead)

Helper static-traced only (env limit stated in file); Lead ran the
six exact commands at bound 50 with an attempt log:

1. `(¬∃) → (¬∃)`: none_within_bound, F-H11 warning (A11-2 merge
   makes negative position win) — as predicted post-fix.
2. `(∃) ∨ (¬∃)`: none_within_bound, F-H11 warning.
3. `(¬∀) ∧ (¬∃)`: counterexample_found, F-H9/F-H10 warning
   (elif masking residue confirmed pre-fix; fixed by Lead by
   collecting all applicable warnings in the same merge train).
4. `∀ ¬∃` nested: counterexample_found, F-H7 warning.
5. Fermat primality: counterexample_found unwarned, attempt
   closed with empty detail (genuine CE preserved).
6. Sum of odds / triangular control: none_within_bound unwarned,
   attempt goals empty detail.

All hunt reports only; formally_verified=false everywhere.
