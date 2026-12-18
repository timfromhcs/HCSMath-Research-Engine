# CI root-cause record — Lean job exit 143 (2026-12-18, UTC)

Status of this document: **diagnostic record** (G15 attempt ledger input). It
contains no proof claim and changes no verification status. All times are UTC,
copied from GitHub Actions logs fetched with `gh run view --log`.

## 1. Observed facts (primary evidence)

| # | Fact | Evidence |
|---|---|---|
| F1 | Main CI run `50235883539` (push `f0a8f92`) = **failure**. Green jobs: `Python tests` 05:55:26–05:55:48, `Python tests (Windows)` 05:55:22–05:56:09, `Lean core (no Mathlib)` 05:55:26–05:55:43, `sorry/admit audit` 05:55:33–05:55:40. | `gh run view 50235883539 --json jobs` |
| F2 | `Lean build (pinned toolchain + Mathlib)` ran 05:55:27 → 06:07:48 (**12m21s**) and ended with exit code **143**. | job record + log |
| F3 | `actions/cache` reported **`Cache not found for input keys: lean-Linux-c79137563637adda5804d35abd81d108d96c40983e812e3b9c5af08598e0b064`** at 05:55:30 → every run started cold. | log line 05:55:30 |
| F4 | `lake exe cache get` (05:55:42) had to download the Mathlib olean set (progress lines advance to `9117` files). | log lines 05:56:21–05:56:55 |
| F5 | The last build line is `✔ [18294/18300] Built HCSMath.Erdos137 (183s)` at **05:59:58**; the next target in the queue is `HCSMath.Erdos406` (133 KB, `maxRecDepth 100000`, `maxHeartbeats 1000000`). | log line 05:59:58 + `lean/HCSMath/Erdos406.lean` head |
| F6 | Nothing is logged for **7m47s**, then `##[error]Process completed with exit code 143` and `##[error]The runner has received a shutdown signal. This can happen when the runner service is stopped, or a manually started runner is canceled.` | log lines 06:07:45 |
| F7 | Configured limits were **not** the cause: job `timeout-minutes: 60`, build step `timeout-minutes: 60`; the job died after 12m21s. No compile error, no `sorry`, no test failure appears anywhere in the log. | `.github/workflows/ci.yml` + log |
| F8 | The same signature (exit 143, "Built HCSMath.Erdos137", no compile error) occurred in runs `50218720132` and `50200292681`. This is a **recurring pattern**, not a one-off flake. | STATUS addenda + prior logs |
| F9 | Packaging run `50235883488` also failed: `Build pinned Lean REPL and smoke probe` ran 05:55:42 → 06:49:43 (**54m01s**). The job checked out `leanprover-community/repl` and ran `lake build` in it **without `lake exe cache get`**, i.e. it rebuilt Mathlib from source. | job record + `.github/workflows/packaging.yml` (pre-fix) |
| F10 | Because the Lean job dies before completion, `actions/cache`'s post-step never saves `lean/.lake`; that is why F3 repeats on every subsequent run (self-reinforcing cold cache). | F2/F3 + cache action semantics |
| F11 | **Measured locally (2026-12-18, pinned 4.36.0, Mathlib-free module):** `lean lean/HCSMath/Erdos406.lean` at the pre-extension state exits 0 in **324 s** wall; the extended `n <= 1176` state runs with a **peak working set of ~13.7 GB** for the single Lean process (measured via `Get-Process` on the same module; CPU time ~1,528 s over ~5 min wall, i.e. multi-threaded elaboration). | local runs `%TEMP%\opencode\erdos406_baseline.log` and `erdos406_1176.log` |

F11 is the missing number: the heavy module alone approaches the 16 GB class
runner's memory. It also explains why a *parallel* build dies and a *sequential*
build has a realistic chance: with one module at a time the 13.7 GB peak is not
stacked on top of Mathlib-loading sibling processes.

## 2. Causal chain (best supported explanation)

1. Cold cache (F3/F10) forces `lake exe cache get` (F4) and then a full
   `lake build` of the HCSMath corpus.
2. Plain `lake build` (pre-fix) parallelises module builds across the runner's
   8 cores. Several targets import `Mathlib` (`AmGm`, `Imo2010P4`,
   `Imo2010P4Complex`, `Imo2010P4Bridge`, `MathlibExamples`), each Lean process
   mapping the Mathlib oleans, while `HCSMath.Erdos406` elaborates a 6,555-line
   case tree with `maxRecDepth 100000`.
3. Peak resident set size therefore stacks: ~5 Mathlib-loading processes plus
   the heavy case-tree elaboration. The documented runner size for
   `ubuntu-latest` is 4 vCPU / 16 GB; the observed runner in this run was
   Ubuntu 26.04 in `westus3`.
4. The runner process is terminated (SIGTERM → exit 143, F6). GitHub reports a
   *failure* with a shutdown message, not a timeout and not a cancellation.
5. Termination prevents the cache save, which returns to step 1.

Honest limits of this diagnosis: **peak RSS was never measured** in these runs
(no `/usr/bin/time`, no `free` sampling), so "memory exhaustion of the runner"
is the best-supported hypothesis, not a proven fact. Distinguishing it from a
runner-side infrastructure shutdown (F6 wording allows that reading) is exactly
what the fix's instrumentation is for.

## 3. Fix applied (commit `2420bd6`, branch `main`)

`ci.yml` (`lean-build`):
- New step `Fetch Mathlib oleans` (`timeout-minutes: 20`) that logs `free -m`
  before and after `lake exe cache get`.
- New step `Build corpus sequentially (memory-bounded)` (`timeout-minutes: 45`)
  that builds **every** module of `HCSMath.lean` one at a time
  (`lake build HCSMath.<M>` for M in Basic, Wave5..Wave15, MathlibExamples,
  AmGm, Imo2010P4, Imo2010P4Complex, Imo2010P4Bridge, Erdos137, Erdos373,
  Erdos1004, Sidon, GreenAdditive, BealBounds, Erdos406), logging `free -m` and
  elapsed seconds per module, then runs the default target as a completeness
  check.
- `Axiom audit`, `Full axiom sweep`, `leanchecker` steps are unchanged — the
  gate is additive, nothing was removed or weakened (G6).
- Because the job can now finish, `lean/.lake` is saved, so subsequent runs hit
  the cache (G17/G20).

`packaging.yml` (`repl-smoke`):
- `lake exe cache get` in `third_party/repl` before `lake build` (F9 root
  cause), `lake exe cache get` for this project, job `timeout-minutes: 50`,
  step timeouts 30/20/40.
- Removed the duplicate repo checkout, SHA-pinned the elan installer, exact
  cache key (no prefix `restore-keys`), `persist-credentials: false`
  (F-H205/F-H207/F-H208/F-H215).

## 4. Attempt ledger (G15)

| Attempt | Date/time (UTC) | Hypothesis | Change | Evidence | Outcome |
|---|---|---|---|---|---|
| 1 | 2026-12-18T03:38–05:53 | transient runner flake | rerun only | run `50218720132` cancelled without conclusion, then rerun failed identically | **failed** — no new information, pattern reproduced |
| 2 | earlier (2026-12-18) | job too long / parallel build unsafe | `64badf9` split fast-core/heavy + pinned elan SHA + exact cache key; `f0a8f92` version-grep fix | run `50235883539`: still exit 143 at the same point, cache still cold | **failed** — split did not address peak parallelism or cache save |
| 3 | 2026-12-18T18:0x | peak RSS of parallel Mathlib-loading modules + `Erdos406` kills the runner; cold cache is self-reinforcing | `2420bd6`: sequential memory-bounded build, per-module memory logging, cache-warm step, repl-smoke olean cache | run `50356407372` (pending conclusion at time of writing) | **pending** |

Circuit-breaker: this is attempt 3 of 3 for the exit-143 slice. If
`50356407372` still terminates with exit 143 and no compile error, the slice
becomes `[BLOCKED] ci_infra` with the exact decision needed (larger runner with
more RAM / GitHub support ticket / documented gate exception with local
verification only), per `AGENT_PLAN_V11.md` §5.

## 5. What this record does *not* claim

- It does not claim the CI is green; it claims the root cause is identified with
  the evidence above and that a memory-bounded, cache-warming fix is running.
- It does not claim `Erdos406` is verified by anything other than the kernel
  build; the corpus status stays as recorded in `VERIFIED_RESULTS.md`.
- It does not claim runner capacity numbers as vendor facts beyond the
  documented `ubuntu-latest` class; the observed image is Ubuntu 26.04
  (`ubuntu26/20261214.36`).