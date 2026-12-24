# v2.1.1 release preparation receipt

**Date:** 2026-12-24 UTC

**Base commit:** `2aa57b17f438cc0a35da342a78ae8612b2e15a06`

**Release commit:** `8cb44e20abd55a2ca33f7419ee3142f2b5e95045`

**Target version:** `2.1.1`

**Status:** GITHUB RELEASE PUBLISHED; PYPI UPLOAD PENDING HUMAN CONFIGURATION

## Prepared changes

- Synchronized `VERSION` and `pyproject.toml` at `2.1.1`; regenerated
  `web/data.json` with 523 declarations and 744 test methods. Generated
  graphics and Observatory were checked and required no content change.
- Added `research/contracts/v2.1.1.md` and validated it with `slice_gate.py`.
- Updated README, CHANGELOG, STATUS, RESEARCH_LOG, and `docs/PYPI_RELEASE.md`
  without changing the honest `no PyPI release yet` statement.
- The release contains the post-v2.1.0 Q-V17-8 lifecycle/recovery fixes, the
  Q-V17-59 deterministic Windows packaging fix, and the Q-V17-9 cache
  disposition. No Lean source, runtime source, or test weakening is included in
  this release-preparation slice.

## Local verification

- `.venv/Scripts/python.exe -m pytest -q` -> **740 passed, 4 skipped, 207
  subtests passed**.
- `.venv/Scripts/python.exe -m ruff check src tests scripts packaging` ->
  **All checks passed!**
- `.venv/Scripts/python.exe scripts/self_audit.py` -> `ok: true`, zero
  failures/warnings; counts 523 theorems, 744 test methods, version 2.1.1.
- `.venv/Scripts/python.exe scripts/check_freshness.py` -> `freshness: OK`.
- `.venv/Scripts/python.exe scripts/check_readme_freshness.py` ->
  `readme-freshness: OK`.
- `.venv/Scripts/python.exe scripts/check_change.py` -> 5 fidelity bridges,
  0 failures.
- `node web/check_dom.mjs` -> **WEB DOM CHECK OK**; JavaScript syntax checks
  passed for `demo.js`, `smoke.mjs`, and `check_dom.mjs`.
- Local `python -m build`, sdist normalization, SBOM generation, strict
  checksum verification, and `twine check` -> wheel and sdist **PASSED**.
  Preparation-tree artifact hashes (the CI release rebuild is authoritative for
  the published assets):
  - wheel: `4f588f02e24d4cc2014a23f3bcec8c48209b60d89ba7df6e25f576ec3faabc43`
  - normalized sdist: `b1d130250c5d72770117f81ab7fa65cca28a8aa7f311457193b2bf77120f5a42`
  - wheel SBOM: `871dceb044d519f200f8f9489f959faff56bffd6cbeb589a1a97c39acefba65a`
- Independent read-only working-tree review `qv2111-release-review`: **PASS**;
  one informational note about the dated changelog heading, no accuracy
  findings. The review did not execute shell commands.

## Post-release verification (2026-12-24 UTC)

- Release commit: `8cb44e20abd55a2ca33f7419ee3142f2b5e95045`.
- CI `51676340495`: success; Packaging `51676340460`: success;
  Auto Release `51676851688`: success.
- GitHub release: <https://github.com/timfromhcs/HCSMath-Research-Engine/releases/tag/v2.1.1>
  published at `2026-12-24T22:19:20Z`, not draft, target commit matches the
  release SHA.
- Asset set verified: `HCSMath.exe`, `HCSMath-Setup.exe`, wheel, sdist, both
  checksum manifests, and both SBOM files (8 assets total).
- `verify_release.py v2.1.1 --repo timfromhcs/HCSMath-Research-Engine
  --source-digest 8cb44e20abd55a2ca33f7419ee3142f2b5e95045` -> zero failures;
  both checksum manifests and all six binary/distribution attestations OK.
- `release_gate.py --repo timfromhcs/HCSMath-Research-Engine --require-contract
  --allow-existing-tag` -> `release gate: OK` on the exact release commit.

## External readiness and pending gates

- `https://pypi.org/pypi/hcsmath/json` returned **HTTP 404** on 2026-12-24 UTC;
  no existing PyPI project was found at that URL.
- No local `.pypirc`, Twine credential, or GitHub Actions PyPI secret was
  found. No credential value was read or disclosed.
- **Completed:** commit/push, green CI and Packaging on the exact v2.1.1
  commit, Auto Release draft creation, complete asset attachment, publish gate,
  and `verify_release.py v2.1.1`.
- **Pending human action:** PyPI trusted-publisher and `pypi` environment
  configuration, followed by explicit manual PyPI dispatch with
  `confirm_publish=true`; see `docs/PYPI_RELEASE.md`.
- No PyPI upload, credential sharing, paid service, or other-repository edit is
  claimed by this receipt.
