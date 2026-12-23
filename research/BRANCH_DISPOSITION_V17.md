# Branch disposition (Q-V17-22) — inventoried 2026-12-23

Source: `git branch -r --no-merged origin/main` (25 remote branches),
149 remote branches already merged into `main`. Nothing is deleted by
this note; deletion stays a Lead decision per slice. The dirty spike
worktree `E:/HCSMATHNEW/hcsmath-spike437` (`spike/lean-4-37-1`) is
**preserve-spike** and must never be overwritten (G34).

| Class | Branches | Rationale / action |
|---|---|---|
| Active (parallel session) | `origin/codex/v17-q32-port-fallback` | Q-V17-32 in flight by another Lead session; do not touch. |
| Active (this slice) | `origin/codex/v17-a06-a07-a10-a11resid` | Merges to `main` after exact-commit CI green, then becomes merged. |
| Cherry-pick candidate (Q-V17-14) | `origin/dependabot/github_actions/actions/cache-6.1.0`, `.../actions/cache/restore-6.1.0`, `.../actions/cache/save-6.1.0`, `.../actions/checkout-7.0.1` | Dependabot bumps; evaluate SHA pins + CI before any merge (G18). The earlier setup-node/upload-artifact branches from the V17 inventory are no longer unmerged. |
| Stale archive | `origin/agent/lead-heavy-ci-fix`, `origin/agent/lead-heavy-ci-split` | Superseded: sequential main build + Erdos406 B–F split are on `main` (see CI_ROOT_CAUSE record). |
| Stale archive | `origin/agent/lead-pyodide-spike`, `origin/agent/lead-v10-20day-draft` | Spike/draft lines superseded by the shipped web demo and V11–V17 queues. |
| Stale archive | `origin/agent/helper-imo2010p4` (+assembly/bridge/formulas/formulas-v2/identity/power/step2a/step2b) | Historical Helper attempts; bridge work on `main` supersedes them, interior lemma remains open (`unverified`). Keep as evidence, never cherry-pick blindly. |
| Stale archive | `origin/agent/helper-ci-yaml-fix`, `origin/agent/helper-gui-campaign-spec`, `origin/agent/helper-hunt-round4-2049`, `origin/agent/helper-hunt-round14-1234`, `origin/agent/helper-reaudit12-1239` | Dec-15/16 Helper lines whose substance landed on `main` via later waves. |
| Stale archive | `origin/rec109`, `origin/rec110` | Dec-17 release-prep branches (v0.6.109/v0.6.110 finals); releases were tagged from `main`. |
| Preserve spike | `spike/lean-4-37-1` worktree `hcsmath-spike437` | Dirty, owner-gated (Q-V17-36); untouched. |

New agents: work from `main` or a fresh `codex/v17-*` branch; a stale
branch is evidence, not a base.
