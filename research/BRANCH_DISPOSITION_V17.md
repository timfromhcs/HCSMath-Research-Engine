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
| Obsolete — close (Q-V17-14, evaluated 2026-12-23) | `origin/dependabot/github_actions/actions/cache-6.1.0`, `.../actions/cache/restore-6.1.0`, `.../actions/cache/save-6.1.0`, `.../actions/checkout-7.0.1` | **Stale base**: dependabot branches were opened against pre-SHA-pin workflow versions. Merging them would revert security hardening (`persist-credentials: false`, F-H217 release-gate checkout pin, F-H222 attestation permissions, release gate step). All actions are already at target versions via direct SHA pins on `main`: `checkout@v7.0.1` (`3d3c42e5…`), `setup-node@v7.2.0` (`8fccf151…`), `upload-artifact@v7.0.2` (`cf430e03…`), `setup-python@v7.1.0` (`6d4fd22b…`), `attest-build-provenance@v4.2.2` (`4d101475…`). The only genuine bump candidate is `actions/cache` (`0057852b… # v4` → v6.1.0 SHA `55cc8345…`), which must be done as a direct SHA-pin edit on `main`, not via the stale dependabot branch. Recommendation: close all 4 dependabot branches. |
| Stale archive | `origin/agent/lead-heavy-ci-fix`, `origin/agent/lead-heavy-ci-split` | Superseded: sequential main build + Erdos406 B–F split are on `main` (see CI_ROOT_CAUSE record). |
| Stale archive | `origin/agent/lead-pyodide-spike`, `origin/agent/lead-v10-20day-draft` | Spike/draft lines superseded by the shipped web demo and V11–V17 queues. |
| Stale archive | `origin/agent/helper-imo2010p4` (+assembly/bridge/formulas/formulas-v2/identity/power/step2a/step2b) | Historical Helper attempts; bridge work on `main` supersedes them, interior lemma remains open (`unverified`). Keep as evidence, never cherry-pick blindly. |
| Stale archive | `origin/agent/helper-ci-yaml-fix`, `origin/agent/helper-gui-campaign-spec`, `origin/agent/helper-hunt-round4-2049`, `origin/agent/helper-hunt-round14-1234`, `origin/agent/helper-reaudit12-1239` | Dec-15/16 Helper lines whose substance landed on `main` via later waves. |
| Stale archive | `origin/rec109`, `origin/rec110` | Dec-17 release-prep branches (v0.6.109/v0.6.110 finals); releases were tagged from `main`. |
| Preserve spike | `spike/lean-4-37-1` worktree `hcsmath-spike437` | Dirty, owner-gated (Q-V17-36); untouched. |

New agents: work from `main` or a fresh `codex/v17-*` branch; a stale
branch is evidence, not a base.

## Status re-inventory (2026-12-25)

- Read-only `git ls-remote --heads origin`: **173 remote heads**.
- `git branch -r --no-merged origin/main`: **26 remote-tracking branches**.
- No branches were deleted, retagged, or merged by this note. The dirty spike
  worktree `E:/HCSMATHNEW/hcsmath-spike437` (`spike/lean-4-37-1`) remains
  **preserve-spike** and was not accessed or modified.
- The historical archive classifications above remain guidance, not deletion
  authorization; any future cleanup remains a separate Lead decision per slice.
