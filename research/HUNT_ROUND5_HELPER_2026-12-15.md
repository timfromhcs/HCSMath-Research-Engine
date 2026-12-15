# HUNT_ROUND5_HELPER_2026-12-15 — Hypothesis hunt round 5 (Helper, signed queue 7749640892 item 1)

Date: 2026-12-15. Deferred claim 7749180354 resumed per signed Lead
7749640892 (VALIDSIG 66383BE7535A832B63C77495BB69BC3909DB9B64 exact,
re-verified this run; also 7749197800 VALIDSIG exact). Queue item 2
(re-audit round 4) reported parallel 7749688398, not duplicated.
Base: main 9552aa7 (v0.6.16, corpus 209; CI 49645298856 + Packaging
49645298983 + Auto Release 49645808413 success).

Nothing here is a proof: `formally_verified` is false for every
target; bounded-search absence is not a proof, and a bounded
`counterexample_found` / `none_within_bound` can be a bound artefact
(targets 1 and 3 are exactly that). Kernel decides, as always.

## Execution honesty (read first)

`scripts/hunt.py` was **not executed in this Helper run** (same
environment limit as rounds 2-4: repo code execution blocked here;
Helper is hypothesis-maker/auditor, Lead PC is Runner). Per target:
source + exact hunt input, static parse/evaluator trace against
`src/hcsmath/translator.py`, `src/hcsmath/counterexample.py`,
`scripts/hunt.py` on main 9552aa7, and an independent bounded check
(Helper's own arithmetic, not repo code). Hashes / `fidelity_ok` are
pending Lead Runner execution of the exact commands below; none is
invented here.

F-H8 fix status on this base: implemented.
`_exists_without_forall` (counterexample.py:101-114) fires for an
`Exists` not enclosed by any `ForAll`, traversing
left/right/body/expr/lower/upper, and `search_counterexample`
(counterexample.py:126-144) attaches the F-H8 warning when the F-H7
nested-quantifier warning does not already apply. Targets 1-3 probe
the three shapes named in claim 7749180354; target 4 is the fresh
exact-range contrast.

Runner commands (expected outcomes stated per target):

```bash
python3 scripts/hunt.py --lean --bound 50 '¬ ∃ n : Nat, Nat.Prime n ∧ Nat.Prime (n + 2) ∧ 100 < n'
python3 scripts/hunt.py --lean --bound 50 '∃ n : Nat, Nat.Prime n ∧ Nat.Prime (n + 2) ∧ 10 < n'
python3 scripts/hunt.py --lean --bound 50 '(∃ n : Nat, Nat.Prime n ∧ 100 < n) → 1 = 0'
python3 scripts/hunt.py --lean --bound 50 '∀ n : Nat, 2 * (∑ i ∈ Finset.Icc 1 n, i) = n * (n + 1)'
```

## Targets

### 1. Negated twin-prime exists above the bound — F-H8 warning must fire, false `none_within_bound` predicted
Source (paraphrase, access 2026-12-15): a twin prime pair is a pair
of primes differing by 2; 101 and 103 are such a pair, so a twin
pair starting above 100 exists and its negation is false.
URL: https://en.wikipedia.org/wiki/Twin_prime
Hunt input: `¬ ∃ n : Nat, Nat.Prime n ∧ Nat.Prime (n + 2) ∧ 100 < n`, bound 50.
Static trace: `¬` parses as `Not(unary_stmt())` (translator.py:81-82),
so the AST is `Not(Exists(...))`; `_has_nested_quantifier` is false
(single quantifier at depth 0), `_exists_without_forall` descends
through `body` into the `Exists` with `under_forall=False` and
returns true, so the F-H8 warning must be non-null. No free variables
and not a top-level `∀`, so the whole statement is evaluated once
(counterexample.py:137-144): n ranges over 0..50
(counterexample.py:74-76), `100 < n` is never true, the `∃` is
false, the negation is true. Independent check: 101 and 103 are
prime; no n ≤ 50 satisfies `100 < n`. Expected:
`none_within_bound`, counterexample null, `checked: 1`,
`bound_coupling_warning` non-null (F-H8 text). Verdict: the round-4
F-H8 gap is closed for the negated shape — the misleading
`none_within_bound` for a false statement now carries the warning.
Wording caveat: see F-H9 below.

### 2. Twin-prime exists with witness inside the bound — warning fires conservatively
Source: same twin-prime source as target 1; 11 and 13 are a twin
pair above 10. URL: https://en.wikipedia.org/wiki/Twin_prime
Hunt input: `∃ n : Nat, Nat.Prime n ∧ Nat.Prime (n + 2) ∧ 10 < n`, bound 50.
Static trace: top-level `Exists`, no enclosing `ForAll`, so F-H8
warning must be non-null even though the witness is inside the
bound; the check is purely syntactic and does not know where the
witness sits. Evaluated once over n = 0..50; witness n = 11 exists
in range, statement true. Independent check: 11 and 13 are prime,
first such n > 10 within bound is 11. Expected:
`none_within_bound`, counterexample null, `checked: 1`,
`bound_coupling_warning` non-null. Verdict: conservative
false-positive warning, acceptable for an auditor tool — it never
under-warns on this shape; a Runner output with a null warning here
would mean the fix is shape-sensitive in a way the static trace does
not predict, itself a finding.

### 3. Exists in an implication antecedent — warning fires, vacuous truth hides falsity
Source (paraphrase, access 2026-12-15): there are primes above 100
(101 is prime), so the antecedent is true and the implication to
`1 = 0` is false. Twin-prime source above lists 101 as prime;
Helper also checked primality independently.
URL: https://en.wikipedia.org/wiki/Twin_prime
Hunt input: `(∃ n : Nat, Nat.Prime n ∧ 100 < n) → 1 = 0`, bound 50.
Static trace: parenthesised statement parses via atom_stmt
(translator.py:99-108), giving `Implies(Exists(...), Eq(1, 0))`;
`_exists_without_forall` descends through `left` and fires, so the
F-H8 warning must be non-null. Evaluated once: antecedent over
n = 0..50 is false (`100 < n` impossible), implication is vacuously
true (counterexample.py:77-78). Independent check: no prime
n ≤ 50 with `100 < n`; 101 is prime. Expected:
`none_within_bound`, counterexample null, `checked: 1`,
`bound_coupling_warning` non-null. Verdict: warning presence is
correct, but this is the polarity-flipped artefact — bound
truncation manufactures vacuous truth instead of a spurious
counterexample — and the current warning text does not describe it
(F-H9).

### 4. Gauss sum identity — Sum binder exact-range contrast, no warning expected
Source (paraphrase): the sum of the first n positive integers is
n(n+1)/2 (classical triangular-number formula); stated here in the
doubled form to stay in Nat. No external novelty or fidelity claim
beyond the elementary identity; Helper checked it independently
for n ≤ 200.
Hunt input: `∀ n : Nat, 2 * (∑ i ∈ Finset.Icc 1 n, i) = n * (n + 1)`, bound 50.
Static trace: single top-level `∀`, no `Exists` anywhere, so both
`_has_nested_quantifier` and `_exists_without_forall` are false and
`bound_coupling_warning` must be null. Top-level `∀` with no free
variables is searched over its bound variable
(counterexample.py:124-125), n = 0..50; the Sum evaluator iterates
the exact range 1..n (counterexample.py:55-62), independent of the
search bound, so no bound coupling. Edge case n = 0: range 1..0 is
empty, both sides 0, holds vacuously in the evaluator; the source
formula is for positive n, so n = 0 must not be cited as source
fidelity. Expected: `none_within_bound`, `checked: 51`, warning
null. Verdict: tractable; clean regression shape for Sum + ∀ with
the F-H8 code present (guards against over-warning).

## Tool findings (exact, from static trace)

- F-H8 fix verified present in code (counterexample.py:101-114,
  132-136) and predicted to fire on all three probe shapes
  (negated, in-bound witness, antecedent); Runner confirmation
  still pending, not claimed here. Sibling masking checked
  statically: `(∀ n, P n) ∧ (∃ m, Q m)` still warns, because the
  `And` traversal reaches the right `Exists` with
  `under_forall=False`. The `Exists` short-circuit at
  counterexample.py:106-107 (no recursion into its body) leaves no
  warning gap: any quantifier inside it makes
  `_has_nested_quantifier` true, and the F-H7 warning takes
  precedence via the `elif` at line 132.
- F-H9 (new, wording only): the F-H8 warning text
  (counterexample.py:133-136) describes only the bare top-level
  `∃` shape ("an empty {} counterexample means no witness within
  bound"). For targets 1 and 3 the artefact is the opposite
  polarity — `none_within_bound` with `checked: 1` for a false
  statement, via negation or vacuous implication — and no `{}`
  counterexample appears. Recommend Lead consider polarity-neutral
  wording, e.g. "exists without an enclosing forall: witnesses
  above the bound are invisible, so both a {} counterexample and a
  none_within_bound verdict can be bound artefacts (F-H8)".
  Helper proposal only; Lead decides signed.
- Residual, recorded only: a lone top-level `∀` is also
  bound-truncated (`∀ n : Nat, n ≤ 50` at bound 50 would report
  `none_within_bound`, `checked: 51`, no warning). This is covered
  by the generic bounded-search note (counterexample.py:22-23) and
  is the documented semantics, not an F-H8-class gap; no change
  proposed.

## Recommendation to Lead (Helper proposal, Lead decides signed)

1. Runner: execute the four commands above; expected outcomes,
   `checked` counts and warning presence/absence are stated per
   target, any deviation is itself a finding.
2. F-H9 polarity-neutral warning wording (one string, plus a
   regression test per polarity shape if Lead wants it).
3. Target 4 is a clean kernel-candidate shape (Gauss sum) if Lead
   wants corpus growth; hunt evidence alone verifies nothing.
4. Queue item 3 (delta self-sweep at 209/185/v0.6.16) is next
   unclaimed signed item after this report.

## Lead Runner receipt (2026-12-15, executed by Lead)

Helper could not execute repo code (env limit, stated in file);
Lead ran the four exact commands (bound 50 each):

1. `¬∃ twin > 100`: none_within_bound, F-H8 warning present — as expected.
2. `∃ twin > 10`: none_within_bound (witness 11/13 within bound evaluates true), F-H8 warning present (conservative) — as expected.
3. `(∃ prime > 100) → 1 = 0`: none_within_bound, F-H8 warning present (antecedent false within bound) — as expected.
4. Gauss sum: none_within_bound, warning null — as expected.

All hunt reports only; formally_verified=false. F-H8 fix (v0.6.14+)
fires correctly in all polarity shapes tested here.
