# GitHub hardening verification receipt (Q-V21-6, 2026-12-26)

Read-only GitHub API checks against `timfromhcs/HCSMath-Research-Engine`
via `gh api` (no settings were changed by this slice; every owner-only
click is listed explicitly below). Repository baseline: public,
default branch `main`.

## Observed settings (API responses, 2026-12-26 UTC)

| Control | Observed | Assessment |
|---|---|---|
| Secret scanning | `enabled` | On |
| Secret scanning push protection | `enabled` | On |
| Secret scanning non-provider patterns | `disabled` | Optional hardening |
| Secret scanning validity checks | `disabled` | Optional hardening |
| Secret scanning open alerts | `[]` (empty) | Clean |
| Dependabot alerts | HTTP 403 "Dependabot alerts are disabled for this repository" | **Gap** — enable in Settings → Code security |
| Dependabot security updates | `disabled` | **Gap** — enable with alerts |
| Dependabot config file | `.github/dependabot.yml` present (weekly `github-actions`, limit 5) | On (version-update PRs only) |
| Vulnerability alerts endpoint | HTTP 404 "Vulnerability alerts are disabled" | Same gap as Dependabot alerts |
| Code scanning (CodeQL) | HTTP 404 "no analysis found" | **Gap** — no code-scanning workflow configured |
| Main branch protection | HTTP 404 "Branch not protected" | **Gap** — no required checks/reviews |
| Rulesets | `[]` | **Gap** — no ruleset |
| Actions permissions | `enabled: true`, `allowed_actions: "all"`, `sha_pinning_required: false` | Permissive; workflows pin full SHAs by convention |
| Default workflow token permission | `default_workflow_permissions: "read"`, `can_approve_pull_request_reviews: false` | Least-privilege default |
| Environments | only `github-pages` (no protection rules) | `pypi` environment absent (Q-V20-8 human gap) |
| GitHub Pages site | HTTP 404 (not enabled) | Human-gated (G40) |
| `allow_auto_merge` | `false` | Fine (manual merges) |
| `delete_branch_on_merge` | `false` | Optional cleanup |
| `web_commit_signoff_required` | `false` | Optional |

## Owner-only actions (human clicks; cannot be set by an agent)

1. Settings → Code security: enable **Dependabot alerts** and
   **Dependabot security updates** (and optionally non-provider secret
   patterns + validity checks).
2. Add a **CodeQL** workflow (or enable default code scanning) so
   code-scanning alerts have an analysis; no workflow exists in the repo
   today.
3. Add **main branch protection / ruleset**: require CI checks
   (`ci.yml` jobs) and pull-request review; disallow force pushes.
4. Optional: set `sha_pinning_required` for Actions after confirming all
   workflows are SHA-pinned (they are by convention).
5. For the prepared PyPI flow (Q-V20-8): create the `pypi` environment
   with required reviewers and register the PyPI Trusted Publisher.
6. For GitHub Pages (Q-V21 / Wave 1): enable Pages source = GitHub
   Actions once the guarded workflow should deploy.

## Scope note

This receipt records what the API reports; it is not a security audit
or a claim that the repository is hardened. No setting was changed.
