# GitHub hardening verification pass (Q-V21-6, 2026-12-26)

Read-only GitHub REST API inspection of `timfromhcs/HCSMath-Research-Engine`
(public, default branch `main`). No setting was changed; owner clicks are
listed below. Every row is the API answer at check time, not an assumption.

## Verified state (2026-12-26 UTC)

| Control | API field / endpoint | State | Verdict |
|---|---|---|---|
| Secret scanning | `security_and_analysis.secret_scanning` | `enabled` | ON |
| Push protection | `security_and_analysis.secret_scanning_push_protection` | `enabled` | ON |
| Secret scanning non-provider patterns | `…secret_scanning_non_provider_patterns` | `disabled` | OFF (recommended) |
| Secret scanning validity checks | `…secret_scanning_validity_checks` | `disabled` | OFF (optional) |
| Dependabot alerts (vulnerability alerts) | `GET /vulnerability-alerts` → HTTP 404; `/dependabot/alerts` → HTTP 403 "Dependabot alerts are disabled" | disabled | OFF (recommended) |
| Dependabot security updates | `security_and_analysis.dependabot_security_updates` | `disabled` | OFF (recommended) |
| Dependabot version updates (config) | `.github/dependabot.yml` (github-actions, weekly) | present | configured (config only proposes PRs; `security_updates` is the auto-PR toggle) |
| Code scanning (default setup) | `GET /code-scanning/default-setup` | `state: not-configured` (languages: actions, javascript, python, typescript) | OFF (recommended) |
| Rulesets | `GET /rulesets` | `[]` | none |
| Branch rules on `main` | `GET /rules/branches/main` | `[]` | none |
| Branch protection `main` | `GET /branches/main/protection` | HTTP 404 "Branch not protected" | none |
| Actions permissions | `GET /actions/permissions` | `enabled: true`, `allowed_actions: all`, `sha_pinning_required: false` | permissive (recommended: allow-list + SHA pinning required) |
| Environments | `GET /environments` | only `github-pages`, no protection rules | `pypi` environment absent |
| Discussions | `has_discussions` | `false` | disabled |
| Secret scanning alerts (open) | `GET /secret-scanning/alerts?state=open` | 0 alerts | clean |
| Allow auto-merge / delete branch on merge | repo fields | `false` / `false` | defaults |

## Owner clicks still recommended (human-gated settings)

1. Enable **Dependabot alerts** and **Dependabot security updates**
   (Settings → Code security; API shows disabled/404).
2. Enable **Code scanning default setup** (CodeQL) for actions/python.
3. Optional: enable secret-scanning **non-provider patterns** and
   **validity checks**.
4. **Ruleset / branch protection for `main`**: require pull request, status
   checks (`CI`), and block force pushes; currently no rules at all (`[]`).
5. **Actions allow-list**: restrict `allowed_actions` to GitHub + `pypa`,
   and consider `sha_pinning_required: true` (current state `all` / `false`;
   all workflow actions are already pinned to full SHAs by policy/tests).
6. Create the **`pypi` environment** with required reviewers before any
   PyPI dispatch (see `docs/SPEC8_PYPI_CHECKLIST.md`).

## Honest limits

- Admin-only settings (e.g. some ruleset/security features) may require
  elevated scopes; the responses above are what the current token received.
- This receipt records the state; it does not claim the settings are
  optimal or that any owner click happened.
