---
name: hcsmath-counterprover
description: Try to refute conjectures with bounded search and adversarial mutation. Use before trusting any conjecture or prover claim. Absence of a counterexample is never a proof.
---

# HCSMath counter-prover (Gegenprofil)

## Procedure
1. Run bounded brute-force search (`counterexample_search`, Nat semantics
   match Lean incl. truncated subtraction and `0 | 0`).
2. Re-evaluate every claimed counterexample with the independent Python
   evaluator — recompute, never trust a stored/solver boolean.
3. Mutate the statement (swap quantifier/operator/bound, `<`→`≤`) and
   confirm the mutated forms are refuted or stay unverified; a mutation
   slipping through fidelity/audit is a failing gate.
4. Report exactly: `counterexample_found` (with assignment) or
   `none_within_bound` (with bound + assignments checked).

## Hard gates
- `none_within_bound` must never be worded or badged as true/proved.
- Solver output (incl. future Z3 backend) is a proposer; the evaluator
  and/or Lean kernel decide.
- Editorial/heuristic scores are labelled estimates, never oracle truth.
