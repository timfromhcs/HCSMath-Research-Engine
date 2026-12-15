# COMPARATOR_LOCAL_PROBE_2026-12-15 — Lead runner probe (PLAN V6 P2)

Date: 2026-12-15. Machine: Lead Windows host, Lean 4.36.0
(`x86_64-w64-windows-gnu`), Mathlib v4.36.0 cache present.
Companion: Helper evaluation `research/COMPARATOR_EVALUATION_2026-12-15.md`
(backlog item 7). This note records only observed local behavior;
a comparator pass is **not** claimed.

## Observed

1. `lake comparator --help` exists in the pinned toolchain and shows
   `--config`, `--paranoid`, and `--inadvisably-no-sandbox` options:
   "Establishes that every named theorem in the solution proves the
   same statement as the challenge, uses no axiom outside the
   permitted list, and is accepted by the kernel."
2. `lake check` (no external checkers configured) exits 2:
   ``error: `lake check` sandboxes the code it checks with `bwrap`,
   which needs Linux namespaces.`` — Windows host cannot run it.
3. Throwaway probe (challenge module = solution module =
   `HCSMath.AmGm`, theorem `HCSMath.four_mul_le_add_sq`, permitted
   axioms propext/Classical.choice/Quot.sound):
   `lake comparator --config comparator-probe.json --inadvisably-no-sandbox`
   warns "Sandbox disabled, this run is not trustworthy" and exits 2:
   ``error: `lake comparator` needs `git` on PATH to build inside
   the sandbox`` — even with Git 2.55.0.windows.4 explicitly placed
   on PATH. Probe config deleted after the run; no project files
   were changed for this probe.
4. `landrun`, `lean4export`, `nanoda` are not on PATH on this host.

## Conclusion (bounded)

- Local Windows comparator/checker execution is blocked at the
  sandbox layer (Linux namespaces/bwrap), independent of our corpus.
- The CI (Ubuntu) route remains the only viable one, per the Helper
  evaluation note: pinned `lean4export`/landrun (or the toolchain's
  bundled checkers via `lake check --paranoid` equivalents), resource
  limits recorded per checker. Adoption stays deferred until a
  reproducible pinned CI job exists; the existing CI gates (kernel
  build + axiom audit + core `leanchecker` replay + self-audit)
  remain the operative assurance stack. No comparator verdict is
  claimed anywhere in this repository.
