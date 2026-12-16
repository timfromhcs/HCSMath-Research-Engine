# HUNT_ROUND15_HELPER_2026-12-16 — Hypothesis hunt round 15 (Helper, signed queue 7769843250 item 1)

Date: 2026-12-16. Claim 7769880550 (earliest/only claim for
item 1 after re-read). Signed Lead 7769843250 verified
VALIDSIG 66383BE7535A832B63C77495BB69BC3909DB9B64 exact.
Base: main c9a72ad (v0.6.36, corpus 209, tests 189 per Lead ack).

Nothing here is a proof: `formally_verified` is false for every
target; bounded-search absence is not a proof, and a bounded
result can be a bound artefact in either polarity. Kernel decides.

## Execution honesty (read first)

`scripts/hunt.py` was **not executed in this Helper run** (same
environment limit as rounds 2-14: Helper is hypothesis-maker/
auditor, Lead PC is Runner). Per target: source + exact hunt
input, static trace against `src/hcsmath/counterexample.py` on
main c9a72ad (A12-4 collect-all warnings, joined with `" | "`),
and an independent bounded check (Helper's own arithmetic, not
repo code). Hashes / `fidelity_ok` / attempt records are pending
Lead Runner execution; none is invented.

Round 15 re-tests A12-4 collect-all on the exact hunt-14 shapes
that motivated it (targets 1-2), probes a triple-family join
(target 3), and isolates the one masking collect-all does not
reach: `_exists_without_forall` still returns a single polarity
(`neg` XOR `pos`, `elif` at append time), so a positive-position
exists artefact is never named when a negative one coexists —
even when the positive artefact is what manufactures the
counterexample (target 4, residue candidate). Controls: Fermat
numbers (target 5), triangular identity (target 6).

Runner commands (expected outcomes per target):

```bash
python3 scripts/hunt.py --lean --bound 50 --attempt-log /tmp/hunt15-attempts.jsonl '(¬ (∀ n : Nat, n ≤ 50)) ∧ ¬ (∃ k : Nat, k = 100)'
python3 scripts/hunt.py --lean --bound 50 --attempt-log /tmp/hunt15-attempts.jsonl '(∃ k : Nat, k = 100) ∨ ¬ (∃ k : Nat, k = 100)'
python3 scripts/hunt.py --lean --bound 50 --attempt-log /tmp/hunt15-attempts.jsonl '(¬ (∀ n : Nat, n ≤ 50)) ∧ ¬ (∃ k : Nat, k = 100) ∧ ∀ m : Nat, ∃ j : Nat, j = m + 100'
python3 scripts/hunt.py --lean --bound 50 --attempt-log /tmp/hunt15-attempts.jsonl '(∃ k : Nat, k = 100) ∧ ¬ (∃ k : Nat, k = 100)'
python3 scripts/hunt.py --lean --bound 50 --attempt-log /tmp/hunt15-attempts.jsonl '∀ n : Nat, ¬ Nat.Prime (2 ^ (2 ^ n) + 1)'
python3 scripts/hunt.py --lean --bound 50 --attempt-log /tmp/hunt15-attempts.jsonl '∀ n : Nat, 2 * (∑ i ∈ Finset.Icc 1 n, i) = n * (n + 1)'
```

## Targets

### 1. Cross-family re-test (hunt 14 target 3) — A12-4 predicts F-H9/F-H10 | F-H11 joined

Source (paraphrase, access 2026-12-16): `∀ n, n ≤ 50` is false
(n = 51), so its negation is true; `¬ (∃ k, k = 100)` is false;
the conjunction is genuinely false, bounded evaluation flips
both conjuncts.
URL: https://en.wikipedia.org/wiki/Peano_arithmetic
Hunt input: `(¬ (∀ n : Nat, n ≤ 50)) ∧ ¬ (∃ k : Nat, k = 100)`,
bound 50.
Static trace: no nesting (F-H7 absent); `_forall_under_not`
true; `_exists_without_forall` returns `'neg'`. Collect-all
appends both texts, joined `" | "`. Evaluated once: bounded
left false, right true, conjunction bounded-false.
Independent check: bounded false; genuine false.
Expected: `counterexample_found`, `{}`, `checked: 1`, warning
contains **both** F-H9/F-H10 and F-H11; attempt `goals`.
Verdict: both texts Runner-confirms A12-4 cross-family; only
F-H9/F-H10 would mean collect-all did not land as read.

### 2. Or both polarities re-test (hunt 14 target 2) — still F-H11 only

Source (paraphrase, access 2026-12-16): `P ∨ ¬P` holds
classically for P = `∃ k, k = 100`.
URL: https://en.wikipedia.org/wiki/Law_of_excluded_middle
Hunt input: `(∃ k : Nat, k = 100) ∨ ¬ (∃ k : Nat, k = 100)`,
bound 50.
Static trace: no nesting, no forall; `_exists_without_forall`
returns single value `'neg'` (neg wins), so only the F-H11
text is appended — collect-all joins across families, not
within the exists-polarity family. Evaluated once: left
bounded-false, right bounded-true, disjunction bounded-true.
Independent check: bounded true; genuine true.
Expected: `none_within_bound`, `null`, `checked: 1`, F-H11
only, no F-H8 text; attempt `goals`. Verdict: safe direction,
but the positive side's hidden witness stays unnamed — the
within-family residue target 4 makes load-bearing.

### 3. Triple-family join — F-H7 | F-H9/F-H10 | F-H11 in one warning

Source (paraphrase, access 2026-12-16): conjuncts as target 1,
plus `∀ m, ∃ j, j = m + 100` (genuinely true, witness above
bound for every m).
URL: https://en.wikipedia.org/wiki/Peano_arithmetic
Hunt input: `(¬ (∀ n : Nat, n ≤ 50)) ∧ ¬ (∃ k : Nat, k = 100) ∧ ∀ m : Nat, ∃ j : Nat, j = m + 100`,
bound 50.
Static trace: `Exists` under `ForAll` → F-H7; forall under
`Not` → F-H9/F-H10; negative exists sibling → `'neg'` → F-H11.
All three appended in code order, joined `" | "`. Evaluated
once: first conjunct bounded-false, conjunction bounded-false
(short-circuit order does not affect the warning, computed
before search). Independent check: bounded false; genuine
false (true ∧ false ∧ true).
Expected: `counterexample_found`, `{}`, `checked: 1`, warning
contains F-H7, F-H9/F-H10 and F-H11; attempt `goals`.
Verdict: maximal collect-all join; any missing family is a
regression in that family's detector, now individually visible.

### 4. Positive artefact manufactures the counterexample, warning names only F-H11 (residue candidate)

Source (paraphrase, access 2026-12-16): `P ∧ ¬P` is genuinely
false for P = `∃ k, k = 100`; bounded evaluation makes the
left conjunct false (witness 100 invisible) and the right true.
URL: https://en.wikipedia.org/wiki/Peano_arithmetic
Hunt input: `(∃ k : Nat, k = 100) ∧ ¬ (∃ k : Nat, k = 100)`,
bound 50.
Static trace: `_exists_without_forall` returns `'neg'`
(neg wins across `And`); the `elif _pol == "pos"` branch never
appends F-H8. Evaluated once: bounded-false ∧ bounded-true =
bounded-false, `{}` counterexample. Independent check:
bounded false; genuine false — same value, but the bounded
counterexample is manufactured by the **positive** artefact
(left conjunct), while the sole warning text describes the
**negative** pass artefact (F-H11). Expected:
`counterexample_found`, `{}`, `checked: 1`, F-H11 only, no
F-H8; attempt `goals` (warned, not closed — safe).
Verdict: residue candidate (Helper proposal, Lead decides):
collect-all is complete across families but the exists family
still collapses two polarities into one return value; here
the named artefact is not the one producing the result.
Returning both polarities (set) and appending F-H8 and F-H11
independently would close it, uniformly with A12-4's intent.

### 5. Fermat numbers — genuine unwarned counterexample at n = 0, attempt `closed`

Source (paraphrase, access 2026-12-16): Fermat numbers
`2^(2^n) + 1` are 3, 5, 17, 257, 65537 for n = 0..4 (prime),
composite from n = 5; "never prime" fails immediately.
URL: https://en.wikipedia.org/wiki/Fermat_number
Hunt input: `∀ n : Nat, ¬ Nat.Prime (2 ^ (2 ^ n) + 1)`, bound 50.
Static trace: single top-level `ForAll`, no `Exists`/`Not`
above quantifiers, warning null; searched n = 0..50, first
failure n = 0 (3 is prime). Independent check (own primality):
3, 5, 17 prime. Expected: `counterexample_found`,
`{"n": 0}`, `checked: 1`, warning null; attempt `closed`,
detail empty. Verdict: control that collect-all does not leak
warnings into a plain prime claim; a warning or `goals` here
is a regression.

### 6. Triangular identity — unwarned `none_within_bound`, empty detail

Source (paraphrase, access 2026-12-16): twice the sum
`1 + … + n` equals `n (n + 1)`.
URL: https://en.wikipedia.org/wiki/Triangular_number
Hunt input: `∀ n : Nat, 2 * (∑ i ∈ Finset.Icc 1 n, i) = n * (n + 1)`,
bound 50 (empty sum at n = 0 gives 0 = 0).
Static trace: single top-level `ForAll`, bounded sum, no
`Exists`/`Not`, warning null; searched n = 0..50.
Independent check: identity holds for all n ≤ 50 (own
arithmetic). Expected: `none_within_bound`, `null`,
`checked: 51`, warning null; attempt `goals`, detail empty.
Verdict: bounded absence only — `formally_verified` stays
false until a Lean kernel checks the exact proposition.

## Summary for the Lead Runner

| # | Shape | Expected status | Warning | Attempt |
|---|-------|-----------------|---------|---------|
| 1 | `(¬∀n,n≤50)∧¬(∃k,k=100)` (false) | counterexample_found `{}` | **F-H9/F-H10 \| F-H11** | goals |
| 2 | `(∃k,k=100)∨¬(∃k,k=100)` (true) | none_within_bound | F-H11 only | goals |
| 3 | target1 ∧ `∀m,∃j,j=m+100` (false) | counterexample_found `{}` | **F-H7 \| F-H9/F-H10 \| F-H11** | goals |
| 4 | `(∃k,k=100)∧¬(∃k,k=100)` (false) | counterexample_found `{}` | **F-H11 only, F-H8 masked** | goals |
| 5 | Fermat never prime (false) | counterexample_found `{"n":0}` | none | closed |
| 6 | triangular identity (true) | none_within_bound | none | goals |

Residue candidate: target 4 — within the exists family,
polarity still collapses to one value, so F-H8 is masked by
F-H11 even when the positive artefact manufactures the
counterexample. Targets 1+3 Runner-confirm A12-4 collect-all
across families. Hashes/fidelity pending Runner.

Made with love by HCSMEDIA and TimFromHCS.
