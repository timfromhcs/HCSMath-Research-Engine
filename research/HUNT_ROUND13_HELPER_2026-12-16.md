# HUNT_ROUND13_HELPER_2026-12-16 — Hypothesis hunt round 13 (Helper, signed queue 7768201510 item 1)

Date: 2026-12-16. Claim 7768247622 (earliest/only claim for
item 1 after re-read). Signed Lead 7768201510 verified VALIDSIG
66383BE7535A832B63C77495BB69BC3909DB9B64 exact.
Base: main 7b81806 (v0.6.33, corpus 209, tests 187; CI
49779490861 + Packaging 49779490925 + AutoRelease 49780059636
success, v0.6.33 published 2026-12-16T10:55:25Z). Hunt round 12
merged cb933d3 with F-H11 fix c545b42; AGENT_COMMS lease expired
2026-12-15T12:59:00Z, sha256 prefix 8d0aa7d6197ae303 unchanged.

Nothing here is a proof: `formally_verified` is false for every
target; bounded-search absence is not a proof, and a bounded
result can be a bound artefact in either polarity. Kernel decides.

## Execution honesty (read first)

`scripts/hunt.py` was **not executed in this Helper run** (same
environment limit as rounds 2-12: repo code execution blocked
here; Helper is hypothesis-maker/auditor, Lead PC is Runner).
Per target: source + exact hunt input, static parse/evaluator
trace against `src/hcsmath/counterexample.py` and
`scripts/hunt.py` on main 7b81806, and an independent bounded
check (Helper's own arithmetic, not repo code). Hashes /
`fidelity_ok` / attempt records are pending Lead Runner
execution of the exact commands below; none is invented.

Round 13 probes the F-H11 polarity-aware exists fix
(`_exists_without_forall` now returns `'neg'`/`'pos'`/None).
Target 1 verifies the antecedent form (round 12 Runner-confirmed
only the `Not` form; the regression test also covers only
`¬ (∃ k, k = 100)`). Targets 2-3 show the fix's residue when
both polarities occur in one statement: the generic `And`/`Or`
traversal lets `'neg'` win, but the `Implies` branch returns the
first non-None side via `or`, so a positive-position exists on
the left masks a negative-position exists on the right — and the
single warning then names the wrong artefact direction again,
one level up from F-H11. Target 4 is the exists parity re-test
(dual of round 12 target 3). Targets 5-6 are the genuine-CE and
true-identity controls (Fermat numbers, triangular sum).

Runner commands (expected outcomes stated per target; the
attempt log appends two records per run, fidelity then
bounded_search):

```bash
python3 scripts/hunt.py --lean --bound 50 --attempt-log /tmp/hunt13-attempts.jsonl '(∃ k : Nat, k = 100) → 0 = 1'
python3 scripts/hunt.py --lean --bound 50 --attempt-log /tmp/hunt13-attempts.jsonl '(¬ (∃ k : Nat, k = 100)) → ¬ (∃ k : Nat, k = 100)'
python3 scripts/hunt.py --lean --bound 50 --attempt-log /tmp/hunt13-attempts.jsonl '(∃ k : Nat, k = 100) ∧ ¬ (∃ k : Nat, k = 100)'
python3 scripts/hunt.py --lean --bound 50 --attempt-log /tmp/hunt13-attempts.jsonl '¬ ¬ (∃ k : Nat, k = 100)'
python3 scripts/hunt.py --lean --bound 50 --attempt-log /tmp/hunt13-attempts.jsonl '∀ n : Nat, Nat.Prime (2 ^ n + 1)'
python3 scripts/hunt.py --lean --bound 50 --attempt-log /tmp/hunt13-attempts.jsonl '∀ n : Nat, 2 * (∑ i ∈ Finset.Icc 1 n, i) = n * (n + 1)'
```

## Targets

### 1. Antecedent exists — false statement, bounded pass, F-H11 warning predicted (fix verification, antecedent form)

Source (paraphrase, access 2026-12-16): 100 is a natural
number, so `∃ k, k = 100` is true and an implication with that
antecedent and a false consequent is false.
URL: https://en.wikipedia.org/wiki/Peano_arithmetic
Hunt input: `(∃ k : Nat, k = 100) → 0 = 1`, bound 50.
Static trace: evaluated once (`checked: 1`); antecedent
`Exists` ranges over k = 0..50 only, bounded-false, so the
implication is bounded-true. Warning checks: no nesting (F-H7
false); no `ForAll` (F-H9/F-H10 false); `_exists_without_forall`
enters `Implies.left` with polarity flipped, finds the `Exists`
in negative position, returns `'neg'`, so the `elif` chain
selects the F-H11 pass-direction text. Independent check:
bounded form true; genuine form false. Expected:
`none_within_bound`, counterexample `null`, `checked: 1`,
F-H11 warning non-null; attempt outcome `goals`, `detail`
starting `none_within_bound: ` + F-H11 text. Verdict: if the
Runner sees F-H11 here, the fix covers both negative-position
shapes (`Not` confirmed round 12, antecedent now); an F-H8 text
or null warning means the antecedent flip did not land as read.
Note the regression test in `tests/test_counterexample.py`
covers only the `Not` form — an antecedent-form assertion is a
candidate test addition (Lead decides).

### 2. Implies both polarities — true statement, bounded pass, F-H8 text predicted masking the F-H11 side (new finding candidate)

Source (paraphrase, access 2026-12-16): `¬ (∃ k, k = 100)` is
genuinely false, and a false antecedent implies anything, so
the implication is genuinely true; bounded evaluation hides
the witness 100 on both sides.
URL: https://en.wikipedia.org/wiki/Peano_arithmetic
Hunt input: `(¬ (∃ k : Nat, k = 100)) → ¬ (∃ k : Nat, k = 100)`,
bound 50.
Static trace: sibling `Exists` under `Not`/`Implies`, no
nesting, no `ForAll`. `_exists_without_forall` on the
`Implies`: left side is entered with polarity flipped, then
`Not` flips it back, so the left `Exists` is in **positive**
position and returns `'pos'`; the `or` chain short-circuits and
the right side — `Exists` under a single `Not`, negative
position, `'neg'` — is never examined. The `elif` chain
therefore selects the F-H8 text ("empty `{}` counterexample
means no witness within bound"). Evaluated once: bounded
`∃ k = 100` is false on both sides, so antecedent and
consequent are both bounded-true and the implication passes.
Independent check: bounded form true; genuine form true
(false → false), but for the opposite reason on each side.
Expected: `none_within_bound`, counterexample `null`,
`checked: 1`, **F-H8** warning non-null and no F-H11 text;
attempt outcome `goals`, `detail` starting
`none_within_bound: ` + F-H8 text. Verdict: safe direction
(warned, never a closed falsification, and the statement is
genuinely true), but the warning again names an artefact that
did not occur — there is no `{}` counterexample; the bounded
pass was manufactured by the masked negative-position exists
hiding its witness, exactly the F-H11 direction. The asymmetry
is structural: the generic `And`/`Or` traversal lets `'neg'`
win over `'pos'`, the `Implies` branch is first-match. Candidate
finding (Helper proposal, Lead decides naming/fix): make the
`Implies` branch polarity-merge like the generic traversal
(neg wins), or collect all applicable warnings (the round
11/12 proposal, which also covers this). F-H11 text, or both
texts, here would mean the merge already landed.

### 3. And both polarities — false statement, spurious warned `counterexample_found {}`, F-H11 text masking the F-H8 side (contrast)

Source (paraphrase, access 2026-12-16): a proposition and its
negation cannot both hold, so the conjunction is genuinely
false; bounded evaluation falsifies the left conjunct by
hiding the witness 100.
URL: https://en.wikipedia.org/wiki/Peano_arithmetic
Hunt input: `(∃ k : Nat, k = 100) ∧ ¬ (∃ k : Nat, k = 100)`,
bound 50.
Static trace: sibling `Exists` under `And`/`Not`, no nesting,
no `ForAll`. Generic traversal: left `Exists` positive
(`'pos'` recorded), right `Exists` under `Not` negative —
`'neg'` wins and returns immediately, so the warning is the
F-H11 pass-direction text. Evaluated once: left conjunct
bounded-false, right bounded-true, conjunction bounded-false.
Independent check: bounded form false; genuine form false
(true ∧ false) — same truth value, opposite conjunct at fault.
Expected: `counterexample_found`, counterexample `{}`,
`checked: 1`, **F-H11** warning non-null and no F-H8 text;
attempt outcome `goals` (warned, not closed), `detail`
starting `counterexample_found: ` + F-H11 text. Verdict: the
mirror of target 2 — here neg-wins masking names the pass
artefact while the reported `{}` counterexample is the
positive-side artefact (hidden witness). Together targets 2-3
show single-warning selection cannot name the right artefact
when both polarities are present, whichever priority rule is
chosen; collecting all applicable warnings is the only
direction-correct option. A warning containing both F-H8 and
F-H11 would mean that already landed.

### 4. Double-negation exists — true statement, spurious warned `counterexample_found {}`, F-H8 text (parity re-test)

Source (paraphrase, access 2026-12-16): `∃ k, k = 100` is true
(k = 100), so its double negation is true.
URL: https://en.wikipedia.org/wiki/Peano_arithmetic
Hunt input: `¬ ¬ (∃ k : Nat, k = 100)`, bound 50.
Static trace: evaluated once; inner `Exists` bounded-false, so
`¬¬` of it is bounded-false. `_exists_without_forall` toggles
at each `Not`: negative, then back to positive, returns
`'pos'`, so the F-H8 text fires. Independent check: bounded
form false; genuine form true. Expected:
`counterexample_found`, counterexample `{}`, `checked: 1`,
F-H8 warning non-null; attempt outcome `goals`, `detail`
starting `counterexample_found: ` + F-H8 text. Verdict: parity
toggling for `Exists` behaves as designed — even-parity exists
is treated exactly like a bare top-level exists (F-H8), the
dual of round 12 target 3 where even-parity `ForAll` is
unwarned like a plain forall. The asymmetry is inherent:
positive exists manufactures `{}` counterexamples, positive
forall manufactures passes, and only the former gets a warning
beyond the `none_within_bound` label. Recorded explicitly so
the parity consequence is a decision, not a silent drift. An
F-H11 text or null warning here would mean toggling did not
land as read.

### 5. Fermat numbers — genuine unwarned counterexample at n = 3, attempt `closed`

Source (paraphrase, access 2026-12-16): `2^n + 1` is prime for
n = 0, 1, 2 (2, 3, 5) but composite at n = 3 (9 = 3 × 3); not
every number of this form is prime.
URL: https://en.wikipedia.org/wiki/Fermat_number
Hunt input: `∀ n : Nat, Nat.Prime (2 ^ n + 1)`, bound 50.
Static trace: single top-level `ForAll`, no `Exists`, no
`Not`, warning null; searched over n = 0..50, stopping at the
first failure. Independent check (Helper's own primality):
2, 3, 5 prime; n = 3 gives 9, composite, the first failure.
Expected: `counterexample_found`, counterexample `{"n": 3}`,
`checked: 4`, warning null; attempt outcome `closed`, `detail`
empty. Verdict: statement genuinely false, counterexample
exact and inside the range; control proving the polarity
machinery of targets 1-4 does not leak warnings into a plain
prime claim. A warning, `goals` outcome, or different first
failure is a regression (or a primality/exponent bug).

### 6. Triangular sum — unwarned `none_within_bound`, empty detail

Source (paraphrase, access 2026-12-16): twice the sum
`1 + 2 + … + n` equals `n (n + 1)` (Gauss summation).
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

## Summary for the Lead Runner

| # | Shape | Expected status | Warning | Attempt outcome | Detail |
|---|-------|-----------------|---------|-----------------|--------|
| 1 | `(∃k,k=100)→0=1` (false) | none_within_bound | F-H11 | goals | `none_within_bound: …` |
| 2 | `(¬∃k,k=100)→¬(∃k,k=100)` (true) | none_within_bound | **F-H8 only, F-H11 masked** | goals | `none_within_bound: …` |
| 3 | `(∃k,k=100)∧¬(∃k,k=100)` (false) | counterexample_found `{}` | **F-H11 only, F-H8 masked** | goals | `counterexample_found: …` |
| 4 | `¬¬(∃k,k=100)` (true) | counterexample_found `{}` | F-H8 | goals | `counterexample_found: …` |
| 5 | Fermat `2^n+1` prime (false) | counterexample_found `{"n":3}` | none | closed | empty |
| 6 | triangular sum (true) | none_within_bound | none | goals | empty |

New finding candidate: targets 2-3 — when both exists
polarities occur in one statement, the single selected warning
names the wrong artefact direction: the `Implies` branch is
first-match (`'pos'` masks `'neg'`, target 2) while the generic
traversal is neg-wins (`'neg'` masks `'pos'`, target 3). No
priority rule fixes both; collecting all applicable warnings
(round 11/12 proposal) does. Secondary: target 1 verifies the
F-H11 antecedent form (test coverage currently `Not`-only),
target 4 records exists parity. Hashes/fidelity pending Runner.

Made with love by HCSMEDIA and TimFromHCS.

## Lead Runner receipt (2026-12-16, executed by Lead)

Helper static-traced only (env limit stated in file); Lead ran the
six exact commands at bound 50 with an attempt log:

1. Antecedent exists `(∃ k=100) → 0=1`: none_within_bound, F-H11
   negative-position warning (attempt goals + detail prefix).
2. `(¬∃) → (¬∃)`: none_within_bound, F-H8 positive-position text
   (double polarity flip; warning present, text residue as
   predicted by the masking analysis).
3. Compound `(∃) ∧ (¬∃)`: counterexample_found, F-H11 text wins
   (single-warning elif residue confirmed), attempt goals.
4. Double negation `¬¬∃`: counterexample_found, F-H8 warning
   (parity toggles back to positive — correct).
5. Fermat primality: counterexample_found unwarned, attempt
   closed with empty detail (genuine CE preserved).
6. Triangular sum: none_within_bound unwarned, attempt goals
   empty detail.

All hunt reports only; formally_verified=false everywhere.
