# v1.0.0 M1 gate matrix — 2026-12-16

Status: **review only; no VERSION bump, no CI/push/publish.** Superseded
2026-12-17 by `research/V1_GATE_STATUS_2026-12-17.md` (v0.6.45 +
follow-up `5691dfc`/`79423fc` status). `v1.0.0` is not claimable.

Legend: ✅ locally evidenced · ◐ partial/local evidence only · ⬜ human/CI-gated

## M1.1 Close audit findings with regression tests — ✅
- A11-3 (REPL deadline re-checked before each JSON parse): fixed in
  `16ac557`; regression coverage in `tests/test_repl_adapter.py`
  (deadline/desync/timeout tests); code comment at
  `src/hcsmath/repl_adapter.py:218`.
- A11-4 (timeout type/range validation order): fixed in `16ac557`;
  `src/hcsmath/repl_adapter.py:95`; REPL adapter tests.
- A12-1/A12-2/A12-3/A12-4 (end-suffix pop, string-aware detection,
  literal-safe normalize, collect-all warnings): fixed in `7a2d1b9`;
  `scripts/self_audit.py` and `src/hcsmath/counterexample.py` carry the
  logic; `tests/test_self_audit.py`, `tests/test_counterexample.py`
  cover the behaviors.
- Re-audit round 11 on v0.6.36 recorded
  (`research/RE_AUDIT_ROUND11_HELPER_2026-12-16.md`); later hunt rounds
  (e.g. `research/HUNT_ROUND13_...`) are in `research/`.

## M1.2 Corpus stability / freeze window / coverage — ◐
- Freeze hash stable and enforced by `scripts/self_audit.py` (removals/
  renames fail; additions allowed); hygiene corrections documented
  (Wave6 `dvd_add_nat` rename etc.).
- Freeze started 2026-12-15 (`research/CORPUS_FREEZE_2026-12-15.txt`);
  the plan does not fix a window duration, so "elapsed" is a policy
  decision, not a date fact (⬜ for the human/coordinator).
- "Every verified theorem cited with a CI run (coverage)": ⬜ no CI run
  on the V7 commit; local evidence only.

## M1.3 Second-kernel replay / leanchecker — ✅
- Clean worktree at `9ddbd98` (Lean `e1bb45f`, `LEAN_NUM_THREADS=1`):
  **19/19 core modules, FAILED: empty** (Basic, Wave5–15,
  Erdos406/137/373/1004, Sidon, GreenAdditive, BealBounds).
- Mathlib-module replay remains scoped/explained (upstream segfault,
  see AGENT_PLAN_V6 §2); CI includes the seven new files but has not
  been run (⬜ for the CI copy).

## M1.4 Packaging assets / checksums / clean rebuild — ◐
- 0.6.36 wheel `dist-test/q3-final/hcsmath-0.6.36-py3-none-any.whl`
  (69394 B, SHA256 `35474973…38C6`): clean venv install + implication
  `translate` exit 0.
- `dist-installer/HCSMath-Setup.exe` + `dist-exe/HCSMath.exe` with
  SHA256SUMS; `checksums.py --strict --verify` → `CHECKSUMS OK`.
- Clean-worktree rebuild 18300 jobs green at `814b2a5`/`9ddbd98`.
- Clean packaging rebuild at `4cb092b` (final HEAD): `python -m build`
  produces `hcsmath-0.6.36.tar.gz` and
  `hcsmath-0.6.36-py3-none-any.whl`; generated SHA256SUMS verifies
  `--strict` (`CHECKSUMS OK`; wheel `a4638d0c…56baa2`, sdist
  `07362b2b…5bbdd0`); the wheel installs in a clean venv and the
  implication `translate` exits 0.
- SLSA build-provenance attestations: ⬜ not present locally; produced
  by packaging CI (not run). No attestation artifacts in the tree.

## M1.5 Gate review / VERSION — ✅ review, ⬜ bump
- This matrix; `STATUS.md` synchronized; VERSION remains `0.6.36`.
- The standing auto-release path bumps only after all boxes are
  evidenced; v1.0.0 is not claimable.

## Overall
M1.1 and M1.3 are locally evidenced; M1.2/M1.4 have local partial
evidence with policy/CI gaps; M1.5 review complete, bump withheld.
Remaining human/CI gates: push/merge + one CI run, freeze-window
policy decision, SLSA attestations via CI, coverage-by-CI. No
push/CI/publish/deploy; no v1.0.0/v2.0.0/prize claims.