# HUNT_ROUND10_HELPER_2026-12-16 — Hypothesis hunt round 10 (Helper, signed queue 7765134158 item 1)

Date: 2026-12-16. Claim 7765199362 (earliest/only for item 1 after
re-read). Signed Lead 7765134158 verified VALIDSIG
66383BE7535A832B63C77495BB69BC3909DB9B64 exact.
Base: main c9df95a (v0.6.28, corpus 209, tests 187; CI 49748500894
+ Packaging 49748501010 + AutoRelease 49748923996 success).

Nothing here is a proof: `formally_verified` is false for every
target; bounded-search absence is not a proof, and a bounded
result can be a bound artefact in either polarity. Kernel decides.

## Execution honesty (read first)

`scripts/hunt.py` was **not executed in this Helper run** (same
environment limit as rounds 2-9: repo code execution blocked
here; Helper is hypothesis-maker/auditor, Lead PC is Runner).
Per target: source + exact hunt input, static parse/evaluator
trace against `src/hcsmath/translator.py`,
`src/hcsmath/counterexample.py` and `scripts/hunt.py` on main
c9df95a, and an independent bounded check (Helper's own
arithmetic, not repo code). Hashes / `fidelity_ok` / attempt
records are pending Lead Runner execution of the exact commands
below; none is invented.

Round 10 probes connective polarity the earlier rounds did not
isolate: quantifiers that are **siblings** under `¬`/`∨`/`→`
rather than nested. `_has_nested_quantifier`
(counterexample.py:86-98) only fires at quantifier depth ≥ 1,
and `_exists_without_forall` (counterexample.py:101-114) only
looks for an `Exists` not enclosed by a `ForAll`; neither check
knows that a `ForAll` under a negation, in a disjunct, or in an
implication antecedent is bound-coupled in the opposite
polarity. Target 1 is the sharp case: a true statement whose
bounded evaluation fails with **no warning at all**, so the
attempt log would ingest it as a `closed` falsification
(hunt.py:70-79: `closed` iff counterexample found and not
warned). Targets 2-3 are warned, but only via the F-H8 exists
check, which does not name the forall-side artefact. Targets
4-5 are the genuine-CE and true-identity controls (Mersenne,
sum of odds).

Runner commands (expected outcomes stated per target; the
attempt log appends two records per run, fidelity then
bounded_search):

```bash
python3 scripts/hunt.py --lean --bound 50 --attempt-log /tmp/hunt10-attempts.jsonl '¬ (∀ n : Nat, n ≤ 50)'
python3 scripts/hunt.py --lean --bound 50 --attempt-log /tmp/hunt10-attempts.jsonl '(∃ k : Nat, k = 100) ∨ (∀ n : Nat, n ≤ 50)'
python3 scripts/hunt.py --lean --bound 50 --attempt-log /tmp/hunt10-attempts.jsonl '(∀ n : Nat, n ≤ 50) → (∃ k : Nat, k = 100)'
python3 scripts/hunt.py --lean --bound 50 --attempt-log /tmp/hunt10-attempts.jsonl '∀ n : Nat, Nat.Prime n → Nat.Prime (2 ^ n - 1)'
python3 scripts/hunt.py --lean --bound 50 --attempt-log /tmp/hunt10-attempts.jsonl '∀ n : Nat, (∑ i ∈ Finset.Icc 1 n, (2 * i - 1)) = n ^ 2'
```

## Targets

### 1. Negated forall — true statement, spurious **unwarned** `counterexample_found {}`, attempt `closed` (new finding candidate)

Source (paraphrase, access 2026-12-16): every natural number
has a successor, so there is no largest natural number; in
particular not every n satisfies n ≤ 50 (n = 51 refutes it).
URL: https://en.wikipedia.org/wiki/Peano_arithmetic
Hunt input: `¬ (∀ n : Nat, n ≤ 50)`, bound 50.
Static trace: top node is `Not`, not `ForAll`, and there are no
free variables, so `search_counterexample`
(counterexample.py:117-144) evaluates the whole statement once
(`checked: 1`, empty env). The inner `ForAll` ranges over
n = 0..50 only (counterexample.py:71-73), so it is bounded-true
and the negation is bounded-false. Warning checks: the single
`ForAll` sits at quantifier depth 0 (negation does not raise
depth), so `_has_nested_quantifier` is false; there is no
`Exists` at all, so `_exists_without_forall` is false; the
elif chain (counterexample.py:127-136) leaves
`bound_coupling_warning` null. Independent check: bounded form
false; genuine statement true (51 > 50). Expected:
`counterexample_found`, counterexample `{}`, `checked: 1`,
warning **null**; attempt bounded_search outcome `closed`,
`detail` empty (hunt.py:70-79). Verdict: this is a bound
artefact ingested as a closed falsification of a true
statement — the A4-1 failure mode, reached through negation
polarity rather than nesting (F-H7) or top-level exists (F-H8).
Candidate finding (Helper proposal, Lead decides naming/fix):
warn when a `ForAll` occurs in a negative position (under an
odd number of `¬`, in an implication antecedent, …) unless it
is the searched top-level forall, symmetric to F-H8. Raising
the bound does not fix the shape: `¬ (∀ n, n ≤ B)` at bound B
reproduces it for every B. A warning or `goals` outcome here
means the gap is already closed; `closed` + empty detail
confirms it.

### 2. Sibling disjunction — true statement, spurious warned `none_within_bound`, warning names only the exists side

Source (paraphrase, access 2026-12-16): 100 is a natural
number, so the left disjunct is true and the disjunction is
true regardless of the right disjunct (which is false, by the
successor fact above).
URL: https://en.wikipedia.org/wiki/Peano_arithmetic
Hunt input: `(∃ k : Nat, k = 100) ∨ (∀ n : Nat, n ≤ 50)`,
bound 50.
Static trace: `Or` of two sibling quantifiers, neither nested
inside the other, so `_has_nested_quantifier` is false (depth
stays 0 across `left`/`right`, counterexample.py:94-98).
`_exists_without_forall` finds the left `Exists` unenclosed,
so the warning is the F-H8 text. Evaluated once: left disjunct
bounded-false (k ≤ 50), right disjunct bounded-true
(n ≤ 50 for all visible n), so the disjunction is
bounded-true — but for the wrong reason: genuinely the left
disjunct is the true one and the right is false; bounded
evaluation swaps which disjunct carries the truth.
Independent check: bounded form true via right; genuine form
true via left. Expected: `none_within_bound`, counterexample
`null`, `checked: 1`, F-H8 warning non-null; attempt outcome
`goals`, `detail` starting `none_within_bound: ` + F-H8 text.
Verdict: not ingested as closed (the F-H8 warning saves it),
but the warning text describes only witness invisibility; the
actual bounded pass is manufactured by the forall disjunct.
Same polarity gap as target 1, masked here by a sibling
exists. A null warning or `closed` record is a regression.

### 3. Forall antecedent — true implication, spurious warned `counterexample_found {}`, classification incomplete

Source (paraphrase, access 2026-12-16): the antecedent is
false (51 > 50) and the consequent is true (k = 100), so the
implication is true on both grounds.
URL: https://en.wikipedia.org/wiki/Peano_arithmetic
Hunt input: `(∀ n : Nat, n ≤ 50) → (∃ k : Nat, k = 100)`,
bound 50.
Static trace: sibling quantifiers under `Implies`, no nesting,
so no F-H7; `_exists_without_forall` reaches the consequent
`Exists` (antecedent `ForAll` body contains no exists), so the
warning is F-H8. Evaluated once: antecedent bounded-true,
consequent bounded-false, implication bounded-false — both
sides are bound artefacts, in opposite polarities.
Independent check: bounded form false; genuine form true.
Expected: `counterexample_found`, counterexample `{}`,
`checked: 1`, F-H8 warning non-null; attempt outcome `goals`,
`detail` starting `counterexample_found: ` + F-H8 text.
Verdict: warned, so not a closed falsification, but the F-H8
text alone would suggest fixing the bound for the witness
would fix the result; it would not — at any bound B, the
antecedent `∀ n, n ≤ B` stays bounded-true. Compare target 1:
remove the consequent exists and the warning disappears
entirely. A `closed` record here is an A4-1 regression.

### 4. Mersenne — genuine unwarned counterexample at n = 11, attempt `closed`

Source (paraphrase, access 2026-12-16): a prime exponent does
not guarantee a Mersenne prime; the smallest counterexample
is M11 = 2^11 − 1 = 2047 = 23 × 89.
URL: https://en.wikipedia.org/wiki/Mersenne_number
Hunt input: `∀ n : Nat, Nat.Prime n → Nat.Prime (2 ^ n - 1)`,
bound 50 (Nat subtraction is truncated, but 2^n ≥ 1 always, so
no truncation artefact).
Static trace: single top-level `ForAll`, no `Exists`, warning
null; searched over n = 0..50 (counterexample.py:121-123).
Independent check (Helper's own primality): prime exponents
2, 3, 5, 7 give 3, 7, 31, 127 (prime); n = 11 gives
2047 = 23·89 (composite), the first failure. Expected:
`counterexample_found`, counterexample `{"n": 11}`,
`checked: 12`, warning null; attempt outcome `closed`,
`detail` empty. Verdict: statement genuinely false,
counterexample exact and well inside the range; control
proving the polarity machinery of targets 1-3 does not leak
warnings into a plain prime implication. A warning, `goals`
outcome, or different first failure is a regression (or a
primality bug).

### 5. Sum of odds — unwarned `none_within_bound`, empty detail

Source (paraphrase, access 2026-12-16): the sum of the first
n odd numbers equals n squared (formalised e.g. as
`sum_of_odds` in Isabelle's NatSum theory).
URL: https://isabelle.in.tum.de/website-Isabelle2019/dist/library/HOL/HOL-ex/NatSum.html
Hunt input: `∀ n : Nat, (∑ i ∈ Finset.Icc 1 n, (2 * i - 1)) = n ^ 2`,
bound 50 (Nat subtraction safe: i ≥ 1 in the sum range, so
2i − 1 is the genuine odd number; empty sum at n = 0 gives
0 = 0).
Static trace: single top-level `ForAll`, bounded sum over
`Finset.Icc 1 n`, no `Exists`, so no warning. Searched over
n = 0..50. Independent check: identity holds for all n ≤ 50
(Helper's own arithmetic). Expected: `none_within_bound`,
counterexample `null`, `checked: 51`, warning null; attempt
outcome `goals`, `detail` empty. Verdict: bounded absence
only — `formally_verified` stays false until a Lean kernel
checks the exact proposition. Contrast with target 2, whose
`none_within_bound` is warned and manufactured by a false
disjunct: the warning, not the status, carries the honesty.

## Summary for the Lead Runner

| # | Shape | Expected status | Warning | Attempt outcome | Detail |
|---|-------|-----------------|---------|-----------------|--------|
| 1 | `¬∀n, n≤50` (true) | counterexample_found `{}` | **none** | **closed** | empty |
| 2 | `(∃k,k=100)∨(∀n,n≤50)` (true) | none_within_bound | F-H8 | goals | `none_within_bound: …` |
| 3 | `(∀n,n≤50)→(∃k,k=100)` (true) | counterexample_found `{}` | F-H8 | goals | `counterexample_found: …` |
| 4 | Mersenne prime-exponent (false) | counterexample_found `{"n":11}` | none | closed | empty |
| 5 | sum of odds = n² (true) | none_within_bound | none | goals | empty |

New finding candidate: target 1 — a `ForAll` in negative
position (under `¬`; by extension implication antecedent /
disjunct, targets 2-3) is bound-coupled but unwarned unless a
sibling exists happens to trigger F-H8, so a true statement
can be ingested as a `closed` falsification with empty detail.
Proposed direction for Lead decision (not implemented here):
polarity-aware warning symmetric to F-H8 — warn on any
`ForAll` that is not the searched top-level forall and occurs
in a position where bounded-true can manufacture a
counterexample (negative polarity), and consider the dual for
`Exists` in negative position (round 5 negated-exists probe).
F-H9 wording polarity remains open. Hashes/fidelity pending
Runner.

Made with love by HCSMEDIA and TimFromHCS.

## Lead Runner receipt (2026-12-16, executed by Lead)

Helper static-traced only (env limit stated in file); Lead ran the
five exact commands at bound 50 with an attempt log:

1. `¬(∀ n ≤ 50)`: counterexample_found, warning NULL pre-fix —
   F-H9 CONFIRMED by execution (sharp case). Fixed by Lead
   (forall-under-not warning) in the same merge train.
2. `(∃ k=100) ∨ (∀ n ≤ 50)`: none_within_bound, F-H8 warning
   (attempt goals + `none_within_bound:` detail prefix).
3. `(∀ n ≤ 50) → (∃ k=100)`: counterexample_found, F-H8 warning,
   attempt goals + `counterexample_found:` detail prefix.
4. Mersenne prime claim: counterexample_found unwarned, attempt
   closed with empty detail (genuine CE preserved).
5. Sum of odds: none_within_bound unwarned, attempt goals empty
   detail.

All hunt reports only; formally_verified=false everywhere.
