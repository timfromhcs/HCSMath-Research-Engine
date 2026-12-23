# Branch disposition (Q-V17-22, 2026-12-23)

Snapshot method: `git fetch origin --prune`, then
`git branch -r --merged origin/main` vs all remote branches.
Counts are vs `origin/main` at snapshot time (main = `5084061`,
v0.7.13). **No branches were deleted by this audit** — deletion is
an owner/Lead decision; this file records the recommendation only.

Totals: 174 remote branches, 149 fully merged into `main`,
25 unmerged.

## Active (do not close)

| Branch | Ahead | Behind | Disposition |
|---|---|---|---|
| `origin/codex/v17-a06-a07-a10-a11resid` | 1 | 0 | Active base stack (A06/A07/A10/A11 residuals), CI pending on exact commit. |
| `origin/codex/v17-q32-port-fallback` | 9 | 0 | Active stacked V17 slices (Q-V17-32/14/20/21/33/34/28/29), CI pending. |

## Dependabot (superseded by pins already on main / stacked branch)

| Branch | Ahead | Behind | Disposition |
|---|---|---|---|
| `origin/dependabot/github_actions/actions/checkout-7.0.1` | 1 | 596 | Obsolete: checkout v7.0.1 already pinned everywhere on main. Close PR branch. |
| `origin/dependabot/github_actions/actions/cache-6.1.0` | 1 | 3 | Superseded: same SHA applied manually on `codex/v17-q32-port-fallback` (Q-V17-14). Close after that merges. |
| `origin/dependabot/github/actions/cache/restore-6.1.0` | 1 | 3 | Superseded as above. Close after merge. |
| `origin/dependabot/github/actions/cache/save-6.1.0` | 1 | 3 | Superseded as above. Close after merge. |

(setup-node-7.2.0 and upload-artifact-7.0.2 Dependabot branches no
longer exist remotely — already merged/superseded on main.)

## Historical agent branches (archive candidates, do not merge wholesale)

All are 440–826 commits behind main with 1–7 unique commits from
2026-12-15/16. Their content was either merged through other
branches into main (the mainline continued through v0.6.x→v0.7.x from
successor branches) or superseded by later rounds. Merging them now
would conflict massively and regress mainline fixes. Recommendation:
leave as historical record or delete after owner confirmation; if
any single fix is ever needed, cherry-pick it explicitly.

- `agent/helper-ci-yaml-fix` (2 ahead), `agent/helper-gui-campaign-spec` (1)
- `agent/helper-hunt-round4-2049` (1), `agent/helper-hunt-round14-1234` (1)
- `agent/helper-imo2010p4-assembly` (1), `-formulas` (2), `-formulas-v2` (7),
  `-identity` (4), `-power` (1), `-step2a` (6), `-step2b` (6) — Imo2010P4
  slices since continued on mainline bridge/complex files.
- `agent/helper-reaudit12-1239` (1)
- `agent/lead-pyodide-spike` (1) — spike concluded; result shipped as web demo.
- `agent/lead-heavy-ci-fix` (1, 88 behind), `agent/lead-heavy-ci-split` (2, 88),
  `agent/lead-hunt26-fh31` (2, 88) — 2026-12-18 CI/hunt fixes on an old
  workflow base; current main CI design (sequential modules, pinned
  actions, split caches) supersedes them. Cherry-pick only with a
  fresh CI proof if revisited.
- `agent/lead-v10-20day-draft` (32 ahead, 83 behind) — V10-era draft
  queue; superseded by plans V11–V17. Archive candidate.
- `rec109` (1, 100 behind), `rec110` (4, 98 behind) — v0.6.109/v0.6.110
  release-prep branches; both releases long superseded by v0.7.x.

## Local branches

- `spike/lean-4-37-1` (worktree `hcsmath-spike437`): untouched by this
  audit per standing instruction; disposition is Q-V17-36.
- `codex/v0.7.8*`, `codex/v14-replay`, `codex/v15-*`, `codex/v16-*`:
  merged into main (in the 149) — local cleanup optional.
