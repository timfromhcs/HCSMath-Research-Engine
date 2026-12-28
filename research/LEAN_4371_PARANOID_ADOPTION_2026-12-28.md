# Lean 4.37.1 paranoid/adoption decision record (Q-V24-9, 2026-12-28)

Scope: decide how Lean/Mathlib **v4.37.1** is used in main CI and whether the
`lake check --paranoid` lane is a required gate. This is a decision record, not
a new proof or a release.

## Adoption evidence (green)

- Main CI on the adoption commit (2026-12-26): `52009573138` success — Lean
  build (pinned 4.37.1 + Mathlib), RealLean kernel tests, axiom/sorry audit,
  Python 3.12/3.14/Windows, WCAG, ruff.
- v3.18.0 release CI: `52175849157` green on `f484ea3` (Lean build, RealLean,
  full axiom sweep, WCAG, lint, Python matrices).
- Packaging run `52032046895` success: REPL retargeted to the repo 4.37.1
  pin, project built, REPL smoke probe through the adapter passed.
- Fallback check stage `51925843174` success: sequential corpus build, axiom
  sweep (no `sorryAx`), freeze recount, and `lake check` own-kernel sandbox
  replay within its 45-minute step budget.

Interpretation: 4.37.1 is adopted for main CI on build + axiom parity +
fallback `lake check` evidence. It compiles the corpus with the same standard
axiom profile.

## Paranoid lane (blocked, explicit reason)

Three attempts, all budget/runner failures, no checker rejection:

1. `51876186895` — paranoid step cancelled (raced/superseded dispatch).
2. `51876267731` — timed out at the 25-minute step limit during
   "Running Lean paranoid kernel"; export succeeded and the printed axioms
   are exactly `propext`/`Classical.choice`/`Quot.sound`, no checker
   rejection. Budget failure, not a soundness finding.
3. `51921803248` — dispatched with a 90-minute step budget; canceled by the
   runner at ~16 minutes mid-replay (job timeout 110 minutes, step budget 90;
   neither was reached). **Blocked: runner resource envelope** after 3
   attempts.

Per `AGENTS.md` rule 7, a slice gets at most three evidenced fix attempts; the
paranoid lane is therefore recorded `blocked: runner resource envelope`, not
green and not silently skipped.

## Decision

- Keep 4.37.1 as the main CI pin (adoption is evidence-complete).
- Keep `lake check --paranoid` as a manual/optional spike lane, not a required
  CI gate, until a runner with the memory/parallelism envelope to complete it
  inside budget is available (self-hosted or AppArmor-constrained runner is
  acceptable). Re-dispatch only with a fresh, explicit attempt cap; record
  `blocked` again if the same envelope recurs.
- G11's second-kernel lane remains the existing leanchecker replay on the
  core oleans; it is not replaced by the unavailable paranoid lane.

## Non-claims

- No claim that the full corpus has passed a paranoid kernel check; the
  paranoid lane did not complete.
- No release, version bump, or external action in this record.