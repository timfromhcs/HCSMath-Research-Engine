# PyPI release preparation — v2.1.1

**Status: PREPARED, NOT PUBLISHED.** No PyPI upload has been performed. The
PyPI project `hcsmath` returned HTTP 404 when checked on 2026-12-24 UTC. No
PyPI token, `.pypirc`, or GitHub Actions PyPI secret is configured in the
inspected environment.

The v2.1.0 GitHub release is already published, but no PyPI release exists for
either v2.1.0 or the v2.1.1 release-preparation line. This document now targets
the v2.1.1 patch release so that a future manual dispatch builds the version
named by `VERSION` on `main`.

## Safety model

`.github/workflows/pypi-release.yml` is manually dispatched and requires an
explicit `confirm_publish=true` input. It first requires an existing GitHub
release and runs `scripts/release_gate.py` on the exact commit. The build job
has no OIDC permission; only the separate publish job can request an OIDC
token. Trusted publishing must be configured on PyPI for this repository,
workflow, and environment before a human dispatches the workflow.

There is no push-triggered PyPI upload and no API-token flow in the prepared
default. Do not paste a token into chat, issues, or repository files.

## Human configuration required before dispatch

1. Create or select the PyPI project `hcsmath` and configure a trusted
   publisher for GitHub repository `timfromhcs/HCSMath-Research-Engine`,
   workflow `pypi-release.yml`, ref `refs/heads/main`, and environment `pypi`.
   The environment name must match the publish job. Create/protect the GitHub
   `pypi` environment if required by the repository policy.
2. Confirm that CI and Auto Release are green for the intended v2.1.1 commit
   and that the GitHub release `v2.1.1` contains the expected assets. The
   workflow builds from `main`, so dispatch only when `main` is the intended
   release commit or a documented follow-up commit with no source changes.
3. Dispatch **PyPI release (manual, gated)** on `main` with
   `confirm_publish=true`. If an API-token flow is explicitly chosen instead,
   a human must configure an environment secret and adjust the workflow; the
   prepared default is secretless Trusted Publishing.

## Verification and sources

- Build: `build==1.6.1`; metadata check: `twine==7.0.0` (workflow-only tools).
- Official action: `pypa/gh-action-pypi-publish` tag `v1.14.3`, peeled commit
  `7245906fb61fa33a13554f9d5fb856fe61758086`, checked 2026-12-24 UTC.
- Official action documentation checked at that tag: trusted publishing
  requires `id-token: write` and no explicit username/password; build and
  publish should be separate jobs.
- PyPI project JSON `https://pypi.org/pypi/hcsmath/json`: HTTP 404, checked
  2026-12-24 UTC. This is a readiness observation, not a publication claim.

After a successful upload, update README/status with the exact PyPI version
and URL, regenerate generated data if needed, and run all freshness gates
before the follow-up push. Until then, the README intentionally retains the
honest statement `no PyPI release yet`.
