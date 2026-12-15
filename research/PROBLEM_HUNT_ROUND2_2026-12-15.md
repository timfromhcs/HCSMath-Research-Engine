# PROBLEM_HUNT_ROUND2_2026-12-15 — Hypothesis hunt round 2 (Helper, signed queue 7742343282 task 3)

Date: 2026-12-15. Base: main baf4c63 (GUI campaign-view spec merge).
Claim: 7742576255. Signed Lead task 7742343282 re-verified VALIDSIG
66383BE7535A832B63C77495BB69BC3909DB9B64 exact before work.

Nothing here is a proof: `formally_verified` is false for every target;
bounded-search absence is not a proof. Kernel decides, as always.

## Execution honesty (read first)

`scripts/hunt.py` was **not executed in this Helper run**: the freshly
cloned repo content failed the local execution-risk check, so running
repo code was blocked in this environment. Instead this round gives, per
target: the exact hunt input, a static parse/evaluator trace against
`src/hcsmath/translator.py` + `src/hcsmath/counterexample.py` at baf4c63
(line-level), and an independent bounded check (Helper's own arithmetic,
not repo code). Proposition hashes and `fidelity_ok` are therefore
**pending Lead Runner execution** of the exact commands below; no hash or
fidelity verdict is invented here. This is the blocked-exactly-here point;
everything else (targets, fidelity records, verdicts, findings) is done.

Runner commands (expected outcomes stated per target):

```bash
python3 scripts/hunt.py --lean --bound 30 '∀ d : Nat, d ≠ 2 → h 1 d = d + 1'
python3 scripts/hunt.py --lean --bound 30 '∀ n i j : Nat, 2 ≤ i → i < j → 2 ^ i ≤ n'
python3 scripts/hunt.py --lean --bound 30 '¬ ∃ n : Nat, Powerful n ∧ Powerful (n + 1) ∧ Powerful (n + 2)'
python3 scripts/hunt.py --lean --bound 50 '∀ n : Nat, Nat.Prime n → n ≠ 2 → 2 ∣ n + 1'
python3 scripts/hunt.py --lean --bound 20 '∀ a b c : Nat, a ∣ b → b ∣ c → a ∣ c'
python3 scripts/hunt.py --lean --bound 50 '∀ n : Nat, (∑ i ∈ Finset.Icc (0) (n), i) * 2 = n * (n + 1)'
```

## Targets

### 1. Erdős 934, variant h_one — retry after F-H1 fix: still out-of-subset, diagnostic improved
Verbatim (Formal Conjectures, recorded round 1, access 2026-12-15):
`theorem erdos_934.variants.h_one : ∀ d : ℕ, d ≠ 2 → h 1 d = d + 1`
URL: https://google-deepmind.github.io/formal-conjectures/src/FormalConjectures/ErdosProblems/«934»/
Hunt input: `∀ d : Nat, d ≠ 2 → h 1 d = d + 1`
Static trace: `≠` now tokenizes (translator.py:40) and parses as
`¬ (d = 2)` (translator.py:127-128) — F-H1 is fixed. Then `h` parses as a
variable, next token `1` is not a relation, left side is a `Var`, so the
parser raises `unsupported predicate/function application involving 'h':
defined predicates need a registry entry with a decidable evaluator
(see PLAN V5 F-H3)` (translator.py:133-136). Expected: exit 2 with that
error. Verdict: out-of-subset; the only remaining blocker is `h` itself
(sInf over graphs), and the error now names the real problem. No fidelity
claim beyond the verbatim record above.

### 2. Erdős 698 fragment — retry after F-H2 fix: multi-binder parses, fragment is false
Verbatim core (Formal Conjectures, recorded round 1, access 2026-12-15):
`(2 : ℝ) ^ i ≤ (n.choose i : ℝ) / (j.choose i : ℝ) ∧ … ≤ (Nat.gcd (n.choose i) (n.choose j) : ℝ)`
URL: https://firsching.ch/formal-conjectures/src/FormalConjectures/ErdosProblems/«698»/
Hunt input (same Nat fragment as round 1, explicitly NOT the Erdős
statement, no fidelity claim): `∀ n i j : Nat, 2 ≤ i → i < j → 2 ^ i ≤ n`
Static trace: multi-binder now parses to nested `∀ n, ∀ i, ∀ j`
(translator.py:87-108) — F-H2 is fixed. Evaluator: `search_counterexample`
strips only the outermost `ForAll` (counterexample.py:72-74), so it
enumerates `n = 0..bound` and evaluates `∀ i, ∀ j` exhaustively inside.
At `n = 0`, `i = 2, j = 3` falsifies (`2 ≤ 2`, `2 < 3`, but `2^2 = 4 ≰ 0`;
independent check confirmed). Expected: exit 0,
`counterexample_found` with counterexample `{"n": 0}`, `checked: 1`.
Verdict: pipeline works end-to-end on multi-binder input and correctly
refutes a false fragment; the real statement remains out-of-subset
(ℝ casts, `Nat.choose`, `Nat.gcd`, division). Note `checked: 1` counts
only outer assignments — see finding F-H4.

### 3. Erdős 364, main statement — retry: still out-of-subset, diagnostic improved
Verbatim (Formal Conjectures, recorded round 1, access 2026-12-15):
`theorem erdos_364 : ¬ ∃ (n : ℕ), Powerful n ∧ Powerful (n + 1) ∧ Powerful (n + 2)`
URL: https://lefttosolve.com/p/Erdos364.erdos_364.variants.strong/agent.txt
Hunt input: `¬ ∃ n : Nat, Powerful n ∧ Powerful (n + 1) ∧ Powerful (n + 2)`
Static trace: `Powerful` parses as a variable, next token `n` is not a
relation, so translator.py:133-136 raises `unsupported predicate/function
application involving 'Powerful': defined predicates need a registry entry
with a decidable evaluator (see PLAN V5 F-H3)`. Expected: exit 2.
Verdict: out-of-subset, but F-H3's misleading-diagnostic half is fixed;
the registry + decidable evaluator half remains a Lead design decision.

### 4. New subset target A — odd primes (exercises `≠` + `Nat.Prime` + `∣`)
Statement (Helper-formulated, elementary, no external claim):
`∀ n : Nat, Nat.Prime n → n ≠ 2 → 2 ∣ n + 1`, bound 50.
Static trace: all constructs in subset (`Nat.Prime` translator.py:118,
`≠` :127, `∣` :40/:140). Independent bounded check: holds for all
`n ≤ 50` (51 values). Expected hunt result: `none_within_bound`,
`checked: 51`, `formally_verified: false`. Verdict: tractable in subset;
bounded evidence only, not a proof. Good first kernel target if Lead
wants a corpus candidate (odd prime ⇒ even successor).

### 5. New subset target B — divisibility transitivity (exercises multi-binder + `∣`, incl. 0 cases)
Statement (Helper-formulated, elementary, no external claim):
`∀ a b c : Nat, a ∣ b → b ∣ c → a ∣ c`, bound 20.
Static trace: multi-binder nested `∀ a, ∀ b, ∀ c`; evaluator `0 ∣ 0`
holds, `0 ∣ b>0` fails (counterexample.py:50-52), matching Lean `Nat`.
Independent bounded check: holds for all 21^3 = 9261 triples, including
the zero corners. Expected hunt result: `none_within_bound` with
`checked: 21` (outer `a` only — F-H4), `formally_verified: false`.
Verdict: tractable in subset; bounded evidence only, not a proof.

### 6. Control C — Gauss sum (exercises bounded `∑`)
Statement (Helper-formulated, elementary, no external claim):
`∀ n : Nat, (∑ i ∈ Finset.Icc (0) (n), i) * 2 = n * (n + 1)`, bound 50.
Static trace: parenthesised sum parses (translator.py:154-168 sum body,
:185-187 parenthesisation); evaluator sums `0..n` with a 100001-term cap
(counterexample.py:38-44). Independent bounded check: holds for
`n ≤ 50`. Expected: `none_within_bound`, `checked: 51`. Verdict:
tractable; bounded evidence only, not a proof.

## Tool findings (exact, from static trace at baf4c63)

- F-H1 (`≠`) and F-H2 (multi-binder): **fixed** — targets 1, 2, 4, 5
  parse past both former blockers (translator.py:40, :87-108, :127-128).
- F-H3: diagnostic half **fixed** (translator.py:133-136 names the
  predicate and the registry requirement); registry + decidable
  evaluator still open, Lead design decision.
- F-H4 (new): `checked` undercounts multi-binder searches.
  `search_counterexample` strips one top-level `ForAll`
  (counterexample.py:72-74); inner quantifiers are evaluated exhaustively
  but not counted, so target 5 reports `checked: 21` for 9261 triples
  actually examined. Not wrong verdicts, but misleading evidence counts;
  strip all leading `ForAll`s (or count inner evaluations) before quoting
  `checked` in reports.
- F-H5 (new): dotted function names give a weak diagnostic.
  `Nat.choose n i` tokenizes as one name (translator.py:39) but fails the
  variable regex in `expr_atom`, raising `unsupported expression atom
  'Nat.choose'` (translator.py:188-189) instead of the F-H3 registry
  message. Same for `Nat.gcd`. Route dotted names to the registry error.
- F-H6 (new, robustness): exponentiation is uncapped in the evaluator
  (`a ** b`, counterexample.py:36) while sums are capped (:40-42). A
  nested input such as `∀ n : Nat, (n ^ n) ^ (n ^ n) = n` at bound 50
  would try to materialise astronomically large integers (hang/memory),
  where the sum path raises cleanly. Add a magnitude cap for `^`
  (e.g. reject `b * log2(a)` above a fixed bit budget) returning a clean
  error, mirroring the sum cap.

## Recommendation to Lead (Helper proposal, Lead decides signed)

1. Runner: execute the six commands above on the Lead PC, paste JSON
   (hashes + `fidelity_ok`) into #1 or amend this file; expected outcomes
   are stated per target so any deviation is itself a finding.
2. Small fixes, in leverage order: F-H4 (checked count), F-H6 (`^` cap),
   F-H5 (dotted-name diagnostic). Each is testable in `tests/test_hunt.py`
   style; Helper can claim as a follow-up slice if Lead signs it.
3. Targets 4-6 are kernel-candidate shaped (subset-exact, elementary);
   Lead chooses whether any enters the corpus. Hunt evidence alone
   verifies nothing.

## Lead Runner receipt (2026-12-15, executed by Lead)

Helper could not execute repo code in its environment (execution-risk
check); Lead (Runner role) ran the six exact commands above on main
baf4c63 content. Results (hunt reports only, never proofs):

1. Erdos 934 h_one: clear F-H3 error - "unsupported predicate/function
   application involving 'h' ... registry entry with a decidable
   evaluator". Diagnostic improvement over round 1 CONFIRMED.
2. Erdos 698 core (multi-binder): counterexample_found within bound 30
   (as statically traced by Helper). Multi-binder parse works (F-H2).
3. Powerful triple: clear F-H3 error naming 'Powerful'. CONFIRMED.
4. Prime -> 2 | n+1 (bound 50): report completed, no counterexample
   within bound (bounded absence, not a proof).
5. Divisibility transitivity (bound 20): report completed, no
   counterexample within bound.
6. Sum formula (bound 50): report completed, no counterexample
   within bound.

No hashes/fidelity verdicts beyond these observed hunt outputs are
claimed. All targets remain formally_verified=false.
