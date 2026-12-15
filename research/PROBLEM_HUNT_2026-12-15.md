# PROBLEM_HUNT_2026-12-15 — Hypothesis hunt round 1 (Helper, signed backlog item 3)

Date: 2026-12-15. Base: main 70b9779. Tool: `scripts/hunt.py --lean --bound 30`.
Nothing here is a proof: `formally_verified` is false for every report;
bounded search absence is not a proof. Kernel decides, as always.

## Targets (verbatim source + URL + access date 2026-12-15)

### 1. Erdős 934, variant h_one — out-of-subset
Verbatim (Formal Conjectures): `theorem erdos_934.variants.h_one : ∀ d : ℕ, d ≠ 2 → h 1 d = d + 1`
URL: https://google-deepmind.github.io/formal-conjectures/src/FormalConjectures/ErdosProblems/«934»/
Hunt input: `∀ d : Nat, d ≠ 2 → h 1 d = d + 1`
Result: exit 2, `{"error": "unsupported character at 13: '≠ 2 → h 1 '"}`.
Verdict: out-of-subset. Blockers, in order: `≠` not in translator subset;
`h` is a defined function (sInf over graphs), not a subset expression.
Needs-bridge: add `≠` (= ¬ =) to translator; `h` itself needs graph
definitions — not a small bridge.

### 2. Erdős 698, Erdős–Szekeres variant core — out-of-subset
Verbatim core (Formal Conjectures): `(2 : ℝ) ^ i ≤ (n.choose i : ℝ) / (j.choose i : ℝ) ∧ … ≤ (Nat.gcd (n.choose i) (n.choose j) : ℝ)`
URL: https://firsching.ch/formal-conjectures/src/FormalConjectures/ErdosProblems/«698»/
Hunt input (closest Nat fragment): `∀ n i j : Nat, 2 ≤ i → i < j → 2 ^ i ≤ n`
Result: exit 2, `{"error": "expected ',', got 'i'"}`.
Verdict: out-of-subset. Finding: multi-binder `∀ n i j : Nat,` is not
supported (single binder only) — this alone blocks most Formal-Conjectures
statements verbatim. Real casts, `Nat.choose`, `Nat.gcd`, division are
also outside the subset. The fragment above is NOT the Erdős statement;
no fidelity claim is made for it.

### 3. Erdős 364, main statement — out-of-subset
Verbatim (Formal Conjectures): `theorem erdos_364 : ¬ ∃ (n : ℕ), Powerful n ∧ Powerful (n + 1) ∧ Powerful (n + 2)`
URL: https://lefttosolve.com/p/Erdos364.erdos_364.variants.strong/agent.txt
Hunt input: `¬ ∃ n : Nat, Powerful n ∧ Powerful (n + 1) ∧ Powerful (n + 2)`
Result: exit 2, `{"error": "expected relation (=, <=, <, >=, >, |), got 'n'"}`.
Verdict: out-of-subset. `Powerful` is a defined predicate; subset has
only `Nat.Prime` as named predicate. Needs-bridge: a predicate registry
(name → definition hash) would let hunt parse such statements, but
counterexample search would still need a decidable evaluator per predicate.

### 4. Subset-fitting control A — tractable (pipeline control, not Erdős)
Input: `∀ n : Nat, n + 1 ≤ 2 ^ n`, bound 30.
Result: fidelity_ok true, counterexample none_within_bound (checked 31),
proposition_hash 94831883c696d102b87f38e26b0e27581bebd720da117184d256b221a209be52.
Verdict: tractable in subset; bounded evidence only, not a proof.

### 5. Subset-fitting control B — tractable (pipeline control, not Erdős)
Input: `∀ n : Nat, Nat.Prime n → 2 ≤ n`, bound 30.
Result: fidelity_ok true, counterexample none_within_bound (checked 31),
proposition_hash 98bd3c8796697f45fb84d9d1535b1fd050981147cea0de9ed49e561ede6ae237.
Verdict: tractable in subset; bounded evidence only, not a proof.

## Tool findings (exact, not worked around silently)
- F-H1: `≠` unsupported character (target 1) — small translator addition.
- F-H2: multi-binder `∀ n i j : Nat,` parse error `expected ',', got 'i'`
  (target 2) — highest-leverage fix: most FC statements use multi-binders.
- F-H3: defined predicates (`Powerful`, `h`) have no parse path and no
  registry; error message (`expected relation … got 'n'`) does not name
  the actual problem (unknown predicate) — misleading diagnostics.

## Recommendation to Lead (Helper proposal, Lead decides signed)
Next hunt round after translator bridges F-H1+F-H2 (both small, testable);
then re-run targets 1–2 verbatim-shaped Nat fragments with fidelity
records. F-H3 predicate registry is a design decision for Lead.
