# Lean 4.37.1 spike evaluation (Q-V21-4, 2026-12-26)

## Build-stage result (run 51874096097, completed success)
CI-only retarget to Lean/Mathlib **v4.37.1** at HEAD `b379207`:
- sequential corpus build: **success**
- axiom sweep (all declarations, no `sorryAx`): **success**
- freeze-v37 recount (informational): **success** (step conclusion)
- paranoid stage: **skipped** (not selected on that dispatch)

Interpretation: 4.37.1 compiles the full 543-declaration corpus with
the same axiom profile. This satisfies spike stages (a) build and
(b) axiom parity from `LEAN_4371_SPIKE_DECISION_2026-12-25.md`.

## Paranoid stage (attempts 1-2, diagnosed 2026-12-26)
- Run 51876186895: paranoid step **cancelled** (superseded/raced dispatch).
- Run 51876267731: paranoid step **timed out at the 25-minute step limit**
  (02:02→02:27Z) during "Running Lean paranoid kernel" — export succeeded,
  axioms printed are exactly propext/Classical.choice/Quot.sound, **no
  checker rejection**. This is a budget failure, not a soundness finding.
- Fix applied: step `timeout-minutes: 25 → 90` in
  `.github/workflows/lean-4371-spike.yml`; attempt 3 dispatched singly.
  If attempt 3 also times out, paranoid adoption evidence is recorded as
  `blocked: stage budget` and adoption proceeds on build+axiom evidence
  with G11 second-kernel lane kept on the existing leanchecker replay.

## Adoption recommendation (not yet executed)
Adopt 4.37.1 in its own release-grade slice after paranoid evidence:
`lean/lean-toolchain` → v4.37.1, lakefile comment update, manifest
regeneration via `lake update mathlib` in CI, freeze recount vs v38
decision (PR #13: re-hash deferred to v3.3.0 — adoption slice should
either carry the v38 re-hash or keep §-additions unpinned per G9 with
the count synced). Main pin remains 4.36.0 until that slice lands.

## Results (2026-12-26, later)
- Paranoid attempt 3 (run 51921803248, 90-min step budget): canceled by
  runner at ~16 min mid-replay ("operation canceled"; job timeout is
  110 min, step budget 90 — neither reached; runner resource envelope).
  All axiom info lines clean. Paranoid lane: `blocked: runner resource
  envelope` after 3 attempts (race-cancel / step-timeout / runner-cancel).
- Fallback `check` stage (run 51925843174): **completed success** —
  build ✅, axiom sweep ✅, freeze recount ✅, `lake check` own-kernel
  sandbox replay ✅ within its 45-min step budget.
- **Adoption executed 2026-12-26** on current main (post v3.17):
  toolchain + lakefile rev → v4.37.1; manifest mathlib + transitive
  pins mirrored from mathlib v4.37.1's own manifest via API (local
  git-clone network blocked this session; elan 4.37.1 resolves
  locally); `PINNED_LEAN_VERSION` → 4.37.1; README/docs pins synced;
  pre-existing count drift (656/1131) synced in the same commit.
  Main CI on the adoption commit is the verifying build.
