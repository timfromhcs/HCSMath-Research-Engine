# Q-V17-9 / V16-A07 — Lead working disposition

**Status: IN PROGRESS — workflow fixes implemented and exact-SHA CI green at `5afcb322b5de0363987f64d279cb9962b6e38a31`; SHWTY PGP signature and human review pending.**

This is a coordinator-authored disposition of the independent unsigned draft
`research/Q-V17-09_audit.md`. It is not a SHWTY attestation and does not complete
Q-V17-9. The audited revision was `97548f41bbc5d49e16b25bd40b5cd0ae48f5f320`.
The functional edits were committed and pushed as
`5afcb322b5de0363987f64d279cb9962b6e38a31`; this receipt is updated with the
resulting CI evidence in a documentation-only follow-up.

## Sources checked (2026-12-24 UTC)

- GitHub Docs, Dependency caching:
  https://docs.github.com/en/actions/reference/workflows-and-actions/dependency-caching
- GitHub Docs, contexts (the `env` context contains workflow/job/step variables):
  https://docs.github.com/en/actions/reference/workflows-and-actions/contexts
- GitHub Docs, workflow syntax:
  https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax
- Official `actions/cache` README, read through the read-only GitHub API at the
  pinned revision `0057852bfaa89a56745cba8c7296529d2fc39830`:
  https://github.com/actions/cache/blob/main/README.md
  The pinned README documents `cache-hit`, `cache-primary-key`, and the separate
  restore/save pattern (including `actions/cache/save@v4`). A direct autonomous
  fetch of the GitHub page was blocked by `robots.txt`; the official API read
  succeeded.

No live GitHub cache state was inspected. The disposition therefore relies on
the checked workflow source, official documentation, local regression tests,
and YAML validation — not on an asserted platform cache experiment.

## Disposition

### F1 — FIXED: split cache restore and save

`.github/workflows/packaging.yml` now uses `actions/cache/restore` with id
`lake-repl-cache` for the existing Lake build directories. A separate
`actions/cache/save` step is after the REPL smoke probe and requires all of:

- `success()`;
- `github.event_name == 'push'`;
- `github.ref == 'refs/heads/main'`;
- `steps.lake-repl-cache.outputs.cache-hit != 'true'`.

The save key is `${{ steps.lake-repl-cache.outputs.cache-primary-key }}`.
Restore remains available for PRs, while cache writes are explicitly limited to
successful main pushes. The pinned action SHA remains
`0057852bfaa89a56745cba8c7296529d2fc39830`, matching the existing `ci.yml`
pin.

### F2 — FIXED: single-source the REPL pin

The job-local `env.REPL_PIN` is the only literal occurrence of
`1b9fdf8ab81e52ba8651207c07e405129de2ffbe` in `packaging.yml`. The REPL checkout
uses `ref: ${{ env.REPL_PIN }}`, and the restore key uses the same expression.
The save step reuses the restore step's primary-key output rather than
maintaining another pin.

### F3 — ACCEPTED: retain hard-coded fail-closed assertions

The assertions in `ci.yml` for Lean `4.36.0` and Mathlib revision
`fc4f59e577feb1a4956671bc04ac18aaaf8cd842` are intentionally unchanged. They
make a toolchain or dependency bump fail closed until the workflow and cache
pins are reviewed. Deriving the expected values from the same files being
checked would weaken that independent guard. This is a deliberate security and
reproducibility choice, not an unresolved defect.

## Verification

All commands below were run locally on 2026-12-24 UTC after the edits:

- `.venv/Scripts/python.exe -m pytest tests/test_packaging.py -q` →
  **19 passed, 2 subtests passed**.
- `.venv/Scripts/python.exe -m pytest -q` →
  **733 passed, 4 skipped, 197 subtests passed**.
- `.venv/Scripts/python.exe -m ruff check src tests scripts packaging` →
  **All checks passed!**
- `.venv/Scripts/python.exe scripts/self_audit.py` → **ok: true**, zero
  failures/warnings; counts: **523 theorems, 737 test methods, version 2.1.0**.
- `.venv/Scripts/python.exe scripts/check_readme_freshness.py` →
  **readme-freshness: OK**.
- `.venv/Scripts/python.exe scripts/check_freshness.py` → **freshness: OK**.
- `.venv/Scripts/python.exe scripts/check_change.py` →
  **fidelity bridges: 5 records, 0 failures**.
- `node web/check_dom.mjs` → **WEB DOM CHECK OK**.
- `node web/smoke.mjs` → **WEB SMOKE OK**.
- PyYAML parsed all **5** workflow files successfully.

The new regression test `test_repl_cache_is_split_and_pin_is_single_sourced`
checks the single pin source, checkout/cache expressions, split restore/save
actions, primary-key reuse, and all save guards. README badges/prose and the
generated graphics/data/Observatory files were refreshed with the repository
counting/regeneration path; the current test-method count is **737**.

## Exact-SHA CI evidence (2026-12-24 UTC)

For commit `5afcb322b5de0363987f64d279cb9962b6e38a31`:

- CI run **51626458538**: `success`; all 8 jobs succeeded, including the pinned
  Lean build, both Python matrix legs, and the sorry/admit audit.
- Packaging run **51626458561**: `success`; all 4 jobs succeeded, including
  `Build pinned Lean REPL and smoke probe`.
- Auto Release run **51627184517**: `success`; `Attach Windows EXE/installer to
  the release` and `Publish release (asset set asserted)` were `skipped`.
  No new release was created; the existing v2.1.0 release remains unchanged.
- The REPL job log shows `Cache hit for: lean-repl-v2-...` and a successful
  restore. The `Save Lake build dirs after successful smoke` step was therefore
  `skipped` by the `cache-hit != 'true'` guard. This verifies the hit-path guard,
  but **does not live-test a cache-miss save**.

## Independent review

- Read-only `explore` child `qv17-09-disposition-review` returned **PASS** on
  the functional changes and **PASS unchanged** after the comment-only budget
  correction. It confirmed the split restore/save guards, single REPL pin,
  action-SHA parity, and absence of a completion overclaim.
- The reviewer could not execute git/tests or fetch external documentation
  under its policy; the command results above are coordinator-run local
  evidence, not reviewer-executed evidence.
- The reviewer noted that source-sensitive exact cache keys can cause
  per-commit cache growth/LRU churn on main. That existing exact-key design was
  deliberately retained; no `restore-keys` fallback was added because it could
  weaken the audited invalidation behavior.

## Boundaries

- No local Lean build was run for this workflow-only slice; the existing Lean
  corpus and freeze v35 were not changed. The exact-SHA CI Lean build above did
  succeed independently.
- The functional commit `5afcb322b5de0363987f64d279cb9962b6e38a31` was pushed to
  `main`. No tag, GitHub release, PyPI upload, Vercel deployment, prize
  submission, or external publication was performed.
- Q-V17-9 remains open pending the required SHWTY PGP-signed report, Lead V11
  disposition review, and human review. The CI evidence above applies to
  `5afcb322...`; the documentation-only follow-up requires its own exact-SHA
  checks.
