# RESEARCH_LOG.md

## 2026-12-25 — Q-V17-60 v6.0.0 readiness assessment

- Added `research/V6_0_0_READINESS_2026-12-25.md` with current baseline,
  verified local evidence, and open release blockers. The v6.0.0 contract draft
  is validated; v6.0.0 remains **DRAFT / NOT RELEASED** and blocked by the
  listed timed, signature, human-review, and exact-SHA gates.

## 2026-12-25 — Q-V17-55 independent read-only re-audit

- Added `research/Q-V17-55_independent_reaudit_2026-12-25.md`: **25/25 manifest
  hashes** match CRLF-normalized Git blobs at baseline `3a73ba8`; forbidden-token
  scan is clean; CI `51582591246` on `dc5a773` is fully green.
- Later changes to `publication/README.md` and `scripts/manifest.py` are disclosed;
  no current-HEAD hash equivalence is claimed. The packet remains
  **DRAFT / HUMAN REVIEW REQUIRED / NOT SUBMITTED**; human accept/reject is pending.

## 2026-12-25 — Q-V17-60 v6.0.0 contract draft

- Created `research/contracts/v6.0.0.md` as **DRAFT / NOT RELEASED**;
  `scripts/slice_gate.py` exits 0. The contract records the required timed,
  signature, human-review, exact-SHA CI, release-gate, and asset-verification
  gates. No tag, release, or external publication was performed.

## 2026-12-25 — Q-V17-50/Q-V17-57 interim telemetry

- Q-V17-50 latest observed iteration `2026-12-25T15:09:52Z` returned `exit=0`;
  the process remains running. Interim log analysis found one historical nonzero
  exit at `2026-12-25T12:44:55Z` (`NameError: IntLit` in SELECT); current
  reproduction returns `SELECT: ok` and exit 0. See
  `research/Q-V17-50_interim_log_analysis_2026-12-25.md`; the final report must
  include the nonzero event.
- Q-V17-57 latest snapshot `2026-12-25T15:07:49Z` reports `attempts.status: ok`
  and only `hcsmath 3.0.1` in the dependency inventory after metadata cleanup.
- Interim health only; the 14-day/30-day runs and final signed reports remain
  pending. No completion claim.

## 2026-12-25 — OQ-11 manual mutation probe

- Added `scripts/mutation_probe.py` and executed four targeted source mutations
  in a temporary `git archive` export. The existing translator/counterexample
  tests caught all four; probe survival rate **0/4 = 0.0%**. Report:
  `research/MUTATION_PROBE_2026-12-25.md`.
- Added the version-aware JSON record `research/MUTATION_PROBE_2026-12-25.json`
  with version, commit and per-mutant results for per-minor tracking. OQ-11 is
  closed as a bounded probe mechanism; no mutation-score gate was added.

## 2026-12-25 — OQ-16 branch disposition documentation

- Recorded a read-only re-inventory in `research/BRANCH_DISPOSITION_V17.md`:
  173 remote heads and 26 unmerged remote-tracking branches. No branches were
  deleted, retagged, or merged; `spike/lean-4-37-1` and its dirty worktree were
  not accessed or modified. OQ-16 is closed as documentation; future cleanup
  remains a separate Lead decision per slice.

## 2026-12-25 — OQ-6 SQLite WAL cross-process benchmark

- Added and ran `scripts/benchmark_sqlite_wal_process.py` with two writer and
  four reader processes. DELETE: 116.7 rec/s, 43.18 ms average read latency;
  WAL: 479.9 rec/s, 0.11 ms; zero errors. Report:
  `research/SQLITE_WAL_PROCESS_BENCHMARK_2026-12-25.md`.
- Decision recorded in `AGENT_PLAN_V17.md`: retain rollback journal as default
  because the default DB is `:memory:` with `RLock` serialization and no
  production multi-writer requirement is established. No runtime DB change.

## 2026-12-25 — OQ-8 subprocess sandbox

- Closed the remaining OQ-8 follow-up in commit
  `277c4ed1dc9e310ae46372467d690ec5fab35b7e`: `spawn_kwargs()` now carries
  `timeout_s`, and `kernel_check.py` uses sanitized env plus resource limits.
  Standalone Lean keeps the 4 GiB RAM cap; the Mathlib lake-project path keeps
  timeout/env isolation without `RLIMIT_AS` because of olean mmap behavior.
- CI `51799118427`, Packaging `51799118446`, Auto Release `51799607998` all
  succeeded; publication was correctly skipped because `v3.0.1` exists.
  Z3 remains an in-process Python API, not a subprocess. Unreleased; no new tag.

## 2026-12-25 — OQ-15 Ruff UP/I stage

- Enabled `UP` and `I` in commit `670fcb450766279b018758a495572fd4877db1ec`.
  Applied 122 mechanical fixes plus nine unused-import cleanups; converted the
  three AST type aliases to PEP 604 unions and retained `str, Enum` behavior
  with explicit `UP042` noqa comments. Browser mirror regenerated.
- Exact-SHA CI `51795809559`, Packaging `51795809578`, Auto Release
  `51796365207` all succeeded; publication was correctly skipped because
  `v3.0.1` already exists. Full local pytest/unittest, Ruff, self-audit,
  freshness/README/change, and web checks are green. Unreleased; no new tag.

## 2026-12-25 — OQ-14/Q-V17-21 doctor version guard

- Closed the remaining OQ-14 follow-up in commit
  `6d742a848d36192efbc4b744e05dd376a6a2025e`: `agent doctor` now exposes
  `version_file` and `version_file_match`, and `version_match` includes the
  repository VERSION when available. CI `51794155957` is green; Auto Release
  skipped because `v3.0.1` already exists. No new release was created.
- Local editable metadata was refreshed and stale ignored egg-info metadata
  was removed; package, metadata and repository VERSION now all report 3.0.1.
  OQ-28 is closed as well: static `VERSION` synchronization remains enforced
  by `self_audit` and is now also observable through `agent doctor`.

## 2026-12-25 — Q-V17-58 external audit closure

- Recorded the existing independent PASS report `research/Q-V17-58_audit.md` and
  disposition commit `82c048786a360610dfdf8d376a1f485e7661ae78` as done in
  `AGENT_PLAN_V17.md`. The read-only re-audit of `82c0487` confirmed all five
  findings resolved/confirmed, with 19/19 manifest hashes and no Lean changes.
- The stale v1.0.0 G25 checkbox remains a separate human decision; this entry
  does not alter it or claim a new release.

## 2026-12-25 — v3.0.1 patch: CAS audit fixes

- Addressed SHWTY `8067000966`: sum bounds are compared with `copy_abs()` before
  integer conversion, preventing huge-exponent hangs; negative integer literals
  now parse and format round-trip, including derivative output. Full suite:
  **781 passed, 4 skipped, 212 subtests** (785 methods). VERSION is `3.0.1`.
- Release commit `9d7c72411410bafb0eef81fddcf18df0216815fe`: CI `51790590120`,
  Packaging `51790590132`, Auto Release `51791123537` all succeeded. GitHub
  `v3.0.1` published at `2026-12-25T13:19:42Z` with 8 assets; `verify_release.py`
  zero failures and clean-clone release gate OK.

## 2026-12-25 — v3.0.0 major release: CAS workbench

- Completed five research rounds with dated sources in
  `research/V3_MAJOR_RESEARCH.md`; wrote the implementation/release plan in
  `research/V3_MAJOR_PLAN.md`. Clean-room boundary: public behavior only, no
  proprietary code, notebook formats or assets.
- Implemented `src/hcsmath/cas.py`, public `parse_expression`/`expression_to_string`
  and the read-only tools `symbolic_diff`, `numeric_eval`, `plot_samples` with
  registry and browser parity. Full suite: **781 passed, 4 skipped, 212 subtests**
  (785 methods). VERSION is `3.0.0`.
- Release commit `9174f0495827318f37c57a2d75d3944ac5a78170`: CI `51788489745`,
  Packaging `51788489770`, Auto Release `51789002744` all succeeded. GitHub
  `v3.0.0` published at `2026-12-25T13:02:44Z` with 8 assets;
  `verify_release.py` zero failures and clean-clone release gate OK.

## 2026-12-25 — Q-V17-57 operating telemetry slice

- Implemented `scripts/operating_telemetry.py`: append-only JSONL snapshots with
  corpus counts, streamed attempt-outcome rates, recent CI duration/flake data,
  dependency inventory hash and packages, and memory/power context. Energy is
  honestly `unavailable` without a direct measurement.
- Added 10 tests; full suite: **761 passed, 4 skipped, 207 subtests** (765
  methods). The 30-day run and final operating report remain pending.
- SHWTY report `8055200929` (PASS WITH NOTES) led to exact outcome categories
  and a guard against writing telemetry into attempt-ledger paths; count unchanged.
- SHWTY report `8055387918` led to symlink-safe path resolution and consistent
  outcome normalization for all rates; raw outcome labels remain visible.

## 2026-12-24 — Q-V17-53 bundle disposition and regeneration

- Human selected receipt-only F1 baseline note, generator + regeneration for
  F3/F6/F7, README + general-manifest correction for F4, and proposed stable
  IDs `HCSMATH-2026-0013`/`0014` (index rows pending final confirmation).
- Generator v4.1.1 commit `a6406a3e2bdce204a76c51cf7f11a0e8a5d22c39` passed
  exact-SHA CI `51685290297`, Packaging `51685290216`, and Auto Release
  `51685807379`. P24/P25 papers and bundle manifest were regenerated from
  clean worktrees with WSL kernel and axiom checks passing.
- Full local suite: **751 passed, 4 skipped, 207 subtests** (755 test methods);
  `self_audit`, freshness/README/change checks, Ruff, and web DOM checks green.
  `publication/README.md` and general manifest now document the actual
  `files`-map schema and raw-byte/CRLF sensitivity.
- Generator v4.1.2 hardens axiom-failure status mapping (`failed` and
  `unknown_axioms` -> `claimed / unverified`); no regeneration was needed for
  the current clean bundle.
- Generator v4.1.3 requires `assigned` stable IDs to have a
  `PUBLICATION_INDEX.md` row; current `proposed` drafts required no
  regeneration.
- Generator v4.1.4 pins known-bad axiom statuses to `claimed / unverified`
  regardless of kernel state. `scripts/manifest.py --lf-normalize` and the
  regenerated general manifest provide LF-normalized cross-platform hashes;
  the P24/P25 bundle retains its raw-byte disclosure.
- Generator v4.1.5 adds `--index-path` with hermetic positive/negative CLI
  tests for stable-ID assignment and a CLI test for `--lf-normalize`; README
  scoping distinguishes general LF and bundle raw-byte manifests.
- Generator v4.1.6 rejects duplicate stable-ID index rows and streams LF
  normalization in chunks with boundary coverage. The general manifest now
  has 35 LF-normalized entries including proof-paper tooling and tests.
- Generator v4.1.7 warns on non-canonical `--index-path` use with `assigned`
  and records `index_is_canonical` in metadata; current proposed drafts are
  unaffected.
- Generator v4.1.8 treats an explicit default index path as canonical and
  regenerates the general manifest after generator/test changes, restoring
  all 35 LF-normalized hash entries.
- SHWTY report `8050937979` returned PASS. A hermetic CLI regression now covers
  an explicit canonical `--index-path` with `assigned`; the receipt date was
  corrected. Full suite: 751 passed, 4 skipped, 207 subtests (755 methods).
- PGP signature, final stable-ID/index confirmation, and human review remain
  pending. Bundle remains **DRAFT / HUMAN REVIEW REQUIRED / NOT SUBMITTED**;
  no external publication. See `research/Q-V17-53_publication_receipt.md` and
  `research/Q-V17-53_bundle_disposition_proposal.md`.

## 2026-12-24 — v2.1.1 GitHub release published

- Release commit `8cb44e20abd55a2ca33f7419ee3142f2b5e95045` passed CI
  `51676340495`, Packaging `51676340460`, and Auto Release `51676851688`.
  The v2.1.1 GitHub release contains all 8 expected assets; `verify_release.py`
  verified checksums and attestations with zero failures, and the online release
  gate is OK.
- Local preparation gates were green: 740 passed, 4 skipped, 207 subtests;
  Ruff, self-audit, freshness/README/change checks, web DOM checks, and local
  wheel/sdist/SBOM/checksum/twine verification passed.
- PyPI remains unpublished (HTTP 404 on recheck). The manual Trusted Publishing
  workflow is prepared, but human publisher/environment setup and explicit
  dispatch are still required. See `research/V2_1_1_RELEASE_PREPARATION.md` and
  `docs/PYPI_RELEASE.md`.

## 2026-12-24 — v2.1.0 GitHub release published

- Release commit `094a6908e11f9b717756b98f2162cb9634ddc7f6` passed CI
  `51606393433`, Packaging `51606393582`, and Auto Release `51607112078`.
  The v2.1.0 GitHub release contains all 8 expected assets; `verify_release.py`
  verified checksums and attestations with zero failures.
- PyPI remains unpublished (HTTP 404 on recheck). The manual Trusted Publishing
  workflow is prepared, but human publisher/environment setup and explicit
  dispatch are still required. See `research/V2_1_0_RELEASE_PREPARATION.md`.

## 2026-12-24 — Q-V17-59 independent clean-room audit

- Independent child audit at exact commit `3d87f7d7ee03eea2d53095af0d2250ee385b93cb`
  used three identical `git archive` exports and recorded environment, commands,
  exit codes, and hashes. Wheels and normalized sdists matched; the full pinned
  WSL Lean build completed 18,380 jobs, with the 523-declaration axiom sweep and
  recorded leanchecker checks passing. Receipt:
  `research/Q-V17-59_cleanroom_audit.md`.
- Original EXE/installer hashes mismatched. `PYTHONHASHSEED=0` confirmation
  builds produced byte-identical EXEs (`585ff993…`); installers built from the
  same EXE bytes in different directories remained path-sensitive. The original
  mismatch values are preserved separately in the audit `.sha` files because
  confirmation builds overwrote retained EXE artifacts.
- Updated `docs/REPRODUCIBILITY.md` with the new evidence. No packaging redesign,
  release, tag, publication, or external action was performed. Human disposition
  remains pending: authorize a separately reviewed `PYTHONHASHSEED=0` plus
  path-independent Inno build change, or accept explicitly non-reproducible
  Windows provenance with the required independent sign-off.

## 2026-12-24 — Q-V17-53 publication-bundle pre-review

- Independent read-only review `qv17-53-bundle-prereview` and coordinator
  hashlib verification confirmed **6/6 manifest hashes** and the P24/P25 finite
  arithmetic/list fidelity. Git inspection confirmed integration commit
  `dff10b8d559a9d26923468e7519a10c1fddc529f` has parent `82c0487…`.
- Recorded two moderate findings: generation/integration metadata mismatch and
  missing standalone DRAFT/NOT SUBMITTED labels. Also recorded minor findings
  for full-open-conjecture/no-novelty labels, template ID/index/Mathlib
  rev/status-enum, publication README/schema, historical receipt wording, and
  attribution/license naming. Exact decisions are in
  `research/Q-V17-53_bundle_prereview.md`.
- No generated paper or Lean file was edited. The bundle remains
  **DRAFT / HUMAN REVIEW REQUIRED / NOT SUBMITTED**; PGP signature, generator/
  human disposition, and human review remain pending. No external publication,
  tag, release, or prize submission was performed.

## 2026-12-24 — Q-V17-55 independent dry-run pre-review

- Independent read-only review `qv17-55-prereview` confirmed the exact finite
  Erdős #406 scope, DRAFT/NOT SUBMITTED markers, license/attribution fields, and
  the then-current 19/19 manifest hashes. It found three minor documentation
  issues: six unlisted cited dependencies, a wrong stable-ID citation target,
  and an undocumented compact-manifest schema deviation.
- Coordinator disposition added `publication/TEMPLATE.md`, `publication/README.md`,
  `AGENTS.md`, `PRIZE_TRACKER.md`, `lean/lakefile.toml`, and `scripts/manifest.py`
  to the manifest; corrected the ID-rule citation; documented the compact
  `files`-map schema. Regenerated from `sha256sum` at `2026-12-24T17:14:03.474Z`:
  **25 entries**, independently verified with Python `hashlib` (25/25 plus the
  three-file packet set). Receipt: `research/Q-V17-55_receipt.md`.
- No mathematical statement, proof, license, source claim, or human-review status
  changed. The packet remains **DRAFT / HUMAN REVIEW REQUIRED / NOT SUBMITTED**;
  human accept/reject and any external use remain pending.

## 2026-12-24 — Q-V17-8 BaseException cleanup follow-up

- Hardened all five JSONL savepoint cleanup handlers to catch `BaseException`,
  latch `_transaction_broken`, and record cleanup notes. Ordinary operational
  errors retain the original exception; `KeyboardInterrupt`/`SystemExit` during
  cleanup now propagate with the primary error as cause. Successful cleanup
  still re-raises the primary import error through the correct nested-handler
  indentation. Receipt: `research/Q-V17-08_baseexception_followup.md`.
- Added five cleanup cases plus a primary-interrupt case covering rollback,
  release-after-rollback, success double fault, second RELEASE, secondary
  interrupt, and primary interrupt. Regenerated `web/py`, README counts/graphics,
  `web/data.json`, and Observatory (739 test methods).
- Local gates: **735 passed, 4 skipped, 202 subtests**; Ruff, self-audit,
  freshness/change checks, web DOM, Pyodide smoke, mirror equality, diff check,
  and all 5 workflow YAML files green. Independent read-only review returned
  **PASS, no remaining findings** (unsigned; no reviewer test execution).
- Raw `conn` bypass, final commit boundary, and other Q-V17-8 limitations remain
  open. SHWTY PGP signature, V16-A12, Lead V11 disposition, and human review
  remain pending; Q-V17-8 is not complete.

## 2026-12-24 — Q-V17-8 semaphore-exhaustion follow-up

- Replaced silent over-capacity connection drops with a bounded `503` JSON
  response and `Connection: close`. The rejection path runs after normal header
  parsing, calls the existing bounded declared-body drain, and uses the standard
  `_send(..., close=True)` response path; no tool handler is dispatched.
- Added `test_semaphore_exhaustion_returns_503_and_recovers` using
  `ThreadingHTTPServer`, a real POST body with a drain spy, and
  `MAX_CONCURRENT_REQUESTS + 1` sequential recovery connections. Regenerated
  `web/py`, README counts/graphics, `web/data.json`, and Observatory (738 test
  methods). Receipt: `research/Q-V17-08_semaphore_followup.md`.
- Local gates: **734 passed, 4 skipped, 197 subtests**; Ruff, self-audit,
  freshness/change checks, web DOM, Pyodide smoke, mirror equality, diff check,
  and all 5 workflow YAML files green. Independent read-only review returned
  **PASS, no blocking findings** (unsigned; no reviewer test execution).
- Residual partial-drain and timeout behavior plus the other documented Q-V17-8
  limitations remain open. SHWTY PGP signature, V16-A12, Lead V11 disposition,
  and human review remain pending; Q-V17-8 is not complete.

## 2026-12-24 — Q-V17-8 lifecycle and bounded shutdown follow-up

- Implemented atomic JSONL import with unique savepoints, rollback on
  BaseException, and commit/release boundaries for legacy, autocommit, and
  caller-owned outer transactions; synchronized export, per-request keep-alive
  deadline reset with HTTP/1.1, and per-handler semaphore isolation.
- Added `HCSMathThreadingHTTPServer` for GUI and `run_server`: active daemon
  handler connections are tracked, `server_close()` waits at most five seconds,
  and the last handler closes the owned DB after finishing. `run_server` no
  longer closes the DB immediately after a bounded timeout. `TheoremDB.close()`
  publishes `_closed` only after SQLite close completes.
- Added the F-2 `DatabaseClosedError` guard for every decorated public DB method
  and closed context re-entry. It subclasses `sqlite3.ProgrammingError`; no new
  wire code was introduced. JSON-RPC, HTTP, MCP and CLI retain masked internal-
  error behavior, with regression tests for each transport.
- Added fail-closed cleanup recovery: `TransactionRecoveryError` and
  `_transaction_broken` block public operations until explicit
  `recover_transaction()`; success-path release failures trigger compensating
  rollback, with double-fault regression coverage. Lifecycle exemptions now use
  explicit markers instead of method names, and `_check_lifecycle` is shared by
  the decorator and `__enter__`. Raw public `conn` callers must recover or close
  themselves.
- Added regression tests for late guard/parse failures, autocommit rollback,
  legacy/autocommit outer-transaction import failure and success, outer rollback,
  file-reopen commit persistence, cleanup/double-fault injection, keep-alive reset
  plus actual 503 deadline firing, semaphore independence,
  constructor/OSError/thread-start/double-close paths, and a real HTTP shutdown
  race with the synchronized DB method blocked. Regenerated `web/py`, README
  counts (736), `web/data.json`, and Observatory.
- Independent read-only shutdown, F-2, and transaction reviews found no
  remaining blocking defects; the transaction review confirmed both medium
  cleanup findings fixed. Reviews could not execute git/tests under their
  approval policy and remain unsigned drafts. The F-2 review's post-close/
  `__enter__` gaps were fixed.
- Keep-alive/process-exit cleanup deferral, send-time-only/`_send_html`/non-200/
  request-line deadline limitations, rejected-connection handling, V16-A12, PGP
  signature, and human review remain open. Raw-direct-`conn` recovery bypass and
  BaseException-during-cleanup masking remain documented low-level limitations;
  the separate unconditional-commit policy of other write methods is unchanged.
  Local suite: 732 passed, 4 skipped, 197 subtests.

## 2026-12-24 — v2.1.0 release and PyPI preparation

- Prepared version 2.1.0 metadata, the v2.1.0 slice contract, and a manual
  gate-checked PyPI Trusted Publishing workflow with isolated build/publish
  jobs. GitHub Auto Release remains the only automatic artifact-release path.
- No PyPI upload, credentials, tag, or external publication was performed by
  the preparation edits. Human publisher setup and explicit dispatch remain
  pending; see `docs/PYPI_RELEASE.md`, `research/contracts/v2.1.0.md`, and
  `research/V2_1_0_RELEASE_PREPARATION.md`.

## 2026-12-24 — Q-V17-9 CI cache keys/trust audit

- Independent read-only static audit of the current revision: PASS WITH NOTES.
  Toolchain and manifest changes miss the relevant `ci.yml` cache keys/prefixes;
  source-only changes rely on mandatory post-restore Lake builds and audits.
- Notes: `packaging.yml` composite cache write restrictions, duplicated REPL pin,
  and hard-coded pin assertions. Draft: `research/Q-V17-09_audit.md`.
  SHWTY PGP signature, Lead V11 disposition, and human review remain pending;
  earlier issue #1 A07/A12 reports are not replaced and Q-V17-9 is not complete.

## 2026-12-24 — Q-V17-9 Lead working disposition

- Disposed the independent audit notes without changing the audit itself:
  F1 fixed by split `actions/cache/restore`/`save` in `packaging.yml`, with
  `success()`, main-push, and cache-miss guards on the save; F2 fixed by one
  job-local `REPL_PIN` used by checkout and the restore key; F3 retained as
  deliberate fail-closed Lean/Mathlib pin assertions.
- Official GitHub cache/context documentation and the official `actions/cache`
  README were checked on 2026-12-24 UTC. No live cache state was inspected.
  Receipt: `research/Q-V17-09_disposition.md`.
- Added `test_repl_cache_is_split_and_pin_is_single_sourced`; regenerated README
  counts/graphics, `web/data.json`, and Observatory. Local gates: 733 passed,
  4 skipped, 197 subtests; Ruff, self-audit, freshness/change checks, web DOM,
  Pyodide smoke, and all 5 workflow YAML files green. Current counts: 523 Lean
  declarations, 737 test methods, version 2.1.0. An independent read-only
  `explore` review returned PASS (unsigned; no git/test execution by reviewer).
- Exact-SHA commit `5afcb322b5de0363987f64d279cb9962b6e38a31`: CI
  `51626458538`, Packaging `51626458561`, and Auto Release `51627184517` all
  succeeded. REPL restore was a cache hit and the save step was skipped by its
  guard; a cache-miss save remains untested live. Auto Release publication jobs
  were skipped; no new release was created.
- This is not a SHWTY attestation. SHWTY PGP signature, Lead V11 review, and
  human review remain pending; the functional commit was pushed, but no tag,
  release, or external publication was performed.

## 2026-12-24 — Q-V17-8 SQLite/GUI lifecycle audit

- Independent static audit found one medium GUI DB-lifecycle gap (F-1), fixed
  with explicit server-owned DB cleanup and safe port-fallback reuse. Independent
  static re-check PASS. At that initial audit, lower-severity F-2..F-5 and
  coverage gaps remained open; subsequent follow-ups are recorded above.
  V16-A12, PGP signature and human review are pending. Receipt:
  `research/Q-V17-08_audit.md`.

## 2026-12-24 — Freeze generator/observatory reconciliation

- Centralized `self_audit.ACTIVE_FREEZE` and updated Observatory to use the
  active v35 inventory with filename-derived version labels. Future freeze
  generator output derives version/date from its filename instead of v7
  defaults. The v35 inventory content/hash was not changed. Receipt:
  `research/FREEZE_GENERATOR_RECONCILIATION_2026-12-24.md`.

## 2026-12-24 — Q-V17-59 reproducibility-guide preparation

- Added `docs/REPRODUCIBILITY.md` and `research/Q-V17-59_preparation_receipt.md`.
  The guide covers clean-checkout wheel/sdist, EXE/installer, SBOM, WSL Lean,
  and web-smoke procedures. Fixed the discovered sdist timestamp defect with
  `scripts/normalize_sdist.py`; local independent-export wheel/sdist repeat
  builds match after the fix. A Windows repeat experiment fixed epoch/Inno
  Setup script defects but found different EXE/installer hashes; PyInstaller
  `base_library.zip` ordering was identified. Windows binary reproducibility
  is blocked pending human disposition. Independent third-party clean-room
  verification remains pending; no mathematical or release claim is made.

## 2026-12-24 — Q-V17-53 P24/P25 publication drafts

- Generated P24/P25 proof-paper drafts and a 6-file SHA-256 manifest; both regenerated with `kernel_check: passed` and `axiom_audit: clean` after generator namespace/HEAD/LaTeX-command fixes.
- Receipt: `research/Q-V17-53_publication_receipt.md`. Drafts remain pending human review and PGP signature; no external publication. Full conjectures remain OPEN.

## 2026-12-24 — Q-V17-58 independent external audit and disposition

- Independent external audit `research/Q-V17-58_audit.md`: PASS with minor discrepancies; Lean kernel, exact-SHA CI, Python gates, supply chain, GUI/browser boundaries, manifest, and prize/G25 evidence reproduced.
- Coordinator corrected the dangling fidelity reference and manifest metadata/CRLF/timestamp disclosures; the stale v1.0.0 G25 checkbox remains pending human disposition. Full conjectures remain OPEN.

## 2026-12-24 — Q-V17-56 G25 eligibility-label reconciliation

- Reconciled `PRIZE_TRACKER.md` with the trace/release notes: Erdős #406 remains `ineligible` on direct primary evidence `prize: "no"`.
- `self_audit` and `check_freshness` exit 0. The stale v1.0.0 G25 checkbox is reported for separate human disposition; no submission.

## 2026-12-24 — Q-V17-55 Erdős #406 dry-run packet

- Created `publication/dry-run-q-v17-55/` with a draft artifact, legal/attribution checklist, and 19-file SHA-256 manifest; independent verification passed.
- Corrected stale scope/evidence references to n≤1200, seven modules, and exact-SHA CI `51582591246`; comment-only Lean header edits. Packet remains **DRAFT / HUMAN REVIEW REQUIRED / NOT SUBMITTED**.

## 2026-12-24 — Q-V17-54 Erdős #406 prize-trace re-check

- Primary sources re-checked, including `data/problems.yaml` in the erdosproblems project repository: #406 has `prize: "no"`.
- `research/prize_trace/erdos-406.md` updated with dated evidence and scoped submission wording; `prize_trace_gate.py` exit 0. G25 remains `ineligible`; no submission.

## 2026-12-24 — Q-V17-53 independent audit and tooling integration

- Independent mathematical/formalization audit of P24/P25: PASS for exact finite propositions; unsigned draft, PGP signature pending.
- Proof-paper generator hardened for WSL-only pinned-toolchain checks, source/hash verification, strict axiom handling, deterministic metadata, and truthful unverified drafts.
- Browser read-only dispatcher extended with compatibility aliases and explicitly labelled static snapshot tools; no kernel/Z3/LLM/MCP capabilities added.
- Audit discrepancies in P13/P17/P20 documentation dispositioned without changing theorem statements.

## 2026-12-24 — P25 Goldbach 1402..1500 + exhaustive Twin Primes 1400..1500

- File: `lean/HCSMath/GoldbachExtended1500.lean`, 3 theorems, all axiom-free.
- WSL kernel check and independent Python arithmetic verification: OK.
- Corpus: 520 → 523. Freeze v35. 661 test methods; local pytest: 657 passed, 4 skipped, 181 subtests passed.
- Full Goldbach and twin prime conjectures remain OPEN.

## 2026-12-24 — README freshness gate and local/web parity matrix

- Added a stdlib-only README/generated-data/honesty-string gate and 17 regression tests.
- Added `research/LOCAL_WEB_PARITY_MATRIX.md`; browser remains a 4-tool read-only snapshot with no Lean kernel.
- Test methods: 644 → 661; generated graphics and `web/data.json` regenerated.

## 2026-12-24 — P24 Goldbach 1302..1400 + exhaustive Twin Primes 1300..1400

- File: `lean/HCSMath/GoldbachExtended1400.lean`, 3 theorems, all axiom-free.
- WSL `lake build HCSMath.GoldbachExtended1400` and root `lake build HCSMath`: OK.
- Corpus: 517 → 520. Freeze v34. 644 test methods; pytest: 640 passed, 4 skipped, 181 subtests passed.
- Parallel work: local GUI/CLI UX and Vercel read-only web tools integrated;
  browser verification boundary remains explicit (no Lean kernel).

## 2026-12-24 — P23 Goldbach 1202..1300 + Twin Primes 1200..1300

- File: `lean/HCSMath/GoldbachExtended1300.lean`, 3 theorems, all axiom-free.
- Corpus: 514 → 517. Freeze v33. self_audit 0/0, 632 tests pass.

## 2026-12-24 — P22 Goldbach 1102..1200 + Twin Primes 1100..1200

- File: `lean/HCSMath/GoldbachExtended1200.lean`, 3 theorems, all axiom-free.
- Corpus: 511 → 514. Freeze v32. self_audit 0/0, 632 tests pass.

## 2026-12-23 — P21 Goldbach 1002..1100 + Twin Primes 1000..1100

- File: `lean/HCSMath/GoldbachExtended1100.lean`, 3 theorems, all axiom-free.
- Corpus: 508 → 511. Freeze v31. self_audit 0/0, 632 tests pass.

## 2026-12-23 — P20 Goldbach 902..1000

- File: `lean/HCSMath/GoldbachExtended1000.lean`, 2 theorems, all axiom-free.
- Corpus: 506 → 508. Freeze v30. self_audit 0/0, 632 tests pass.
- Q-V17-53 audit correction: Python-only recomputation found no twin primes in 900..1000; this file has no Lean twin-prime interval theorem (`claimed / unverified` formally).

## 2026-12-23 — P19 Cauchy-Schwarz 5 terms

- File: `lean/HCSMath/CauchySchwarz5.lean`, 1 theorem.
- Corpus: 505 → 506. Freeze v29. self_audit 0/0, 632 tests pass.

## 2026-12-23 — P18 Goldbach 802..900 + Twin Primes 800..900

- File: `lean/HCSMath/GoldbachExtended900.lean`, 3 theorems, all axiom-free.
- Corpus: 502 → 505. Freeze v28. self_audit 0/0, 632 tests pass.

## 2026-12-23 — P17 Goldbach 702..800

- File: `lean/HCSMath/GoldbachExtended800.lean`, 2 theorems, all axiom-free.
- Corpus: 500 → 502. Freeze v27. self_audit 0/0, 632 tests pass.
- Q-V17-53 audit correction: Python-only recomputation found no twin primes in 700..800; this file has no Lean twin-prime interval theorem (`claimed / unverified` formally).

## 2026-12-23 — P16 Sum of Squares inequality

- File: `lean/HCSMath/SumSquares.lean`, 3 theorems.
- Corpus: 497 → 500. Freeze v26. self_audit 0/0, 632 tests pass.

## 2026-12-23 — P15 Cauchy-Schwarz 4 terms

- File: `lean/HCSMath/CauchySchwarz4.lean`, 1 theorem.
- Corpus: 496 → 497. Freeze v25. self_audit 0/0, 632 tests pass.

## 2026-12-23 — P14 Goldbach 602..700 + Twin Primes 600..700

- File: `lean/HCSMath/GoldbachExtended700.lean`, 3 theorems, all axiom-free.
- Corpus: 493 → 496. Freeze v24. self_audit 0/0, 632 tests pass.

## 2026-12-23 — P13 Goldbach 502..600 + non-exhaustive Twin Prime witnesses 500..600

- File: `lean/HCSMath/GoldbachExtended600.lean`, 3 theorems, all axiom-free.
- Corpus: 490 → 493. Freeze v23. self_audit 0/0, 632 tests pass.
- Q-V17-53 audit correction: Lean proves only the positive witnesses (521,523) and (569,571); (599,601) is also a twin-prime pair, so no exhaustive 500..600 classification is claimed.

## 2026-12-23 — P12 Goldbach Extended 402..500 + Twin Primes 400..500

- Role: Lead. Task: Extend Goldbach finite verification from 4..400 to 402..500.
- File: `lean/HCSMath/GoldbachExtended500.lean` with 3 theorems (all axiom-free).
- Corpus: 487 → 490 declarations. Freeze v22. self_audit 0/0, 632 tests pass.


Chronological log of research activity. Every entry: date (UTC),
actor/role, what was done, evidence (command/output/source), outcome,
next step. External facts need source + date checked. Failed
approaches also go to [FAILED_APPROACHES.md](FAILED_APPROACHES.md).

## 2026-12-23 — P11 Goldbach Extended 302..400 + Twin Primes 300..400

- Role: Lead (formalizer/builder). Task: Extend Goldbach finite verification
  from 4..300 (P05+P07+P09) to 302..400, plus twin primes in 300..400.
- Statement: Goldbach's strong conjecture — SOURCE: Christian Goldbach,
  letter to Euler, 1742. FINITE CHECK only; full conjecture remains OPEN.
- File: `lean/HCSMath/GoldbachExtended400.lean` with 3 theorems:
  `goldbach_even_302_to_400`, `goldbach_400_explicit`,
  `twin_primes_300_to_400`.
- All theorems depend on NO axioms (pure `decide` computation).
- Reuses `goldbachCheck` and `twinPrimeCheck` from `GoldbachFinite.lean`.
- Kernel check: WSL Ubuntu, Lean 4.36.0, `lake build HCSMath.GoldbachExtended400` exit 0.
- Corpus: 484 → 487 declarations. Freeze v21 generated.
- self_audit: 0 failures. pytest: 632 passed, 4 skipped. ruff: clean.
- Commit: pending.

## 2026-12-23 — P10 Chebyshev's Sum Inequality

- Role: Lead (formalizer/builder). Task: Formalize Chebyshev's sum inequality.
- Statement: For sorted sequences a₁≤a₂≤...≤aₙ and b₁≤b₂≤...≤bₙ,
  n·∑aᵢbᵢ ≥ (∑aᵢ)(∑bᵢ). Source: P. L. Chebyshev (1821–1894).
- File: `lean/HCSMath/Chebyshev.lean` with 3 theorems:
  `chebyshev_two`, `chebyshev_two_diff`, `chebyshev_three`.
- Proof: algebraic identity — difference equals sum of nonnegative products.
- Axioms: [propext, Classical.choice, Quot.sound].
- Kernel check: WSL Ubuntu, Lean 4.36.0, `lake build HCSMath.Chebyshev` exit 0.
- Corpus: 481 → 484 declarations. Freeze v20 generated.
- self_audit: 0 failures. pytest: 632 passed, 4 skipped. ruff: clean.
- Commit: pending.

## 2026-12-23 — P09 Goldbach Extended 202..300 + Twin Primes 200..300

- Role: Lead (formalizer/builder). Task: Extend Goldbach finite verification
  from 4..200 (P05+P07) to 202..300, plus twin primes in 200..300.
- Statement: Goldbach's strong conjecture — SOURCE: Christian Goldbach,
  letter to Euler, 1742. FINITE CHECK only; full conjecture remains OPEN.
- File: `lean/HCSMath/GoldbachExtended300.lean` with 3 theorems:
  `goldbach_even_202_to_300`, `goldbach_300_explicit`,
  `twin_primes_200_to_300`.
- All theorems depend on NO axioms (pure `decide` computation).
- Reuses `goldbachCheck` and `twinPrimeCheck` from `GoldbachFinite.lean`.
- Kernel check: WSL Ubuntu, Lean 4.36.0, `lake build HCSMath.GoldbachExtended300` exit 0.
- Corpus: 478 → 481 declarations. Freeze v19 generated.
- self_audit: 0 failures. pytest: 632 passed, 4 skipped. ruff: clean.
- Commit: pending.

## 2026-12-23 — P08 Bernoulli's Inequality

- Role: Lead (formalizer/builder). Task: Formalize Bernoulli's inequality.
- Statement: For real x ≥ -1 and natural n, (1+x)^n ≥ 1 + n*x.
  Source: Jacob Bernoulli, Ars Conjectandi (1713); also Pascal (1653).
- File: `lean/HCSMath/Bernoulli.lean` with 4 theorems:
  `bernoulli_inequality`, `bernoulli_inequality_nonneg`,
  `bernoulli_square`, `bernoulli_cube`.
- Proof: induction on n. Axioms: [propext, Classical.choice, Quot.sound].
- Kernel check: WSL Ubuntu, Lean 4.36.0, `lake build HCSMath.Bernoulli` exit 0.
- Corpus: 474 → 478 declarations. Freeze v18 generated.
- self_audit: 0 failures. pytest: 632 passed, 4 skipped. ruff: clean.
- Commit: pending.

## 2026-12-23 — P07 Goldbach Extended 102..200 + Twin Primes 100..200

- Role: Lead (formalizer/builder). Task: Extend Goldbach finite verification
  from 4..100 (P05) to 102..200, plus twin primes in 100..200.
- Statement: Goldbach's strong conjecture (every even integer > 2 is sum
  of two primes) — SOURCE: Christian Goldbach, letter to Euler, 1742.
  FINITE CHECK only; full conjecture remains OPEN.
- File: `lean/HCSMath/GoldbachExtended.lean` with 3 theorems:
  `goldbach_even_102_to_200`, `goldbach_200_explicit`,
  `twin_primes_100_to_200`.
- All theorems depend on NO axioms (pure `decide` computation).
- Reuses `goldbachCheck` and `twinPrimeCheck` from `GoldbachFinite.lean`.
- Kernel check: WSL Ubuntu, Lean 4.36.0, `lake build HCSMath.GoldbachExtended` exit 0.
- Corpus: 471 → 474 declarations. Freeze v17 generated.
- self_audit: 0 failures. pytest: 632 passed, 4 skipped. ruff: clean.
- Commit: pending.

## 2026-12-23 — P06 Erdős #406 Extended to n ≤ 1200

- Role: Lead (formalizer/builder). Task: Extend Erdős #406 finite checks
  from n ≤ 1152 to n ≤ 1200 (per SYSTEM_EXPANSION_PLAN.md recommendation).
- Statement: Powers of two without ternary digit 2 are exactly n ∈ {0,2,8}.
  Source: https://erdosproblems.com/406 (checked 2026-12-23).
  Full conjecture: **OPEN**. This is a finite check 0..1200 only.
- File: `lean/HCSMath/Erdos406G.lean` with 2 theorems:
  `erdos406_le_1176`, `erdos406_le_1200`.
- Pattern: each theorem extends the bound by 24 values, using `decide`
  for the new range and the previous theorem for the old range.
- Axioms: [propext, Quot.sound] — allowlisted.
- Build time: 95s in WSL Ubuntu, Lean 4.36.0.
- Corpus: 469 → 471 declarations. Freeze v16 generated.
- self_audit: 0 failures. pytest: 632 passed, 4 skipped. ruff: clean.
- Commit: `d96c5b5`.

## 2026-12-23 — P05 Goldbach Finite Verification 4..100

- Role: Lead (formalizer/builder). Task: Finite verification of Goldbach
  conjecture for even numbers 4..100 + twin prime pairs up to 100.
- Statement: Goldbach's strong conjecture (every even integer > 2 is sum
  of two primes) — SOURCE: Christian Goldbach, letter to Euler, 1742.
  This is a FINITE CHECK, full conjecture remains OPEN.
- File: `lean/HCSMath/GoldbachFinite.lean` with 4 theorems:
  `goldbach_even_4_to_100`, `goldbach_100_explicit`,
  `twin_primes_up_to_100`, `collatz_reach_27_extends`.
- All theorems depend on NO axioms (pure `decide` computation).
- `primeCheck` is explicit trial division (from Wave14), agrees with
  `Nat.Prime` for numbers ≤ 100.
- Kernel check: WSL Ubuntu, Lean 4.36.0, `lake build HCSMath.GoldbachFinite` exit 0.
- Corpus: 465 → 469 declarations. Freeze v15 generated.
- self_audit: 0 failures. pytest: 632 passed, 4 skipped. ruff: clean.
- Commit: pending (CI queue).

## 2026-12-23 — P04 Schur S(2) = 5 Formalization

- Role: Lead (formalizer/builder). Task: Formalize Schur number S(2) = 5.
- Statement: Every 2-coloring of {1..5} has a monochromatic x+y=z triple;
  there exists a 2-coloring of {1..4} without one (sharpness).
  Source: I. Schur, J. reine angew. Math. 152 (1916), 95–101.
- File: `lean/HCSMath/SchurS2.lean` with 3 theorems:
  `schur_s2_lower`, `schur_s2_upper`, `schur_s2_eq_5`.
- Encoding: all 32 colorings of {1..5} as `Fin 32` via bit manipulation
  (`decodeColoring5`), enabling `decide` computation.
- Axioms: [propext, Classical.choice, Quot.sound] for all three theorems.
- Kernel check: WSL Ubuntu, Lean 4.36.0, `lake build HCSMath.SchurS2` exit 0.
- Corpus: 462 → 465 declarations. Freeze v14 generated.
- self_audit: 0 failures. pytest: 632 passed, 4 skipped. ruff: clean.
- Commit: 56eaa5d (Lean code), 9d288df (freeze + self_audit).
- Receipt: `research/P04_schur_s2_receipt.md`.

## 2026-12-23 — Q-V17-52 Erdős–Szekeres Theorem Formalization

- Role: Lead (formalizer/builder). Task: Complete Lean 4 formalization of the
  Erdős–Szekeres theorem on monotone subsequences (List-based formulation).
- Statement record read: `research/Q-V17-51_statement_record.md`.
- **Mathlib duplicate check: FOUND**. Mathlib v4.36.0 already contains
  `Theorems100.erdos_szekeres` in
  `Archive/Wiedijk100Theorems/AscendingDescendingSequences.lean`.
  Mathlib formulation: given `r*s < Fintype.card α` and injective `f : α → β`,
  there exists `t : Finset α` with `r < #t ∧ StrictMonoOn f t` OR
  `s < #t ∧ StrictAntiOn f t`. This is equivalent to the Q-V17-51 statement
  (with r'=r-1, s'=s-1).
- Lean file created: `lean/HCSMath/ErdosSzekeres.lean` with:
  - `StrictlyIncreasing` / `StrictlyDecreasing` predicates for `List α`
  - `listLength` (equals `List.length`)
  - Helper lemmas (nil, singleton, head_lt, tail)
  - `erdos_szekeres_list_statement` as a `def` (statement only, NOT a `theorem`)
  - No `sorry`/`admit`, no Mathlib imports (core Lean only).
- Kernel check via WSL Ubuntu: `lean HCSMath/ErdosSzekeres.lean` → **exit 0**,
  Lean 4.36.0. Only warnings: unused variables in the `def` (expected).
- **Proof attempt (a): FAILED** — Deriving List version from
  `Theorems100.erdos_szekeres`. Core application compiles (using
  `List.nodup_iff_injective_get` for injectivity, `Fintype.card_fin` for
  cardinality), but the full conversion chain (Finset → sorted List →
  sublist of original, StrictMonoOn → StrictlyIncreasing) requires
  100+ lines of helper lemmas. Logged in `FAILED_APPROACHES.md`.
- **Proof attempt (b): NOT TRIED** — Independent pigeonhole proof for lists.
- Status: `blocked` — definitions and statement kernel-checked, full theorem
  proof pending. No novelty claimed (formalization of known result, Category B).
- Receipt: `research/Q-V17-52_receipt.md`.
- No push/tag/release (G7).

## 2026-12-23 — Q-V17-51 Select published result for v4.0.0

- Role: Lead (coordinator/selection). Task: select ONE published
  mathematical result for v4.0.0 formalization (Phase VII "Proof Factory").
- Selected: **Erdős–Szekeres theorem on monotone subsequences**.
  Statement: For any positive integers r, s, every sequence of distinct
  real numbers of length ≥ (r−1)(s−1)+1 contains a strictly increasing
  subsequence of length r or a strictly decreasing subsequence of length s.
- Primary source: P. Erdős, G. Szekeres, "A combinatorial problem in
  geometry", Compositio Mathematica 2 (1935), 463–470.
  URL: https://www.numdam.org/item/CM_1935__2__463_0/ (also EUDML
  https://eudml.org/doc/88611). Date checked: 2026-12-23.
- License: public domain (1935, >90 years old). Mathematical statements
  are not copyrightable.
- Cross-checks: Wikipedia + Wolfram MathWorld (both checked 2026-12-23)
  confirm the statement. Numdam full-text fetch was rate-limited (HTTP 429)
  in this session; primary source recorded as authoritative reference.
- Record: `research/Q-V17-51_statement_record.md` with G2 (statement
  fidelity), G24 (formalization fidelity — selection phase), G26
  (attribution) fields complete.
- Status: **selection done**. No Lean formalization yet (Q-V17-52).
  Prior-art / Mathlib duplication check: `unverified` until Q-V17-52.
  No novelty claimed. No push/tag/release (G7).
- Next: Q-V17-52 — full Lean 4 formalization with proof-step mapping.

## 2026-12-23 — Q-V17-44 Category C Benchmark Target

- Role: Lead (formalizer/builder). Category C (Finite-in-Disguise Refutation).
- Conjecture (agent-formulated): "For all n ≥ 1, n² + n + 1 is not a
  powerful number." No external primary source; autonomously formulated
  as a Category C test case.
- Counterexample found by bounded Python search (n ≤ 1000): n = 18,
  18² + 18 + 1 = 343 = 7³, which is powerful.
- Lean formalization: `lean/HCSMath/BenchmarkC1.lean` with 4 theorems.
  Kernel-checked via WSL Ubuntu, Lean 4.36.0, `lake build
  HCSMath.BenchmarkC1` exit 0. Axioms: none or `[propext, Classical.choice,
  Quot.sound]` (allowlisted). Uses canonical `PowerfulByPrimes` predicate.
  No `sorry`/`admit`, no `native_decide`.
- File SHA-256: `c8f11fb457d8fee7ab01cfc6634d8a209a40b946e2b1007e924d6b1658de0e46`
- Receipt: `research/Q-V17-44_receipt.md`. Failed approaches in
  `FAILED_APPROACHES.md` (initial `native_decide` + `sorry` attempt).
- Status: `formally_verified` for the exact refutation proposition.
  No novelty claimed. Independent audit (G3) pending.
- Next: independent sign-off, full corpus build confirmation.

## 2026-12-19 — V14 certificate bridge and helper dispositions

- Lean 4.36.0 accepted `PowerfulCertificates.lean` and
  `PowerfulFinite48.lean` after compiling their imports. The proofs connect
  modular residues to prime divisibility and establish
  `∀ i : Fin 180, ¬ PowerfulByPrimes (consecutiveProduct (i.val + 1) 48)`.
  The finite proof uses `propext`, `Classical.choice`, and `Quot.sound`.
  All other new printed axioms are within the same allowlist.
- SHWTY reports [H14-1](https://github.com/timfromhcs/HCSMath-Research-Engine/issues/1#issuecomment-7871151992)
  and [H14-2/3/4](https://github.com/timfromhcs/HCSMath-Research-Engine/issues/1#issuecomment-7871171948)
  passed local GPG signature checks for the recorded helper fingerprint.
- H14-1's missing SBOM checksum finding was accepted. Future release
  manifests now include the SBOM and the verifier requires coverage.
  Historical SBOM-bearing releases without coverage fail the stricter audit.
- H14-2's scope finding was accepted. README now distinguishes the Lean
  length-48 result from the wider Python checks. The old frozen Boolean
  statements remain unchanged. The reported exhaustive factorization is
  helper evidence; the independent Lean certificate covers length 48.
- H14-3's #367 external claim was rechecked at
  [issue 78](https://github.com/plasma-ai/erdos/issues/78). Part i is
  claimed conditional on abc, and part ii is claimed unconditional.
  The external proof and abc instantiation were not rebuilt here.
- H14-4 remains pending owner evidence for the separate spike. No toolchain
  was adopted. Full project build and independent review remain pending.
- V14-3 adds an iteration limit to the Python Powerful evaluator. It
  returns unknown on exhaustion internally and raises an evaluation-limit
  error at the boundary. Tests compare all completed results for 0–499
  against the unrestricted evaluator across eight limits.

## 2026-12-19 — V14 predicate audit

- Role: Lead, formalizer and builder. Independent review is pending.
- Source checked 2026-12-19: [Plymesser, Simple prime factors of products
  of consecutive integers](https://hexagonmath.org/pdf/2612.02795v1), §1.
  The preprint's conclusion is conditional on stated hypotheses and finite
  computations. The catalog page was inaccessible to the web reader.
- Lean 4.36.0 accepted `PowerfulPredicateAudit.lean` with exit 0.
  Command used the pinned `lean.exe` with `LEAN_PATH` set to the project
  build library after `lake build HCSMath.Erdos137`.
  `powerfulFast_budget_example` proves `isPowerfulFast (223 ^ 2) = false`
  with no axioms. `divisors_223` and `prime_square_powerful_example`
  depend on `propext` and `Quot.sound` only. The latter explicitly assumes
  the multiplicative divisibility property of the divisor.
- The same run checked `product_1_48_simple_divisor`, which proves
  `47 ∣ consecutiveProduct 1 48 ∧ ¬ 47 ^ 2 ∣ consecutiveProduct 1 48`
  using `propext`, and `divisors_47`, which classifies divisors of 47
  using `propext` and `Quot.sound`.
- `python scripts/powerful_witness.py --min-length 3 --length 48 --starts 180`
  found a simple prime divisor for each of 8,280 products. Three targeted
  Python tests passed, including the full range.
  The arithmetic checker has no kernel proof of its own.
- Next: independent audit and exact certificates for the other #137
  ranges. The Boolean checks alone do not establish non-powerfulness.

## 2026-12-15 — Wave 1: discovery data

- Role: discovery (parallel workstream).
- Produced `research/OPEN_PROBLEMS_DATA.md` and
  `research/PRIZE_TRACKER_DATA.md` (sourced, dated 2026-12-15).
  Recent (2026) claimed solutions are labelled `claimed / unverified`
  in those files; no sponsor award is reported for them.
- Outcome: data present; summaries in [OPEN_PROBLEMS.md](OPEN_PROBLEMS.md)
  and [PRIZE_TRACKER.md](PRIZE_TRACKER.md); integration into
  `publication/2026-12-15-discovery-note.md` pending coordinator.

## 2026-12-15 — Wave 2: Lean foundation + docs/CI

- Role: formalizer / engine builder.
- Environment check: no `lean`/`lake`/`elan` on the VM. Installed
  elan 4.5.0 via the official script
  (`curl -sSf https://elan.lean-lang.org/elan-init.sh | sh -s -- -y
  --default-toolchain leanprover/lean4:v4.36.0`) into `~/.elan`.
  Result: Lean 4.36.0 (commit
  `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`), Lake 5.0.0-src.
  v4.36.0 identified by web search on 2026-12-15 as the latest stable
  Lean release (2026-11-16).
- Wrote `lean/` (pinned toolchain, Mathlib `v4.36.0` pin in
  `lakefile.toml`, `HCSMath.Basic`, `HCSMath.MathlibExamples`,
  `HCSMath.AxiomAudit`, root module). No `sorry`/`admit` tokens in
  `lean/` (grep-clean).
- Kernel check: `lean lean/HCSMath/Basic.lean` → exit 0, no output
  (2026-12-15T11:42:25Z). Axiom audit clean, no `sorryAx`.
  Recorded in [VERIFIED_RESULTS.md](VERIFIED_RESULTS.md).
- Deliberately **not** done: local Mathlib clone/build (heavy; CI's
  job), any push/tag/release, any novelty claim.
- Wrote root docs, `.github/workflows/ci.yml` +
  `release.yml` (manual only), and `publication/` scaffolding.
- Open: Mathlib pin pairing unverified until first CI run; MIT
  license is a proposal pending approval. See [STATUS.md](STATUS.md).

## 2026-12-15T11:43:57Z — Waves 1-4 foundation checkpoint

- Discovery: 36 public timfromhcs repos; CQ-HECS (1,793 files, HEAD 25e16e5c), HCScrypt (43 files, Lean v4.33.1), HCSUDA (563 files, HEAD b64deb0c) audited read-only. No prior HCSMath repo found (code search unverified).
- Python engine: 39/39 unittest pass. Lean 4.36.0 installed via elan; 13 core theorems kernel-checked, axiom audit clean (no sorryAx); Mathlib examples pending_verification.
- Prize tracker/open problems data written with sources; 2026 Riemann/Navier-Stokes/Yang-Mills/Beal claims marked claimed/unverified.
- Publication artifact HCSMATH-2026-0001 integrated; manifest generated.

## 2026-12-15T11:47:36Z — Wave 5 endless-work round

- Decision (TimFromHCS authorization 2026-12-15, decide autonomously): MIT final; first target elementary corpus, no novelty claimed.
- Lean Wave5.lean: 20 theorems, exit 0, axiom audit clean, total 33 kernel-checked.
- Translator Sum node, status_page.py; Python 57/57 tests.
- Literature 5 entries claimed/unverified; experiments Collatz/Goldbach bounded negative, Euler counterexample n=40.
- Artifact HCSMATH-2026-0002. GitHub repo created public empty; snapshot push follows.

## Publication push attempt 2026-12-15T11:48:24Z
- Repo https://github.com/timfromhcs/HCSMath-Research-Engine public, confirmed empty (branches [], commits 409 empty).
- Snapshot push (61 files, main) approved but failed twice: `403 Resource not accessible by integration` on POST git/trees — Muse GitHub App has no write access to this new repo (not in App repository selection).
- Side effect of initialization: remote main now has Initial commit c6e36f26a64b5d0b688a5641ddac92e516190dca with empty README.md. No snapshot files pushed, no sync record advanced.
- Next: Tim adds HCSMath-Research-Engine to Muse GitHub App repository selection, then re-run snapshot push (README replacement intended). CI cannot run until push succeeds.

## 2026-12-15T11:51:51Z — Snapshot push SUCCESS

- TimFromHCS confirmed App access to all repos. Push diagnosis:
  single-file write OK, full 61-file snapshot 403, 59-file snapshot
  without `.github/workflows/*` OK — App lacks `workflows` permission.
- Remote main: `dc118a2e7e662828d144ac6716217328962d3d76` (59 files),
  README `e97ff98`, STATUS `f9c1691`, initial `c6e36f2`.
  Verified by reading back README.md, VERIFIED_RESULTS.md,
  lean/HCSMath/Wave5.lean from GitHub.
- CI: no runs (workflows not on remote). Next: TimFromHCS adds the
  two workflow files via web UI or grants workflows permission;
  then CI validates Mathlib pin.

## 2026-12-15 Wave6 / auto-release
CI green incl Mathlib lake build (run 49534107621). GitHub-write
connector verified timfromhcs. Auto-release v0.1.0 system built.
Wave6 +12 kernel-checked theorems, Python 64/64.

## 2026-12-15T12:05:40Z — Wave 7
Concurrency groups in ci/auto-release workflows; Mathlib axiom
readout from CI log job 152505765848 (no placeholder axiom, 4
theorems formally_verified); Wave7 +14 kernel-checked core
theorems (59 core, 63 total); translator >=/> canonicalisation,
Python 69/69; artifact HCSMATH-2026-0004; VERSION 0.1.1.
Failures: pow_two/pow_succ unknown in core Lean (Mathlib names),
fixed with Nat.pow_succ/Nat.pow_one; NL variable 'a' collided
with article guard in test, renamed to n/m.

## 2026-12-15T12:10:14Z — Wave 8
Wave7 CI success (49536186078), v0.1.1 released 12:08:17Z.
Wave8 +12 kernel-checked core theorems (min/max, sub, pow,
list/bool/int, dvd, mod_lt), axiom audit clean, corpus 75 total;
artifact HCSMATH-2026-0005; VERSION 0.1.2. No failures.

## 2026-12-15T12:13:02Z — Wave 9
Wave9 +12 kernel-checked core theorems (le_add, add_assoc,
distributivity, list length/reverse, Bool or_false, Int add_neg,
div_le_self), axiom audit clean, corpus 87 total; artifact
HCSMATH-2026-0006; VERSION unchanged 0.1.2. No failures
(first test run without PYTHONPATH=src was a harness error,
69/69 with correct PYTHONPATH).

## 2026-12-15T12:17:28Z — Wave 10
Wave10 +12 kernel-checked core theorems (sub, add_eq_zero,
le_antisymm, lt_irrefl, succ_add/add_succ, list map_id/append_nil,
Bool and_true, Int neg_neg, dvd_add), axiom audit clean, corpus
99 total; artifact HCSMATH-2026-0007; VERSION unchanged 0.1.2.
No failures.

## 2026-12-15T12:20:50Z — Wave 11
Wave11 +12 kernel-checked core theorems (eq_zero_of_not_pos,
pos_of_ne_zero, add_lt_add_left, min/max/gcd comm, Bool not_not/
and_self, Option map_id/map_some, Prod fst_snd, Int add_comm),
axiom audit clean (propext/Quot.sound or none), corpus 111 total
(100 milestone); artifact HCSMATH-2026-0008; VERSION 0.1.3.
Python 69/69. No failures.

## 2026-12-15T12:24:57Z — Wave 12
Wave12 +12 kernel-checked core theorems (le/lt trans,
add_le_add_left, min_le_right, le_max_right, gcd_dvd_left,
Bool or_self/and_false, Option getD_some/isSome_some,
Int mul_comm/sub_add_cancel), axiom audit clean
(propext/Quot.sound or none), corpus 123 total;
artifact HCSMATH-2026-0009; VERSION unchanged 0.1.3.
Python 69/69. No failures.

## 2026-12-15T12:28:07Z — Wave 13
Wave13 +12 kernel-checked core theorems (le_of_lt,
add_lt_add_right, lt_add_one, max_le, gcd_dvd_right, Bool
or_true/and_comm, List length_singleton, Option
getD_none/isNone_none, Int add_assoc/mul_one), axiom audit clean
(propext/Quot.sound or none), corpus 135 total;
artifact HCSMATH-2026-0010; VERSION unchanged 0.1.3.
Python 69/69. No failures.

## 2026-12-15T12:30:13Z — Wave14 big problems / graphics / Gegenprofil
Big-problem scan with sources (2026 claims claimed/unverified, no
award), SVG graphics from real data, DE/EN proof explanations,
neutral adversarial profile without oracle, Wave14 +12 kernel-checked
partial lemmas, corpus 147, Python 77/77, VERSION 0.2.0,
artifact HCSMATH-2026-0011. Wave13/0010 had been completed by the
3-minute cron first; not overwritten.

## 2026-12-15 — Lead: AM-GM two-variable formalization target

Source statement (verbatim, checked 2026-12-15):
"Let a and b be positive real numbers. Show that a/b + b/a >= 2."
Source: Brilliant.org wiki, "Applying the Arithmetic Mean Geometric
Mean Inequality",
https://brilliant.org/wiki/applying-the-arithmetic-mean-geometric-mean/
(Direct Application section; proof there sets x=a/b, y=b/a in AM-GM).

Second statement (same page, cross-multiplied core): for a, b positive
reals, (a+b)^2 >= 4ab. Formalized over all reals (stronger), since the
proof via (a-b)^2 >= 0 needs no positivity.

Translation choices: reals as `Real` (ℝ) with strict positivity
hypotheses 0 < a, 0 < b for the ratio form (division definedness);
squared form stated for all reals. Formalized in
lean/HCSMath/AmGm.lean following docs/PROOF_DOCUMENTATION.md.
Status at writing: pending_verification until CI kernel check;
no novelty claimed (classical textbook inequalities).

Addendum same day, same Brilliant page (verbatim, checked 2026-12-15):
"Show that (1+a2)(1+b2) >= 4ab for positive reals a,b" and Additional
Problem 2: "Let a, b and c be positive real numbers. Show that
1/a + 1/b >= 4/(a+b)." Formalized in AmGm.lean as
four_mul_le_one_add_sq_mul (all reals, stronger) and
four_div_le_inv_add_inv (positive reals). Translation choices as above.

Addendum 2 (same day): three-variable product form
(a+b)(b+c)(c+a) >= 8abc for positive reals and
(1+a^2)(1+b^2) >= (a+b)^2 for all reals, formalized as
eight_mul_le_prod_add and add_sq_le_one_add_sq_mul in AmGm.lean.
Same Brilliant AM-GM page is the source context (pairwise AM-GM
multiplied cyclically); the second follows from the square
(a*b-1)^2 identity. No novelty claimed.

Addendum 3 (same day): Titu's lemma general statement, verbatim
checked 2026-12-15 on Brilliant "Titu's Lemma" page: for positive
reals a1..an and b1..bn, sum a_i^2/b_i >= (sum a_i)^2/(sum b_i).
Formalized here only as the n=2 specialization
sq_div_add_sq_div_ge in AmGm.lean (a,b real; x,y positive).
The general n-term statement is NOT claimed. Source:
https://brilliant.org/wiki/titus-lemma/

Addendum 4 (same day): Nesbitt's inequality, verbatim from the same
Brilliant Titu's Lemma page (checked 2026-12-15): "Let a,b,c in R+.
Show that a/(b+c) + b/(a+c) + c/(b+a) >= 3/2." Formalized as
nesbitt in AmGm.lean (denominator order b+c, c+a, a+b — same terms).
Proof route on that page: Engel form on a^2/(a(b+c)) etc., then
(a+b+c)^2 >= 3(ab+bc+ca) via pairwise squared differences.
The three-term Engel form sq_div_add_sq_div_add_sq_div_ge is proved
by applying the two-term form twice (no n-term claim).

Addendum 5 (same day): the classical two-variable AM-GM itself,
from the Brilliant AM-GM page checked 2026-12-15: for non-negative
values, (x+y)/2 >= sqrt(xy). Formalized as
geom_mean_le_arith_mean_two in AmGm.lean (a,b >= 0 reals), derived
from the squared form applied to sqrt a, sqrt b. No novelty claimed.

Addendum 6 (same day): Cauchy-Schwarz two-term case, verbatim from
Brilliant "Cauchy-Schwarz Inequality" (checked 2026-12-15):
"(a2+b2)(c2+d2) >= (ac+bd)2. This easily follows from the
Fibonacci-Brahmagupta identity (a2+b2)(c2+d2) = (ac+bd)2 + (ad-bc)2."
Formalized as cauchy_schwarz_two in AmGm.lean. The general
finite-sum Cauchy-Schwarz statement on that page is NOT claimed.
Source: https://brilliant.org/wiki/cauchy-schwarz-inequality/

Addendum 7 (same day): three-term Cauchy-Schwarz, verbatim from the
same page: "The case of 3 terms states that (a2+b2+c2)(d2+e2+f2) >=
(ad+be+cf)2." Formalized as cauchy_schwarz_three (Lagrange identity
for n=3). Also formalized the AM-GM equality characterization
geom_mean_eq_arith_iff (sqrt(ab) = (a+b)/2 iff a = b, a,b >= 0) as a
derived corollary of geom_mean_le_arith_mean_two's proof ingredient;
general finite-sum forms NOT claimed.

Addendum 8 (same day): quadratic mean dominates arithmetic mean
for two reals, formalized as arith_le_quadratic_mean_two in
AmGm.lean. Classical mean inequalities family (same Brilliant
AM-GM/Cauchy-Schwarz context checked 2026-12-15); proof by the
squared comparison ((a+b)/2)^2 <= (a^2+b^2)/2 via (a-b)^2 >= 0.
Derived here directly, not presented as a verbatim quote.

Addendum 9 (same day): triangle inequality for two-term vectors,
from the Brilliant Cauchy-Schwarz page checked 2026-12-15, which
states the general form sqrt(sum a_i^2) + sqrt(sum b_i^2) >=
sqrt(sum (a_i+b_i)^2) and notes squaring reduces it to
Cauchy-Schwarz. Formalized as sqrt_add_sqrt_ge_sqrt_add_two
(n=2 specialization) in AmGm.lean using cauchy_schwarz_two.
General inner-product form NOT claimed.

## 2026-12-15 — Helper: Imo2010P4 fidelity-first slice (statement only)

Signed Lead assignment (Issue #1 comment 7736405064, PGP VALIDSIG
6638 3BE7 535A 832B 63C7 7495 BB69 BC39 09DB 9B64 verified exact).
Correction first: Imo2010P4 is **geometry**, not combinatorics —
the Runde-B draft in `research/COMPFILES_TARGETS.md` misclassified
it; the process/box problem of IMO 2010 is Problem 5. No process
or state model is needed.

Source statement (verbatim, official IMO 2010 English paper,
Day 2, Thursday July 8 2010; accessed 2026-12-15):
"Problem 4. Let P be a point inside the triangle ABC. The lines AP,
BP and CP intersect the circumcircle Γ of triangle ABC again at the
points K, L and M respectively. The tangent to Γ at C intersects
the line AB at S. Suppose that SC = SP. Prove that MK = ML."
URL: https://dev.skoljka.org/media/documents/d936dfd2-3ac8-4523-a1dc-8dca9d973f3b/IMO-2010-problems-eng.pdf
(official-paper mirror; cross-checked 2026-12-15 against
Mathematics Magazine 83 (2010) 320–323, http://yisun.io/papers/imo2010.pdf,
and https://www.imo-register.org.uk/2010-report.html).
Wording discrepancy flagged: secondary compilations (Evan Chen,
https://web.evanchen.cc/exams/IMO-2010-notes.pdf, accessed
2026-12-15) restate it with "interior" and explicit `CA ≠ CB`;
the official paper says "inside" and omits `CA ≠ CB`, because the
existence of S already excludes the parallel case. Formalization
follows the official paper.

Formalized in `lean/HCSMath/Imo2010P4.lean` as the proposition
`HCSMath.Imo2010P4Statement` only — **no proof, no verified
claim**, pending CI kernel check of the statement file itself.
Choice: Mathlib (core Lean has no Euclidean geometry); points in
`EuclideanSpace ℝ (Fin 2)`, inside = interior of convex hull,
circumcircle via one shared equidistant centre O, second
intersections via collinearity + on-circle + distinctness, tangent
via the Pythagorean right-angle condition at C. Full translation
table and proof-strategy note (power of point S, similarity
SAP ~ SPB, key sub-angle identity ∠PAB + ∠PCB = ∠PBA + ∠PCA,
then equal arcs/chords MK = ML) are in the Lean file header.
Next step needs a Lead decision: directed-angle formalization in
Mathlib vs coordinate/complex model on the unit circle.

## 2026-12-15 — Helper: Imo2010P4 complex model (statement only)

Lead signed decision (Issue #1 comment 7736700707, VALIDSIG
6638...9B64 exact): coordinate/complex unit-circle model is the
primary proof route; directed angles are the fallback. This slice
adds `lean/HCSMath/Imo2010P4Complex.lean` with
`Imo2010P4ComplexStatement` (a, b, c on |z| = 1 pairwise distinct,
p strict barycentric interior, k/l/m second intersections via
real-parameter collinearity, s on line AB with tangent condition
Re((s - c) * conj c) = 0, |s - c| = |s - p| implies
|m - k| = |m - l|) and the power-of-point skeleton
`Imo2010P4PowerOfPoint` (|s - c|^2 = -t(1 - t)|b - a|^2 for
s = a + t(b - a), signed SA * SB). Statement only: no proof, no
verified claim, and equivalence with the Euclidean
`Imo2010P4Statement` is explicitly not claimed yet — that bridge
is its own later lemma. Derivation of the power identity
(tangency gives Re(s * conj c) = 1, so |s - c|^2 = |s|^2 - 1,
then expand |(1 - t)a + tb|^2) is in the Lean file header.

## 2026-12-15T13:50Z — Helper: Imo2010P4 power-of-point identity proved
(salvaged by Lead from helper branch commit 1007039, whose recount
parts were superseded by main's 170-count; log entry kept verbatim)
- Continuing Lead signed assignment 7736700707 (VALIDSIG
  6638...9B64), step 1 of the algebraic skeleton; claim comment
  7737028460, branch agent/helper-imo2010p4-power.
- `HCSMath.imo2010P4_power_of_point` proves the exact proposition
  `Imo2010P4PowerOfPoint`: for `s = a + t*(b-a)`, `t` real,
  `a,b,c` on the unit circle and tangency at `c`,
  `‖s-c‖^2 = -t*(1-t)*‖b-a‖^2` (signed SA*SB). Proof: coordinate
  expansion of squared norms + `linear_combination`
  (coefficients 1-t, t, -1, -2 for the unit-circle and tangency
  equations). No statement change.
- Evidence: CI run 49554979408, Lean job 152578988963 success
  (Lean 4.36.0, lake build), axiom audit
  [propext, Classical.choice, Quot.sound]. That run's Python jobs
  failed only on corpus recount 165 != 166; counts/graphics/
  VERIFIED_RESULTS updated in the follow-up commit on this branch.
- Not proved: `Imo2010P4ComplexStatement`, Euclidean equivalence
  bridge, IMO 2010 Problem 4 conclusion.

## 2026-12-15T14:06Z — Helper: Imo2010P4 second-intersection formula
- Lead signed decision 7737491290 (VALIDSIG
  6638 3BE7 535A 832B 63C7 7495 BB69 BC39 09DB 9B64 exact):
  k,l,m rational formulas first, no bridge yet; claim comment
  7737638789, branch agent/helper-imo2010p4-formulas from main
  5adb4f0 (corpus 171).
- `HCSMath.imo2010P4_second_intersection_formula` states/proves
  exact proposition `Imo2010P4SecondIntersectionFormula`: for
  `|a| = 1`, `p != a`, `k = (p-a)/(1-a*conj p)` has `|k| = 1`,
  satisfies chord equation `p + a*k*conj p = a + k`, and is the
  unique point satisfying it; cyclically for l, m (a := b, c).
  `k != a` not claimed (tangent case k = a, e.g. a = 1, p = 1+i);
  distinctness/interior and chord-to-collinearity conversion are
  later slices. Corpus recount 171 -> 172 (README + graphics).
- Evidence: CI 49562036933 all 4 jobs success (Lean job
  152604130152), axiom audit [propext, Classical.choice,
  Quot.sound]. Earlier attempts 49559392634/49560146075 failed
  on conjugate-injectivity/norm steps + recount incl.
  web/data.json; fixed by author, Lead review 7737839733 noted.
  (Evidence lines salvaged by Lead from helper branch 4560612;
  the branch's recount parts were superseded by main's 177.)
- Not proved: `Imo2010P4ComplexStatement`, Euclidean equivalence
  bridge, IMO 2010 Problem 4 conclusion.

## 2026-12-15T15:01Z — Helper: Imo2010P4 step-2(b) chord-uniqueness + factorization
(salvaged by Lead from agent/helper-imo2010p4-step2b; its recount
parts were superseded by main counts, this entry kept verbatim)
- Lead signed assignment 7738852320 (VALIDSIG
  6638 3BE7 535A 832B 63C7 7495 BB69 BC39 09DB 9B64 exact):
  step-2(b) full identity, incremental lemmas welcome, stop at
  largest clean intermediate + exact blocker if it explodes.
  Claim comment 7739083545, branch
  agent/helper-imo2010p4-step2b from main c6cd5be (corpus 181).
- Proved intermediate: `HCSMath.imo2010P4_second_intersection_unique`
  (exact `Imo2010P4SecondIntersectionUnique`): unit `a`, `k'`,
  `p != a`, real-parameter collinearity of `p` on line `a-k'`
  give chord equation `p + a*k'*conj p = a + k'`
  (linear_combination with `a*conj a = 1`, `k'*conj k' = 1`),
  hence `k' = (p-a)/(1-a*conj p)` by formula uniqueness;
  cyclically `l`, `m`. CI 49569617451 Lean job 152631272489
  success + sorry/admit audit success, axioms
  [propext, Classical.choice, Quot.sound]; first attempt
  49569004898 failed on rewrite order (hp before hconj),
  Python failure was recount 181 != 182 only.
- Symbolic exploration (sympy, NOT kernel evidence): with
  `q = conj p`, `conj k = (1-a*q)/(p-a)` etc., the numerator of
  `2*Re(m*conj k - m*conj l)` over the formula denominators
  factors as `(a-b)*(p*q-1)^2 * C` where
  `C = 2*a*b*c*q - a*b*p*q - a*b - a*c^2*q + a*p - b*c^2*q
  + b*p + c^2*p*q + c^2 - 2*c*p` is exactly (up to the
  denominator `a*b-c^2`) the SC=SP + tangency condition
  `2*Re(conj s * p) = p*q + 1` with
  `s = c*(2*a*b-c*(a+b))/(a*b-c^2)`,
  `conj s = (a+b-2*c)/(a*b-c^2)`. So the full identity reduces
  to deriving `C = 0` from the statement hypotheses
  (eliminating `s`, `t`; the case `a*b = c^2` is the parallel
  tangent case excluded by existence of `s`) plus clearing
  denominators `p-a`, `p-b`, `p-c`, `1-a*q`, `1-b*q`, `1-c*q`
  (nonzero from interior/`p` distinctness, still to formalize).
  That derivation is the exact remaining blocker/next slice;
  not forced in this round.
- Not proved: `||m-k|| = ||m-l||`, `Imo2010P4ComplexStatement`,
  Euclidean equivalence bridge, IMO 2010 Problem 4 conclusion.
