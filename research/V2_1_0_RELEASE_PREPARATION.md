# v2.1.0 release preparation receipt

**Date:** 2026-12-24 UTC  
**Base commit:** `9e744066af351d9c7e3d42a966550f1a30933f18`  
**Target version:** `2.1.0`  
**Status:** PREPARATION COMPLETE LOCALLY; EXACT-SHA CI, AUTO RELEASE, AND PYPI UPLOAD PENDING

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
- **Pending:** commit/push, green CI and Auto Release on the exact v2.1.0
  commit, complete GitHub asset verification, human PyPI trusted-publisher and
  `pypi` environment configuration, and explicit manual PyPI dispatch.
- No tag, GitHub release, PyPI upload, credential sharing, paid service, or
  other-repository edit is claimed by this receipt.
