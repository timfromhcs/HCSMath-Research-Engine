# Q-V17-9 / V16-A07 — CI cache keys, restore prefixes, and cache write permissions

**Status: IN PROGRESS / UNSIGNED DRAFT — independent coordinator-child audit; SHWTY PGP signature, Lead V11 disposition, and human review pending.**

`formally_verified=false`. This is a tooling/static-review report, not a mathematical or Lean-kernel claim.

## Scope and independence

- Requested revision: `97548f41bbc5d49e16b25bd40b5cd0ae48f5f320`.
- Coordinator verification at integration time: `git rev-parse HEAD` returned the requested revision; the working tree was clean and the four workflow files had no diff from `HEAD`.
- The child auditor could not run `git rev-parse` or `git status` because of its approval policy. It therefore read the working tree and did not independently verify the revision or clean-tree state. The coordinator verified those two facts separately.
- Scope files: `.github/workflows/ci.yml`, `.github/workflows/packaging.yml`, `.github/workflows/auto-release.yml`, and `.github/workflows/release.yml`.
- Method: read-only static review. The child did not execute repository code, builds, tests, installs, edits, commits, pushes, releases, deployments, or GitHub posts.
- Public documentation checks were not possible in the child environment because no network/fetch tool was available. Platform behaviors identified below are assumptions, not independently verified live GitHub behavior.
- Historical scope note: issue #1 contains earlier V16-A07/A12 reports and dispositions. This draft is a fresh independent review of the current revision; it does not replace those reports, claim a new SHWTY attestation, or complete Q-V17-9.

## Cache inventory

### `ci.yml` — `lean-build` job

- `Restore pinned Lake packages` (`ci.yml:120-125`): `actions/cache/restore` at SHA `0057852bfaa89a56745cba8c7296529d2fc39830`; path `lean/.lake/packages`; key includes OS, architecture, and hashes of `lean/lean-toolchain`, `lean/lakefile.toml`, and `lean/lake-manifest.json`; no `restore-keys`.
- `Restore project Lake build` (`ci.yml:126-133`): path `lean/.lake/build`; exact key includes the same toolchain/manifest hashes plus hashes of `lean/HCSMath/**/*.lean` and `lean/HCSMath.lean`; its restore prefix contains OS, architecture, and toolchain/manifest hashes only.
- `Save pinned Lake packages` and `Save project Lake build` (`ci.yml:239-250`): both require `github.event_name == 'push'`, `github.ref == 'refs/heads/main'`, and a cache miss. They occur after the mandatory build and audit steps.

### `packaging.yml` — `repl-smoke` job

- `Cache Lake build dirs` (`packaging.yml:100-110`): composite `actions/cache` at the same pinned SHA; paths `lean/.lake` and `third_party/repl/.lake`; no `restore-keys`.
- The key includes OS, architecture, the hard-coded REPL checkout SHA `1b9fdf8ab81e52ba8651207c07e405129de2ffbe`, hashes of both projects' toolchain/lakefile/manifest files, HCSMath sources, and `scripts/repl_smoke.py`.
- The REPL checkout (`packaging.yml:91-96`) occurs before the cache step, so the `hashFiles` inputs exist when the step evaluates.
- No event/ref condition or separate success-gated save step is present on this composite cache step.

`auto-release.yml` and `release.yml` contain no `actions/cache` usage.

## Invalidation traces

### Toolchain change

- `ci.yml:125`: the packages exact key changes because the toolchain hash changes; there is no fallback restore key.
- `ci.yml:131,133`: both the build exact key and its restore prefix change because the toolchain hash changes. A previous toolchain's build cache therefore does not match the prefix.
- `packaging.yml:110`: the REPL cache key changes because the HCSMath toolchain hash is included; there is no restore prefix.
- Fail-closed backstops are at `ci.yml:154` (Lean version assertion) and `packaging.yml:124-129` (REPL/repository toolchain equality).

### Manifest or lakefile change

- `ci.yml:125,131,133`: the packages key, build exact key, and build restore prefix all include the manifest hash. A dependency/manifest change causes a miss rather than a cross-manifest restore.
- `packaging.yml:110`: both projects' manifests are hashed, so a REPL or HCSMath manifest change misses the exact key.
- `ci.yml:155` additionally checks the expected Mathlib revision string; this is a pin assertion, not a parsed manifest validation.

### Project source-only change

- The packages cache in `ci.yml:125` remains unchanged and can be reused because package contents are source-independent.
- The build exact key in `ci.yml:131` changes, while the prefix at `ci.yml:133` can restore an earlier build with the same toolchain/manifest hashes. Correctness depends on the subsequent mandatory per-module build, default build, axiom audit, full axiom sweep, and leanchecker replay (`ci.yml:172-235`), together with Lake trace validation. Those steps are unconditional in the inspected workflow.
- `packaging.yml:110` has no restore prefix, so a source-only change causes a cold exact-key miss. This is safe but more expensive; subsequent cache fetches and builds remain mandatory.

### REPL pin change

- The REPL checkout ref is at `packaging.yml:94`, while the same SHA is duplicated in the cache-key string at `packaging.yml:110`.
- Hashing the REPL toolchain/lakefile/manifest files is a partial backstop, but a pin change that leaves those files unchanged and updates only one of the two SHA locations would not be reliably bound by the key.
- Mandatory `lake build` and the REPL smoke probe (`packaging.yml:130-171`) limit silent correctness impact, but the duplicated pin is a hygiene note.

## Cache write permissions and trust boundaries

| Workflow | Observed restriction | Assessment |
|---|---|---|
| `ci.yml` | Saves require push to `refs/heads/main` and `cache-hit != 'true'` (`ci.yml:240,246`); saves follow the mandatory build/audit steps; top-level `contents: read`; same-ref concurrency queues main pushes (`ci.yml:22-24`). | Matches the intended main-only, successful-job write model, assuming ordinary GitHub Actions implicit `success()` semantics. |
| `packaging.yml` | Composite `actions/cache` at `packaging.yml:100-110` has no event/ref `if` and no separate success-gated save step. | Note F1: write containment relies on platform cache scoping and post-job behavior, which the child could not verify live. |
| `auto-release.yml`, `release.yml` | No cache steps. | No cache write path in scope. |

A restored cache is not treated as a substitute for verification in either inspected workflow: toolchain installation, pin checks, cache fetching, builds, audits, and smoke checks remain mandatory. The `ci.yml` prefix restore is therefore a defense-in-depth risk only if those mandatory steps are later made conditional.

## Findings

1. **F1 — note: packaging cache write restrictions.** `packaging.yml:100-110` uses composite `actions/cache` without the event/ref and success restrictions used by `ci.yml:240,246`. The child identified two platform behaviors as assumptions: PR cache scoping and possible post-job saves after failure. No live verification was performed. Impact is primarily cache availability/quota and inconsistent-state risk; mandatory subsequent builds and smoke checks are the correctness backstop.
2. **F2 — note: duplicated REPL pin.** `packaging.yml:94` and `packaging.yml:110` maintain the REPL SHA in two places. Single-source the pin in a future Lead-owned workflow change if desired.
3. **F3 — note: hard-coded pin assertions.** `ci.yml:154-155` hard-codes Lean `4.36.0` and the Mathlib revision grep. This intentionally fails closed during toolchain/dependency bumps but couples cache-key hygiene to workflow edits.
4. **F4 — positive observation:** cache and related actions are SHA-pinned (`ci.yml:122,128,241,247`; `packaging.yml:101`).
5. **F5 — positive observation:** `~/.elan` and toolchain binaries are not cached; toolchains are reinstalled from a SHA-256-verified installer (`ci.yml:134-148`; `packaging.yml:113-124`).

## Limitations

- No workflow was executed and no live GitHub cache state was inspected.
- GitHub `hashFiles` glob behavior, implicit `success()`, PR cache scoping, and post-job save-on-failure were not independently verified by the child.
- The child did not verify the Git revision; the coordinator did so at integration time.
- No source or workflow fix was made in this audit slice. F1–F3 require separate Lead disposition; this report does not authorize a workflow change, push, tag, release, or external publication.

## Verdict

**PASS WITH NOTES** for the inspected static cache design. The `ci.yml` toolchain/manifest/source invalidation traces and main-only save conditions are sound under the stated mandatory post-restore checks. F1–F3 remain open notes. **Q-V17-9 is not complete:** a SHWTY PGP-signed report, Lead V11 disposition, and human review remain pending.

## Coordinator verification (2026-12-24)

- `git rev-parse HEAD` returned `97548f41bbc5d49e16b25bd40b5cd0ae48f5f320`; the pre-edit working tree was clean and the inspected workflow files had no diff from `HEAD`.
- `.venv/Scripts/python.exe -m pytest -q` → **717 passed, 4 skipped, 181 subtests passed**.
- `.venv/Scripts/python.exe -m ruff check src tests scripts packaging` → **All checks passed!**
- `scripts/self_audit.py` → `ok: true`, zero failures/warnings; counts remained 523 theorems, 721 test methods, version 2.0.0.
- `scripts/check_readme_freshness.py` → `readme-freshness: OK`; `scripts/check_freshness.py` → `freshness: OK`; `scripts/check_change.py` → 5 fidelity bridges, 0 failures.
- `node web/check_dom.mjs` → **WEB DOM CHECK OK**; `node web/smoke.mjs` → **WEB SMOKE OK**.
- No Lean build or exact-SHA CI run is claimed by this documentation-only draft.
