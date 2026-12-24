# Q-V17-59 deterministic packaging fix receipt — 2026-12-24

**Status: CLEAN-ROOM PASS FOR COMMIT `a3e9865c99d89cd0d9eca6dad83ebd6f145b95dd` / HUMAN DISPOSITION ACCEPTED — QUEUE ITEM CLOSED (2026-12-24).**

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

## Independent clean-room verification — completed

- Exact implementation commit: `a3e9865c99d89cd0d9eca6dad83ebd6f145b95dd`.
  Two fresh `git archive` exports were byte-identical with SHA-256
  `33c8ae409a700085cfdb2e8fa82b590a85e9483d526b09967d3418ace1b44fc8`.
- `SOURCE_DATE_EPOCH=1798142567` was derived from that commit. The isolated
  environment used Python 3.13.13, `build==1.6.1`, `setuptools==84.2.1`,
  `PyInstaller==6.22.3`, and Inno Setup 6.7.3. The orchestrated build process
  completed with exit code 0 after both exports.
- Both EXE smoke tests passed and both Inno compilations succeeded (A: 1,891 s;
  B: 1,781 s). All four Inno inputs in each export had mtime 1798142567.
- Independent read-only reviewer `qv17-59-cleanroom-review` recomputed all
  eight artifact hashes and issued **FINAL PASS**. Its scope is two builds on
  this machine with the identical toolchain; cross-machine/cross-toolchain
  reproducibility is not demonstrated. The reviewer did not re-execute the EXE
  smoke binaries; that evidence is the asserted exit-0 build logs.

| Artifact | export A and export B SHA-256 | Result |
|---|---|---|
| wheel | `269fbb81ddbdcee7afdc48de95f46a01c3d666592738d82402e87438948e2b02` | MATCH |
| normalized sdist | `d3d4e31e9ea134ca22cbf049e8c9fbdcd12c45af844271f31c9db4fbb333ede3` | MATCH |
| EXE | `f843040514ae501eec0b6849dc63cc1e4c1183aa1b538a36ad208cc40e66ed80` | MATCH |
| installer | `0a2a0c35279d13e9192f73ca8e6912811eb56c33b7a98939e1ca5003405f0e2c` | MATCH |

The Lean corpus was unchanged by this packaging slice (`git diff ... -- lean/`
exit 0). No new local WSL Lean build is claimed by this receipt; the final
exact-SHA CI remains the Lean gate for the pushed commit.

## Human disposition and boundaries

On 2026-12-24 the human accepted the independent clean-room PASS and closed the
Q-V17-59 queue item. The evidence applies to commit `a3e9865…`; the later
documentation-only follow-up `019fa8d…` had exact-SHA CI `51658686401`,
Packaging `51658686413`, and Auto Release `51659286702` all successful, with
publish jobs skipped. Later Q-V17-8 slices do not alter this packaging evidence.
No release, tag, PyPI upload, Vercel deployment, prize submission, or other
external publication is authorized by this receipt.
