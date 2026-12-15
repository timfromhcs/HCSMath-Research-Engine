# HUNT_ROUND8_HELPER_2026-12-15 — Hypothesis hunt round 8 (Helper, signed queue 7751678808 item 1)

Date: 2026-12-15. Claim 7751724432 (earliest/only for item 1 after
re-read; header-only 7751705691 was the same claim with the PGP
body missing due to a local gpg-agent socket-path failure,
superseded by the encrypted+signed claim). Signed Lead 7751678808
verified VALIDSIG 66383BE7535A832B63C77495BB69BC3909DB9B64 exact.
Base: main b72ff99 (v0.6.22 published 2026-12-15T22:16:11Z,
corpus 209, tests 187; CI 49660553960 + Packaging 49660553881 +
Auto Release 49661141053 success).

Nothing here is a proof: `formally_verified` is false for every
target; bounded-search absence is not a proof, and a bounded
result can be a bound artefact in either polarity (targets 1-3
are exactly that). Kernel decides.

## Execution honesty (read first)

`scripts/hunt.py` was **not executed in this Helper run** (same
environment limit as rounds 2-7: repo code execution blocked
here; Helper is hypothesis-maker/auditor, Lead PC is Runner).
Per target: source + exact hunt input, static parse/evaluator
trace against `src/hcsmath/translator.py`,
`src/hcsmath/counterexample.py` and `scripts/hunt.py` on main
b72ff99, and an independent bounded check (Helper's own
arithmetic, not repo code). Hashes / `fidelity_ok` / attempt
records are pending Lead Runner execution of the exact commands
below; none is invented.

Round 8 probes the A6-1 attempt-detail status prefix end to end
(`scripts/hunt.py:78-79`: detail is
`f"{ce.status}: {ce.bound_coupling_warning}"` when warned, else
empty): a warned `counterexample_found` (targets 1, 3) and a
warned `none_within_bound` (target 2) must now be distinguishable
in the attempt log by their detail prefix alone, while a genuine
unwarned counterexample stays `closed` with empty detail
(target 4) and an unwarned true identity `goals` with empty
detail (target 5). Targets 1-2 are a matched implication pair
differing only in antecedent truth, isolating the prefix from
the warning text, which is identical in both.

Runner commands (expected outcomes stated per target; the
attempt log appends two records per run, fidelity then
bounded_search):

```bash
python3 scripts/hunt.py --lean --bound 50 --attempt-log /tmp/hunt8-attempts.jsonl '1 = 1 → ∃ n : Nat, Nat.Prime n ∧ 100 < n'
python3 scripts/hunt.py --lean --bound 50 --attempt-log /tmp/hunt8-attempts.jsonl '1 = 2 → ∃ n : Nat, Nat.Prime n ∧ 100 < n'
python3 scripts/hunt.py --lean --bound 50 --attempt-log /tmp/hunt8-attempts.jsonl '∀ n : Nat, ∃ m : Nat, m = n + 100'
python3 scripts/hunt.py --lean --bound 50 --attempt-log /tmp/hunt8-attempts.jsonl '∀ n : Nat, Nat.Prime (2 * n + 3)'
python3 scripts/hunt.py --lean --bound 50 --attempt-log /tmp/hunt8-attempts.jsonl '∀ n : Nat, 6 * (∑ i ∈ Finset.Icc 1 n, i ^ 2) = n * (n + 1) * (2 * n + 1)'
```

## Targets

### 1. True antecedent, exists consequent — warned `counterexample_found`, detail prefix `counterexample_found:`

Source (paraphrase, access 2026-12-15): there are infinitely many
primes (Euclid), so a prime above 100 exists; 101 is one, hence
the implication below is true.
URL: https://home.cit.tum.de/~wvi/NT.pdf (Theorem 3.9, Euclid)
Hunt input: `1 = 1 → ∃ n : Nat, Nat.Prime n ∧ 100 < n`, bound 50.
Static trace: `Implies(Eq(1, 1), Exists(...))`; no nested
quantifier, so no F-H7. `_exists_without_forall`
(counterexample.py:101-114) descends into `right` and reaches
the `Exists`: F-H8 warning must be non-null. No free variables
and not a top-level `∀`, so evaluated once
(counterexample.py:123-144): antecedent true, consequent false
within bound (`100 < n` impossible for n ≤ 50), implication
false. Independent check: 101 is prime; no n ≤ 50 satisfies
`100 < n`. Expected: `counterexample_found`, counterexample
`{}`, `checked: 1`, `bound_coupling_warning` non-null (F-H8
text); attempt bounded_search record outcome `goals` (warned,
hunt.py:74-77), `detail` starting `counterexample_found: `
followed by the full F-H8 text (A6-1). Verdict: statement is
true, the `{}` is purely a bound artefact, and the detail
prefix is what now separates this record from target 2
downstream. A `closed` record, empty detail, or a
`none_within_bound:` prefix here is an A6-1/A4-1 regression.

### 2. False antecedent, same consequent — warned `none_within_bound`, detail prefix `none_within_bound:`

Source: same Euclid fact as target 1; with a false antecedent
the implication is vacuously true regardless of the consequent.
URL: https://home.cit.tum.de/~wvi/NT.pdf (Theorem 3.9, Euclid)
Hunt input: `1 = 2 → ∃ n : Nat, Nat.Prime n ∧ 100 < n`, bound 50.
Static trace: identical shape to target 1, so the same F-H8
warning text must be produced; evaluated once: antecedent
false, implication vacuously true (counterexample.py:77-78)
even though the consequent is false within bound. Independent
check: as target 1. Expected: `none_within_bound`,
counterexample `null`, `checked: 1`, F-H8 warning non-null and
byte-identical to target 1's; attempt outcome `goals`, `detail`
starting `none_within_bound: ` (A6-1). Verdict: matched pair
with target 1 — same warning, opposite bounded status; before
A6-1 these two attempt records were indistinguishable in
`detail`, now only the prefix differs. Any other detail
difference, or identical details, is an A6-1 regression.

### 3. Nested forall-exists — F-H7 warned `counterexample_found` with named variable

Source (paraphrase): for every natural n, n + 100 is a natural
number, so the statement below is true (elementary successor/
addition closure on Nat; no external theorem needed).
Hunt input: `∀ n : Nat, ∃ m : Nat, m = n + 100`, bound 50.
Static trace: `Exists` under `ForAll`, so
`_has_nested_quantifier` (counterexample.py:86-98) fires first:
warning is the F-H7 text, not F-H8 (elif order,
counterexample.py:131-140). Top-level `∀` with no free
variables is searched over n = 0..50; inner m ranges over
0..50 only, so already n = 0 fails (m = 100 invisible).
Independent check: first failure n = 0, witness m = 100 > 50.
Expected: `counterexample_found`, counterexample `{"n": 0}`,
`checked: 1`, F-H7 warning non-null; attempt outcome `goals`,
`detail` starting `counterexample_found: ` + F-H7 text.
Verdict: true statement, spurious named counterexample purely
from inner-bound coupling; contrast target 1's anonymous `{}`
— both must carry the same status prefix with different
warning texts. A `closed` record here would ingest a bound
artefact as a falsification (A4-1 regression).

### 4. Odd linear prime claim — genuine unwarned counterexample, attempt `closed`, empty detail

Source (paraphrase): 2n + 3 runs over odd numbers ≥ 3; not all
are prime, e.g. 9 = 3·3 at n = 3.
Hunt input: `∀ n : Nat, Nat.Prime (2 * n + 3)`, bound 50.
Static trace: single top-level `∀`, no `Exists` anywhere, so
both warning checks are false and `bound_coupling_warning`
must be null. Searched over n = 0..50. Independent check
(Helper's own primality): 3, 5, 7 prime, first failure n = 3
with 9 = 3·3. Expected: `counterexample_found`,
counterexample `{"n": 3}`, `checked: 4`, warning null; attempt
outcome `closed`, `detail` empty (hunt.py:74-79). Verdict:
statement is genuinely false and the counterexample is exact,
not a bound artefact; contrast case proving the A6-1 prefix
does not leak into unwarned records. Any warning, `goals`
outcome, or non-empty detail is a regression.

### 5. Sum-of-squares identity — unwarned `none_within_bound`, empty detail

Source (paraphrase, access 2026-12-15): the square pyramidal
number ∑_{k=1}^n k² equals n(n+1)(2n+1)/6 (Faulhaber special
case, provable by induction).
URL: https://en.wikipedia.org/wiki/Square_pyramidal_number
Hunt input:
`∀ n : Nat, 6 * (∑ i ∈ Finset.Icc 1 n, i ^ 2) = n * (n + 1) * (2 * n + 1)`,
bound 50 (multiplied through by 6 to stay in Nat).
Static trace: single top-level `∀`, bounded sum over
`Finset.Icc 1 n` (translator.py:171-176), no `Exists`, so no
warning. Searched over n = 0..50 (empty sum at n = 0 gives
0 = 0). Independent check: identity holds for all n ≤ 50
(Helper's own arithmetic). Expected: `none_within_bound`,
counterexample `null`, `checked: 51`, warning null; attempt
outcome `goals`, `detail` empty. Verdict: bounded absence
only — `formally_verified` stays false until a Lean kernel
checks the exact proposition; this target guards that the
A6-1 prefix appears only on warned records.

## Summary for the Lead Runner

| # | Shape | Expected status | Warning | Attempt outcome | Detail |
|---|-------|-----------------|---------|-----------------|--------|
| 1 | `1=1 → ∃ prime>100` | counterexample_found `{}` | F-H8 | goals | `counterexample_found: …` |
| 2 | `1=2 → ∃ prime>100` | none_within_bound | F-H8 (same text) | goals | `none_within_bound: …` |
| 3 | `∀n ∃m, m=n+100` | counterexample_found `{"n":0}` | F-H7 | goals | `counterexample_found: …` |
| 4 | `∀n Prime(2n+3)` | counterexample_found `{"n":3}` | none | closed | empty |
| 5 | sum-of-squares identity | none_within_bound | none | goals | empty |

New finding candidates: none claimed in advance; F-H9 wording
polarity (warning text describes an empty `{}` counterexample
even in target 2's `none_within_bound` shape) remains open for
Lead wording decision, now with the A6-1 prefix as the
downstream disambiguator. Hashes/fidelity pending Runner.

## Lead Runner receipt (2026-12-15, executed by Lead)

Helper static-traced only (env limit stated in file); Lead ran the
five exact commands at bound 50 with an attempt log:

1. `1=1 → ∃ prime >100`: counterexample_found, attempt goals with
   detail prefix `counterexample_found:` + F-H8 text — as predicted.
2. `1=2 → ∃ prime >100`: none_within_bound, attempt goals with
   detail prefix `none_within_bound:` + same F-H8 text — the
   A6-1 pair is now distinguishable in the log alone, as predicted.
3. `∀∃ m=n+100`: counterexample_found, attempt goals with
   `counterexample_found:` + F-H7 text — as predicted.
4. Prime polynomial: counterexample_found unwarned, attempt
   closed with empty detail — genuine CE preserved, as predicted.
5. Sum of squares: none_within_bound, attempt goals, empty
   detail — as predicted.

All hunt reports only; formally_verified=false everywhere.
