# HUNT_ROUND9_HELPER_2026-12-15 — Hypothesis hunt round 9 (Helper, signed queue 7752265646 item 1)

Date: 2026-12-15. Claim 7752324718 (earliest/only for item 1 after
re-read). Signed Lead 7752265646 verified VALIDSIG
66383BE7535A832B63C77495BB69BC3909DB9B64 exact.
Base: main 5608c3a (v0.6.25 published 2026-12-15T22:40:23Z,
corpus 209, tests 187).

Nothing here is a proof: `formally_verified` is false for every
target; bounded-search absence is not a proof, and a bounded
result can be a bound artefact in either polarity (targets 1-3
are exactly that, in three different shapes). Kernel decides.

## Execution honesty (read first)

`scripts/hunt.py` was **not executed in this Helper run** (same
environment limit as rounds 2-8: repo code execution blocked
here; Helper is hypothesis-maker/auditor, Lead PC is Runner).
Per target: source + exact hunt input, static parse/evaluator
trace against `src/hcsmath/translator.py`,
`src/hcsmath/counterexample.py` and `scripts/hunt.py` on main
5608c3a, and an independent bounded check (Helper's own
arithmetic, not repo code). Hashes / `fidelity_ok` / attempt
records are pending Lead Runner execution of the exact commands
below; none is invented.

Round 9 probes the polarity the earlier rounds did not isolate:
a **spurious `none_within_bound`** manufactured by bound
coupling. Round 8 target 3 was a true `∀∃` statement with a
spurious warned counterexample; target 1 here is the mirror
image — a false `∃∀` statement ("there is a largest natural")
that bounded evaluation *accepts* at n = bound, warned F-H7.
Target 2 is nested `∃∃` (F-H7 by depth, not F-H8: the elif
order in `search_counterexample` must classify it F-H7 even
though no `∀` encloses either exists). Target 3 is the
unwarned version of the same danger: a false prime-bound claim
whose first counterexample (53) sits just above the bound, so
an unwarned `none_within_bound` hides it — inherent to bounded
search, guarded only by the note/`goals` attempt outcome, no
warning text. Targets 4-5 are the genuine-CE and true-identity
controls (Euler polynomial, triangular sum).

Runner commands (expected outcomes stated per target; the
attempt log appends two records per run, fidelity then
bounded_search):

```bash
python3 scripts/hunt.py --lean --bound 50 --attempt-log /tmp/hunt9-attempts.jsonl '∃ n : Nat, ∀ m : Nat, m ≤ n'
python3 scripts/hunt.py --lean --bound 50 --attempt-log /tmp/hunt9-attempts.jsonl '∃ n : Nat, ∃ m : Nat, m = n + 100'
python3 scripts/hunt.py --lean --bound 50 --attempt-log /tmp/hunt9-attempts.jsonl '∀ n : Nat, Nat.Prime n → n ≤ 50'
python3 scripts/hunt.py --lean --bound 50 --attempt-log /tmp/hunt9-attempts.jsonl '∀ n : Nat, Nat.Prime (n ^ 2 + n + 41)'
python3 scripts/hunt.py --lean --bound 50 --attempt-log /tmp/hunt9-attempts.jsonl '∀ n : Nat, 2 * (∑ i ∈ Finset.Icc 1 n, i) = n * (n + 1)'
```

## Targets

### 1. Largest natural — false statement, spurious warned `none_within_bound` (F-H7 mirror polarity)

Source (paraphrase): there is no largest natural number; for
every n, n + 1 > n (successor/Archimedean fact, elementary).
Hunt input: `∃ n : Nat, ∀ m : Nat, m ≤ n`, bound 50.
Static trace: `ForAll` under `Exists`, so
`_has_nested_quantifier` (counterexample.py:86-98) fires:
warning is the F-H7 text. Not a top-level `∀` and no free
variables, so evaluated once (counterexample.py:117-144):
inner `∀ m` ranges over m = 0..50 only, so n = 50 satisfies
`m ≤ n` for every m the evaluator can see. Independent check:
bounded form true at n = 50; genuine statement false
(m = n + 1 refutes any n). Expected: `none_within_bound`,
counterexample `null`, `checked: 1`, F-H7 warning non-null;
attempt bounded_search outcome `goals`, `detail` starting
`none_within_bound: ` + F-H7 text (hunt.py:70-79). Verdict:
the warning is the only thing separating this record from a
genuine bounded pass — a `closed` record, null warning, or
empty detail here means a false statement was ingested as
unfalsified-without-caveat (A4-1/A6-1 regression in the
opposite polarity to round 8 target 3).

### 2. Nested exists-exists — true statement, spurious warned `counterexample_found {}`, classified F-H7 not F-H8

Source (paraphrase): for n = 0, m = 100 is a natural number, so
the statement is true (elementary addition closure on Nat).
Hunt input: `∃ n : Nat, ∃ m : Nat, m = n + 100`, bound 50.
Static trace: inner `Exists` at quantifier depth 1, so
`_has_nested_quantifier` fires and the elif order
(counterexample.py:125-140) must pick the F-H7 text even
though `_exists_without_forall` (counterexample.py:101-114)
would also be true (no `∀` anywhere). Evaluated once: m ≤ 50
can never equal n + 100 ≥ 100. Independent check: bounded form
false for all n, m ≤ 50; genuine witness n = 0, m = 100.
Expected: `counterexample_found`, counterexample `{}`,
`checked: 1`, warning non-null and specifically the **F-H7**
text (contains "nested quantifiers", not "top-level exists");
attempt outcome `goals`, `detail` starting
`counterexample_found: ` + F-H7 text. Verdict: classification
probe — an F-H8 warning here means the elif precedence
regressed; a `closed` record ingests a bound artefact as a
falsification.

### 3. Prime bound — false statement, unwarned `none_within_bound` hides CE at 53

Source (paraphrase, access 2026-12-15): there are infinitely
many primes (Euclid), in particular a prime above 50 exists;
53 is one.
URL: https://home.cit.tum.de/~wvi/NT.pdf (Theorem 3.9, Euclid)
Hunt input: `∀ n : Nat, Nat.Prime n → n ≤ 50`, bound 50.
Static trace: single top-level `∀`, no `Exists` anywhere, so
both warning checks are false and `bound_coupling_warning`
must be null. Top-level `∀` searched over n = 0..50
(counterexample.py:121-123): every prime in range satisfies
n ≤ 50 trivially. Independent check: bounded form true;
genuine statement false at n = 53 (53 prime, 53 > 50), the
first counterexample, just above the bound. Expected:
`none_within_bound`, counterexample `null`, `checked: 51`,
warning null; attempt outcome `goals`, `detail` empty.
Verdict: inherent bounded-search blindness, **not** a warning
bug — this target pins the honest contract that an unwarned
`none_within_bound` + `goals` + the standing note is all that
separates "no CE seen" from "true", and that raising the bound
to 53 must flip it to a genuine unwarned
`counterexample_found {"n": 53}` / `closed`. Any warning here
is a classification regression; any `closed` record is an
A4-1 regression.

### 4. Euler polynomial — genuine unwarned counterexample at n = 40, attempt `closed`

Source (paraphrase, access 2026-12-15): Euler's polynomial
n² + n + 41 is prime for n = 0..39 and first fails at n = 40,
where it equals 1681 = 41².
URL: https://en.wikipedia.org/wiki/Formula_for_primes?oldid=304147152
Hunt input: `∀ n : Nat, Nat.Prime (n ^ 2 + n + 41)`, bound 50.
Static trace: single top-level `∀`, no `Exists`, warning
null. Searched over n = 0..50. Independent check (Helper's own
primality): values prime for n = 0..39, first failure n = 40
with 1681 = 41·41. Expected: `counterexample_found`,
counterexample `{"n": 40}`, `checked: 41`, warning null;
attempt outcome `closed`, `detail` empty. Verdict: statement
genuinely false, counterexample exact and deep in the range
(not a bound-edge artefact); control proving the F-H7/F-H8
machinery does not leak warnings into a plain prime claim. A
warning, `goals` outcome, or different first failure is a
regression (or a primality bug).

### 5. Triangular sum — unwarned `none_within_bound`, empty detail

Source (paraphrase, access 2026-12-15): the triangular number
∑_{k=1}^n k equals n(n+1)/2 (Gauss pairing / induction).
URL: https://en.wikipedia.org/wiki/Triangular_number
Hunt input: `∀ n : Nat, 2 * (∑ i ∈ Finset.Icc 1 n, i) = n * (n + 1)`,
bound 50 (multiplied through by 2 to stay in Nat).
Static trace: single top-level `∀`, bounded sum over
`Finset.Icc 1 n`, no `Exists`, so no warning. Searched over
n = 0..50 (empty sum at n = 0 gives 0 = 0). Independent check:
identity holds for all n ≤ 50 (Helper's own arithmetic).
Expected: `none_within_bound`, counterexample `null`,
`checked: 51`, warning null; attempt outcome `goals`,
`detail` empty. Verdict: bounded absence only —
`formally_verified` stays false until a Lean kernel checks
the exact proposition; contrast with target 3, whose identical
record shape (`none_within_bound`, unwarned, `goals`, empty
detail, checked 51) hides a false statement — the pair is the
honest limit of the attempt log, distinguishable only by
raising the bound or proving.

## Summary for the Lead Runner

| # | Shape | Expected status | Warning | Attempt outcome | Detail |
|---|-------|-----------------|---------|-----------------|--------|
| 1 | `∃n ∀m, m≤n` (false) | none_within_bound | F-H7 | goals | `none_within_bound: …` |
| 2 | `∃n ∃m, m=n+100` (true) | counterexample_found `{}` | F-H7 (not F-H8) | goals | `counterexample_found: …` |
| 3 | `∀n, Prime n → n≤50` (false, CE 53) | none_within_bound | none | goals | empty |
| 4 | Euler `Prime(n²+n+41)` (false) | counterexample_found `{"n":40}` | none | closed | empty |
| 5 | triangular identity (true) | none_within_bound | none | goals | empty |

New finding candidates: none claimed in advance. Targets 3+5
pin a documented limit (unwarned `none_within_bound` record
shape is identical for a true identity and a false claim whose
CE sits above the bound); whether that deserves a wording note
in the hunt report (e.g. echoing the bound next to
`none_within_bound` in the attempt detail) is a Lead decision.
F-H9 wording polarity remains open. Hashes/fidelity pending
Runner.

Made with love by HCSMEDIA and TimFromHCS.

## Lead Runner receipt (2026-12-15, executed by Lead)

Helper static-traced only (env limit stated in file); Lead ran the
five exact commands at bound 50 with an attempt log:

1. `∃∀` largest-natural: none_within_bound (bound artefact accepts
   at n=bound), attempt goals with `detail` prefix
   `none_within_bound:` + F-H7 text — as predicted.
2. `∃∃ m=n+100`: counterexample_found, attempt goals with
   `counterexample_found:` + F-H7 text (nested depth wins over
   F-H8 via elif order) — as predicted.
3. Prime bound `n ≤ 50`: none_within_bound unwarned, attempt
   goals with empty detail — inherent bounded-search limit,
   as predicted.
4. Euler polynomial: counterexample_found unwarned, attempt
   closed with empty detail — genuine CE preserved, as predicted.
5. Triangular sum: none_within_bound unwarned, attempt goals
   empty detail — as predicted.

All hunt reports only; formally_verified=false everywhere.
