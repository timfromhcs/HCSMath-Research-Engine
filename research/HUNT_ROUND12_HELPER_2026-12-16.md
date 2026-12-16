# HUNT_ROUND12_HELPER_2026-12-16 — Hypothesis hunt round 12 (Helper, signed queue 7767496286 item 1)

Date: 2026-12-16. Claim 7767635825 (earliest/only valid claim for
item 1 after re-read; supersedes header-only 7767613213, a
gpg-agent failure with no body). Signed Lead 7767496286 verified
VALIDSIG 66383BE7535A832B63C77495BB69BC3909DB9B64 exact.
Base: main c925aab (v0.6.32, corpus 209, tests 187; CI
49773503076 + Packaging 49773503139 + AutoRelease 49774014890
success, v0.6.32 published 2026-12-16T10:22:05Z).
Lead-owned `agent/lead-attest6@d815822` (CI 49775962882 +
Packaging 49775962880 in progress at claim) not touched.

Nothing here is a proof: `formally_verified` is false for every
target; bounded-search absence is not a proof, and a bounded
result can be a bound artefact in either polarity. Kernel decides.

## Execution honesty (read first)

`scripts/hunt.py` was **not executed in this Helper run** (same
environment limit as rounds 2-11: repo code execution blocked
here; Helper is hypothesis-maker/auditor, Lead PC is Runner).
Per target: source + exact hunt input, static parse/evaluator
trace against `src/hcsmath/translator.py`,
`src/hcsmath/counterexample.py` and `scripts/hunt.py` on main
c925aab, and an independent bounded check (Helper's own
arithmetic, not repo code). Hashes / `fidelity_ok` / attempt
records are pending Lead Runner execution of the exact commands
below; none is invented.

Round 12 probes the F-H10 polarity fix for its dual and its
residue. `_forall_under_not` now toggles polarity at `Not` and
`Implies.left`, but `_exists_without_forall` is still
polarity-blind: it fires for an `Exists` in negative position,
where the artefact direction is reversed (manufactured pass,
not a `{}` counterexample), and its warning text still
describes the positive-position case. Target 2 shows the
single-warning `elif` chain (F-H7 > F-H9/F-H10 > F-H8) still
masking a compound artefact after the fix. Target 3 re-tests
double negation, whose hunt-11 receipt recorded a warning
pre-fix; the toggling fix predicts warning null now. Targets
4-5 are the genuine-CE and true-identity controls (Euler
polynomial, sum of odd numbers).

Runner commands (expected outcomes stated per target; the
attempt log appends two records per run, fidelity then
bounded_search):

```bash
python3 scripts/hunt.py --lean --bound 50 --attempt-log /tmp/hunt12-attempts.jsonl '¬ (∃ k : Nat, k = 100)'
python3 scripts/hunt.py --lean --bound 50 --attempt-log /tmp/hunt12-attempts.jsonl '((∀ n : Nat, n ≤ 50) → 0 = 1) ∧ (∃ k : Nat, k = 100)'
python3 scripts/hunt.py --lean --bound 50 --attempt-log /tmp/hunt12-attempts.jsonl '¬ ¬ (∀ n : Nat, n ≤ 50)'
python3 scripts/hunt.py --lean --bound 50 --attempt-log /tmp/hunt12-attempts.jsonl '∀ n : Nat, Nat.Prime (n ^ 2 + n + 41)'
python3 scripts/hunt.py --lean --bound 50 --attempt-log /tmp/hunt12-attempts.jsonl '∀ n : Nat, (∑ i ∈ Finset.Icc 1 n, (2 * i - 1)) = n ^ 2'
```

## Targets

### 1. Negated exists — false statement, bounded pass, F-H8 warning over-fires with wrong artefact text (new finding candidate, dual of F-H10)

Source (paraphrase, access 2026-12-16): 100 is a natural
number, so `∃ k, k = 100` is true and its negation is false;
a witness above a search bound is invisible to bounded search.
URL: https://en.wikipedia.org/wiki/Peano_arithmetic
Hunt input: `¬ (∃ k : Nat, k = 100)`, bound 50.
Static trace: evaluated once (`checked: 1`); inner `Exists`
ranges over k = 0..50 only, so it is bounded-false and the
negation is bounded-true. Warning checks: no quantifier
nesting (F-H7 false); no `ForAll`, so `_forall_under_not` is
false; `_exists_without_forall` finds the `Exists` not under
any `ForAll` and returns true — it never looks at polarity
(`Not`/`Implies` ancestors are traversed via generic
`left`/`right`/`body` attributes with `under_forall`
unchanged). So the `elif` chain selects the F-H8 warning,
whose text says an empty `{}` counterexample means no witness
within bound. Independent check: bounded form true; genuine
form false. Expected: `none_within_bound`, counterexample
`null`, `checked: 1`, F-H8 warning non-null; attempt outcome
`goals`, `detail` starting `none_within_bound: ` + F-H8 text.
Verdict: safe direction (warned, never a closed falsification),
but the warning names the wrong artefact: there is no `{}`
counterexample here; the bound manufactured a pass by hiding
the witness that refutes the negation. This is the exact dual
of the F-H10 antecedent-forall gap, one level down: polarity
is now tracked for `ForAll` but not for `Exists`. Candidate
finding (Helper proposal, Lead decides naming/fix): make the
exists check polarity-aware — positive-position exists warns
as F-H8 (hidden witness, spurious `{}`), negative-position
exists (under odd `Not`/`Implies.left` flips) warns with
pass-direction text (hidden witness manufactures
`none_within_bound`), mirroring `_forall_under_not`. Same
shape in an antecedent: `(∃ k : Nat, k = 100) → 0 = 1` is
genuinely false, bounded-true, predicted F-H8-warned
`none_within_bound`. A null warning or pass-direction text
here means the dual is already handled.

### 2. Compound antecedent-forall + exists — true statement, spurious warned `counterexample_found {}`, F-H8 still masked by elif (residue)

Source (paraphrase, access 2026-12-16): both conjuncts are
genuinely true — `(∀ n, n ≤ 50) → 0 = 1` by n = 51 refuting
the antecedent, and `∃ k, k = 100` by k = 100 — so the
conjunction is true.
URL: https://en.wikipedia.org/wiki/Peano_arithmetic
Hunt input: `((∀ n : Nat, n ≤ 50) → 0 = 1) ∧ (∃ k : Nat, k = 100)`,
bound 50.
Static trace: sibling quantifiers under `And`/`Implies`, no
nesting, so no F-H7. `_forall_under_not` flips at
`Implies.left` and finds the antecedent `ForAll` in negative
position, so the `elif` chain selects F-H9/F-H10 and never
reports F-H8, although `_exists_without_forall` would also be
true for the right conjunct. Evaluated once: left conjunct
bounded-false (antecedent bounded-true, consequent false),
right conjunct bounded-false (witness 100 > 50), conjunction
bounded-false. Independent check: bounded form false; genuine
form true. Expected: `counterexample_found`, counterexample
`{}`, `checked: 1`, F-H9/F-H10 warning non-null and **no**
F-H8 text; attempt outcome `goals`, `detail` starting
`counterexample_found: ` + F-H9/F-H10 text only. Verdict:
warned, so not a closed falsification, but hunt-11 target 3's
masking residue survives the F-H10 fix in antecedent form:
raising the bound past 51 fixes the named side and still
leaves the result wrong via the unnamed exists side until the
bound also passes 100. Candidate improvement (Lead decides,
unchanged from round 11): collect all applicable warnings
(list or joined text) instead of first-match `elif`. Warning
text containing both F-H9/F-H10 and F-H8 would mean this is
already fixed.

### 3. Double negation re-test — false statement, bounded pass, warning now predicted null (parity toggle landed)

Source (paraphrase, access 2026-12-16): as round 11,
`∀ n, n ≤ 50` is false (n = 51), so its double negation is
false.
URL: https://en.wikipedia.org/wiki/Peano_arithmetic
Hunt input: `¬ ¬ (∀ n : Nat, n ≤ 50)`, bound 50.
Static trace: evaluated once; inner `ForAll` bounded-true, so
`¬¬` of it is bounded-true. `_forall_under_not` now toggles:
outer `Not` sets negative, inner `Not` flips it back, so the
`ForAll` is in positive position and the check returns false;
no `Exists`, no nesting; warning null. Independent check:
bounded form true; genuine form false. Expected:
`none_within_bound`, counterexample `null`, `checked: 1`,
warning **null**; attempt outcome `goals`, `detail` empty.
Verdict: this is the parity decision the F-H10 fix made —
even-parity forall is treated exactly like a plain top-level
forall (`∀ n, n ≤ 50` alone is likewise unwarned
`none_within_bound`), so the manufactured pass is the inherent
bounded-absence caveat, carried by the `none_within_bound`
status and note, not by a warning. Recorded so the change
from the hunt-11 Runner receipt (warning fired, conservative)
is explicit and intentional, not a silent regression: if the
Lead wants even-parity bound-coupled passes warned, that is a
new decision, and target 1's dual exists check is the same
decision on the other quantifier. A non-null warning here
would mean parity toggling did not land as read.

### 4. Euler polynomial — genuine unwarned counterexample at n = 40, attempt `closed`

Source (paraphrase, access 2026-12-16): Euler's polynomial
`n^2 + n + 41` is prime for n = 0..39, but at n = 40 it gives
1681 = 41 × 41, the smallest composite value for n ≥ 0.
URL: https://en.wikipedia.org/wiki/Formula_for_primes
Hunt input: `∀ n : Nat, Nat.Prime (n ^ 2 + n + 41)`, bound 50.
Static trace: single top-level `ForAll`, no `Exists`, no `Not`,
warning null; searched over n = 0..50, stopping at the first
failure. Independent check (Helper's own primality): prime
for n = 0..39; n = 40 gives 1681 = 41·41 (composite), the
first failure. Expected: `counterexample_found`,
counterexample `{"n": 40}`, `checked: 41`, warning null;
attempt outcome `closed`, `detail` empty. Verdict: statement
genuinely false, counterexample exact and inside the range;
control proving the polarity machinery of targets 1-3 does
not leak warnings into a plain prime claim, and that a long
prime streak (40 values) is not mistaken for evidence. A
warning, `goals` outcome, or different first failure is a
regression (or a primality/exponent bug).

### 5. Sum of odd numbers — unwarned `none_within_bound`, empty detail

Source (paraphrase, access 2026-12-16): the sum of the first
n odd numbers `1 + 3 + … + (2n-1)` equals `n^2`.
URL: https://byjus.com/maths/sum-of-odd-numbers/
Hunt input: `∀ n : Nat, (∑ i ∈ Finset.Icc 1 n, (2 * i - 1)) = n ^ 2`,
bound 50 (empty sum at n = 0 gives 0 = 0; Nat truncated
subtraction never bites since i ≥ 1 in the sum range).
Static trace: single top-level `ForAll`, bounded sum over
`Finset.Icc 1 n`, no `Exists`/`Not`, so no warning. Searched
over n = 0..50. Independent check: identity holds for all
n ≤ 50 (Helper's own arithmetic). Expected:
`none_within_bound`, counterexample `null`, `checked: 51`,
warning null; attempt outcome `goals`, `detail` empty.
Verdict: bounded absence only — `formally_verified` stays
false until a Lean kernel checks the exact proposition.
Contrast with target 3, whose `none_within_bound` is likewise
unwarned but manufactured by a false inner forall: identical
status/warning/detail, opposite genuineness — the
`none_within_bound` label, never the silence, carries the
honesty.

## Summary for the Lead Runner

| # | Shape | Expected status | Warning | Attempt outcome | Detail |
|---|-------|-----------------|---------|-----------------|--------|
| 1 | `¬(∃k,k=100)` (false) | none_within_bound | F-H8 (wrong artefact text) | goals | `none_within_bound: …` |
| 2 | `((∀n,n≤50)→0=1)∧(∃k,k=100)` (true) | counterexample_found `{}` | F-H9/F-H10 only, F-H8 masked | goals | `counterexample_found: …` |
| 3 | `¬¬(∀n,n≤50)` (false) | none_within_bound | **none** (parity toggle) | goals | empty |
| 4 | Euler `n²+n+41` prime (false) | counterexample_found `{"n":40}` | none | closed | empty |
| 5 | sum of odds `= n²` (true) | none_within_bound | none | goals | empty |

New finding candidate: target 1 — `_exists_without_forall` is
polarity-blind, the dual of the F-H10 gap: an `Exists` in
negative position manufactures a bounded pass, but the F-H8
warning text still describes a `{}` counterexample that was
never reported. Secondary: target 2 the `elif` chain still
masks compound artefacts after the polarity fix, and target 3
records the parity-toggle consequence (double-negation pass
now unwarned, as with a plain forall). Proposed direction for
Lead decision (not implemented here): polarity-aware exists
check with direction-correct warning text, plus collecting
all applicable warnings. Hashes/fidelity pending Runner.

Made with love by HCSMEDIA and TimFromHCS.

## Lead Runner receipt (2026-12-16, executed by Lead)

Helper static-traced only (env limit stated in file); Lead ran the
five exact commands at bound 50 with an attempt log:

1. `¬(∃ k=100)`: none_within_bound (spurious pass), F-H8 warning
   fired pre-fix with positive-position text — F-H11 CONFIRMED.
   Fixed by Lead (polarity-aware exists warning) in same merge.
2. Compound antecedent-forall ∧ exists: counterexample_found,
   F-H9/F-H10 warning only (elif masking residue, as recorded).
3. Double negation `¬¬∀`: none_within_bound, warning null
   (polarity toggle correct) — as predicted post-fix.
4. Fermat primality: counterexample_found unwarned, attempt
   closed with empty detail (genuine CE preserved).
5. Sum of odds: none_within_bound unwarned, attempt goals empty
   detail.

All hunt reports only; formally_verified=false everywhere.
