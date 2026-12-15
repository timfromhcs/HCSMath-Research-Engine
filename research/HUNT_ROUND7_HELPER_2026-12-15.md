# HUNT_ROUND7_HELPER_2026-12-15 — Hypothesis hunt round 7 (Helper, signed queue 7750967146 item 1)

Date: 2026-12-15. Claim 7750992750 (earliest/only for item 1 after
re-read; item 2 claimed parallel 7751014619, not duplicated).
Signed Lead 7750967146 verified VALIDSIG
66383BE7535A832B63C77495BB69BC3909DB9B64 exact. Base: main
0789689 (v0.6.19 published 2026-12-15T21:48:02Z, corpus 209,
tests 186; CI 49655095834 + Packaging 49655095582 + Auto Release
49655619436 success).

Nothing here is a proof: `formally_verified` is false for every
target; bounded-search absence is not a proof, and a bounded
result can be a bound artefact in either polarity (targets 1-2
are exactly that). Kernel decides.

## Execution honesty (read first)

`scripts/hunt.py` was **not executed in this Helper run** (same
environment limit as rounds 2-6: repo code execution blocked
here; Helper is hypothesis-maker/auditor, Lead PC is Runner).
Per target: source + exact hunt input, static parse/evaluator
trace against `src/hcsmath/translator.py`,
`src/hcsmath/counterexample.py` and `scripts/hunt.py` on main
0789689, and an independent bounded check (Helper's own
arithmetic, not repo code). Hashes / `fidelity_ok` / attempt
records are pending Lead Runner execution of the exact commands
below; none is invented.

Round 7 probes the A5-1 attempt-detail fix end to end: a warned
result must land in the attempt log as outcome `goals` with
`detail` carrying the full warning text (`scripts/hunt.py:70-78`,
`detail=ce.bound_coupling_warning or ""`), while a genuine
unwarned counterexample must stay `closed` with empty detail
(target 3), and an unwarned non-counterexample `goals` with
empty detail (target 4). Targets 1-2 also re-probe the F-H9
wording polarity in its two remaining shapes: negation and
implication antecedent, where the bound artefact is a spurious
`none_within_bound`, not a spurious `{}` counterexample.

Runner commands (expected outcomes stated per target; the
attempt log appends two records per run, fidelity then
bounded_search):

```bash
python3 scripts/hunt.py --lean --bound 50 --attempt-log /tmp/hunt7-attempts.jsonl '¬ ∃ n : Nat, Nat.Prime n ∧ 100 < n'
python3 scripts/hunt.py --lean --bound 50 --attempt-log /tmp/hunt7-attempts.jsonl '(∃ n : Nat, Nat.Prime n ∧ 100 < n) → 1 = 2'
python3 scripts/hunt.py --lean --bound 50 --attempt-log /tmp/hunt7-attempts.jsonl '∀ n : Nat, Nat.Prime (n * n + n + 41)'
python3 scripts/hunt.py --lean --bound 50 --attempt-log /tmp/hunt7-attempts.jsonl '∀ n : Nat, 4 * (∑ i ∈ Finset.Icc 1 n, i ^ 3) = (n * (n + 1)) ^ 2'
```

## Targets

### 1. Negated exists — F-H8 fires, spurious `none_within_bound`, attempt `goals` + detail

Source (paraphrase, access 2026-12-15): there are infinitely many
primes (Euclid), so a prime above 100 exists; 101 is one, hence
the negation below is false.
URL: https://home.cit.tum.de/~wvi/NT.pdf (Theorem 3.9, Euclid)
Hunt input: `¬ ∃ n : Nat, Nat.Prime n ∧ 100 < n`, bound 50.
Static trace: `Not(Exists(...))` (translator.py:81-104). No
nested quantifier, so no F-H7. `_exists_without_forall`
(counterexample.py:101-114) descends through `body` of the `Not`
with `under_forall=False` and reaches the `Exists`: F-H8 warning
must be non-null. No free variables and not a top-level `∀`, so
evaluated once (counterexample.py:123-144): the inner exists is
false for n ≤ 50 (`100 < n` impossible), negation true.
Independent check: 101 is prime; no n ≤ 50 satisfies `100 < n`.
Expected: `none_within_bound`, counterexample `null`,
`checked: 1`, `bound_coupling_warning` non-null (F-H8 text);
attempt bounded_search record outcome `goals`,
`detail` = the full F-H8 warning text (A5-1). Verdict: statement
is false, the bounded result is purely a bound artefact in the
opposite polarity from rounds 5-6, and the warning plus attempt
detail are exactly what must accompany it. The F-H8 wording
("an empty {} counterexample means no witness within bound")
describes a counterexample this shape never produces — see F-H9.

### 2. Exists in implication antecedent — vacuous bounded truth, attempt `goals` + detail

Source: same Euclid fact as target 1; with a true antecedent and
false consequent the implication is false.
URL: https://home.cit.tum.de/~wvi/NT.pdf (Theorem 3.9, Euclid)
Hunt input: `(∃ n : Nat, Nat.Prime n ∧ 100 < n) → 1 = 2`,
bound 50.
Static trace: `Implies(Exists(...), Eq(1, 2))`
(translator.py:63-67, parenthesised statement 109-117). No
nested quantifier; `_exists_without_forall` descends into `left`
and reaches the `Exists`: F-H8 warning must be non-null.
Evaluated once: antecedent false within bound, so the
implication is vacuously true (counterexample.py:77-78) even
though `1 = 2` is false. Independent check: 101 is prime and
above 100, so the antecedent is true unbounded and the
implication is false. Expected: `none_within_bound`,
counterexample `null`, `checked: 1`, F-H8 warning non-null;
attempt outcome `goals`, `detail` = full F-H8 text. Verdict:
second F-H9 polarity shape — the artefact is vacuous truth, and
again no `{}` counterexample exists for the warning text to
describe. A `closed` attempt record or empty detail here would
be an A5-1 regression.

### 3. Euler prime polynomial — genuine unwarned counterexample, attempt `closed`, empty detail

Source (paraphrase, access 2026-12-15): Euler's polynomial
n² + n + 41 yields primes for n = 0..39 but not for all n; at
n = 40 it gives 1681 = 41².
URL: https://en.wikipedia.org/wiki/Lucky_numbers_of_Euler
Hunt input: `∀ n : Nat, Nat.Prime (n * n + n + 41)`, bound 50.
Static trace: single top-level `∀`, no `Exists` anywhere, so
both warning checks are false and `bound_coupling_warning` must
be null. Top-level `∀` with no free variables is searched over
n = 0..50 (counterexample.py:124-125, 138-142). Independent
check (Helper's own primality): n²+n+41 is prime for n = 0..39,
first failure n = 40 with 1681 = 41·41. Expected:
`counterexample_found`, counterexample `{"n": 40}`,
`checked: 41`, warning null; attempt outcome `closed`,
`detail` empty (hunt.py:74-78: closed only for an unwarned
counterexample). Verdict: statement is genuinely false and the
counterexample is exact, not a bound artefact; this is the
contrast case proving the A5-1 downgrade does not swallow real
falsifications. Any warning, `goals` outcome or non-empty
detail here would be an over-warning regression.

### 4. Nicomachus sum of cubes — exact-range contrast, no warning, attempt `goals`, empty detail

Source (paraphrase, access 2026-12-15): Nicomachus's theorem,
the sum of the first n cubes is the square of the nth triangular
number; stated multiplied by 4 to stay in Nat without division.
URL: https://en.wikipedia.org/wiki/Squared_triangular_number
Hunt input: `∀ n : Nat, 4 * (∑ i ∈ Finset.Icc 1 n, i ^ 3) = (n * (n + 1)) ^ 2`,
bound 50.
Static trace: single top-level `∀`, no `Exists`, warning must
be null. Searched over n = 0..50; the Sum evaluator iterates the
exact range 1..n (counterexample.py:55-62), independent of the
search bound. Edge case n = 0: empty range, both sides 0; the
source theorem is for positive n, so n = 0 must not be cited as
source fidelity. Independent check: identity holds for n ≤ 200.
Expected: `none_within_bound`, `checked: 51`, warning null;
attempt outcome `goals`, `detail` empty. Verdict: tractable;
clean regression shape for Sum with `^` in the body plus `∀`,
and the unwarned-`goals` attempt contrast to targets 1-2
(warned `goals` with detail) and target 3 (`closed`).

## Tool findings (exact, from static trace)

- F-H9 (still open, now both polarity shapes specified): the
  F-H8 text at counterexample.py:133-136 describes only the
  bare-`∃`/`{}` shape. Under `¬` (target 1) or in an implication
  antecedent (target 2) the same warning fires but the artefact
  is a spurious `none_within_bound` with counterexample `null`;
  the sentence about `{}` describes nothing in the report, and
  after A5-1 that same text is also persisted as the attempt
  `detail`, so the misleading wording now propagates downstream.
  Severity low (a warning is always present and outcome stays
  `goals`), but the fix is now precisely scoped. Helper proposal
  only, Lead decides signed: make the F-H8 text polarity-neutral,
  e.g. append "under negation or in an implication antecedent the
  artefact flips to a spurious none_within_bound", or select the
  sentence by whether an odd number of `Not`/antecedent positions
  enclose the exists. Regression shapes: targets 1-2 must carry
  the polarity-correct text, round 6 target 1 must keep the
  `{}` sentence.
- A5-1 attempt detail (verification target, not a finding): the
  four targets cover all three attempt outcomes of hunt.py:74-78
  — warned `goals` + full-text detail (1-2), unwarned
  counterexample `closed` + empty detail (3), unwarned
  non-counterexample `goals` + empty detail (4). Note the Lead
  ack wording "detail=bound_coupling_warning" matches the code:
  the full warning string is stored, not a literal tag, so
  downstream consumers must match on text (F-H7/F-H8 suffix) —
  recorded so a future schema change is a deliberate decision.
- F-H10 (round 6, multi-binder warning classification) is
  unchanged on this base: counterexample.py:127-136 still checks
  nested quantifiers before exists-without-forall, so a
  top-level `∃ n m : Nat, ...` still carries the F-H7 text. Not
  re-probed this round; recorded so the queue does not lose it.

## Recommendation to Lead (Helper proposal, Lead decides signed)

1. Runner: execute the four commands above; expected status,
   counterexample, `checked` counts, warning class and attempt
   outcome/detail are stated per target, any deviation is itself
   a finding.
2. F-H9 polarity-neutral F-H8 wording (targets 1-2 are the
   regression shapes; round 6 target 1 guards the `{}` case).
3. Target 4 is a clean kernel-candidate shape (sum of cubes) if
   Lead wants corpus growth after the freeze window; hunt
   evidence alone verifies nothing.
4. Queue item 2 (re-audit round 6) is claimed parallel
   7751014619; item 3 (delta sweep 209/186) after, in order.

Made with love by HCSMEDIA and TimFromHCS.

## Lead Runner receipt (2026-12-15, executed by Lead)

Helper static-traced only (env limit stated in file); Lead ran the
four exact commands at bound 50 with an attempt log:

1. Negated exists: none_within_bound, F-H8 warning; attempt record
   outcome=goals with detail=warning text — as predicted.
2. Implication antecedent exists: none_within_bound, F-H8 warning;
   attempt goals + detail — as predicted.
3. Prime polynomial: counterexample_found (genuine, unwarned);
   attempt outcome=closed, detail="" — as predicted.
4. Sum of cubes: none_within_bound, warning null; attempt goals,
   detail="" — as predicted.

A5-1 attempt-detail fix verified end to end. All hunt reports
only; formally_verified=false everywhere.
