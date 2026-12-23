# CI timing & flake ledger

Gate: **G19** (failure capture) / **G20** (capacity honesty) / **G22** (freshness).
Append-only. One row per workflow run that reached a conclusion. Times are UTC
as reported by the GitHub API; durations are derived from job `startedAt` /
`completedAt`. A `cancelled` run is **not** evidence of green or red.

Generator (manual until Q-V11-20 lands):
`gh run list --limit 20 --json databaseId,name,status,conclusion,headSha,createdAt,updatedAt`

## 2026-12-18

| Run | Workflow | Commit | Conclusion | Window (UTC) | Duration | Notes |
|---|---|---|---|---|---|---|
| 50200292681 (2026-12-18) | CI | `84d1b37` | failure | 01:20:34 → 02:45:21 | ~85 min | exit 143 in the Lean job; runner restart signature |
| 50200292694 (2026-12-18) | Packaging | `84d1b37` | failure | 01:20:34 → 01:32:10 | ~12 min | exit 143 |
| 50218720132 (2026-12-18) | CI (dispatch) | `4ba1860` | cancelled | 03:38:48 → 05:53:39 | ~135 min | rerun; Lean job kept a stale `updatedAt`; no conclusion |
| 50220373495 (2026-12-18) | Auto Release | `4ba1860` | skipped | 03:52:11 | — | CI not green |
| 50235883488 (2026-12-18) | Packaging | `f0a8f92` | failure | 05:55:19 → 06:49:44 | ~54 min | `repl-smoke` built Mathlib from source (no oleans), 54m01s |
| 50235883539 (2026-12-18) | CI | `f0a8f92` | failure | 05:55:19 → 06:07:49 | ~12 min | Lean job 12m21s, exit 143 after `Built HCSMath.Erdos137`, cold cache (`Cache not found`) |
| 50356407276 (2026-12-18) | Packaging | `2420bd6` | cancelled | 18:04:45 → 18:13:52 | ~9 min | superseded by the next push (concurrency `cancel-in-progress`) |
| 50356407372 (2026-12-18) | CI | `2420bd6` | cancelled | 18:04:46 → 18:13:53 | ~9 min | attempt 3 of the exit-143 slice was **cancelled**, not failed — no verdict on the fix |
| 50358045096 (2026-12-18) | CI | `4d7d885` | in progress | 18:13:35 → | — | docs-only diff on top of `2420bd6`; same Lean content, so this run carries the verdict |
| 50358045312 (2026-12-18) | Packaging | `4d7d885` | in progress | 18:13:35 → | — | repl-smoke with olean cache |
| 50358107534 (2026-12-18) | Auto Release | `4d7d885` | skipped | 18:13:55 | — | correct: CI not concluded |

### 2026-12-18T18:24Z — attempt 3 verdict (`50358045096`, commit `4d7d885`)

| Job | Conclusion | Window | Note |
|---|---|---|---|
| Python tests (Linux) (2026-12-18) | success | 18:14:00–18:14:22 | |
| Python tests (Windows) (2026-12-18) | success | 18:13:54–18:14:25 | |
| Lean core (no Mathlib) (2026-12-18) | success | 18:14:00–18:14:24 | |
| sorry/admit audit (2026-12-18) | success | 18:13:59–18:14:03 | |
| **Lean build** (2026-12-18) | **failure** | 18:13:59–18:24:39 | **exit 143** after `== build HCSMath.Erdos406 (t+120s, free before:)` at 18:17:15, i.e. 7m21s into the single heavy module |

The sequential strategy worked as designed for the other 22 modules (all built
in 120 s, cache got fetched, `free -m` telemetry present: 15,700 MB total /
13,370 MB available before `Erdos406`). The single remaining module exceeded the
runner. Local measurement of the same module: **~13.2–13.7 GB peak RSS**
(`%TEMP%\opencode\erdos406_*.log`).

**New information (why this is not a blind retry):** `Erdos406.lean` enumerated
*every* case 0..N inside each of its 53 theorems (O(N²) proof terms, 6,645
lines). Rewriting all theorems to the already-used incremental pattern (new
cases + previous theorem) is statement-preserving (frozen statement hashes
unchanged) and reduces the module to 1,860 lines. Attempt 4 tests exactly that.

## Structural finding (F-H216, new)

`concurrency: {group: ci-${{ github.ref }}, cancel-in-progress: true}` combined
with a cold cache and a 10–45 min Lean build means **every push on `main`
restarts the Lean gate from zero and destroys the previous verdict**. Consequences:

1. A single-commit verdict is only obtainable if nobody pushes while CI runs —
   impossible for a loop that works continuously.
2. The cache is never saved when runs are cancelled mid-build, so the cold-cache
   chain (see `research/CI_ROOT_CAUSE_2026-12-18.md`) is sustained by the
   concurrency policy itself.
3. Any "green CI" claim becomes a race rather than a property.

Fix (Q-V11-1b): cancel superseded runs only for `pull_request`; pushes to
`main` **queue** instead (`cancel-in-progress: ${{ github.event_name == 'pull_request' }}`).
GitHub keeps one pending run per group and cancels the older *pending* run, so
queueing does not pile up. Additionally: batch pushes so that one push carries a
whole slice.

### 2026-12-18T19:10Z — attempt 4/5 (`65a6b8d`): capacity split

| Run | Workflow | Commit | Conclusion | Note |
|---|---|---|---|---|
| 50367811038 (2026-12-18) | CI | `65a6b8d` | in progress at write time | Python Linux/Windows, sorry/admit and Lean-core jobs green; the Lean build job carries the verdict |
| 50367810912 (2026-12-18) | Packaging | `65a6b8d` | pending (queued) | F-H216 works: queued behind `50358045312` instead of cancelling it |

Change under test: the Erdos406 chain is now **six modules partitioned by the
sum of the exponents each module checks** (locally: peaks 2.66–6.18 GB, all
`lean -o` exit 0, total 649 s), so the ~14 GB single-elaboration peak that
killed the 16 GB runner no longer occurs.

### 2026-12-18T20:55Z — flake `50376182499` (elan installer, transient 443)

| Run | Workflow | Commit | Conclusion | Root cause |
|---|---|---|---|---|
| 50376182499 (2026-12-18) | CI | `e479d29` | failure | `elan-init.sh` could not reach `github.com:443` while downloading elan ("curl: (7) Failed to connect … after 37 ms"); no HCSMath code involved; Python/Linux+Windows, sorry audit and Lean-core jobs were green |

Classification: `flake` / `ci_infra`. Fix **F-H219**: the elan install step in
`ci.yml` (lean-core + lean-build) and `packaging.yml` (repl-smoke) now retries
3× with backoff and fails closed if `$HOME/.elan/bin/lean` is still missing.
This is resilience, not a weakened gate: a missing toolchain still fails the job.

### 2026-12-18T20:10Z — GitHub connectivity incident (release blocked, not code)

| Run | Workflow | Commit | Conclusion | Signature |
|---|---|---|---|---|
| 50377807880 (2026-12-18) | Auto Release | `4eb12f9` | failure | `fatal: unable to access 'https://github.com/…': Connection timed out` / `Failed to connect` after 3 retries |
| 50378641254 (2026-12-18) | CI | `8a36d03` | failure | checkout exit 128 in several jobs; same connectivity signature (`Python tests (Windows)` and `Lean build`) |
| 50378164940 (2026-12-18) | Packaging | `66d33f7` | failure | `wheel` job checkout exit 128 (same signature), all other jobs green |

Classification: `ci_infra` (GitHub-side connectivity), **not** HCSMath code. The
local API is reachable (`HTTP 200`, 74 ms), so the failure is inside the runner
network path. Consequence: `v0.6.113` (VERSION is on `4eb12f9`, `66d33f7`,
`8a36d03`) has no tag yet; it is released only after a **green CI on the exact
commit** (G4) — no dispatch on a red commit.

Remediation: rerun the failed jobs once GitHub connectivity is stable; if a
release run fails again, keep retrying on new commits (the retry is infra, not a
gate exception).

### 2026-12-18T21:40Z — release train after the quality gate (runs 50385x–50389x)

| Run | Workflow | Commit | Conclusion | Note |
|---|---|---|---|---|
| 50385845990 (2026-12-18) | CI | `8648324` (v0.6.114) | success | first run including the new `lint` job |
| 50385846079 (2026-12-18) | Packaging | `8648324` | success | |
| 50386459688 (2026-12-18) | CI | `15d6c9b` | queued→superseded | cancelled as the older *pending* run when a new commit arrived |
| 50386459734 (2026-12-18) | Packaging | `15d6c9b` | in progress at write time | |
| 50388280898 (2026-12-18) | CI | `70c3447` | cancelled | superseded (pending-run replacement) |
| 50389401535 (2026-12-18) | CI | `436cefa` | success | Python Linux/Windows, lint, sorry audit, lean-core and Lean build all green |
| 50390902850 (2026-12-18) | CI | `32c07b5` | **success** | leanchecker pilot: `Erdos406` (first module of the split chain) replayed through the second kernel in CI without hitting memory limits |
| 50390902722 (2026-12-18) | Packaging | `32c07b5` | in progress at write time | |

### 2026-12-18T22:05Z — second-kernel replay extended (Q-V12-21 pilot, green)

Run `50390902850` replayed `HCSMath.Erdos406` through `leanchecker` in addition to
the Wave modules: exit 0. The remaining chain modules (`Erdos406B..F`) stay on
`lake build` + axiom sweep until their replay cost is measured — recorded, not
silently skipped.

Observation: rapid successive pushes replace the *pending* CI run in the
concurrency group. That is expected GitHub behaviour (not `cancel-in-progress`
on a running job) and costs no verdict — the newest commit is always the one
tested. It does mean the repo must batch pushes when a verdict on a specific
commit matters (e.g. before a release).

### 2026-12-19T00:56Z — push bursts queue the CI (F-H216 working as designed)

Observed: after the 00:41–00:49 burst (a132df7 → 0fc7203 → 800209d → 3ccbd60),
`800209d` was replaced while still pending, `0fc7203` ran 00:43:11 → (in
progress), and `3ccbd60` (the v0.6.118 release commit) is **pending** behind it
in the `ci-refs/heads/main` group (`cancel-in-progress: false` for pushes). Each
CI run takes ≈13 min, so a release commit can wait one queue slot. Lesson: after
pushing a release commit, do not push again until its CI starts/finishes —
otherwise the pending run is replaced and the release waits for the next commit.

### 2026-12-19T01:15Z — F-H221: `gh release create --target` 403 when workflow files differ

Observation: auto-release for `3ccbd60` (v0.6.118) failed at "Create release":
`HTTP 403: Resource not accessible by integration` on `POST /releases`, although
the job's `GITHUB_TOKEN` showed `Contents: write`; a rerun and a
`workflow_dispatch` reproduced it (the dispatch correctly refused earlier at the
CI assertion because the dispatched HEAD `5bd0f7c` had no concluded CI yet).

Root cause (upstream, `cli/cli#9514`): GitHub requires **workflow write
permission** to create a tag pointing at a commit whose `.github/workflows/*`
differs from the default branch HEAD. `GITHUB_TOKEN` cannot be granted that
permission. Here `main` had moved from `3ccbd60` to `5bd0f7c` (F-H208
attestation change in `packaging.yml`) before the release job ran, so the
workflow files no longer matched.

Operational rule (added to the release playbook):
- after pushing a release commit, **do not push again until the auto-release job
  has finished** (or: if main has moved, release the *next* commit from HEAD —
  `5bd0f7c` is also VERSION 0.6.118 and is HEAD, so its own release is the clean
  path).
- a PAT with `workflows` write is the alternative and remains human-gated
  (credentials).

## Rules (unchanged from plan §8.3)

- An unexplained exit 143 is a P0.
- Two consecutive identical failures block the release train.
- A timing regression > 30% for a job triggers a capacity review.
- Nothing is released on a cancelled or skipped run.

## 2026-12-22/23 (raw gh run list dump)

| Run | Workflow | Commit | Status | Duration | Failing jobs |
|---|---|---|---|---|---|
| 51378458053 (2026-12-22) | Packaging artifacts only, no publish | `73938b1` | pending/- | 0m01s |  |
| 51378457813 (2026-12-22) | CI | `73938b1` | pending/- | 0m01s |  |
| 51378414364 (2026-12-22) | Packaging artifacts only, no publish | `c984a02` | in_progress/- | 0m16s |  |
| 51378414352 (2026-12-22) | CI | `c984a02` | in_progress/- | 0m09s |  |
| 51372726976 (2026-12-22) | Auto Release | `2243330` | completed/success | 2m09s |  |
| 51369857581 (2026-12-22) | Packaging artifacts only, no publish | `838ae69` | completed/success | 12m41s |  |
| 51369857528 (2026-12-22) | CI | `838ae69` | completed/success | 17m12s |  |
| 51369850819 (2026-12-22) | CI | `3596878` | completed/success | 15m12s |  |
| 51369850686 (2026-12-22) | Packaging artifacts only, no publish | `3596878` | completed/success | 15m58s |  |
| 51369678969 (2026-12-22) | github_actions in / for actions/cache/restore - Update #1817744652 | `2243330` | completed/success | 0m40s |  |
| 51369678923 (2026-12-22) | github_actions in / for actions/cache - Update #1817744657 | `2243330` | completed/success | 0m42s |  |
| 51369370652 (2026-12-22) | CI | `2243330` | completed/success | 15m24s |  |
| 51369370407 (2026-12-22) | Packaging artifacts only, no publish | `2243330` | completed/success | 15m12s |  |
| 51359735897 (2026-12-22) | Packaging artifacts only, no publish | `6567f93` | completed/success | 2m12s |  |
| 51359729910 (2026-12-22) | CI | `6567f93` | completed/success | 30m22s |  |
| 51358995704 (2026-12-22) | Packaging artifacts only, no publish | `60e3c49` | completed/success | 2m41s |  |
| 51358989921 (2026-12-22) | CI | `60e3c49` | completed/success | 17m22s |  |
| 51345997026 (2026-12-22) | Packaging artifacts only, no publish | `38456f1` | completed/success | 6m42s |  |
| 51345992344 (2026-12-22) | CI | `38456f1` | completed/success | 23m46s |  |
| 51345522418 (2026-12-22) | Packaging artifacts only, no publish | `8a2ee26` | completed/cancelled | 2m26s |  |

| Run | Workflow | Commit | Status | Duration | Failing jobs |
|---|---|---|---|---|---|
| 51381550805 (2026-12-22) | Auto Release | `50be306` | completed/success | 2m07s |  |
| 51380896164 (2026-12-22) | Packaging artifacts only, no publish | `50be306` | completed/success | 3m49s |  |
| 51380896029 (2026-12-22) | CI | `50be306` | completed/success | 2m59s |  |
| 51380014751 (2026-12-22) | Auto Release | `73938b1` | completed/success | 0m15s |  |
| 51379253224 (2026-12-22) | Auto Release | `73938b1` | completed/success | 0m16s |  |
| 51378458053 (2026-12-22) | Packaging artifacts only, no publish | `73938b1` | completed/cancelled | 11m10s |  |
| 51378457813 (2026-12-22) | CI | `73938b1` | completed/success | 7m05s |  |
| 51378414364 (2026-12-22) | Packaging artifacts only, no publish | `c984a02` | completed/success | 12m53s |  |
| 51378414352 (2026-12-22) | CI | `c984a02` | completed/success | 3m45s |  |
| 51372726976 (2026-12-22) | Auto Release | `2243330` | completed/success | 2m09s |  |
| 51369857581 (2026-12-22) | Packaging artifacts only, no publish | `838ae69` | completed/success | 12m41s |  |
| 51369857528 (2026-12-22) | CI | `838ae69` | completed/success | 17m12s |  |
| 51369850819 (2026-12-22) | CI | `3596878` | completed/success | 15m12s |  |
| 51369850686 (2026-12-22) | Packaging artifacts only, no publish | `3596878` | completed/success | 15m58s |  |
| 51369678969 (2026-12-22) | github_actions in / for actions/cache/restore - Update #1817744652 | `2243330` | completed/success | 0m40s |  |
| 51369678923 (2026-12-22) | github_actions in / for actions/cache - Update #1817744657 | `2243330` | completed/success | 0m42s |  |
| 51369370652 (2026-12-22) | CI | `2243330` | completed/success | 15m24s |  |
| 51369370407 (2026-12-22) | Packaging artifacts only, no publish | `2243330` | completed/success | 15m12s |  |
| 51359735897 (2026-12-22) | Packaging artifacts only, no publish | `6567f93` | completed/success | 2m12s |  |
| 51359729910 (2026-12-22) | CI | `6567f93` | completed/success | 30m22s |  |
| 51358995704 (2026-12-22) | Packaging artifacts only, no publish | `60e3c49` | completed/success | 2m41s |  |
| 51358989921 (2026-12-22) | CI | `60e3c49` | completed/success | 17m22s |  |
| 51345997026 (2026-12-22) | Packaging artifacts only, no publish | `38456f1` | completed/success | 6m42s |  |
| 51345992344 (2026-12-22) | CI | `38456f1` | completed/success | 23m46s |  |
| 51345522418 (2026-12-22) | Packaging artifacts only, no publish | `8a2ee26` | completed/cancelled | 2m26s |  |
| 51345516729 (2026-12-22) | CI | `8a2ee26` | completed/cancelled | 2m25s |  |
| 51345151318 (2026-12-22) | Packaging artifacts only, no publish | `5ccf900` | completed/cancelled | 1m49s |  |
| 51345144223 (2026-12-22) | CI | `5ccf900` | completed/cancelled | 1m50s |  |
| 51344756397 (2026-12-22) | Packaging artifacts only, no publish | `ffb2e64` | completed/cancelled | 1m59s |  |
| 51344750651 (2026-12-22) | CI | `ffb2e64` | completed/cancelled | 1m59s |  |

| Run | Workflow | Commit | Status | Duration | Failing jobs |
|---|---|---|---|---|---|
| 51386856325 (2026-12-22) | Auto Release | `6e64b78` | completed/success | 0m13s |  |
| 51386057783 (2026-12-22) | Packaging artifacts only, no publish | `6e64b78` | completed/success | 2m11s |  |
| 51386057743 (2026-12-22) | CI | `6e64b78` | completed/success | 3m45s |  |
| 51385740237 (2026-12-22) | Auto Release | `86f058b` | completed/success | 0m14s |  |
| 51384933795 (2026-12-22) | CI | `86f058b` | completed/success | 3m46s |  |
| 51384933664 (2026-12-22) | Packaging artifacts only, no publish | `86f058b` | completed/success | 2m34s |  |
| 51383989881 (2026-12-22) | Auto Release | `c4e75e2` | completed/skipped | 0m01s |  |
| 51383191784 (2026-12-22) | Auto Release | `c4e75e2` | completed/success | 0m13s |  |
| 51382494385 (2026-12-22) | Auto Release | `c4e75e2` | completed/skipped | 0m01s |  |
| 51382476956 (2026-12-22) | Packaging artifacts only, no publish | `c4e75e2` | completed/success | 4m35s |  |
| 51382476353 (2026-12-22) | CI | `c4e75e2` | completed/failure | 6m58s | WCAG 2.2 AA audit (Playwright + axe-core, Q-V17-27 / OQ-10)=failure |
| 51382445453 (2026-12-22) | CI | `799bddf` | completed/cancelled | 0m10s |  |
| 51382445288 (2026-12-22) | Packaging artifacts only, no publish | `799bddf` | completed/cancelled | 0m10s |  |
| 51382364110 (2026-12-22) | CI | `c2960ad` | completed/success | 3m45s |  |
| 51382364080 (2026-12-22) | Packaging artifacts only, no publish | `c2960ad` | completed/success | 2m32s |  |
| 51381550805 (2026-12-22) | Auto Release | `50be306` | completed/success | 2m07s |  |
| 51380896164 (2026-12-22) | Packaging artifacts only, no publish | `50be306` | completed/success | 3m49s |  |
| 51380896029 (2026-12-22) | CI | `50be306` | completed/success | 2m59s |  |
| 51380014751 (2026-12-22) | Auto Release | `73938b1` | completed/success | 0m15s |  |
| 51379253224 (2026-12-22) | Auto Release | `73938b1` | completed/success | 0m16s |  |
