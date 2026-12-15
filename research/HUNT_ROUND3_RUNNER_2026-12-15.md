# HUNT_ROUND3_RUNNER_2026-12-15 — Lead runner batch (engine sanity)

Date: 2026-12-15. Runner: Lead (`scripts/hunt.py --lean`, main fa026fd
content). These are **engine sanity targets chosen by Lead**, not
verbatim Formal Conjectures statements — no source claim is made.
All results are hunt reports: `formally_verified` is false for every
target; `none_within_bound` is bounded absence, never a proof.

| # | Hunt input | Bound | Observed status |
|---|---|---|---|
| 1 | `∀ n : Nat, Powerful (n * n)` | 15 | `none_within_bound` |
| 2 | `∀ n : Nat, 2 ∣ n * n - n` | 20 | `none_within_bound` |
| 3 | `∀ a b : Nat, a ≤ b → a * a ≤ b * b` | 20 | `none_within_bound` |

Notes: target 1 exercises the new Powerful predicate registry
entry (v0.6.5) end to end through parser → fidelity → bounded
evaluator. Targets 2–3 exercise Divides/Le with nonlinear terms.
No errors, no crashes. Helper hunt round 3 (sourced Formal
Conjectures targets, signed queue) remains separate and open.
