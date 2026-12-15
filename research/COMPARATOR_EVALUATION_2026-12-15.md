# Comparator evaluation — `lake comparator --paranoid` / `lake check --paranoid` in CI

Date: 2026-12-15
Backlog: signed mega-backlog issue #1 comment 7741101922, item 7
Base: main `70b9779` (Lean `leanprover/lean4:v4.36.0`, Mathlib `v4.36.0`, corpus 190)
Status: research only. Nothing below was implemented or run by the Helper.
No claim is made that comparator accepts this corpus.

## Verdict

Feasible as a **separate, initially non-blocking CI job**, but not as a
drop-in step in the existing `lean-build` job. Three blockers must be
fixed first, in this order:

1. **No `lean/lake-manifest.json` is checked in.** Both `lake comparator`
   and `lake check` require the project to have a manifest (the only
   exception is judging prebuilt exports). Today the manifest is
   generated implicitly in CI, so dependency revisions are not pinned
   in the repo — Mathlib is pinned only by the `v4.36.0` tag in
   `lean/lakefile.toml`, and transitive deps are unpinned.
2. **The existing CI cache restores `lean/.lake`.** Comparator's trust
   assumptions require a clean build state with no pre-existing `.lake`
   directory. A comparator job must start from a fresh checkout with
   no Lake cache restore, or the guarantee it sells is void.
3. **Bubblewrap on GitHub-hosted Ubuntu runners is not automatic.**
   The sandbox is Linux-only and needs working unprivileged user
   namespaces; Ubuntu 24.04+ AppArmor hardening commonly makes
   `bwrap` fail with `setting up uid map: Permission denied` until the
   runner is adjusted. This must be probed explicitly and must fail
   loudly (exit 2 = "could not run"), never silently fall back to
   `--inadvisably-no-sandbox` in CI.

## Which command do we actually want?

These are different tools; the backlog item names comparator, but for
*our own corpus* the better first step is `lake check`:

| | `lake check --paranoid` | `lake comparator --paranoid` |
|---|---|---|
| Question answered | Does our whole project replay through Lean's kernel + all bundled external checkers, using only standard axioms? | Does an untrusted *solution* prove exactly the statements in a trusted *challenge*, with only permitted axioms, accepted by all kernels? |
| Config needed | None | `comparator.json`: `challenge_module`, `solution_module`, `theorem_names`, `permitted_axioms` (+ optional `definition_names`, `external_kernels`) |
| Extra files needed | None | A `Challenge` module restating every theorem with `sorry`, a `Solution` module |
| Fit for HCSMath today | Direct: corpus self-audit, replaces/augments the current per-module `leanchecker` step | Indirect: only pays off for external/untrusted submissions (Beal-style claims, agent-submitted proofs against a locked statement) |

Recommendation: pilot `lake check --paranoid` on the corpus first
(phase 1 below). Build the comparator Challenge/Solution split only
when we actually judge foreign proofs — and note the maintenance cost:
`theorem_names` would list ~190 names and the Challenge module would
duplicate every statement, so every corpus wave would have to update
three places (proof, challenge, config) or the gate silently checks a
stale subset. A generated config (from the same recount source that
produces README/STATUS counts) is the only sane way to keep that in
sync. Also: a Challenge module contains `sorry` by design, which
collides with the current CI `sorry/admit` grep over all of `lean/` —
the audit job would need a scoped exception for exactly the challenge
file, which is precisely the kind of hole the auditor pass keeps
finding. Keep challenge files outside `lean/HCSMath/` (e.g.
`lean/Challenge.lean`) and scope the exception to that one path.

## What `--paranoid` adds

Per the Lake reference, `--paranoid` requires acceptance by every
external checker distributed with Lean, in addition to Lean's kernel:
`leanchecker-paranoid`, `lean4lean`, `nanoda`, `con-leche`, `con-ron`.
These ship with the toolchain, so **checker pins = the toolchain pin**:
`leanprover/lean4:v4.36.0` in `lean/lean-toolchain` already determines
checker versions. No separate checker downloads should be introduced;
if `external_kernels` is ever configured with custom commands, those
binaries become new supply-chain surface and must be pinned by hash.
The standalone `leanprover/comparator` repo is deprecated since Lean
v4.35.0 (merged into core as `lake comparator` / `lake check`); do not
add it as a dependency.

Exit codes are machine-distinguishable and CI should preserve that:
`0` accepted, `1` rejected (statement mismatch / non-permitted axiom /
checker rejection / build failure), `2` judgment could not run
(environment). A `2` must be reported as infra failure, never as a
proof failure, and never retried into a pass. `--json` emits one
structured report (dependency resolution, builds, exports, statement
comparison, axiom checks, per-kernel replay, config used, overall
judgment) — upload it as a CI artifact as the receipt.

## Exact steps (pilot, in order)

Phase 0 — prerequisites (Lead/Builder, small):

1. Generate and check in `lean/lake-manifest.json`
   (`cd lean && lake update` once on the pinned toolchain), review the
   diff: every transitive rev becomes explicit. Add a CI check that
   the manifest is unchanged after `lake build` (drift = failure).
2. Decide the axiom allowlist explicitly: `propext`, `Classical.choice`,
   `Quot.sound` (the standard three; matches all current axiom audits).
   Anything else appearing later is a finding, not a config edit to
   silence it.

Phase 1 — `lake check --paranoid` pilot job (non-blocking first):

3. New job, `ubuntu-latest` (pin the exact image label once green;
   `ubuntu-latest` is a moving target and the AppArmor behaviour
   differs between 24.04 and 26.04 images), `permissions: contents: read`,
   fresh checkout, **no `lean/.lake` cache restore** (elan toolchain
   cache is fine; it is outside the workspace). Set a job timeout
   (start: 60 min) so a hung checker cannot burn the loop.
4. Install bubblewrap and probe it before anything else:
   `sudo apt-get install -y bubblewrap`, then a probe such as
   `bwrap --ro-bind / / --dev /dev --proc /proc true`. If the probe
   fails with the uid-map/AppArmor error, apply the documented runner
   adjustment (`sudo sysctl -w kernel.apparmor_restrict_unprivileged_userns=0`,
   and on images shipping it, unload the `bwrap-userns-restrict`
   profile) — acceptable only because GitHub-hosted runners are
   ephemeral VMs; never copy that to a persistent machine. Record
   `bwrap --version`, runner image, and probe result in the job log.
   If the probe still fails: job ends as infra failure (exit-2 class),
   not as a skipped/passed check.
5. Install elan with the pinned toolchain exactly as the existing
   job does; print `lean --version` / `lake --version`.
6. Run, from `lean/`: `lake check --paranoid --json > comparator-report.json`
   and upload the report as an artifact even on failure
   (`if: always()`). Do **not** run `lake exe cache get` first and do
   not pre-build: clean state is a trust assumption, and dependency
   resolution is the only sandbox phase with network access — the
   build/export/checkers run offline, home directories are hidden, and
   writes are confined to `.lake`. Consequence: Mathlib oleans cannot
   come from the usual cache download inside the sandbox; expect Lake
   to fetch sources during dependency resolution and build what it
   needs. This is the main resource unknown (below).
7. Keep the existing `lean-build` job (with cache + `lake exe cache get`)
   as the fast gate. The paranoid job is the slow, high-assurance gate:
   run it on push to main + nightly/manual dispatch first, not on every
   loop push, until its duration is measured.

Phase 2 — comparator proper (only for judging untrusted proofs):

8. Add `lean/Challenge.lean` (statements verbatim + `sorry`),
   `lean/Solution.lean` (imports the corpus), generated
   `lean/comparator.json` (`theorem_names` generated, not hand-edited;
   `permitted_axioms` = the standard three). Scope the sorry-audit
   exception to the challenge file only.
9. Negative controls before trusting it: (a) weaken one challenge
   statement → must reject; (b) add a `sorry` to one solution proof →
   must reject via `sorryAx`; (c) rename a theorem in the solution →
   must reject. A gate that has never been seen to fail is decoration.
10. Only then consider making either job required for merge/release.

## Expected resource use (honest: unmeasured)

Nobody has run this on our corpus; the following are the cost drivers,
not measurements:

- **Build inside sandbox:** without Mathlib olean cache, the
  Mathlib-importing modules (AmGm, Imo2010P4, Imo2010P4Complex,
  MathlibExamples, root `HCSMath.lean`) may force a large source build.
  This could dominate everything else and is the first thing the pilot
  measures. Mitigation if it explodes: scope phase 1 to a core-only
  target set first (Basic + Waves, mirroring the current leanchecker
  step), then expand.
- **Export size:** `leanexport` NDJSON for Mathlib-importing modules is
  large; five external checkers each replay it. Disk and RAM on the
  runner, not CPU alone, are the likely limits.
- **Known local precedent:** replaying root/Mathlib-importing modules
  through `leanchecker` already segfaulted a runner (exit 139, run
  49582428584, noted in `ci.yml`); the current step is scoped to core
  modules for exactly that reason. Expect the same class of failure
  from paranoid checkers on the full corpus until proven otherwise —
  another reason for core-first scoping and a hard job timeout.
- **Time:** budget the pilot as "tens of minutes, possibly the full
  60-minute timeout on first run"; record wall time per phase from the
  `--json` report and only then decide cadence (per-push vs nightly).

## Risks and trust assumptions that remain

- Challenge imports and `lakefile`/`lake-manifest.json` are trusted
  inputs: comparator proves the solution matches the challenge, not
  that the challenge says what we mean. Statement fidelity stays a
  human/auditor job (cf. Beal audit, item 4).
- Clean-state and sandbox assumptions are load-bearing: cached `.lake`,
  pre-built oleans, `--inadvisably-no-sandbox`, or running as a
  privileged user each void the guarantee while still printing green.
  CI must make these states impossible, not just unlikely.
- Relaxing AppArmor on the runner weakens isolation for the whole job;
  acceptable on an ephemeral GitHub VM, and the reason this job should
  hold no secrets and `contents: read` only.
- All-kernels-agree is not "true": it guards against kernel bugs and
  some logical issues, under the assumption that not every checker
  shares the same soundness bug. Label results accordingly
  (`paranoid-check-accepted`, not a new tier of "verified").
- Toolchain upgrades change checker behaviour; the v4.36.0 pin must
  move together with Mathlib rev + manifest, with the pilot re-run
  before the gate is trusted again.

## Sources (checked 2026-12-15)

- Lake reference, Challenges and External Checkers:
  https://lean-lang.org/doc/reference/stable/Build-Tools-and-Distribution/Lake/#lake-comparator
- Standalone comparator deprecation / migration note:
  https://github.com/leanprover/comparator
- Bubblewrap on GitHub Actions Ubuntu images (AppArmor userns):
  https://www.lesstep.com/github-actions/errors/bwrap-ubuntu-26-04/
  and https://docs.sweny.ai/advanced/agent-sandbox/
- Repo state at base `70b9779`: `lean/lean-toolchain`,
  `lean/lakefile.toml`, `.github/workflows/ci.yml` (cache restore of
  `lean/.lake`, leanchecker scope note exit 139), absence of
  `lean/lake-manifest.json` and of any comparator config/challenge file.
