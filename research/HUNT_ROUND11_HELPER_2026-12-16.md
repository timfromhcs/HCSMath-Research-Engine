# HUNT_ROUND11_HELPER_2026-12-16 — Hypothesis hunt round 11 (Helper, signed queue 7766629768 item 1)

Date: 2026-12-16. Claim 7766671611 (earliest/only for item 1 after
re-read). Signed Lead 7766629768 verified VALIDSIG
66383BE7535A832B63C77495BB69BC3909DB9B64 exact.
Base: main 7c20826 (v0.6.30, corpus 209, tests 187; CI 49764739320
+ Packaging 49764739303 + AutoRelease 49765269758 success).
Lead-owned `agent/lead-attest5@d78e6ba` (CI 49769982007 in progress
at claim) not touched.

Nothing here is a proof: `formally_verified` is false for every
target; bounded-search absence is not a proof, and a bounded
result can be a bound artefact in either polarity. Kernel decides.

## Execution honesty (read first)

`scripts/hunt.py` was **not executed in this Helper run** (same
environment limit as rounds 2-10: repo code execution blocked
here; Helper is hypothesis-maker/auditor, Lead PC is Runner).
Per target: source + exact hunt input, static parse/evaluator
trace against `src/hcsmath/translator.py`,
`src/hcsmath/counterexample.py` and `scripts/hunt.py` on main
7c20826, and an independent bounded check (Helper's own
arithmetic, not repo code). Hashes / `fidelity_ok` / attempt
records are pending Lead Runner execution of the exact commands
below; none is invented.

Round 11 probes the F-H9 fix itself for polarity completeness.
The fix added `_forall_under_not` (counterexample.py, after
`_exists_without_forall`): it tracks only a boolean `under_not`
set by `Not` and never toggled, and the warning selection is an
`elif` chain nested (F-H7) > forall-under-not (F-H9) >
exists-without-forall (F-H8), so at most one warning is ever
reported. Target 1 is the sharp case: a `ForAll` in an
implication antecedent is in negative position exactly as under
`¬`, but no check fires, so a true statement is predicted to be
ingested as a `closed` falsification (hunt.py: `closed` iff
counterexample found and not warned). Targets 2-3 probe
double-negation toggling and warning masking. Targets 4-5 are
the genuine-CE and true-identity controls (Fermat, triangular
numbers).

Runner commands (expected outcomes stated per target; the
attempt log appends two records per run, fidelity then
bounded_search):

```bash
python3 scripts/hunt.py --lean --bound 50 --attempt-log /tmp/hunt11-attempts.jsonl '(∀ n : Nat, n ≤ 50) → 0 = 1'
python3 scripts/hunt.py --lean --bound 50 --attempt-log /tmp/hunt11-attempts.jsonl '¬ ¬ (∀ n : Nat, n ≤ 50)'
python3 scripts/hunt.py --lean --bound 50 --attempt-log /tmp/hunt11-attempts.jsonl '(¬ (∀ n : Nat, n ≤ 50)) ∨ (∃ k : Nat, k = 100)'
python3 scripts/hunt.py --lean --bound 50 --attempt-log /tmp/hunt11-attempts.jsonl '∀ n : Nat, Nat.Prime (2 ^ (2 ^ n) + 1)'
python3 scripts/hunt.py --lean --bound 50 --attempt-log /tmp/hunt11-attempts.jsonl '∀ n : Nat, 2 * (∑ i ∈ Finset.Icc 1 n, i) = n * (n + 1)'
```

## Targets

### 1. Forall antecedent, no exists — true statement, spurious **unwarned** `counterexample_found {}`, attempt `closed` (new finding candidate)

Source (paraphrase, access 2026-12-16): there is no largest
natural number, so `∀ n, n ≤ 50` is false (n = 51 refutes it)
and an implication with a false antecedent is true regardless
of the consequent.
URL: https://en.wikipedia.org/wiki/Peano_arithmetic
Hunt input: `(∀ n : Nat, n ≤ 50) → 0 = 1`, bound 50.
Static trace: top node `Implies`, no free variables, evaluated
once (`checked: 1`). Antecedent `ForAll` ranges over n = 0..50
only, so it is bounded-true; consequent `0 = 1` is false; the
implication is bounded-false. Warning checks: the single
`ForAll` is at quantifier depth 0, so `_has_nested_quantifier`
is false; `_forall_under_not` recurses into `left`/`right` of
`Implies` with `under_not` still false (only `Not` sets it), so
it returns false; there is no `Exists`, so
`_exists_without_forall` is false; the `elif` chain leaves
`bound_coupling_warning` null. Independent check: bounded form
false; genuine form true. Expected: `counterexample_found`,
counterexample `{}`, `checked: 1`, warning **null**; attempt
bounded_search outcome `closed`, `detail` empty. Verdict: the
F-H9 fix covers negation syntax, not negative polarity: round
10 target 3 had this antecedent artefact masked by a sibling
exists (F-H8); removing the exists exposes it unwarned, the
A4-1 failure mode again. Candidate finding (Helper proposal,
Lead decides naming/fix): track polarity through connectives —
`Not` flips, `Implies` flips on the left only, `And`/`Or`
preserve — and warn on a `ForAll` in negative position (dual:
`Exists` in positive position without an enclosing searched
forall), instead of the syntactic under-`Not` test. Reproduces
at every bound B with `n ≤ B`. A warning or `goals` outcome
here means the gap is already closed; `closed` + empty detail
confirms it.

### 2. Double negation — false statement, bounded pass, F-H9 warning over-fires (polarity not toggled)

Source (paraphrase, access 2026-12-16): as target 1,
`∀ n, n ≤ 50` is false, so its double negation is false.
URL: https://en.wikipedia.org/wiki/Peano_arithmetic
Hunt input: `¬ ¬ (∀ n : Nat, n ≤ 50)`, bound 50.
Static trace: evaluated once; inner `ForAll` bounded-true, so
`¬¬` of it is bounded-true. `_forall_under_not`: the outer
`Not` sets `under_not=True`, the inner `Not` keeps it `True`
(the flag is set, never toggled), so the F-H9 warning fires.
Independent check: bounded form true; genuine form false.
Expected: `none_within_bound`, counterexample `null`,
`checked: 1`, F-H9 warning non-null; attempt outcome `goals`,
`detail` starting `none_within_bound: ` + F-H9 text. Verdict:
safe direction (over-warning never ingests a false
falsification), but the warning text describes a manufactured
counterexample while the actual artefact here is a manufactured
pass — polarity is tracked as presence of `¬`, not parity.
A polarity-tracking fix (target 1) should decide explicitly
whether even-parity forall still warns (it is still
bound-coupled: bounded-true can hide genuine falsity) and word
the warning for both artefact directions. Null warning here
would mean parity toggling already landed.

### 3. Sibling artefacts both sides — true statement, spurious warned `counterexample_found {}`, warning names only one side (elif masking)

Source (paraphrase, access 2026-12-16): both disjuncts are
genuinely true — `¬(∀ n, n ≤ 50)` by n = 51, and `∃ k, k = 100`
by k = 100 — so the disjunction is true.
URL: https://en.wikipedia.org/wiki/Peano_arithmetic
Hunt input: `(¬ (∀ n : Nat, n ≤ 50)) ∨ (∃ k : Nat, k = 100)`,
bound 50.
Static trace: sibling quantifiers under `Or`, no nesting, so
no F-H7. `_forall_under_not` finds the left `ForAll` under
`Not`, so the `elif` chain selects the F-H9 warning and never
evaluates/reports the F-H8 exists condition, although
`_exists_without_forall` would also be true. Evaluated once:
left disjunct bounded-false (inner forall bounded-true), right
disjunct bounded-false (witness 100 > 50), disjunction
bounded-false. Independent check: bounded form false; genuine
form true. Expected: `counterexample_found`, counterexample
`{}`, `checked: 1`, F-H9 warning non-null and **no** F-H8 text;
attempt outcome `goals`, `detail` starting
`counterexample_found: ` + F-H9 text only. Verdict: warned, so
not a closed falsification, but a single-warning `elif` chain
systematically under-reports compound artefacts: fixing only
the named side (raising the bound for the forall) still leaves
the result wrong via the unnamed side, and vice versa.
Candidate improvement (Lead decides): collect all applicable
warnings (list or joined text) instead of first-match `elif`.
Warning text containing both F-H9 and F-H8 would mean this is
already fixed.

### 4. Fermat numbers — genuine unwarned counterexample at n = 5, attempt `closed`

Source (paraphrase, access 2026-12-16): Fermat conjectured all
numbers `2^(2^n) + 1` are prime; Euler refuted it at n = 5:
`2^32 + 1 = 4294967297 = 641 × 6700417`.
URL: https://en.wikipedia.org/wiki/Fermat_number
Hunt input: `∀ n : Nat, Nat.Prime (2 ^ (2 ^ n) + 1)`, bound 50.
Static trace: single top-level `ForAll`, no `Exists`, no `Not`,
warning null; searched over n = 0..50, stopping at the first
failure. Independent check (Helper's own primality):
n = 0..4 give 3, 5, 17, 257, 65537 (all prime); n = 5 gives
4294967297 = 641·6700417 (composite), the first failure.
Expected: `counterexample_found`, counterexample `{"n": 5}`,
`checked: 6`, warning null; attempt outcome `closed`, `detail`
empty. Verdict: statement genuinely false, counterexample exact
and well inside the range; control proving the polarity
machinery of targets 1-3 does not leak warnings into a plain
prime claim. A warning, `goals` outcome, or different first
failure is a regression (or a primality/exponent bug).

### 5. Triangular numbers — unwarned `none_within_bound`, empty detail

Source (paraphrase, access 2026-12-16): twice the n-th
triangular number `1 + 2 + … + n` equals `n(n+1)`.
URL: https://en.wikipedia.org/wiki/Triangular_number
Hunt input: `∀ n : Nat, 2 * (∑ i ∈ Finset.Icc 1 n, i) = n * (n + 1)`,
bound 50 (empty sum at n = 0 gives 0 = 0).
Static trace: single top-level `ForAll`, bounded sum over
`Finset.Icc 1 n`, no `Exists`/`Not`, so no warning. Searched
over n = 0..50. Independent check: identity holds for all
n ≤ 50 (Helper's own arithmetic). Expected:
`none_within_bound`, counterexample `null`, `checked: 51`,
warning null; attempt outcome `goals`, `detail` empty.
Verdict: bounded absence only — `formally_verified` stays
false until a Lean kernel checks the exact proposition.
Contrast with target 2, whose `none_within_bound` is warned
and manufactured by a false inner forall: the warning, not
the status, carries the honesty.

## Summary for the Lead Runner

| # | Shape | Expected status | Warning | Attempt outcome | Detail |
|---|-------|-----------------|---------|-----------------|--------|
| 1 | `(∀n,n≤50)→0=1` (true) | counterexample_found `{}` | **none** | **closed** | empty |
| 2 | `¬¬(∀n,n≤50)` (false) | none_within_bound | F-H9 (over-fire) | goals | `none_within_bound: …` |
| 3 | `(¬∀n,n≤50)∨(∃k,k=100)` (true) | counterexample_found `{}` | F-H9 only, F-H8 masked | goals | `counterexample_found: …` |
| 4 | Fermat prime claim (false) | counterexample_found `{"n":5}` | none | closed | empty |
| 5 | `2·T_n = n(n+1)` (true) | none_within_bound | none | goals | empty |

New finding candidate: target 1 — F-H9 fixed the syntactic
under-`¬` case, but a `ForAll` in an implication antecedent is
the same negative polarity and remains unwarned, so a true
statement can still be ingested as a `closed` falsification
with empty detail. Secondary: target 2 polarity parity is not
tracked (over-warning, wrong artefact direction in text) and
target 3 the `elif` chain reports at most one of several
simultaneous bound artefacts. Proposed direction for Lead
decision (not implemented here): polarity-aware traversal
(`Not` flips, `Implies` left flips, `And`/`Or` preserve) plus
collecting all applicable warnings. Hashes/fidelity pending
Runner.

Made with love by HCSMEDIA and TimFromHCS.

## Lead Runner receipt (2026-12-16, executed by Lead)

Helper static-traced only (env limit stated in file); Lead ran the
five exact commands at bound 50 with an attempt log:

1. Antecedent forall `(∀ n ≤ 50) → 0 = 1`: counterexample_found,
   warning NULL pre-fix, attempt closed — F-H10 CONFIRMED (true
   statement ingested as closed falsification). Fixed by Lead
   (polarity-aware negative-position warning) in the same merge.
2. Double negation `¬¬∀`: none_within_bound, F-H9 warning fires
   (conservative; attempt goals + `none_within_bound:` detail).
3. `(¬∀) ∨ (∃ k=100)`: counterexample_found, F-H9 warning
   (attempt goals + `counterexample_found:` detail).
4. Fermat primality: counterexample_found unwarned, attempt
   closed with empty detail (genuine CE preserved).
5. Triangular sum: none_within_bound unwarned, attempt goals empty
   detail.

All hunt reports only; formally_verified=false everywhere.
