# SPEC 8 PyPI release checklist (Q-V20-8, 2026-12-26)

Status: **PREPARED, NOT PUBLISHED.** External publishing remains
human-gated by AGENTS.md rule 4. No PyPI upload has been performed; the
README keeps the honest statement `no PyPI release yet` until a human
publishes and verifies the upload.

Scope: review `.github/workflows/pypi-release.yml` against Scientific
Python SPEC 8 (build/publish separation, least-privilege permissions,
trusted publishing, attestations) and list the remaining human-only
configuration. Companion doc: [PYPI_RELEASE.md](PYPI_RELEASE.md).

## SPEC 8 items and current state

| Item | State in repo | Evidence |
|---|---|---|
| Documented process | Done | `docs/PYPI_RELEASE.md` + this checklist |
| Separate build and publish jobs | Done | `build` job has no `id-token`; `publish` job `needs: build` and is the only job with `id-token: write` |
| Trusted Publishing (OIDC), no API tokens | Done (default flow) | `pypa/gh-action-pypi-publish@7245906f… # v1.14.3` with `attestations: true`; no `secrets.` references, no `password:`/`user:` inputs |
| PEP 740 attestations | Done | `attestations: true` on the publish step; verification is a human post-upload step (Rekor/Fulcio inclusion proofs; an attestation proves publisher identity, not trustworthiness) |
| Default-deny workflow permissions | Done (this slice) | Workflow-level `permissions: {}`; job-level grants only: build `contents: read` + `actions: read`, publish `contents: read` + `actions: read` + `id-token: write` |
| Full-SHA action pins | Done | checkout `3d3c42e5…` v7.0.1, setup-python `6d4fd22b…` v7.1.0, upload-artifact `cf430e03…` v7.0.2, download-artifact `9000827c…` v8.0.2, pypi-publish `7245906f…` v1.14.3 |
| Manual, main-only, gated dispatch | Done | `workflow_dispatch` with required boolean `confirm_publish` default `false`; both jobs require `github.ref == 'refs/heads/main'` and `inputs.confirm_publish == true`; no `push`/`pull_request` trigger |
| Exact-commit release gate before build | Done | `scripts/release_gate.py --require-contract --allow-existing-tag` after `gh release view v$VERSION` |
| Deterministic build + metadata check | Done | `SOURCE_DATE_EPOCH=$(git log -1 --format=%ct)`, `normalize_sdist.py`, SBOM + `SHA256SUMS.txt` verified, `twine check` step; pinned `build==1.6.1`, `twine==7.0.0` |
| Second-reviewer approval via GitHub Environments | **Human configuration required** | Publish job targets environment `pypi`; required reviewers / protection rules must be configured in GitHub repository settings (cannot be set from repository files) |
| PyPI Trusted Publisher registration | **Human configuration required** | Must be registered on PyPI for repo `timfromhcs/HCSMath-Research-Engine`, workflow `pypi-release.yml`, ref `refs/heads/main`, environment `pypi` |
| Signed commits where feasible | Not enforced | Repo does not enforce commit signing; note as known limitation, human decision |

## Build/publish separation review (pypi-release.yml)

- Workflow-level `permissions: {}` (changed in this slice from
  `contents: read` + `actions: read`); every job re-declares its own
  minimal grants, so the change is behavior-preserving.
- `build` job: checkout (`persist-credentials: false`), setup-python,
  release gate, deterministic build, SBOM/checksums, `twine check`,
  upload `pypi-dist` artifact (retention 1 day). No `id-token`, no
  write permissions.
- `publish` job: downloads the artifact only, runs
  `pypa/gh-action-pypi-publish` with `attestations: true`, environment
  `pypi` (URL `https://pypi.org/p/hcsmath`), `id-token: write`. No
  build step runs in the publish job.
- No push-triggered upload, no API-token flow, no secret references.

## Local twine check (evidence, 2026-12-26)

Built locally with `SOURCE_DATE_EPOCH` fixed and checked with
`twine==7.0.0`:

```
python -m build --outdir dist-check .
python -m twine check dist-check/*.whl dist-check/*.tar.gz
```

Result: `twine check` passed for both the wheel and the sdist
(`Checking dist-check/hcsmath-3.1.0-py3-none-any.whl: PASSED`,
`Checking dist-check/hcsmath-3.1.0.tar.gz: PASSED`). Local check only;
nothing was uploaded.

## Human actions before any upload (G40 / rule 4)

1. Configure the PyPI Trusted Publisher for `hcsmath` (repo
   `timfromhcs/HCSMath-Research-Engine`, workflow `pypi-release.yml`,
   ref `refs/heads/main`, environment `pypi`).
2. Create/protect the GitHub `pypi` environment and add required
   reviewers (second-reviewer approval gate).
3. Confirm CI and Auto Release are green for the exact commit and the
   GitHub release `v<VERSION>` exists with expected assets.
4. Dispatch **PyPI release (manual, gated)** on `main` with
   `confirm_publish=true`; verify the uploaded files and PEP 740
   attestations afterwards.
5. Update README/status with the exact PyPI version and URL, regenerate
   generated data, and run all freshness gates in a follow-up commit.

Until then: no PyPI publication claim.
