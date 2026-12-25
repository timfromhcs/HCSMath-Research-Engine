# Branch disposition V19 (Q-V19-9/Q-V19-10, 2026-12-25)

Refresh of `research/BRANCH_DISPOSITION_V17.md` after v3.1.0 (`2148837`).
Method: `git fetch --prune origin`, merge-base ahead/behind count for all
208 local+remote refs. No branch content was merged or rewritten by this
slice; deletions: exactly one superseded Dependabot branch (SHA recorded).
Fetch-prune also dropped already-merged `origin/shwty2/p01..p03-*` refs
(merged via PRs #9/#10/#11) — remote-side, not done by this commit.

## Totals (2026-12-25, post-v3.1.0)
- 208 refs scanned; **24 unmerged remote branches**; 25 ahead-entries
  (incl. local `codex/v17-q32-port-fallback` duplicating its remote).
- Supersedes V17-era counts (173 remote heads / 26 unmerged at OQ-16).

## Cherry-pick candidates (inspect in own slices, never blind-merge)
| Branch | ahead/behind | Diffstat | Action |
|---|---|---|---|
| `origin/agent/lead-v10-20day-draft` | 32/303 | 3 files +517/−7 | Inspect first (largest unique work) |
| `codex/v17-q32-port-fallback` (+remote) | 10/219 | 32 files +1002/−81 | Inspect; overlaps transport code |
| `origin/shwty2/p06-collatz-affine` | 5/109 | 5 files +167/−2 | Via SHWTY protocol/PR |
| `origin/shwty2/p06-collatz-affine-rebased` | 1/102 | 2 files +114 | Prefer rebased variant |
| `origin/agent/lead-hunt26-fh31` | 2/308 | 14 files +228/−47 | Inspect FH31 content vs landed fixes |
| `origin/rec109` / `origin/rec110` | 1/320, 4/318 | 2 files each | Inspect receipts |

## Archive-as-ref (superseded research, keep reachable, do not merge)
- `helper-imo2010p4-*` (formulas-v2 7/973, step2a 6/951, step2b 6/935,
  identity 4/921, formulas 2/977, power 1/1003, assembly 1/888):
  IMO-2010-P4 interior sub-lemmas; mainline kept its own `Imo2010P4*`
  modules. Reference only.
- `helper-hunt-round4-2049` (1/775), `helper-hunt-round14-1234` (1/662),
  `helper-reaudit12-1239` (1/660), `helper-ci-yaml-fix` (2/1046):
  hunt/audit rounds long superseded on main.
- `agent/helper-gui-campaign-spec` (1/853, +248): implemented in
  `ui.py` + attempts endpoints since.
- `agent/lead-pyodide-spike` (1/1007): spike superseded by shipped web demo.
- `agent/helper-hunt30` lineage, `lead-heavy-ci-fix` (1/308),
  `lead-heavy-ci-split` (2/308): CI-split ideas superseded by current
  workflow set; re-check only if CI capacity regresses (G20).

## Dependabot disposition (Q-V19-10) — executed
Current workflow pins (verified by grep 2026-12-25):
- `actions/checkout@3d3c42e5… # v7.0.1` — **already adopted everywhere**;
  PR #3 content landed via other route (PR closed unmerged, change present).
  Branch `origin/dependabot/github_actions/actions/checkout-7.0.1`
  (tip `191436e1d2f8437b08a67401838035167a1f04e4`, ahead=1/behind=816)
  **deleted remotely in this slice** (superseded; SHA preserved here).
- `actions/setup-node@8fccf151… # v7.2.0` (packaging.yml) — adopted.
- `actions/upload-artifact@cf430e03… # v7.0.2` — adopted (PR #4 merged).
- `actions/setup-python` bump — adopted (PR #5 merged).
- `actions/cache/{restore,save}@0057852b… # v4` used in ci.yml/packaging.yml;
  Dependabot PRs #6/#7/#8 (cache 6.1.0) were **closed unmerged** and their
  branches pruned. v4→v6.1.0 is a major bump: **not adopted blindly** —
  scheduled after Q-V17-9/A07 CI-cache-trust audit closes (G18/G34), as its
  own tested slice. Dependabot config should keep watching; disposition =
  `deferred-major, audit-first`.

## Preserve (never touch without owner slice)
- Worktree `E:/HCSMATHNEW/hcsmath-spike437` / branch `spike/lean-4-37-1`
  (dirty toolchain files) — preserve-untouched per G34/V17 §2.3.
- Local `codex/*` merged branches: ancestors of main; local cleanup is
  cosmetic and deferred (no global `git branch -D` sweep in this slice).

## Next branch actions (own slices)
1. Inspect `lead-v10-20day-draft` + `shwty2/p06-*` (cherry-pick candidates).
2. Cache v6.1.0 bump slice after A07 audit (Q-V17-9).
3. Re-run this inventory quarterly (G43).
