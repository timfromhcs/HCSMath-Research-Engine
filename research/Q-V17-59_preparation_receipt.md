# Q-V17-59 preparation receipt — 2026-12-24

**Status: IN PROGRESS / WINDOWS BINARY REPRODUCIBILITY BLOCKED; THIRD-PARTY CLEAN-ROOM VERIFICATION PENDING**

- Date (UTC): 2026-12-24T13:43:00Z
- Preparation baseline: `dff10b8d559a9d26923468e7519a10c1fddc529f`
  (the parent commit before this documentation slice)
- Scope: prepare the public clean-room rebuild guide required by Phase IX and
  Q-V17-59. This is not an independent reproducibility verdict.

## Added or updated

- `docs/REPRODUCIBILITY.md`: clean-checkout instructions for wheel, sdist,
  repeated-build hash comparison, checksums, SBOM, Windows EXE/installer, WSL
  Lean, and optional web smoke tests.
- `scripts/normalize_sdist.py` and `tests/test_normalize_sdist.py`: stdlib-only
  deterministic sdist metadata normalization with four regression tests.
- `pyproject.toml`, `.github/workflows/packaging.yml`,
  `.github/workflows/auto-release.yml`, and `scripts/build_packaging.ps1`:
  pinned build frontend/backend and sdist normalization in release builds.
- `README.md`: link to the guide.
- `AGENT_PLAN_V17.md`, `STATUS.md`, `RESEARCH_LOG.md`, `CHANGELOG.md`: record
  the preparation state and the remaining independent-verification requirement.

## Commands and checks performed in this slice

The guide's commands were derived from the checked-in workflows and scripts,
including `.github/workflows/ci.yml`, `.github/workflows/packaging.yml`,
`scripts/build_packaging.ps1`, `scripts/checksums.py`, `scripts/make_sbom.py`,
and `scripts/axiom_sweep.py`.

A pre-commit clean-room experiment used two independent `git archive HEAD`
exports of `dff10b8d559a9d26923468e7519a10c1fddc529f`, with the working-tree
versions of `pyproject.toml` and `scripts/normalize_sdist.py` copied into both
exports. Before the fix, the wheel matched but the sdist did not: setuptools
wrote current tar-member and gzip timestamps despite `SOURCE_DATE_EPOCH`.
After adding the pinned backend and normalization step, both independent
builds produced:

- `hcsmath-2.0.0-py3-none-any.whl`: `5ba3f3dff276f3e12e77d93afb8ee488e2e77cb3f6a28cba718ec69ad3885f5e` — MATCH
- `hcsmath-2.0.0.tar.gz`: `ce8c4e2767e91993e009c8674954bd41e0d2e1f628b01d70e2e0642315be3263` — MATCH

A same-tree repeated build also matched after normalization. These are
pre-commit working-tree-overlay results, not a substitute for CI on the final
exact commit. The wheel/sdist experiment above did not include EXE, installer,
SBOM, or Lean; the separate Windows experiment is recorded below.

## Windows clean-room experiment — 2026-12-24T13:57:32Z

Two independent `git archive` exports of exact commit
`3187f42f6278290a0df725e2ddcd11c771c40e7f` were built with the working-tree
fix to `scripts/build_packaging.ps1` and the same explicit
`SOURCE_DATE_EPOCH`. The first attempt exposed two packaging-script defects:
the Inno Setup fallback did not test each candidate path, and the script
overwrote an explicitly supplied epoch in an archive export without `.git`.
Both were fixed; the subsequent wheel, EXE smoke test, installer, SBOM, and
checksum builds succeeded.

The independent repeat comparison then gave:

| Artifact | Export B SHA-256 | Export C SHA-256 | Result |
|---|---|---|---|
| wheel | `2ca3fdcb010170bd5972c83cf0908c1e686d903e05f2c4de7b06e5060c1dd206` | same | MATCH |
| EXE | `76a880663188449c37d0e4fff0525c6bf5f9de560923c75d61bd5be1177415d1` | `b5fd00cf117fd049ea47312708ecaf8a95fa76443d7a542d2f5900873bf8f5a6` | MISMATCH |
| installer | `6266e1da4a28bd14185612bac36cdebde8ec546c046f081154b09537ff80ea02` | `f1344fd36296b499b04039c996816ebef481555e3d8f41b381092346788f329c` | MISMATCH |

PyInstaller archive inspection found 85 entries with identical names. The
`base_library.zip` member contents and metadata were identical, but member
order differed (first member: `genericpath.pyc` versus `heapq.pyc`). This
changes the compressed size and subsequent CArchive offsets. The installer
also differs; no claim is made that EXE ordering is its sole cause.

**Blocker / decision needed:** Windows EXE and installer are not currently
byte-reproducible under the tested PyInstaller 6.22.3 / Inno Setup 6 pipeline.
A human must either accept honestly labelled non-reproducible Windows binaries
or authorize a packaging redesign for deterministic archive ordering and
installer metadata. Q-V17-59 is not complete, and no third-party verdict is
claimed.

## Repository verification (pre-commit)

- `.venv/Scripts/python.exe -m pytest -q`: **717 passed, 4 skipped,
  181 subtests passed**.
- Ruff on the changed Python files: **All checks passed!**
- `scripts/self_audit.py`: `ok: true`, zero failures/warnings; counts are
  523 declarations and 721 test methods.
- `scripts/check_readme_freshness.py` and `scripts/check_change.py`: exit 0.
- `tests/test_packaging.py`: 16 passed; web DOM and Pyodide smoke checks: OK.

## Not done / remaining acceptance evidence

- No third-party clean-room checkout or independent auditor receipt exists yet.
- The local pre-commit wheel/sdist and Windows experiments above are not a
  third-party audit; final exact-commit CI and independent EXE/installer/SBOM/
  Lean checks remain required. Windows binary byte-reproducibility is blocked
  by the evidenced mismatch above.
- No external publication, tag, release, prize submission, credentials use, or
  edits to other repositories were performed.
- Q-V17-59 remains open until an independent auditor records the exact commit,
  environment, commands, exit codes, artifact hashes, match/mismatch results,
  and required sign-off.

The full Goldbach, twin-prime, and Erdős #406 conjectures remain OPEN; this
documentation slice makes no mathematical verification claim.
