# Lean 4.37.1 spike decision (Q-V20-1, 2026-12-25)

Read-only inspection (no worktree touched):

- Committed branch `spike/lean-4-37-1` tip is `da17602` (v0.7.7 era) and is
  an **ancestor of main**; its `lean/lean-toolchain` still pins
  `leanprover/lean4:v4.36.0` — identical to main. The branch carries no
  unmerged toolchain work.
- The actual 4.37 attempt lives only as **uncommitted edits** in the
  separate dirty worktree `E:/HCSMATHNEW/hcsmath-spike437`
  (`lean-toolchain`, `lakefile.toml`, `lake-manifest.json` modified).
  Per G34 it is preserved untouched; this slice does not read-modify it
  beyond this recorded existence (state per V17 §2.3 / BRANCH_DISPOSITION_V19).

## Decision

1. **Do not adopt 4.37.1 on main yet.** Current pin 4.36.0 is fully
   CI-verified (535 declarations, axiom sweep, second-kernel replay in
   the release lane). A toolchain bump is a release-grade change, not a
   docs commit.
2. **Next spike = fresh CI-only branch from current main** (not the old
   spike branch, not the dirty worktree): bump `lean-toolchain` to
   `leanprover/lean4:v4.37.1` + matching Mathlib tag pairing (Mathlib
   tags releases by Lean version; `lake exe cache get` in CI), full
   `lake build`, axiom sweep, corpus recount vs freeze v37 (declaration
   drift expected to be zero — any drift is a finding, investigate).
3. **Paranoid lane feasibility (R1):** `lake check --paranoid` on
   4.37.x bundles leanchecker-paranoid/con-leche/con-ron + lean4lean +
   nanoda, but the sandbox needs bubblewrap user namespaces; on
   GitHub-hosted runners that requires the AppArmor relaxation
   (`kernel.apparmor_restrict_unprivileged_userns=0`) per lean-action
   docs. Spike order: (a) plain build+axiom sweep on 4.37.1,
   (b) `lake-check: "true"`, (c) `"paranoid"` with the AppArmor step —
   each recorded with run ids; stop at first hard failure (≤3 attempts).
   Note 4.38 drops bundled nanoda/lean4lean, so paranoid value declines
   after 4.37.x — another reason to evaluate 4.37.1 now, not later.
4. **Adoption rule:** mainline bump only after (a)–(c) evidence at one
   exact SHA + SHWTY audit note; otherwise defer-with-reason recorded
   here (G44). Local PATH Lean 4.33.1 remains labelling-only throughout.

Owner-open question (non-blocking): whether Tim wants the dirty spike
worktree committed elsewhere for archaeology — preserved either way.
