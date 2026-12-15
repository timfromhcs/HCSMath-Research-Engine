---
name: hcsmath-fidelity
description: Formalize a mathematical statement in Lean with verbatim source fidelity. Use before any proof attempt or statement change. Never use to prove.
---

# HCSMath fidelity

## Procedure
1. Record the source statement **verbatim** in the research log, with
   source (primary where possible) + date checked. Unknown = `unverified`.
2. Note every translation choice (quantifier scope, Nat vs Int,
   truncated subtraction, `0 | 0`) explicitly.
3. Formalize in the supported subset; run parse → Lean → reparse and
   compare proposition hashes (`check_fidelity` / `verify_statement`).
4. Store the AST + hash in `TheoremDB`; status stays `conjecture` or
   `pending_verification` until kernel evidence exists.

## Hard gates
- A fidelity pass means *syntactic* equality only — it never implies truth.
- Hash mismatch or a fidelity diff blocks all downstream prover work.
- Never silently "fix" a source statement to make it provable.
