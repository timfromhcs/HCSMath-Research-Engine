# Q-V17-59 deterministic packaging fix receipt — 2026-12-24

**Status: IMPLEMENTED AND INDEPENDENTLY REVIEWED / EXACT-COMMIT CLEAN-ROOM VERIFICATION PENDING.**

This is an engineering receipt, not a SHWTY attestation, release, or external
publication. The human authorized the deterministic fix after the independent
clean-room audit at `3d87f7d7ee03eea2d53095af0d2250ee385b93cb`.

## Root cause established by the audit and probe

- The original audit found different EXE hashes without a pinned hash seed and
  different installer hashes even when the EXE bytes were identical.
- A small Inno Setup 6.7.3 probe using the repository's actual `hcsmath.iss`
  showed that different checkout directories with identical input bytes and
  identical mtimes produced identical installers. Changing only the EXE mtime
  changed the installer; restoring the mtime restored the original hash.
- Therefore the remaining variance is input timestamp embedding, not an
  independently required fixed checkout path. The fix normalizes all inputs
  instead of merely hiding the path.

## Implemented changes

- `scripts/build_packaging.ps1` sets `PYTHONHASHSEED=0` for the child
  PyInstaller process and invokes the Inno input normalizer before ISCC.
- `.github/workflows/packaging.yml` (`windows-exe`) and
  `.github/workflows/auto-release.yml` (`windows-assets`) set
  `PYTHONHASHSEED: "0"`, derive `SOURCE_DATE_EPOCH` from the checked-out commit
  through `GITHUB_ENV`, and invoke the same normalizer before ISCC.
- New stdlib-only `scripts/normalize_inno_inputs.py` validates an unsigned
  32-bit epoch, fails closed on missing inputs/epoch, and sets the mtime/atime of
  `dist-exe/HCSMath.exe`, `LICENSE`, `packaging/hcsmath.iss`, and
  `packaging/hcsmath.ico` without changing their bytes.
- `packaging/hcsmath.iss`, `docs/REPRODUCIBILITY.md`, `STATUS.md`,
  `CHANGELOG.md`, and `AGENT_PLAN_V17.md` record the fix and its remaining
  verification boundary.
- New `tests/test_normalize_inno_inputs.py` plus packaging/workflow assertions
  provide four regression tests and static fail-closed coverage. Generated
  counts were regenerated: 523 Lean declarations, 743 Python test methods.

## Verification already performed

- Independent read-only child `qv17-59-fix-review`: **PASS, no defects found**.
- Focused tests: `32 passed, 7 subtests passed`.
- Full suite: `739 passed, 4 skipped, 207 subtests passed`.
- `self_audit.py`: `ok: true`, zero failures/warnings; counts 523/743/2.1.0.
- `check_readme_freshness.py`, `check_freshness.py`, and `check_change.py`: OK.
- Ruff `src tests scripts`: All checks passed.
- `node web/check_dom.mjs`: WEB DOM CHECK OK; `node web/smoke.mjs`: WEB SMOKE OK.
- All workflow YAML files parsed successfully; `git diff --check`: clean.
- Focused Inno probe after normalization: different directories and different
  original mtimes produced the same installer SHA-256
  `9969a526375e4238fb3cc86c3d6ffec620da6f4289cbfa90a958c2cee16bca94`.
  This tiny probe is evidence for the mechanism, not a substitute for the full
  exact-commit clean-room build.

## Still required

Build two independent exports of the exact implementation commit with the same
pinned tool environment, record EXE and installer SHA-256 values, and require
both pairs to match. Record any skipped checks honestly. Q-V17-59 remains open
pending that verification and the human's final disposition. No release, tag,
PyPI upload, Vercel deployment, prize submission, or other external publication
is authorized by this receipt.
