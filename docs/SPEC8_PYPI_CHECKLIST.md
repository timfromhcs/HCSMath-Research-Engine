# SPEC 8 — Securing the Release Process: PyPI readiness checklist (Q-V20-8)

**Reviewed 2026-12-26 UTC** against Scientific Python
[SPEC 8 — Securing the Release Process](https://scientific-python.org/specs/spec-0008/)
(spec page fetched 2026-12-26) and the repository state at that date.
**Status: PREPARED, NOT PUBLISHED** — no PyPI upload has been performed;
publishing stays human-gated (AGENTS.md rule 4).

Scope: `.github/workflows/pypi-release.yml` (manual trusted-publishing
workflow) and its supporting docs. Evidence checked read-only:
GitHub REST API (`/environments`, `/branches/main/protection`), local
`python -m build` + `python -m twine check`, workflow source.

## Checklist

| # | SPEC 8 recommendation | State 2026-12-26 | Evidence / gap |
|---|---|---|---|
| 1 | Document the release process | **PARTIAL** | `docs/PYPI_RELEASE.md` (trusted publishing, human config steps, no-token rule) + this checklist + README "Download". Gap: no single top-level `RELEASING.md` covering GitHub + PyPI releases together; `docs/PYPI_RELEASE.md` still titled v2.1.1 and needs a refresh for the current version before any dispatch. |
| 2 | Intentional trigger + second-maintainer approval | **PARTIAL (human config open)** | Workflow is `workflow_dispatch`-only with required `confirm_publish=true` boolean and `github.ref == 'refs/heads/main'` guard on both jobs. The `publish` job targets environment `pypi`, but **the `pypi` environment does not exist yet** (`/environments` lists only `github-pages`; no protection rules). Required reviewers must be configured by a repository admin in Settings → Environments. |
| 3 | Separate building from publishing | **PASS** | `build` job: no `id-token`; builds wheel+sdist, normalizes sdist, SBOM, checksums, `twine check`, uploads `pypi-dist` workflow artifact. `publish` job: `needs: build`, downloads only that artifact, no checkout, no repo write scope; publishes the exact tested files. |
| 4 | Minimum permissions / default runner permissions none | **PASS (tightened 2026-12-26)** | Workflow-level `permissions: {}`; `build`: `contents: read`, `actions: read` (needs the GitHub release + `release_gate` CI lookup); `publish`: `id-token: write` only. Previously workflow-level read grants applied to both jobs. |
| 5 | `persist-credentials: false` on checkout | **PASS** | `build` checkout sets `persist-credentials: false`; `publish` has no checkout. |
| 6 | Pin GitHub Actions to full commit SHAs (+ version comment) | **PASS** | `actions/checkout@3d3c42e5…` # v7.0.1, `actions/setup-python@6d4fd22b…` # v7.1.0, `actions/upload-artifact@cf430e03…` # v7.0.2, `actions/download-artifact@9000827c…` # v8.0.2, `pypa/gh-action-pypi-publish@7245906f…` # v1.14.3. `.github/dependabot.yml` proposes weekly `github-actions` SHA bumps (reviewed, never auto-merged). |
| 7 | Restrict allowed actions (repo settings allow-list) | **unverified / human** | Repository Actions permission settings are an admin toggle not readable with the current token; no claim made. Recommended: allow GitHub + `pypa`, `actions/*` with full SHA enforcement. |
| 8 | Trusted Publishers (OIDC, no long-lived tokens) | **CONFIGURED, PyPI side HUMAN** | Workflow uses `pypa/gh-action-pypi-publish` with no username/password and no secret; `publish` job has `id-token: write`. PyPI project `hcsmath` side: trusted publisher for repo `timfromhcs/HCSMath-Research-Engine`, workflow `pypi-release.yml`, ref `refs/heads/main`, environment `pypi` must be created by a human (PyPI JSON was HTTP 404 on 2026-12-24; not re-published). |
| 9 | Publish digital attestations (PEP 740) | **CONFIGURED** | `attestations: true` in the publish step (action generates PEP 740 SLSA provenance + PyPI publish attestations by default under Trusted Publishing). Post-upload verification via PyPI Integrity API / `pypi-attestations` is a follow-up after the first human-approved publish; nothing is claimed before that. |
| 10 | Hardened environment (signed commits, protected branch) | **OPEN (human)** | `GET /branches/main/protection` returns 404 (not protected); Lead commits are not GPG/SSH-signed. Human decision: enable branch protection / required checks and signed-commit policy before a PyPI dispatch. |
| 11 | Build metadata check | **PASS (local 2026-12-26)** | `python -m build --outdir <tmp> .` → `hcsmath-3.1.0-py3-none-any.whl` + `hcsmath-3.1.0.tar.gz`; `python -m twine check` (twine 7.0.0, pinned in the workflow) → both **PASSED**. |
| 12 | No publication without human approval | **ENFORCED** | Rule 4 (AGENTS.md): PyPI upload is external publishing, human-gated. The workflow's `confirm_publish=false` default refuses to run any job. |

## Human configuration still required before dispatch

1. Create GitHub environment `pypi` (Settings → Environments) with at least
   one required reviewer and restrict deployment to `main`.
2. Create the PyPI project/trusted publisher (environment `pypi`).
3. Decide branch protection + signed-commit policy for `main`.
4. Optionally add a repository Actions allow-list.
5. Refresh `docs/PYPI_RELEASE.md` to the release version being published and
   confirm green CI + Auto Release + `release_gate` on that exact commit.
6. Dispatch **PyPI release (manual, gated)** with `confirm_publish=true`.

## Honest non-claims

Not a SPEC 8 adoption badge claim (items 1, 2, 7, 10 remain open/human);
no PyPI publication; no attestation verification claim from a registry (no
published artifact exists yet).
