# v2.1.0 release preparation receipt

**Date:** 2026-12-24 UTC  
**Base commit:** `9e744066af351d9c7e3d42a966550f1a30933f18`  
**Target version:** `2.1.0`  
**Status:** GITHUB RELEASE PUBLISHED; PYPI UPLOAD PENDING HUMAN CONFIGURATION

## Prepared changes

- Synchronized `VERSION` and `pyproject.toml` at `2.1.0`; regenerated
  `web/data.json` with 523 declarations and 721 test methods.
- Added `research/contracts/v2.1.0.md` and validated it with `slice_gate.py`.
- Updated README, CHANGELOG, STATUS, and RESEARCH_LOG without changing the
  honest `no PyPI release yet` statement.
- Modernized package license metadata to SPDX `license = "MIT"` with
  `license-files = ["LICENSE"]`; runtime code is unchanged.
- Added `.github/workflows/pypi-release.yml`: manual confirmation, exact-commit
  release gate, separate read-only build and OIDC publish jobs, full-SHA action
  pins, wheel/sdist artifact transfer, and `twine check`.
- Added `docs/PYPI_RELEASE.md` with the human Trusted Publishing/environment
  setup and dispatch procedure.

## Local verification

- `.venv/Scripts/python.exe -m pytest -q` -> **717 passed, 4 skipped, 181
  subtests passed**.
- `.venv/Scripts/python.exe -m ruff check src tests scripts packaging` ->
  **All checks passed!**
- `.venv/Scripts/python.exe scripts/self_audit.py` -> `ok: true`, zero
  failures/warnings; counts 523 theorems, 721 test methods, version 2.1.0.
- `.venv/Scripts/python.exe scripts/check_readme_freshness.py` ->
  `readme-freshness: OK`.
- `.venv/Scripts/python.exe scripts/check_freshness.py` -> `freshness: OK`.
- `.venv/Scripts/python.exe scripts/check_change.py` -> 5 fidelity bridges,
  0 failures.
- `.venv/Scripts/python.exe scripts/slice_gate.py research/contracts/v2.1.0.md`
  -> `slice contract: OK`.
- Local `python -m build`, sdist normalization, SBOM generation, strict
  checksum verification, and `twine check` -> wheel and sdist **PASSED**;
  the post-license-metadata build log contains no deprecation warnings.
- `node web/check_dom.mjs` -> **WEB DOM CHECK OK**; `node web/smoke.mjs` ->
  **WEB SMOKE OK**.
- PyPI workflow YAML parsed successfully; top-level permissions are read-only
  and only the publish job has `id-token: write`.

## External readiness and pending gates

- `https://pypi.org/pypi/hcsmath/json` returned **HTTP 404** on 2026-12-24 UTC;
  no existing PyPI project was found at that URL.
- No local `.pypirc`, Twine credential, or GitHub Actions PyPI secret was
  found. No credential value was read or disclosed.
- Official action source checked on 2026-12-24 UTC:
  `pypa/gh-action-pypi-publish` `v1.14.3`, peeled commit
  `7245906fb61fa33a13554f9d5fb856fe61758086`; its documentation requires
  `id-token: write` and no explicit username/password for Trusted Publishing.
- **Completed:** commit/push, green CI and Auto Release on the exact v2.1.0
  commit, and complete GitHub asset verification are recorded below.
- **Pending:** human PyPI trusted-publisher and `pypi` environment configuration,
  followed by explicit manual PyPI dispatch.
- No PyPI upload, credential sharing, paid service, or other-repository edit is
  claimed by this receipt.

## Post-release verification (2026-12-24 UTC)

- Release commit: `094a6908e11f9b717756b98f2162cb9634ddc7f6`.
- CI `51606393433`: success; Packaging `51606393582`: success;
  Auto Release `51607112078`: success.
- GitHub release: <https://github.com/timfromhcs/HCSMath-Research-Engine/releases/tag/v2.1.0>
  published at `2026-12-24T14:44:36Z`, not draft, target commit matches the
  release SHA.
- Asset set verified: `HCSMath.exe`, `HCSMath-Setup.exe`, wheel, sdist, both
  checksum manifests, and both SBOM files (8 assets total).
- `verify_release.py v2.1.0 --repo timfromhcs/HCSMath-Research-Engine
  --source-digest 094a6908e11f9b717756b98f2162cb9634ddc7f6` -> zero failures;
  both checksum manifests and all six binary/distribution attestations OK.
- PyPI recheck remains HTTP 404; no PyPI upload or manual PyPI workflow dispatch
  was performed.
