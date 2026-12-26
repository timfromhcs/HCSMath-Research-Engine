# Q-V23-12 — PR-scoped Lake-Cache-Experiment: Plan-Only Receipt (2026-12-26)

Status: **plan only**. This receipt documents the experiment design and its
evidence base. It changes no workflow, saves no cache, and runs no CI. Execution
is explicitly deferred to a separately authorized slice (see §7).

Queue entry: `AGENT_PLAN_V23.md` §8, Q-V23-12 — "Measure PR-scoped Lake cache
experiment | Branch CI timings + cache ids | ready as experiment".

## 1. Hypothesis

The cold-cache chain documented in `research/CI_ROOT_CAUSE_2026-12-18.md`
(F3/F10) is self-reinforcing **because saves are restricted to main pushes**:

- F3: every run logs `Cache not found for input keys: lean-Linux-...` → cold start.
- F10: because the Lean job dies before completion (exit 143), the
  `actions/cache` post-step never saves `lean/.lake`; the next run is cold again.

Hypothesis: if PR/branch runs were also allowed to **save** their
`lake-packages` / `lake-build` caches under a PR-scoped key namespace, then
re-runs of the same branch (new commits, `workflow_dispatch`, re-runs after a
fixed exit-143) would start from a warm cache instead of cold. Expected effect:
shorter `lean-build` job duration on branch CI, fewer `lake exe cache get`
full downloads (F4), and a measurable reduction in the exit-143 exposure window.

This is a measurement experiment, not a fix claim. The main-only save policy
was deliberate (ci.yml comment: "Only successful main pushes save shared
caches"); the experiment tests whether PR-scoped namespacing breaks that policy
safely or not.

## 2. Existing state (evidence: `.github/workflows/ci.yml`)

Restore side (lines 162–175):

- Line 162: `Restore pinned Lake packages` — `actions/cache/restore` (v4 SHA-pinned),
  path `lean/.lake/packages`, key
  `lake-packages-v2-${{ runner.os }}-${{ runner.arch }}-${{ hashFiles('lean/lean-toolchain', 'lean/lakefile.toml', 'lean/lake-manifest.json') }}`.
- Line 168: `Restore project Lake build` — `actions/cache/restore`, path
  `lean/.lake/build`, key
  `lake-build-v2-${{ runner.os }}-${{ runner.arch }}-${{ hashFiles('lean/lean-toolchain', 'lean/lakefile.toml', 'lean/lake-manifest.json') }}-${{ hashFiles('lean/HCSMath/**/*.lean', 'lean/HCSMath.lean') }}`.
- Line 174: `restore-keys` fallback prefix
  `lake-build-v2-${{ runner.os }}-${{ runner.arch }}-${{ hashFiles('lean/lean-toolchain', 'lean/lakefile.toml', 'lean/lake-manifest.json') }}-`.

Save side (lines 277 and 283) — **main-push only**:

- Line 277: `Save pinned Lake packages`
  `if: github.event_name == 'push' && github.ref == 'refs/heads/main' && steps.lake-packages.outputs.cache-hit != 'true'`
- Line 283: `Save project Lake build`
  same `if` condition, key from `steps.lake-build.outputs.cache-primary-key`.

Concurrency (lines 16–24): group `ci-${{ github.ref }}`;
`cancel-in-progress: ${{ github.event_name == 'pull_request' }}` — PR runs
cancel superseded runs on the same ref; pushes to main **queue** (deliberate,
per the F-H216 comment: a cancelled Lean build never saves `lean/.lake`,
recreating the cold-cache chain).

Toolchain pin verification: `scripts/check_toolchain_pins.py` (Q-V23-8) derives
expected Lean version and Mathlib rev/inputRev solely from
`lean/lean-toolchain` and `lean/lake-manifest.json`; CI runs it as
`Verify toolchain identity and manifest pin` after elan install. The cache keys
above already hash these pin files, so any toolchain/manifest change
automatically produces a fresh cache key — the pin files are the canonical
key input, not hardcoded versions.

## 3. Proposed PR-scoped cache-key schema (plan only, not applied)

Design goal: PR/branch saves must never collide with or evict the shared
main-line caches, and must be trivially rollbackable.

- **Namespace separator**: insert a `pr-` segment after the `v2` version segment.
  - Packages: `lake-packages-v2-pr-${{ github.run_id }}-${{ runner.os }}-${{ runner.arch }}-${{ hashFiles('lean/lean-toolchain', 'lean/lakefile.toml', 'lean/lake-manifest.json') }}`
  - Build: `lake-build-v2-pr-${{ github.run_id }}-${{ runner.os }}-${{ runner.arch }}-${{ hashFiles('lean/lean-toolchain', 'lean/lakefile.toml', 'lean/lake-manifest.json') }}-${{ hashFiles('lean/HCSMath/**/*.lean', 'lean/HCSMath.lean') }}`
  - Rationale for `github.run_id`: makes each PR run's cache unique and
    self-identifying in evidence (cache IDs in logs map 1:1 to run IDs), at the
    cost of no cross-run reuse within a branch. A branch-scoped variant
    (`github.head_ref` slug) is the alternative if cross-commit reuse within a
    branch is desired; that variant risks stale-trace restores, which Lake
    validates anyway.
- **Save condition (proposed)**: extend the `if` on lines 277/283 to also allow
  `github.event_name == 'pull_request'` (and branch pushes on non-main refs),
  keeping `cache-hit != 'true'` so we never overwrite a hit cache.
- **Restore side unchanged**: existing restore keys/restore-keys continue to
  serve main; PR runs would additionally try their own `pr-` key first via a
  second restore step or an extended key list. Exact wiring is part of the
  deferred execution slice, not this receipt.
- **Explicit non-goals**: no change to `concurrency` (lines 22–24), no change to
  main-push save behavior, no change to `packaging.yml`, no `ci.yml` trigger
  changes.

## 4. Expected evidence format

When the experiment is executed, the receipt must contain, per run:

1. **Run identity**: `gh run view <run_id> --json jobs,headBranch,event` — run
   id, branch, event type (`pull_request` / `push`).
2. **Cache ids**: from the `actions/cache` log lines — either
   `Cache not found for input keys: <key>` (cold) or
   `Cache restored from key: <key>` / `Creating cache...` (save) — extracted
   with the exact key string, to prove which namespace served the run.
3. **Branch CI timings**: per-job `started_at`/`completed_at` from
   `gh run view --json jobs`, focusing on the `lean-build` job duration
   (baseline reference: F2 = 12m21s cold, exit 143, run 50235883539).
4. **Comparison table**: cold main-push run vs warm PR-scoped run, same
   toolchain pins (per `scripts/check_toolchain_pins.py` output), same commit
   where possible.

## 5. Risks

- **GitHub cache eviction under 10 GB**: the repo-wide cache size limit is
  10 GB with eviction of least-recently-used caches. `lean/.lake/build` plus
  `lean/.lake/packages` for this corpus can approach that class; PR-scoped
  caches multiply the number of stored entries (one per run_id), accelerating
  LRU eviction of the shared main caches. Mitigation in design: unique
  `run_id` keys are short-lived; execution slice must measure total cache size
  via the actions/cache usage API before enabling saves.
- **Main-only save policy**: the current policy (ci.yml lines 277/283 `if`
  conditions and the F-H216 comment) intentionally restricts saves to successful
  main pushes so that only known-good commits populate shared caches. PR-scoped
  saves write caches produced by unmerged code; if namespacing is wrong, PR
  caches could be restored into main runs (poisoned-cache risk). The `pr-`
  segment and unchanged main restore keys are the mitigation; this must be
  verified in the execution slice, not assumed.
- **Concurrency queueing (lines 16–24)**: PR runs use
  `cancel-in-progress: true`. A cancelled run never reaches the cache save
  post-step (the F10 mechanism), so PR-scoped saves only occur on runs that
  actually complete. Under rapid pushes, most PR runs are cancelled and save
  nothing — the experiment needs completed runs to produce evidence. Pushes to
  main queue instead of cancelling; branch pushes other than main follow the
  PR-like cancel behavior per ref group.
- **Exit-143 recurrence**: if the lean-build job still dies (F6/F8 pattern),
  PR-scoped saves also fail for those runs; the experiment measures cache-hit
  rates, not a guaranteed fix.

## 6. Rollback

Trash-level rollback, no data migration:

1. Revert the ci.yml diff that introduced PR-scoped save conditions/keys
   (single-file revert; main-push save lines 277/283 return to their current
   `if` conditions verbatim).
2. PR-scoped caches (`*-v2-pr-*` keys) become unreferenced; GitHub LRU-evicts
   them within the 10 GB policy in due course. No manual cache deletion is
   required, and none is performed by this plan.
3. Main-line caches (`lake-packages-v2-*`, `lake-build-v2-*`) are untouched by
   the rollback because their keys and save conditions never changed.
4. No workflow trigger, concurrency, or pin-file changes are part of the
   experiment, so rollback touches exactly one file: `.github/workflows/ci.yml`.

## 7. Deferral of execution

This receipt is **plan only**. Execution of the PR-scoped Lake-cache experiment
(ci.yml diff + branch CI runs + evidence collection per §4) is explicitly
**deferred to a separately authorized slice**. Nothing in this receipt
authorizes: workflow edits, pushes, cache saves, or CI runs. The execution
slice requires its own authorization and must re-run the gates
(`scripts/self_audit.py`, `scripts/check_change.py`,
`scripts/validate_workflows.py`) plus `scripts/check_toolchain_pins.py` before
any workflow change.

## 8. Gates for this receipt

This commit adds one file under `research/` only. Gates to be run and recorded
at commit time:

- `python scripts/self_audit.py`
- `python scripts/check_change.py`
- `python scripts/validate_workflows.py`
