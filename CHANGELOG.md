# Changelog

Release line: v0.1.0 foundation, v0.1.x patches for fixes, v0.2.0
next research wave, v1.0.0 only after Mathlib CI green plus a stable
theorem corpus. Pre-releases are used while CI/Mathlib verification
is pending. Auto-release: `.github/workflows/auto-release.yml` plus
`scripts/auto_release.py` (dry-run by default). A release is created
only when the version in `VERSION` has no existing tag and CI is
green; no release spam per commit.

## v3.18.1 - 2026-12-30

- Documentation reconciliation release (V24 active masterplan): plan chain
  prose reconciled in AGENTS.md/ROADMAP.md/README.md/research/INDEX.md
  (V24 active, V23 adopted-then-superseded, V22/V21 historical). Hard rules
  unchanged.
- Release/platform statements verified against GitHub: latest published
  release v3.18.0 (2026-12-27T21:48:26Z), `verify_release.py` exit 0 with
  8 assets, checksums and SLSA attestations ok; platform matrix updated.
- Corpus counts refreshed: 656 live Lean declarations (freeze v37 pins 535),
  1164 Python test methods; same-day Erdős–Szekeres contradictions marked
  SUPERSEDED in STATUS.md/VERIFIED_RESULTS.md.
- New research notes: FRESHNESS_REVIEW, DISPOSITION_REVIEW (122 files),
  FIDELITY_NOTES (Erdős #373 statement fidelity, IMO 2010 P4 audit pending,
  solved-count 7 vs 6), V23_DOC_DEBT_CLOSED/COMPLETE, AUDITOR_BRIEFING for
  owner sign-off. No mathematical claims or lean/ sources changed.

## v3.18.0 - 2026-12-27

- Complete masterplan adopted: [AGENT_PLAN_V23_ADDENDUM_2026-12-27.md] with
  canonical gates G1–G84 (V22 G1–G72 plus G73–G84), queue Q-V24-0..20, the
  autonomous endless loop, and the reminder-only 2-minute ping. No V24 until
  this plan's exit criteria pass or are explicitly blocked.
- README/CHANGELOG current-state and GitHub-best-practice pass: v3.18.0
  pointer, repository health, documentation map, security, open-problem and
  compute limits, Pages live / Vercel human-gated.
- Canonical gate registry: V23 G49–G60 folded into G73–G84 to remove
  duplicate numbers; G1–G72 are not renumbered.
- Baseline reconciled: main `e8f1734`, v3.17.0 published
  2026-12-26T16:05:19Z, 656 declarations / 1131 tests, Lean 4.37.1,
  freeze v37 active + v38 candidate (656, not active).
- Lean 4.37.1 adoption (Q-V21-4) consolidated; paranoid lane
  budget-blocked (3 attempts, no checker rejection); actions/cache v6.1.0,
  toolchain timeout 120 s, REPL 4.37-series pin, freeze v38 candidate.

## v3.17.0 - 2026-12-26

- Deterministic theorem searcher hardening (v23-15 build slice):
  `append_report_log(report, report_log)` — an append-only JSONL persistence
  helper. Serializes via `report_to_dict` (schema v1), appends one JSONL
  line in append mode (existing content never truncated/overwritten); each
  line is exactly what `report_from_dict` accepts (lossless restore).
  Fail-closed: schema violations raise `ValueError` before any write.
  Purely additive: kernel-only acceptance and honest labels unchanged.
  13 new regression tests; test-method count 1118 -> 1131.
- Erdős #153 finite checks extended (v23-15 theorem slice): 8 additional
  zero-axiom declarations in `lean/HCSMath/Erdos153Gap.lean` for Sidon sets
  {1,3,8,14} (sumSqGaps=100) and {2,5,7,14} (sumSqGaps=88), all proved by
  `decide`, `#print axioms`: "does not depend on any axioms" on all 110
  module theorems. Corpus now 656 declarations; full conjecture remains
  OPEN. (Candidate set {1,3,15} was rejected pre-verification: not
  Sidon, 1+15 = 8+8.)
- Release notes: v3.16.0 section completed with live `gh` evidence after
  publication (published 2026-12-26T15:47:19Z on `0361080…`).

## v3.16.0 - 2026-12-26

- Deterministic theorem searcher hardening (v23-14 build slice):
  `filter_attempts(attempt_log, outcome=None, tactic=None, source=None,
  limit=DEFAULT_FILTER_LIMIT, offset=0)` — a bounded read-only query/filter
  over the JSONL attempt log. Corrupt lines skipped/counted via
  `read_attempts_tolerant`; `total_matching` reports the full match count
  before limiting; the source log is never modified; fail-closed parameter
  validation (`limit` in 1..`MAX_FILTER_LIMIT`, `offset` non-negative,
  criteria str-or-None). Purely additive: kernel-only acceptance, honest
  labels and fail-closed behavior unchanged. 17 new regression tests;
  test-method count 1101 -> 1118.
- Erdős #153 finite checks extended (v23-14 theorem slice): 8 additional
  zero-axiom declarations in `lean/HCSMath/Erdos153Gap.lean` for Sidon sets
  {1,2,4,17} (sumSqGaps=282) and {2,4,9,13} (sumSqGaps=62), all proved by
  `decide`, `#print axioms`: "does not depend on any axioms". Corpus now
  648 declarations; full conjecture remains OPEN. (Candidate set
  {1,5,9,14} was rejected pre-verification: not Sidon, 1+9 = 5+5.)
- Release notes: v3.15.0 section completed with live `gh` evidence after
  publication (published 2026-12-26T15:29:35Z on `1350ea3…`).

- Deterministic theorem searcher hardening (v23-14 build slice):
  `filter_attempts(attempt_log, outcome=None, tactic=None, source=None,
  limit=DEFAULT_FILTER_LIMIT, offset=0)` — a bounded read-only query/filter
  over the JSONL attempt log by optional `outcome`/`tactic`/`source`
  criteria with `limit`/`offset` pagination. Corrupt lines are skipped and
  counted via the tolerant reader; `total_matching` reports the full match
  count honestly before limiting; the source log is never modified.
  Fail-closed parameter validation (`limit` in 1..`MAX_FILTER_LIMIT`,
  `offset` non-negative int, criteria str-or-None). Purely additive:
  kernel-only acceptance, `none_within_bound` labels and fail-closed
  behavior unchanged. 17 new regression tests; test-method count
  1101 -> 1118.

## v3.15.0 - 2026-12-26

- Deterministic theorem searcher hardening (v23-13 build slice):
  `candidate_ladder(text, parser="lean")` — a pure introspection helper
  that lists the canonical (ordered + deduplicated) candidate ladder of a
  statement (dicts with exactly `rank`/`origin`/`tactic`/`detail`) WITHOUT
  executing any kernel check, counterexample search or fidelity check.
  Fail-closed by construction: no `kernel_check` parameter exists, unknown
  origins get fallback rank 99, parse errors raise `ValueError`. Ladder
  construction shared with `search_statement` via the new
  `_canonical_ladder` helper (pure refactor, no semantic change). 14 new
  regression tests; test-method count 1087 -> 1101. Kernel-only acceptance
  and honest labels unchanged.
- Erdős #153 finite checks extended (v23-13 theorem slice): 8 additional
  zero-axiom declarations in `lean/HCSMath/Erdos153Gap.lean` for Sidon sets
  {1,4,10,14} (sumSqGaps=82) and {2,3,10,13} (sumSqGaps=78), all proved by
  `decide`, `#print axioms`: "does not depend on any axioms" on all 94
  module theorems. Corpus now 640 declarations; full conjecture remains
  OPEN.
- Release notes: v3.14.0 section completed with live `gh` evidence after
  publication (published 2026-12-26T15:12:36Z on `d7ce167…`).

- Deterministic theorem searcher hardening (v23-13 build slice):
  `candidate_ladder` — a pure candidate-ladder introspection helper that
  lists the canonical (ordered + deduplicated) candidate ladder of a
  statement (origins, ladder ranks, tactics, details) WITHOUT executing
  any kernel check and without running the bounded counterexample search
  or fidelity check. Fail-closed by construction: no `kernel_check`
  parameter exists, unknown origins get the fallback rank 99, and parse
  errors raise `ValueError`. The ladder construction is shared with
  `search_statement` via the new `_canonical_ladder` helper (no semantic
  change). Kernel-only acceptance, `none_within_bound` labels and
  fail-closed behavior unchanged. 14 new regression tests; test-method
  count 1087 -> 1101.

## v3.14.0 - 2026-12-26

- Deterministic theorem searcher hardening (v23-12 build slice):
  schema-versioned `SearchReport` export/serialization —
  `REPORT_SCHEMA_VERSION = 1` plus `report_to_dict` / `report_from_dict`
  with strict fail-closed validation on both sides (exact key sets, types,
  ranges, status enum, `kernel_metrics` counter invariants and
  candidate-label/metrics consistency; any violation raises `ValueError`,
  and `to_dict` never emits a payload `from_dict` would reject). Purely
  additive: kernel-only acceptance, honest labels and fail-closed behavior
  unchanged. 21 new regression tests; test-method count 1066 -> 1087.
- Erdős #153 finite checks extended (v23-12 theorem slice): 8 additional
  zero-axiom declarations in `lean/HCSMath/Erdos153Gap.lean` for Sidon sets
  {2,5,6,12} (sumSqGaps=66) and {1,2,14,17} (sumSqGaps=228), all proved by
  `decide`, `#print axioms`: "does not depend on any axioms". Corpus now
  632 declarations; full conjecture remains OPEN. (Candidate set
  {1,3,12,14} was rejected pre-verification: not Sidon, 1+14 = 3+12.)
- Release notes: v3.13.0 section completed with live `gh` evidence after
  publication; v3.12.0 status block cleaned up.

- Deterministic theorem searcher hardening (v23-12 build slice):
  `report_to_dict`/`report_from_dict` — a bounded, schema-versioned
  (`REPORT_SCHEMA_VERSION = 1`) JSON-safe export/restore helper for
  `SearchReport` with strict fail-closed validation on both sides
  (structure, types, ranges, `kernel_metrics` counter invariants and
  candidate-label consistency; any violation raises `ValueError`,
  never guessed). Honest labels preserved verbatim: `formally_verified`
  only via an injected kernel check, `none_within_bound` != proof,
  metrics are measurements only. Kernel-only acceptance, the
  `none_within_bound` label and fail-closed behavior unchanged.
  21 new regression tests; test-method count 1066 -> 1087.

## v3.13.0 - 2026-12-26

- Deterministic theorem searcher hardening (v23-11 build slice):
  `compact_attempt_log` — a bounded attempt-log compaction helper that keeps
  only the most recent N valid JSONL records, counts dropped records honestly,
  skips corrupt lines tolerantly and never modifies the source log in place
  (writes to a separate `out_path`). Fail-closed `keep` validation
  (positive int in 1..`MAX_COMPACTION_KEEP`). Honest labels preserved:
  closed != kernel-verified, `none_within_bound` != proof. 10 new regression
  tests; test-method count 1056 -> 1066. Kernel-only acceptance unchanged.
- Erdős #153 finite checks extended (v23-11 theorem slice): 8 additional
  zero-axiom declarations in `lean/HCSMath/Erdos153Gap.lean` for Sidon sets
  {1,2,13,16} (sumSqGaps=190) and {2,3,8,11} (sumSqGaps=46), all proved by
  `decide`, `#print axioms`: "does not depend on any axioms" on all 78
  module theorems. Corpus now 624 declarations; full conjecture remains OPEN.
- Release notes: v3.12.0 section completed with live `gh` evidence after
  publication (publishedAt, CI/Auto Release run ids, 8 assets,
  `verify_release.py` exit 0).

## v3.12.0 - 2026-12-26

- Deterministic theorem searcher hardening (v23-10 slice): bounded
  kernel-check metrics on `SearchReport.kernel_metrics` — measurement
  counters `total` / `attempted` / `skipped_not_attempted` / `accepted` /
  `rejected` / `error` / `not_checked` over the canonical (ordered +
  deduplicated) candidate ladder. Pure measurements, never proof:
  kernel-only acceptance, the `none_within_bound` label and fail-closed
  behavior (budget, timeout/error, no-checker) are unchanged.
  Invariants: with a kernel check `total == attempted +
  skipped_not_attempted` and `attempted == accepted + rejected + error`;
  without one `total == not_checked`; no candidates generated means all
  zeros. 18 new regression tests (budget boundaries, dedup-before-budget
  interaction, timeout vs rejection split, corrupt JSONL tolerance,
  metric invariants); test-method count 1038 -> 1056.
- Erdős #153 finite checks extended: 8 additional zero-axiom declarations in
  `lean/HCSMath/Erdos153Gap.lean` for Sidon sets {1,2,12,15} and {2,4,5,9}
  (including Sidon-membership proofs). Corpus now 616 declarations; full
  conjecture remains OPEN.
- Release notes extended with the v3.11.0 section, live-verified via `gh`.

## v3.11.0 - 2026-12-26

- Deterministic theorem searcher hardening (v23-9 slice): bounded
  candidate budget per statement (`search_statement` gains
  `candidate_budget`, default `DEFAULT_CANDIDATE_BUDGET = 8`, hard clamp
  `MAX_CANDIDATE_BUDGET = 100`). After the canonical ordering and
  deduplication, at most the first `candidate_budget` candidates are
  kernel-checked; further candidates are labeled
  `kernel_checked: "not_attempted"` and are neither checked nor logged
  as attempts. The budget changes no verification semantics:
  kernel-only acceptance, fail-closed behavior and the
  `none_within_bound` label are unchanged; a candidate beyond the
  budget can never be accepted. 12 new regression tests (bounded
  kernel-check calls, budget 0, dedup-before-budget interaction,
  canonical checked prefix under shuffled ladder yields, skipped
  candidate can never be accepted, budget validation, attempt-log
  exclusion); test-method count 1026 -> 1038.
- Erdős #153 finite checks extended: 8 additional zero-axiom declarations in
  `lean/HCSMath/Erdos153Gap.lean` for Sidon sets {2,3,7,9} and {1,6,7,10}
  (including Sidon-membership proofs). Corpus now 608 declarations; full
  conjecture remains OPEN.
- Release notes extended with the v3.10.0 section, live-verified via `gh`.

## v3.10.0 - 2026-12-26

- Deterministic theorem searcher: stable candidate ordering
  (`order_candidates` sorts the ladder by ladder rank, origin, tactic and
  detail; generic `decide` rank 0 before the omega equation/inequality
  steps, unknown origins sort last fail-closed). Sorting happens before
  deduplication so the lowest-origin candidate wins. Kernel-only acceptance
  and `none_within_bound` labels unchanged; 8 new regression tests;
  test-method count 1018 -> 1026.
- Erdős #153 finite checks extended: 8 additional zero-axiom declarations in
  `lean/HCSMath/Erdos153Gap.lean` for Sidon sets {1,2,10,13} and {1,4,8,13}
  (including Sidon-membership proofs). Corpus now 600 declarations; full
  conjecture remains OPEN.
- Release notes extended with the v3.9.0 section, live-verified via `gh`.

## v3.9.0 - 2026-12-26

- Deterministic theorem searcher hardening (v23-7 slice): candidate
  deduplication (`deduplicate_candidates` — same `(tactic, detail)` appears
  at most once in the ladder, first occurrence wins) plus dedup measurement
  fields (`unique_tactic_detail`, `duplicate_records`) in the bounded
  `summarize_attempts` helper; duplicates are counted, never merged, and
  kernel-only acceptance / `none_within_bound` labels are unchanged.
  11 new regression tests (dedup, cap, corrupt JSONL, kernel
  timeout/refusal); test-method count 1007 -> 1018.
- Erdős #153 finite checks extended: 8 additional zero-axiom declarations in
  `lean/HCSMath/Erdos153Gap.lean` for Sidon sets {1,2,8,12} and {1,3,6,10}
  (including Sidon-membership proofs). Corpus now 592 declarations; full
  conjecture remains OPEN.
- Release notes extended with the v3.8.0 section, live-verified via `gh`.

## v3.8.0 - 2026-12-26

- Deterministic theorem searcher: new candidate step for closed linear Nat
  inequalities (`closed_linear_nat_ineq_candidates` emits an `omega`
  candidate for closed `Le` statements over linear Nat expressions; `≥` is
  canonicalized by swapping sides, strict `<` is excluded fail-closed).
  Acceptance remains exclusively via the injected Lean-kernel check;
  `none_within_bound` stays labelled "not a proof". 16 new regression tests;
  test-method count 991 -> 1007.
- Erdős #153 finite checks extended: 8 additional zero-axiom declarations in
  `lean/HCSMath/Erdos153Gap.lean` for Sidon sets {1,2,8,11} and {1,5,6,8}
  (including Sidon-membership proofs). Corpus now 584 declarations; full
  conjecture remains OPEN.
- Release notes extended with v3.6.0/v3.7.0 sections, live-verified via
  `gh` (run ids, releases, 8 assets each).

## v3.7.0 - 2026-12-26

- Deterministic theorem searcher: new candidate step for closed linear Nat
  equations (`closed_linear_nat_eq_candidates` emits an `omega` candidate for
  closed `Eq` statements over linear Nat expressions). Acceptance remains
  exclusively via the injected Lean-kernel check; `none_within_bound` stays
  labelled "not a proof"; fail-closed when omega is unavailable. 13 new
  regression tests; four existing tests updated for the two-candidate
  (decide + omega) behaviour. Test-method count 978 -> 991.
- Erdős #153 finite checks extended: 8 additional zero-axiom declarations in
  `lean/HCSMath/Erdos153Gap.lean` for Sidon sets {1,2,7,10} and {1,4,6,10}
  (including Sidon-membership proofs). Corpus now 576 declarations; full
  conjecture remains OPEN.
- Prioritized next-queue plan receipt with blockers and owner decisions
  (`research/NEXT_QUEUE_PLAN_V23_2026-12-26.md`), plan-only.

## v3.6.0 - 2026-12-26

- Deterministic theorem searcher hardening: bounded `summarize_attempts`
  JSONL summary (counts by outcome/tactic, `records_dropped`, tolerant
  corrupt-line handling, honest labels) and fail-closed kernel-check
  exceptions/timeouts (attempt logged as `error`, candidate unverified).
  Kernel-only acceptance and `none_within_bound` labels unchanged; 8 new
  regression tests; test-method count 970 -> 978.
- Erdős #153 finite checks extended: 8 additional zero-axiom declarations in
  `lean/HCSMath/Erdos153Gap.lean` for Sidon sets {1,2,6,9} and {1,3,4,9}
  (including Sidon-membership proofs). Corpus now 568 declarations; full
  conjecture remains OPEN.
- Evidence-based release notes for v3.3.0–v3.5.0
  (`research/RELEASE_NOTES_V23_2026-12-26.md`) with live-verified run ids,
  releases and asset counts.

## v3.5.0 - 2026-12-26

- Bounded deterministic local theorem searcher (compute addendum §3
  slice): new stdlib-only `src/hcsmath/theorem_search.py` with exact
  statement records, bounded numeric search, a deterministic candidate
  ladder (`by decide` only for closed quantifier-free decidable statements),
  and an optional injected Lean-kernel check as the only acceptance path.
  `none_within_bound` remains labelled "not a proof"; no models/LLMs and no
  new dependencies. 22 regression tests; test-method count 948 -> 970.
- Erdős #153 finite checks extended: 8 additional kernel-checked declarations
  in `lean/HCSMath/Erdos153Gap.lean` for Sidon sets {1,2,5,11} and {1,3,7,8}
  (including Sidon-membership proofs), again with **zero axioms**. Corpus now
  560 declarations; full conjecture remains OPEN.
- Documentation: evidence-based update proposal for the five reconciliation
  blockers (`research/DOC_RECONCILIATION_UPDATE_2026-12-26.md`) plus
  `research/INDEX.md` disposition entries. No mathematical status changed.

## v3.4.0 - 2026-12-26

- Q-V23-13: machine-checkable Lean replay exclusions —
  `lean/replay_exclusions.txt`, fail-closed
  `scripts/check_lean_replay_exclusions.py` (every `lean/HCSMath/` module is
  replayed XOR excluded with a factual reason), 24 regression tests, wired
  into `check_change.py` shared checks. Test-method count 924 -> 948.
  Replay-list drift (Wave16/17/18 and new core-only modules) is recorded as
  excluded-pending-measurement; adding modules to the CI replay list remains
  a separate CI decision.
- Erdős #153 finite gap-sum checks: six kernel-checked declarations in
  `lean/HCSMath/Erdos153Gap.lean`, proved by `decide` with **zero axioms**
  (finite facts for Sidon sets {1,2,5,10} and {1,2,4,8,13}). Full conjecture
  remains OPEN; corpus now 552 declarations.
- Q-V23-9: plan-only coverage/type-check evaluation receipt with measured
  local evidence (no coverage/type-check CI jobs exist; prioritized
  recommendations P1-P3, no workflow changes).

## v3.3.0 - 2026-12-26

- SO-RSI LoopRunner integration: optional `attempt_log`, per-iteration
  `so_rsi` snapshots, `--attempt-log` CLI in `loop_once`/`__main__`, and
  checkpoint/recover persistence with integration tests.
- Q-V23-10: checkpoints now persist circuit-breaker state
  (`stage_failures`/`blocked_stages`/`max_stage_failures`); `recover` raises
  a clear `ValueError` on missing/corrupt checkpoints; `loop_once --resume`
  loads and writes checkpoints; SO-RSI snapshots cap detector input at
  `MAX_RECORDS` and report `records_dropped`; `loop_once` exits non-zero on
  `blocked` stages. Test-method count 922 -> 924.
- CI hardening: `check_freshness.py` wired into shared checks (Q-V23-3),
  new `reallean-tests` lane with pinned elan/toolchain and lake warm-up
  (Q-V23-4), fail-closed workflow YAML validation (Q-V23-5), dependency
  pins + Dependabot for actions/pip/npm (Q-V23-6), Pages `workflow_run`
  CI gate (Q-V23-7), toolchain/manifest pin derivation (Q-V23-8).
- Rust workspace `hcsmath-core` with SO-RSI parity tests (Q-V23-11) and
  `research/INDEX.md` disposition backlog (Q-V23-2).
- Erdős #153 sub-lemma: three kernel-checked declarations in
  `lean/HCSMath/Erdos153.lean` (pair-count identity; axioms propext +
  Quot.sound only). Full conjecture remains OPEN; corpus now 546
  declarations.
- Documentation/plan reconciliation, dLLM gate fixed after deep research,
  bounded CPU LoRA smoke-training receipt (toy scale, not promoted), and
  Q-V23-12 plan-only PR-scoped Lake-cache experiment receipt.
- CI release fixes: Lean subprocesses in `kernel_check.py`/`kernel.py` no
  longer use `RLIMIT_AS` on POSIX (the 4 GiB address-space cap killed valid
  Lean runs in CI; wall-clock timeout + sanitized env retained), and the
  README release-pointer test derives the expected version from `VERSION`
  instead of a hardcoded string.
- Auto-release race guard (v3.2.0 incident): stale `workflow_run` events
  whose CI-tested `head_sha` is older than the run's `github.sha` are
  skipped cleanly.
- Q-V21-6: GitHub hardening verification receipt
  (`research/GITHUB_HARDENING_STATUS_2026-12-26.md`): secret scanning and
  push protection enabled; Dependabot/CodeQL/rulesets owner clicks
  documented; open secret-scanning alerts = 0.

## v3.2.0 - 2026-12-26

- Wave 3 CSP tightening: no `'unsafe-inline'` in the deployed CSP —
  inline fallback script externalized to `web/fallback.js`, Observatory
  styles to `web/observatory.css`, regression gates in
  `tests/test_csp_tightening.py` + `web/check_dom.mjs`.
- P06 `CollatzAffine` adopted (SHWTY 2, Q-V20-12 candidate):
  `lean/HCSMath/CollatzAffine.lean` (+8 kernel-checked declarations on
  `CollatzPrefix`: halfStep parity/positivity, `iter_pos`,
  `parityPrefix_length`, `halfStep_shift_pow`, `iter_affine_shift`,
  `iter_27_example`), imported from `HCSMath.lean`; fidelity record
  `research/P06_collatz_affine_record.md`; local `lake build
  HCSMath.CollatzAffine` exit 0 (33.8 s, Lean 4.36.0), axioms only
  propext/Quot.sound or none; corpus 535 -> 543. Scope: affine identity
  only — Collatz remains OPEN, no termination/descent claim.
- F-H31 port (hunt26 follow-up from Q-V20-12 receipt): `tactic_search`
  validates its work parameters at the search boundary (`max_depth` 1–2,
  `budget` 1–256, `ladder` ≤ 32 entries, `timeout_s` (0, 600], bool
  rejected) — closes the direct-caller gap left when the API schema bounds
  were not enforced in `search.py`; regression test added; web mirror synced.
- Q-V20-12: cherry-pick inspection receipt
  (`research/BRANCH_DISPOSITION_Q-V20-12_2026-12-26.md`) for the 7 V19
  candidate branches: v10-draft/codex/rec109/rec110 superseded archive;
  P06 `CollatzAffine` and hunt26 F-H31 (`tactic_search` work-parameter
  clamps, still missing on main) are real candidates for their own
  verified slices; F-H36/F-H37 superseded; cache v6.1.0 stays audit-blocked.
- Q-V20-8: SPEC 8 PyPI release-security review — `docs/SPEC8_PYPI_CHECKLIST.md`
  (12-point checklist, human-config gaps listed: `pypi` environment reviewers,
  branch protection, PyPI trusted publisher, actions allow-list);
  `pypi-release.yml` tightened to SPEC 8 default `permissions: {}` with
  job-level grants (`build`: contents/actions read; `publish`: id-token only);
  local `twine check` PASSED for wheel+sdist. No publication (human-gated).
- Q-V20-5: MCP 2026-07-28 dual-era compatibility — `server/discover`
  (DiscoverResult with supportedVersions/capabilities/serverInfo/cache hints),
  per-request `_meta` protocolVersion/clientCapabilities validation
  (`-32022` UnsupportedProtocolVersionError, `-32602` missing params),
  `resultType: "complete"` + serverInfo `_meta` on modern results,
  `tools/list` caching hints; legacy 2025-11-25 responses unchanged
  (no `resultType` injected). 12 fixture tests + stdio probe suite
  (`tests/test_mcp_2026_07_28.py`), deltas documented in
  `docs/MCP_2026_07_28_COMPAT.md`.
- Q-V20-4: `so_rsi_report` registered as the 24th local tool (21st
  browser-safe read-only tool): SO-RSI anomaly diagnostics over
  caller-supplied attempt records with strict sanitize/bounds validation;
  tool-definition hash re-pinned, transport parity (CLI/HTTP/MCP/web)
  verified. Diagnostics only (`formally_verified: False`).
- Q-V20-1 (decision only): Lean 4.37.1 CI-spike plan recorded in
  `research/LEAN_4371_SPIKE_DECISION_2026-12-25.md`; no toolchain adoption yet.

## v3.1.0 - 2026-12-25

- Released: commit `2148837`, exact-SHA CI `51847196729` success, Auto
  Release `51847783038` success; GitHub `v3.1.0` published
  2026-12-25T21:07:00Z with all 8 expected assets;
  `verify_release.py v3.1.0` exit 0 (checksums + attestations OK).
  Wave17/18 Lean verified on pinned 4.36.0 in CI (535 declarations).
- Adopted `AGENT_PLAN_V19.md` as active masterplan (TimFromHCS, 2026-12-25;
  supersedes V17 execution order + uncommitted V18 draft): gates G1–G43,
  queue Q-V19-0..14, consolidated single 2-minute reminder-only backup ping,
  new `skills/hcsmath-endless-v19` protocol, tooling inventory in
  `research/TOOLING_EXPANSION_V19_2026-12-25.md` (no new external MCP/skills
  installed; G18/G30 pin+trust review required first).
- Q-V19-1: `git fetch --tags` — local tags were stale at v2.0.0.
- Clean-room computational workbench expansion (`formally_verified: False` on
  every result — never a Lean-kernel proof):
  - `src/hcsmath/cas.py`: exact univariate polynomials over `Q` (`Fraction`),
    canonical simplification (`symbolic_simplify`), exact indefinite/definite
    polynomial integration (`symbolic_integrate`), finite Taylor/Maclaurin
    series (`taylor_series`), polynomial analysis & rational/quadratic roots
    (`polynomial_info`), safeguarded Newton-Raphson + bisection root solver
    (`numeric_solve`), computational equivalence checking (`expression_equiv`),
    and offline WCAG-accessible SVG plot rendering (`render_plot_svg`).
  - `src/hcsmath/linalg.py`: exact rational linear algebra over `Q` via
    `matrix_ops` (`analyze`, `determinant`, `rref`, `inverse`, `transpose`,
    `add`, `sub`, `mul`, `solve` with unique/inconsistent/underdetermined
    classification).
  - `src/hcsmath/numtheory.py`: bounded elementary number theory via
    `number_theory` (`is_prime`, `factorize`, `divisors`, `totient`, `gcd_lcm`,
    `mod_pow`, `is_powerful`, `goldbach_pairs`, `collatz_orbit`).
  - `src/hcsmath/ui.py`: offline interactive CAS workbench with safe SVG curve
    preview plus quick tool-explorer presets for `matrix_ops` and
    `number_theory`.
  - Full parity across CLI/HTTP/MCP (**23 tools**) and the Pyodide web demo
    (**20 browser-safe read-only tools**). Tests expanded to **831** methods
    (`tests/test_cas_advanced.py`, `tests/test_linalg.py`,
    `tests/test_numtheory.py`).

- Q-V17-21/OQ-14: `agent doctor` now reports the repository `VERSION` as
  `version_file` with `version_file_match`; `version_match` also checks that
  repository version when available. This closes the editable-metadata drift
  diagnostic gap without creating a new release.
- OQ-15: enabled Ruff `UP` and `I` rules and applied pyupgrade/import-sorting
  fixes across `src`, `scripts`, `tests`, and the regenerated browser mirror.
  The `str, Enum` compatibility cases retain explicit `UP042` noqa comments.
- OQ-8: `spawn_kwargs()` now carries the wall-clock timeout, and the bounded
  proof-loop Lean checker uses sanitized environment plus resource limits.
  Standalone Lean keeps the 4 GiB RAM cap; the Mathlib lake-project path keeps
  timeout/env isolation without `RLIMIT_AS` because of olean mmap behavior.
- OQ-6: added a reproducible cross-process SQLite WAL benchmark. WAL measured
  faster under contention, but rollback remains the default because TheoremDB
  uses `:memory:` with `RLock` and no production multi-writer requirement is
  established. No runtime DB behavior changed.
- OQ-11: added a bounded manual mutation probe for translator/counterexample
  code with a version-aware JSON record for per-minor tracking. Four targeted
  mutants were caught (0/4 survival in this probe); no mutation-score gate was
  introduced.
- Q-V17-60: drafted `research/contracts/v6.0.0.md` as **DRAFT / NOT RELEASED**;
  no tag, release, or external publication was performed.
- Q-V17-55: independent read-only re-audit verified 25/25 manifest hashes and
  clean CI evidence; the packet remains **DRAFT / HUMAN REVIEW REQUIRED / NOT
  SUBMITTED**.
- Q-V17-60: added `research/V6_0_0_READINESS_2026-12-25.md` separating verified
  local evidence from open release blockers; v6.0.0 remains not released.
- Q-V17-50: interim log analysis recorded one historical nonzero exit
  (`NameError: IntLit`); current loop reproduction passes. The final 14-day
  report must include this event; no all-green claim is made.

## v3.0.1 - 2026-12-25

- Patch after SHWTY audit `8067000966`: reject oversized sum bounds before
  integer conversion and support negative-literal parse/format round-trips.
  Test count remains 785; no Lean or mathematical claim changes.
- Release commit `9d7c72411410bafb0eef81fddcf18df0216815fe`: CI `51790590120`,
  Packaging `51790590132`, Auto Release `51791123537` all succeeded. GitHub
  `v3.0.1` published at `2026-12-25T13:19:42Z` with all 8 expected assets;
  `verify_release.py` and the clean-clone release gate passed. PyPI upload
  remains pending human Trusted Publisher configuration and explicit dispatch.

## v3.0.0 - 2026-12-25

- Added the clean-room CAS workbench: public expression parsing/formatting,
  `symbolic_diff`, `numeric_eval` and `plot_samples` across CLI/HTTP/MCP and the
  browser read-only dispatcher. Real decimal semantics; all results remain
  `formally_verified: False` and are not proofs.
- Added five dated research rounds and the v3.0.0 plan in
  `research/V3_MAJOR_RESEARCH.md` and `research/V3_MAJOR_PLAN.md`. Mathematica
  and Maple sources were fetched directly; MathWorks snippets remain claimed /
  unverified because primary fetch was blocked. No proprietary code or assets
  were copied.
- Q-V17-53 bundle disposition: generator v4.1.1 adds proposed stable IDs,
  Mathlib checkout rev, template verification status, standalone DRAFT and
  open-conjecture/no-novelty labels, and license/copyright metadata. P24/P25
  papers and the bundle manifest were regenerated with WSL kernel and axiom
  checks passing; `publication/README.md` and the general manifest were
  corrected. Stable IDs `HCSMATH-2026-0013`/`0014` remain proposed pending
  final human confirmation. PGP signature and human review remain pending;
  no external publication.
- Generator v4.1.2 hardens axiom-failure status mapping (`failed` and
  `unknown_axioms` now map to `claimed / unverified`); the current clean
  P24/P25 bundle required no regeneration.
- Generator v4.1.3 accepts `assigned` stable IDs only when present in
  `PUBLICATION_INDEX.md`; current `proposed` drafts required no regeneration.
- Generator v4.1.4 keeps known-bad axiom statuses at `claimed / unverified`
  regardless of kernel state. `scripts/manifest.py --lf-normalize` and the
  regenerated general manifest now provide LF-normalized, cross-platform
  hashes; the P24/P25 bundle keeps its disclosed raw-byte convention.
- Generator v4.1.5 adds `--index-path` with hermetic positive/negative CLI
  tests for stable-ID assignment and a CLI test for `--lf-normalize`; the
  publication README now scopes LF normalization to the general manifest.
- Generator v4.1.6 rejects duplicate stable-ID index rows and streams LF
  normalization in chunks with boundary coverage. The general manifest now
  has 35 LF-normalized entries including proof-paper tooling and tests.
- Generator v4.1.7 warns on non-canonical `--index-path` use with `assigned`
  and records `index_is_canonical` in metadata; current proposed drafts are
  unaffected.
- Generator v4.1.8 treats an explicit default `PUBLICATION_INDEX.md` path as
  canonical and regenerates the general manifest so all 35 LF-normalized
  entries match the committed bytes again.
- SHWTY report `8050937979` returned PASS for v4.1.8. Its non-blocking notes
  were addressed with a hermetic explicit-canonical-`--index-path` CLI
  regression and a receipt-date correction; test count is now 755.
- Q-V17-57: added stdlib-only operating telemetry snapshots (JSONL) for corpus,
  attempts, CI, dependencies, and memory/power context, with 10 regression
  tests. The 30-day collection and final operating report remain pending;
  energy use is marked unavailable without direct measurement.
- SHWTY Q-V17-57 follow-up `8055200929`: exact failed/blocked outcome categories
  and rejection of telemetry output paths that overlap attempt ledgers.
- SHWTY Q-V17-57 follow-up `8055387918`: symlink-safe path resolution and
  consistent outcome normalization; test count unchanged.

## v2.1.1 - 2026-12-24

- Published the v2.1.1 patch release from the post-v2.1.0 fixes: deterministic
  Windows packaging, Q-V17-8 lifecycle/recovery hardening, Q-V17-9 cache
  disposition, and documentation-only audit follow-ups. The GitHub release
  contains wheel, sdist, EXE, installer, checksums, SBOMs, and verified
  attestations. PyPI upload remains pending human Trusted Publisher
  configuration and explicit dispatch.

- Q-V17-8 compatibility characterization: human direction recorded to retain
  raw `conn` and current commit semantics with explicit tests. Added coverage
  for the public recovery guard versus raw SQL execution and for later public
  `add()` committing outer/imported rows in both isolation modes. These are
  residual-risk characterizations, not safety claims. Full suite: 740 passed,
  4 skipped, 207 subtests. Receipt:
  `research/Q-V17-08_compatibility_characterization.md`; Q-V17-8 is not complete.

- Q-V17-8 initialization cleanup micro-slice: `TheoremDB.__init__` and GUI
  `_start` now catch `BaseException`, close the owned connection/DB, and re-raise.
  Added KeyboardInterrupt regression coverage and regenerated web mirrors/counts
  (744 test methods). Full suite: 740 passed, 4 skipped, 207 subtests; independent
  static review PASS. Raw `conn` and commit-policy design decisions remain pending;
  Q-V17-8 is not complete. Receipt: `research/Q-V17-08_baseexception_init_followup.md`.

- Q-V17-8 follow-up: made JSONL import atomic with explicit rollback and
  synchronized export; reset HTTP deadlines per keep-alive request with
  HTTP/1.1; isolated handler semaphores. Added bounded, DB-safe shutdown for
  GUI and `run_server`, with active-handler tracking and deferred close after
  the last request; added constructor/OSError/thread-start/double-close and
  real HTTP race regression coverage. Added the F-2 `DatabaseClosedError` guard
  for all public DB methods and context re-entry, preserving masked wire
  contracts with cross-transport regression tests. Replaced unconditional JSONL
  import `BEGIN` with savepoints for atomic nested/autocommit recovery and added
  legacy/autocommit outer-transaction regression coverage. Cleanup failures now
  fail closed with explicit recovery; success-path release and double-fault
  regression tests are included. Lifecycle exemptions now use explicit markers
  instead of method names, with the closed/broken guard shared by the decorator
  and `__enter__`. Regenerated web mirrors/counts. Independent
  read-only reviews found no High/Medium defects
  (unsigned drafts).
  Keep-alive/process-exit cleanup deferral and other documented deadline
  limitations remain open; Q-V17-8 is not complete.

- Q-V17-59 deterministic packaging fix verified: local and both Windows CI
  PyInstaller paths pin `PYTHONHASHSEED=0`; a stdlib helper normalizes all Inno
  input timestamps to `SOURCE_DATE_EPOCH`. Two independent clean-room exports of
  `a3e9865…` produced byte-identical wheels, normalized sdists, EXEs, and
  installers; independent review returned final PASS. Four regression tests added;
  generated counts refreshed to 743 test methods. Evidence is limited to the same
  machine/toolchain; the human accepted the clean-room PASS and closed Q-V17-59
  on 2026-12-24. Exact-SHA CI for the documentation commit was green; publish
  jobs were skipped. No release or external publication was performed.

- Q-V17-59 independent clean-room audit: at `3d87f7d…`, wheels/sdists matched
  and the full pinned Lean gate passed (18,380 jobs, 523 declarations). Original
  EXE/installer hashes mismatched; `PYTHONHASHSEED=0` confirmation builds produced
  identical EXEs, while installers remained build-path sensitive. Recorded the
  evidence in `research/Q-V17-59_cleanroom_audit.md` and updated the reproducibility
  guide. No packaging change was made; the human choice between a reviewed
  deterministic-build fix and explicitly non-reproducible provenance remains
  pending.

- Q-V17-53 documentation-only pre-review follow-up: corrected F2/F5 wording
  in the receipt without changing papers, JSON metadata, manifests, or Lean
  sources. The enclosing receipt/manifest labels are distinguished from
  standalone papers, and pre-fix axiom wording is marked historical. F4 remains
  pending because editing the hashed publication README requires manifest
  regeneration and separate disposition. F1/F3/F6/F7, PGP signature,
  generator/human disposition, and human review remain pending.
  Receipt: `research/Q-V17-53_documentation_followup.md`.

- Q-V17-53 publication-bundle pre-review: independent review and coordinator
  hashlib verification passed all 6 manifest hashes and finite arithmetic/list
  fidelity. Git inspection confirmed integration commit `dff10b8d` directly
  follows the recorded `82c0487` baseline. Moderate findings require disposition:
  generation/integration metadata mismatch and missing standalone DRAFT labels.
  Minor findings also cover open-conjecture/no-novelty labels and
  template/schema/receipt/attribution issues, recorded in
  `research/Q-V17-53_bundle_prereview.md`. No generated
  paper or Lean file was changed; PGP signature and human review remain pending.

- Q-V17-55 dry-run pre-review: independent review confirmed the finite-scope
  honesty and 19/19 then-current hashes, and identified three minor documentation
  issues. Added six cited dependencies to the manifest (now 25 entries), corrected
  the stable-ID citation to `publication/TEMPLATE.md`, and documented the compact
  dry-run schema. Regenerated and independently verified all 25 hashes. The packet
  remains DRAFT / HUMAN REVIEW REQUIRED / NOT SUBMITTED; human accept/reject is
  still pending. See `research/Q-V17-55_receipt.md`.

- Q-V17-8 BaseException cleanup follow-up: all five JSONL savepoint cleanup
  handlers now fail closed for `BaseException`, preserve ordinary primary-error
  behavior, and propagate `KeyboardInterrupt`/`SystemExit` during cleanup with
  the primary error as cause. Added rollback/release/double-fault/second-release
  and primary/secondary interrupt regression coverage; regenerated web mirror
  and counts (739 test methods). Raw `conn` and final commit boundaries remain
  unchanged. See `research/Q-V17-08_baseexception_followup.md`.

- Q-V17-8 semaphore-exhaustion follow-up: over-capacity HTTP connections now
  receive a bounded `503` with `Connection: close` after normal header parsing
  and the existing bounded declared-body drain, instead of being silently
  dropped. Added a ThreadingHTTPServer POST/drain/slot-recovery regression test
  and regenerated the web mirror/counts (738 test methods). Residual drain and
  other Q-V17-8 limitations remain documented; SHWTY signature and human review
  are still pending. See `research/Q-V17-08_semaphore_followup.md`.

- Q-V17-9 working disposition: split the packaging REPL Lake cache into
  restore plus a success-gated, main-push-only save; single-sourced the REPL
  checkout/cache-key pin through job-local `REPL_PIN`; retained the hard-coded
  Lean/Mathlib assertions as deliberate fail-closed guards. Added regression
  coverage and refreshed generated counts (737 test methods). The audit remains
  an unsigned draft; SHWTY signature, Lead V11 review, and human review remain
  pending. Exact-SHA CI/Packaging were green at `5afcb322`; Auto Release
  publication jobs were skipped. See `research/Q-V17-09_disposition.md`.

## v2.1.0 - 2026-12-24

- Prepared the latest stable GitHub artifact release and a manual, gate-checked
  PyPI Trusted Publishing workflow. PyPI upload remains pending human publisher
  configuration and explicit dispatch; no PyPI release is claimed yet.
- Modernized Python package license metadata to the SPDX `MIT` form supported
  by the pinned setuptools backend; runtime behavior is unchanged.
- Published the v2.1.0 GitHub release with wheel, sdist, EXE, installer,
  checksums, SBOMs, and verified attestations. PyPI upload remains pending
  human trusted-publisher configuration and explicit dispatch.

- Q-V17-9: added an unsigned independent static draft for CI cache keys,
  restore prefixes, and cache write permissions (`research/Q-V17-09_audit.md`).
  Verdict: PASS WITH NOTES; packaging cache restrictions, duplicated REPL pin,
  and hard-coded pin assertions remain open. SHWTY signature, Lead V11
  disposition, and human review are pending; no workflow fix or release.

- Q-V17-8: independent SQLite/GUI shutdown audit completed with notes; fixed
  the medium GUI DB lifecycle issue (F-1) and added fallback cleanup assertions.
  Lower-severity findings, V16-A12, PGP signature and human review remain open.

- Reconciled freeze generator/observatory freshness: `self_audit.ACTIVE_FREEZE`
  is now shared, Observatory displays the active v35 inventory (523 entries),
  and future freeze inventories derive version/date from their filenames.
  Historical freeze content and its pinned hash remain unchanged.

- Q-V17-59 preparation: added `docs/REPRODUCIBILITY.md` and a preparation
  receipt for independent clean-room wheel/sdist/EXE/installer/Lean rebuilds.
  Fixed sdist timestamp reproducibility with `scripts/normalize_sdist.py`,
  pinned build tools, and workflow integration; local repeat builds match.
  Windows epoch/Inno Setup script defects were fixed, but independent EXE and
  installer hashes differ; Windows binary reproducibility is blocked pending
  human disposition. Third-party verification remains pending; no release or
  external publication.

- P25: Goldbach finite verification 1402..1500 and exhaustive twin-prime
  interval 1400..1500; corpus 523 declarations (freeze v35), 661 test methods.
- Added mechanical README freshness gate (`scripts/check_readme_freshness.py`) and 17 regression tests.
- Added local/web parity matrix; browser read-only dispatcher now exposes 9 tools (4 native, 3 compatibility aliases, 2 explicitly labelled static snapshots), with kernel/Z3/LLM/MCP capabilities still unavailable.
- Q-V17-53: added P24/P25 proof-paper drafts and a verified 6-file SHA-256
  manifest; fixed generator namespace-qualified axiom checks, Git-normalized
  HEAD comparison, and LaTeX command formatting. Drafts remain pending human
  review and PGP signature.
- Q-V17-58: independent external audit PASS with minor discrepancies
  (`research/Q-V17-58_audit.md`); coordinator corrected the fidelity reference
  and manifest metadata/CRLF/timestamp disclosures. No blocking findings.
- Q-V17-56: reconciled G25 eligibility labels in `PRIZE_TRACKER.md` with the
  Erdős #406 trace and release notes; `self_audit` and `check_freshness` green.
  The stale v1.0.0 G25 checkbox remains a separate human disposition.
- Q-V17-55: Erdős #406 dry-run packet and legal/attribution checklist added
  under `publication/dry-run-q-v17-55/` with a verified 19-file SHA-256
  manifest. Status: **DRAFT / HUMAN REVIEW REQUIRED / NOT SUBMITTED**.
- Q-V17-54: Erdős #406 prize trace re-checked against primary sources,
  including `data/problems.yaml` (`prize: "no"`); gate exit 0, no submission.
- Q-V17-53: independent unsigned P24/P25 audit PASS; proof-paper generator hardened and audit documentation discrepancies dispositioned. Draft publication bundle created; PGP signature and human review remain pending.
- Current generated counts: 523 Lean declarations, 721 Python test methods.
- Latest local gates: 717 passed, 4 skipped, 181 subtests; targeted WSL Lean build OK.

- P24: Goldbach finite verification 1302..1400 and exhaustive twin-prime
  interval 1300..1400; corpus 520 declarations (freeze v34), 644 test methods.
- Parallel GUI/CLI and Vercel web UI/UX integration with read-only browser
  tools; the browser still has no Lean kernel.
- Local gates: 640 passed, 4 skipped, 181 subtests; WSL root build and
  axiom sweep OK (520 declarations).

## v2.0.0 - 2026-12-24

- **Major release**: 511 kernel-checked Lean declarations (freeze v31),
  632 Python tests, all HARD GATES G1–G34 evaluated.
- **P01–P21 math problems**: Erdős-Szekeres full proof, Schur S(2)=5,
  Bernoulli's inequality, Chebyshev's inequality, Cauchy-Schwarz (4+5
  terms), sum of squares inequality, Goldbach finite verification
  4..1100, twin primes to 1099.
- **Proof paper generator**: `scripts/generate_proof_paper.py` generates
  AMS LaTeX papers from Lean theorem files. 9 papers in
  `publication/papers/`.
- **SOTA-aligned**: Hybrid informal/formal reasoning roadmap based on
  AlphaProof, Aristotle, DeepSeek-Prover-V2 research (2024-2025).
- **Dependabot cleanup**: SHA-pinned actions, obsolete PRs closed.

## v1.0.0 - 2026-12-23

- **Stable release**: 412 kernel-checked Lean declarations (freeze v8),
  610 Python tests, all HARD GATES G1–G34 evaluated.
- **Q-V17-43**: Subprocess sandbox with RAM/CPU caps (POSIX) for
  Lean/Z3/REPL — `spawn_kwargs()` + `make_resource_limits()`.
- **OQ-15**: ruff S (security) subset — curated rules active.
- **OQ-9/OQ-31**: HTTP hardening — body-drain stress test + port fallback.
- **Q-V17-45**: ASGI remote-mode RFC (design only, deferred to v2.0+).
- **SHWTY independent re-audit**: CI/REPL blockers fixed; WSL
  `lake build` + `axiom sweep: OK (412 declarations)`.
- **G3 decision**: Release without PGP signature (TimFromHCS 2026-12-23);
  session independence (Author ≠ Auditor) suffices.

## v0.7.15 - 2026-12-23

- **Q-V17-24**: Add `lean/HCSMath/Wave16.lean` with 5 new kernel-checked
  lemmas (`add_swap_middle`, `mul_add_one`, `mod_add_div`, `gcd_mul_right`,
  `pow_succ`). Corpus grows from 407 to **412 declarations**. Full corpus
  build + axiom sweep verified via WSL Ubuntu (Windows Mathlib cache was
  the blocker). See `research/Q-V17-24_wsl_receipt.md`.
- **Q-V17-36**: Lean 4.37.1 evaluation complete — decision: **REJECT**.
  4.37.1 is +32% slower at build time despite -30% RSS. Pin remains
  `leanprover/lean4:v4.36.0`. See
  `research/LEAN_4_37_1_EVALUATION_2026-12-23.md`.

## v0.7.14 - 2026-12-23

- **Q-V17-15**: Modularize `api.py` — tool handlers/registry extracted to
  `src/hcsmath/registry.py`; `api.py` is now an HTTP-only facade
  (backward-compatible re-exports).
- **Q-V17-20**: Activate ruff `B` (flake8-bugbear) lint subset; fix 5 findings.
- **Q-V17-21**: Fix `.venv` editable metadata drift; `agent doctor` reports
  `version_match: true`.
- **Q-V17-22**: Commit `research/BRANCH_DISPOSITION_V17.md`.
- **Q-V17-14**: Evaluate Dependabot branches — obsolete (stale base), close
  recommended; all actions already SHA-pinned on `main`.
- **Q-V17-28**: `SOURCE_DATE_EPOCH` in build workflows for reproducible
  wheel/sdist builds (G17).
- **Q-V17-29**: `MAX_RESPONSE_BYTES` (1 MiB) cap + pagination on
  `/theorems`, `list_theorems`, `search_problems`.
- **Q-V17-30**: `ThreadingHTTPServer` + semaphore-bounded concurrency (8)
  + 30s total request deadline → 503 on overflow (G20).
- **Q-V17-31**: Optional anti-CSRF session-token mode (`X-HCSMath-Token`
  header required on POST when `csrf_token` set).
- **Q-V17-33**: `observatory.py` streams JSONL line-by-line; 10k-record
  fixture test.
- **Q-V17-34**: CDN trust-boundary notice in `web/index.html` (Pyodide).
- **Q-V17-38**: `make_sbom.py` extended for PyInstaller EXE bundles; EXE
  SBOM generated, attested, attached to release.
- **Q-V17-39**: MCP dual protocol version support (`2025-11-25` +
  `2026-07-28`), `_meta` field accepted.
- **Q-V17-27**: WCAG 2.2 AA audit with Playwright + axe-core; fix
  `aria-prohibited-attr` violation (`role="img"` on chart div).
- **Q-V17-37**: PyInstaller onedir vs onefile benchmark; report in
  `research/PYINSTALLER_BENCHMARK_2026-12-23.md`.
- **OQ-8**: Subprocess environment sanitization (`subprocess_utils.py`)
  for Lean/Z3/REPL subprocesses.
- **OQ-19**: Tool-definition freeze hash + injection-pattern scan tests.

## v0.7.13 - 2026-12-23

- Add read-only `GET /evidence` corpus provenance endpoint (`src/hcsmath/api.py`, fixed repo-relative `web/data.json`, zero user paths).
- Add offline **Evidence explorer** section to the embedded cockpit (`src/hcsmath/ui.py`, escaped DOM rendering via `textContent`).
- Extend `scripts/generate_powerful_lean.py` to length 50 and add `lean/HCSMath/PowerfulFinite50.lean` (180 starts, Python witnesses verified, Lean 4.36.0 kernel + `axiom_sweep` + `leanchecker` checked in CI).

## v0.7.12 - 2026-12-23

- Integrate `AGENT_PLAN_V17.md` (`v0.7.11 -> v6.0.0`, HARD GATES v6 G1–G34, 36 open questions across 10 domains, branch/worktree inventory).
- Ship post-v0.7.11 A01–A05 fixes and `PowerfulFinite49.lean` (already merged on `main`: `7c6c055`, `4428d83`, `2abae7f`, `6de03f6`).
- Harden `agent_cli.py`: strict JSON rejecting `NaN`/`Infinity`, binary UTF-8 stdin with byte-accurate `MAX_REQUEST_BYTES`, enriched `doctor` diagnostics.
- Harden `mcp_server.py`: bounded `MAX_DISCARD_CHUNKS` for unterminated oversized lines, `allow_nan=False` on stdout replies, explicit `TheoremDB` close.
- Enforce `maxLength` and `maxItems` bounds across all 12 tool schemas (`tool_schema.py` / `api.py`) and expose MCP `annotations.openWorldHint`.
- Add shared machine-readable `ERROR_CODES` / `classify_rpc_code()` mapping and `error.data.error_code` in `transport.py`.
- Polish embedded cockpit (`ui.py`) for WCAG 2.2 AA (skip-link, `<main id="main" tabindex="-1">`, minimum `28px` target sizing, honest unsigned/loopback footer).
- Upgrade Windows installer (`packaging/hcsmath.iss`): German (`de`) language, `CloseApplications=yes`, `AppMutex`, `UninstallDisplayIcon`.
- Close unclosed `TheoremDB()` handles across 10 test files and handler defaults (`api.py`, `mcp_server.py`), cutting full-suite runtime from ~69 s to ~32 s.

## v0.7.11 - 2026-12-19

- Fix duplicate audit-button IDs and prevent overlapping audit results.
- Keep MCP sessions alive after unexpected tool failures.
- Bound Z3 seeds and reject malformed or mismatched HTTP Host ports.
- Restrict publishing to the gated main workflow and verify draft assets before publication.
- Convert the manual release workflow to read-only preflight and disable legacy publishing.

## v0.7.10 - 2026-12-19

- Validate tool arguments against the advertised registry schemas before dispatch.
- Bound tool timeouts and tactic search budgets, and reject non-finite numbers.
- Cover invalid arguments and side-effect prevention across RPC and MCP.

## v0.7.9 - 2026-12-19

- Add bounded loopback HTTP and MCP transport handling, with recovery tests.
- Add JSON agent discovery, diagnostics and tool calls through the shared registry.
- Add the local tool explorer and accessible attempt outcome chart.
- Serialize SQLite access across GUI workers and check database access in the
  Windows launcher smoke test.
- Load public Python exports lazily and provide repeatable startup and engine benchmarks.
- Separate pinned dependency and source-keyed Lake build caches in CI.
- Add release preflight planning and update the engineering-first V16 roadmap.

## v0.7.8 - 2026-12-19

- Refresh the README and citation metadata, pin the optional Z3 extra, and
  check bounded Z3 examples in CI. Update the roadmap through v6.0.0.
- Add replayable fidelity checks, shared opt-in hooks, provenance records and
  Linux build resource logging. These checks do not prove source equivalence.
- Add kernel-checked finite Powerful certificates for length 48 and clarify
  the bounded predicate's scope. The general Erdős #137 problem remains open.
- Bound Python Powerful evaluation during trial division and report budget
  exhaustion explicitly.
- Include the wheel SBOM in release checksums and require coverage of all
  published payloads in the release verifier. Historical incomplete manifests
  fail the stricter audit.

## v0.7.7 - 2026-12-19

- **Q-V13-4**: every release now carries `hcsmath-<version>.sbom.cdx.json`, a
  deterministic stdlib-generated CycloneDX inventory (per-file SHA-256 of the
  wheel contents, `scripts/make_sbom.py`, +5 tests). The SBOM is attested with
  the other binary assets and asserted by the publish job (7-asset set).

## v0.7.6 - 2026-12-19

- **Publish-job fix (Q-V13-3 follow-up)**: the `publish-release` job now sets
  `GH_REPO`. In the v0.7.5 rehearsal `gh` failed without a checkout context;
  the draft correctly stayed private (fail-closed) and was published manually
  after asset assertion. This release rehearses the fixed job end-to-end.

## v0.7.5 - 2026-12-19

- **Q-V13-3**: draft-then-publish release flow. `auto-release.yml` now creates
  the release as a draft, attaches wheel/sdist and Windows assets, asserts the
  complete expected asset set in a `publish-release` job, and only then flips
  it public (`--draft=false`). A failed windows job leaves a private draft —
  never a partial public release.

## v0.7.4 - 2026-12-19

- **Q-V13-2**: attestation action upgraded v2 -> v4.2.2
  (`actions/attest-build-provenance@4d101475…`, SHA verified via the GitHub
  API 2026-12-19) in all four attestation steps (packaging wheel/windows,
  auto-release wheel/windows). Same inputs/permissions; rehearsed by this
  release (`verify_release.py` must pass on the v4 provenance).

## v0.7.3 - 2026-12-19

- **F-H222**: the wheel/sdist built and uploaded by `auto-release.yml` now
  carry their own build attestation in that workflow (v0.7.2's wheel had
  none — only the separate packaging build was attested; its bytes differ).
- **F-H223**: `SHA256SUMS-windows.txt` is generated from a single staging
  directory, so entries are bare filenames verifiable from the download
  directory (v0.7.2 shipped `../dist-exe/HCSMath.exe` paths; the published
  v0.7.2 manifest asset was replaced in place with the same digests in
  portable form).
- **Q-V13-1**: `scripts/verify_release.py` (SHWTY) — post-release audit:
  downloads all assets, verifies both checksum manifests `--strict` and
  `gh attestation verify` per binary asset; +7 tests.

## v0.7.2 - 2026-12-19

- **Autonomous release authority (AGENTS.md rule 4)**: standing authorization
  by TimFromHCS (2026-12-19) for the Lead to push/tag/publish GitHub releases
  incl. EXE/installer — still only with green CI on the exact commit,
  `release_gate.py` 0 and `self_audit` 0/0. SHWTY remains audit-only.
- **EXE/installer as release assets**: `auto-release.yml` gains a
  `windows-assets` job (pinned to the CI-validated SHA) that builds,
  smoke-tests, attests (`actions/attest-build-provenance`) and uploads
  `HCSMath.exe`, `HCSMath-Setup.exe` and `SHA256SUMS-windows.txt` to the
  release. Previously releases carried only wheel/sdist.
- **Installer version fixed**: `packaging/hcsmath.iss` no longer hardcodes
  `0.2.0`; `build_packaging.ps1`, `packaging.yml` and `auto-release.yml`
  pass `/DMyAppVersion=<VERSION>`.
- **Sprint module**: `src/hcsmath/sprint.py` (+ web mirror, +10 tests) wires
  harvested statements into the bounded loop/ledger — candidates only, the
  kernel check alone closes a target.
- **README rewrite + plan V13**: README brought to the 2026-12-19 stand
  (382 declarations / 474 tests, download + verification recipes);
  `AGENT_PLAN_V13.md` is the active delta plan to v6.0.0 (draft-then-publish,
  attestation v4 upgrade and Lean 4.37.1 spike queued, 2-min ping = backup).

## v0.7.1 - 2026-12-19

- **Erdős #137 finite extension**: `erdos137_k48_le_180` — no powerful product
  of 48 consecutive integers for 1 ≤ n ≤ 180 (decidable finite check, same
  pattern as k=47 with one more factor). Local kernel check `lean
  HCSMath/Erdos137.lean` exit 0, 63.8 s; header k-list extended to k=48.
  Corpus **382**. Scope block unchanged: #137 stays OPEN, no novelty claim.
- CI re-runs the full corpus (axiom audit + sweep) on the new statement.

## v0.7.0 - 2026-12-19 — "Audit-Hardened Pipeline Stable" (stable-A)

Milestone release. Everything below was already merged in the 0.6.11x train; this
tag is the audited stable-A point (Phase II exit criteria of `AGENT_PLAN_V12.md`).

- **Independent audit (T8, SHWTY, comment 7857873948): PASS WITH NOTES**; all
  three notes closed before this tag:
  - observatory freshness: `self_audit` rebuilds `web/observatory.html` from
    `data.json` + freeze inventory + ledger and fails on drift (caught a
    436-vs-464 test-count drift; page regenerated at 381 declarations / 464 tests);
  - F-H208: the `windows-exe` packaging job now attests `HCSMath.exe` and
    `HCSMath-Setup.exe` (least-privilege `id-token`/`attestations` write);
  - F-H184..F-H198: explicitly **deferred** (hardening-stack commits
    `0ca24c5`/`97b626d` are not on origin); v0.7.0 does **not** claim them.
- **Freeze v7**: 381 declarations pinned (`CORPUS_FREEZE_v7_2026-12-18.txt`,
  sha256 `6f62311c…c14`), generator + drift check `scripts/freeze_inventory.py`.
- **Release integrity**: `release_gate.py` runs inside `auto-release.yml` before
  the release is created (clean tree, VERSION == pyproject, CHANGELOG entry, tag
  absent, CI-success assertion, slice contract); `--target` pins the tag to the
  validated commit; skipped checks are reported explicitly.
- **Gates**: G27 slice contracts (`slice_gate.py`), G28 lint (`ruff` curated set
  + CI job), G29 test-oracle discipline, G30 dependency verification; G23
  prize-trace validation in `self_audit`; G22 freshness checker hardened
  (fences, pipe-less tables, future/invalid dates, section headings, CLI bounds).
- **Engine**: ledger v3 optional fields + analytics; `runner.py` bounded loop
  with injected kernel check; `kernel_check.py` real `lake env lean` checker;
  `harvest.py` offline statement harvester + triage; deterministic offline
  observatory; loop demo (5 elementary facts closed through the loop).
- **Corpus**: 381 Lean declarations (unchanged statements; 45 docstrings
  restored); **464** Python tests; `self_audit` 0/0; `ruff` clean.
- **Known limits (honest)**: F-H184..F-H198 deferred; no deployment (OQ-4); no
  prize claim; no v0.8.0 prover work yet.

## v0.6.118 - 2026-12-19

- **F-H690 remainder** (`a132df7`): freshness checker ignores fenced code blocks,
  detects GFM tables without a leading pipe, only lets a header/section date
  exempt its table while it is fresh, reports unreadable watched files as
  failures, bounds `--max-age-days` to 1..365 and validates `--today`. +6 tests.
- **G23 in the audit** (`0fc7203`): `self_audit` validates every
  `research/prize_trace/*.md`; a broken trace is a hard audit failure (negative
  path verified).
- **F-H209 / F-H207** (`800209d`): packaging wheel smoke asserts
  `importlib.metadata.version("hcsmath") == VERSION`; pip build tools bounded
  (`build>=1.2,<3`, `pyinstaller>=6,<8`) in packaging and auto-release.
- **Backlog disposition (plan §14.9)**: F-H205/206/207/209/210/211–213 done,
  F-H208 partial (attestation covers wheel/sdist only), F-H184..F-H198 deferred —
  the hardening-stack commits `0ca24c5`/`97b626d` are neither in this clone nor
  on origin. Task T8 sent to the helper for the independent `v0.7.0` audit
  sign-off.

## v0.6.117 - 2026-12-19

- **Release-gate step order fixed**: `auto-release.yml` now runs the fail-closed
  `release_gate.py --offline --require-contract` **before** `release-notes.md`
  is generated. The first v0.6.116 attempt failed there (the notes file made the
  worktree dirty); the gate worked as designed and blocked the release — the step
  order was the bug.
- **F-H680 (SHWTY T6)**: the 45 per-theorem docstrings lost in the 2026-12-18
  Erdos406 split are restored from the pre-split file (`f0a8f92`); comments only,
  statements/proofs untouched (verified byte-identical by the helper's audit;
  83/83 statements equal pre/post).
- **Freshness hardening (SHWTY T5/T7, F-H682/F-H683/F-H685..F-H687)**:
  `check_freshness.py` now watches `research/WEB_RECHECK_*.md` and
  `research/CI_TIMING_LEDGER.md`, rejects future dates, accepts ISO timestamps,
  recognises dated section headings, and validates calendar dates strictly
  (`2026-13-40` no longer counts as dated). The WEB_RECHECK open-questions table
  and the undated prose bullets carry dates; `--strict-rows` is green repo-wide.
  +6 tests.

## v0.6.116 - 2026-12-19

- **Deterministic offline observatory (Q-V12-11)**: `scripts/observatory.py` →
  `web/observatory.html` built only from committed artefacts (data.json, freeze
  v7 inventory + sha256, attempt ledger analytics). No wall clock, no network,
  sorted maps → two builds are byte-identical; self-contained inline CSS; a11y
  basics; honest wording ("counts are measurements, not proof claims"). 8 tests.
- **Release gate enforced in the workflow (G13/G17/G27)**:
  `auto-release.yml` now runs `scripts/release_gate.py --offline
  --require-contract` before creating a release (clean tree, VERSION ==
  pyproject, CHANGELOG entry, tag absent, self_audit 0/0, slice contract
  `research/contracts/v<VERSION>.md`), on top of the CI-success assertion and the
  `--target` pinning (F-H220). Job timeout added (20 min).
- Slice contract `research/contracts/v0.6.116.md` (first release gated by the
  new workflow step).

## v0.6.115 - 2026-12-18

- **Freeze v7 (G9, Q-V12-9)**: the corpus inventory now pins **all 381 live
  declarations** (including the six-module Erdos406 chain and
  `erdos137_k47_le_180`) — `research/CORPUS_FREEZE_v7_2026-12-18.txt`, generated
  by the new `scripts/freeze_inventory.py` (generator + `--check` drift mode,
  6 tests). `self_audit` pins the new inventory hash and the 381 entry count; the
  v5 inventory stays as history.
- **Second kernel**: `Erdos406` joined the `leanchecker` core replay in CI
  (green in run `50390902850`); the other five chain modules stay on
  `lake build` + axiom sweep until their replay cost is measured.
- **Prize trace (G23)**: `templates/prize_trace.md` + `scripts/prize_trace_gate.py`
  (11 tests) and the first real trace `research/prize_trace/erdos-406.md`
  (label `ineligible`, no submission planned).

## v0.6.114 - 2026-12-18

- **Quality gate (G28)**: `ruff==0.16.9` pinned, curated rule set in
  `pyproject.toml` (`E9,F63,F7,F82,F401,W292,E401`), new CI `lint` job; 49 safe
  autofixes applied (unused imports, trailing newlines, one-line imports,
  f-string placeholder); repo clean under the selected rules.
- **Slice contracts (G27)**: `templates/slice_contract.md` (goal, non-goals,
  invariants, allowed files/deps, risk lane, evidence, rollback) +
  `scripts/slice_gate.py` validator (9 tests); the release gate now validates
  `research/contracts/v<VERSION>.md` (note by default, failure with
  `--require-contract`; 3 tests). First real contract: `research/contracts/v0.6.114.md`.
- **Engineering standards v2** (`AGENT_PLAN_V12.md` §19 + sourced digest
  `research/ENGINEERING_PRACTICES_2026-12-18.md`): slice loop, test-oracle
  discipline, dependency verification, deliberate non-adoptions (no formatter
  mandate, no typing gate, no coverage/mutation thresholds yet).
- **Findings F-H674..F-H679** (SHWTY T2) shipped: checksum manifest hardening,
  attempt-ledger validation, test recount like unittest, AmGm coverage regex +
  web-copy IO, workflow permission/pin coverage, structured statement records.
- **Secret scan**: unreadable known-suffix files are now failures (F-H677
  remainder), `.ruff_cache`/`.pytest_cache` are skip dirs.

## v0.6.113 - 2026-12-18

- **F-H217 (release integrity)**: `auto-release.yml` checks out the exact
  `workflow_run.head_sha` (not the default-branch HEAD) and asserts the checkout
  matches it, so a tag can no longer point at a commit CI never tested.
- **F-H219 (flake resilience)**: the elan installer downloads from GitHub; a
  transient `443` failure killed an otherwise green run (`50376182499`). The
  install now retries 3× with backoff and fails closed if the toolchain is still
  missing (ci.yml lean-core + lean-build, packaging repl-smoke).
- **`scripts/release_gate.py`** (G13/G17/G18): seven fail-closed checks —
  clean worktree, VERSION==pyproject, tag absent or at HEAD, CHANGELOG entry,
  CI success on the exact commit, `checksums.py --verify --strict`, `self_audit`
  0/0. 8 tests.
- **`scripts/check_freshness.py`** (G22): file freshness (max age 14 days) and
  undated-table-row detection, deterministic via `--today`; undated rows are
  warnings by default and failures with `--strict-rows`. 7 tests.
- **`scripts/ci_ledger.py`** (G19/G20): renders CI timing/flake ledger rows from
  `gh` run/job metadata; pure functions tested offline. 7 tests.
- Plan V12 (`AGENT_PLAN_V12.md`, horizon v6.0.0, gates G1–G26) and the prize
  landscape baseline (`research/PRIZE_LANDSCAPE_2026-12-18.md`).

## v0.6.112 - 2026-12-18

- **CI / capacity (F-H214, F-H215, F-H216, F-H661, F-H662, F-H663)**:
  - `ci.yml` Lean job now fetches the Mathlib oleans in their own step and then
    builds the corpus **sequentially**, one module at a time, with `free -m`
    and elapsed-time telemetry per module (45 min step budget). The module list
    is **derived from `HCSMath.lean` imports**, so adding a module cannot
    silently fall back to a parallel build.
  - `concurrency.cancel-in-progress` is now true only for pull requests; pushes
    to `main` **queue** instead of cancelling a running Lean build (a cancelled
    build never saves `lean/.lake`, which was the root of the cold-cache chain).
  - `packaging.yml` `repl-smoke` fetches oleans for **both** `third_party/repl`
    and `lean/` before building (it previously rebuilt Mathlib from source for
    54m01s and failed), SHA-pins the elan installer, drops `~/.elan` from the
    cache, keys the cache on the REPL pin + both manifests, fails closed if
    `lake exe cache get` fails, and uses step budgets that sum below the job cap.
  - `erdos406` finite-check chain rewritten to **incremental proofs**
    (statement-identical; 6645 -> 1860 lines) to cut O(N^2) proof terms, which
    is what pushed the single module past the 16 GB runner.
- `erdos137_k47_le_180`: no powerful product of 47 consecutive integers for
  1 <= n <= 180 (decidable finite check); header k-list extended to 47.
- **F-H652 (translator round-trip)**: generated text is parseable again —
  `\operatorname{Powerful}(e)`, `"e is powerful"`, and fully parenthesised
  NL `(A) and (B)` / `(A) or (B)` reparse to the same canonical AST, while
  unparenthesised English connectives stay rejected. 11 regression tests.
- Docs: `AGENT_PLAN_V11.md` (gates G1-G22, queue Q-V11-0..34), CI root-cause
  record, hardware profile, tooling routing, web/prize re-check, CI timing
  ledger, Lead V11 identity.

## v0.6.111 - 2026-12-17

- `erdos406_le_1152`: classification extended n ≤ 1128 -> n ≤ 1152
  (1153 decidable cases + omega); header updated. Corpus 380. Tests: 251.
- `erdos137_k46_le_180`: no powerful product of 46 consecutive integers
  for 1 ≤ n ≤ 180 (decidable finite check); header updated to k=46.
  Corpus 380 (combined). Tests: 251.

## v0.6.110 - 2026-12-17

- `erdos406_le_1128`: classification extended n ≤ 1104 -> n ≤ 1128
  (1129 decidable cases + omega); header updated. Corpus 378. Tests: 251.
- `erdos137_k45_le_180`: no powerful product of 45 consecutive integers
  for 1 ≤ n ≤ 180 (decidable finite check); header updated to k=45.
  Corpus 378 (combined). Tests: 251.

## v0.6.109 — 2026-12-17

- `erdos406_le_1104`: classification extended n ≤ 1080 -> n ≤ 1104
  (1105 decidable cases + omega); header updated. Corpus 376. Tests: 251.
- `erdos137_k44_le_180`: no powerful product of 44 consecutive integers
  for 1 ≤ n ≤ 180 (decidable finite check); header updated to k=44.
  Corpus 376 (combined). Tests: 251.

## v0.6.108 — 2026-12-17

- `erdos406_le_1080`: classification extended n ≤ 1056 -> n ≤ 1080
  (1081 decidable cases + omega); header updated. Corpus 374. Tests: 251.
- `erdos137_k43_le_180`: no powerful product of 43 consecutive integers
  for 1 ≤ n ≤ 180 (decidable finite check); header updated to k=43.
  Corpus 374 (combined). Tests: 251.

## v0.6.107 — 2026-12-17

- `erdos406_le_1056`: classification extended n ≤ 1032 -> n ≤ 1056
  (1057 decidable cases + omega); header updated. Corpus 372. Tests: 251.
- `erdos137_k42_le_180`: no powerful product of 42 consecutive integers
  for 1 ≤ n ≤ 180 (decidable finite check); header updated to k=42.
  Corpus 372 (combined). Tests: 251.

## v0.6.106 — 2026-12-17

- `erdos406_le_1032`: classification extended n ≤ 1008 -> n ≤ 1032
  (1033 decidable cases + omega); header updated. Corpus 370. Tests: 251.
- `erdos137_k41_le_180`: no powerful product of 41 consecutive integers
  for 1 ≤ n ≤ 180 (decidable finite check); header updated to k=41.
  Corpus 370 (combined). Tests: 251.

## v0.6.105 — 2026-12-17

- `erdos406_le_1008`: classification extended n ≤ 984 -> n ≤ 1008
  (1009 decidable cases + omega); header updated. Corpus 368. Tests: 251.
- `erdos137_k40_le_180`: no powerful product of 40 consecutive integers
  for 1 ≤ n ≤ 180 (decidable finite check); header updated to k=40.
  Corpus 368 (combined). Tests: 251.

## v0.6.104 — 2026-12-17

- `erdos406_le_984`: classification extended n ≤ 960 -> n ≤ 984
  (985 decidable cases + omega); header updated. Corpus 366. Tests: 251.
- `erdos137_k39_le_180`: no powerful product of 39 consecutive integers
  for 1 ≤ n ≤ 180 (decidable finite check); header updated to k=39.
  Corpus 366 (combined). Tests: 251.

## v0.6.103 — 2026-12-17

- `erdos406_le_960`: classification extended n ≤ 936 -> n ≤ 960
  (961 decidable cases + omega); header updated. Corpus 364. Tests: 251.
- `erdos137_k38_le_180`: no powerful product of 38 consecutive integers
  for 1 ≤ n ≤ 180 (decidable finite check); header updated to k=38.
  Corpus 364 (combined). Tests: 251.

## v0.6.102 — 2026-12-17

- `erdos406_le_936`: classification extended n ≤ 912 -> n ≤ 936
  (937 decidable cases + omega); header updated. Corpus 362. Tests: 251.
- `erdos137_k37_le_180`: no powerful product of 37 consecutive integers
  for 1 ≤ n ≤ 180 (decidable finite check); header updated to k=37.
  Corpus 362 (combined). Tests: 251.

## v0.6.101 — 2026-12-17

- `erdos406_le_912`: classification extended n ≤ 888 -> n ≤ 912
  (913 decidable cases + omega); header updated. Corpus 360. Tests: 251.

## v0.6.100 — 2026-12-17

- `erdos406_le_888`: classification extended n ≤ 864 -> n ≤ 888
  (889 decidable cases + omega); header updated. Corpus 359. Tests: 251.
- `erdos137_k36_le_180`: no powerful product of 36 consecutive integers
  for 1 ≤ n ≤ 180 (decidable finite check); header updated to k=36.
  Corpus 359 (combined). Tests: 251.

## v0.6.99 — 2026-12-17

- `erdos406_le_864`: classification extended n ≤ 840 -> n ≤ 864
  (865 decidable cases + omega); header updated. Corpus 357. Tests: 251.

## v0.6.98 — 2026-12-17

- `erdos406_le_840`: classification extended n ≤ 816 -> n ≤ 840
  (841 decidable cases + omega); header updated. Corpus 356. Tests: 251.
- `erdos137_k35_le_180`: no powerful product of 35 consecutive integers
  for 1 ≤ n ≤ 180 (decidable finite check); header updated to k=35.
  Corpus 356 (combined). Tests: 251.

## v0.6.97 — 2026-12-17

- `erdos406_le_816`: classification extended n ≤ 792 -> n ≤ 816
  (817 decidable cases + omega); header updated. Corpus 354. Tests: 251.

## v0.6.96 — 2026-12-17

- `erdos406_le_792`: classification extended n ≤ 768 -> n ≤ 792
  (793 decidable cases + omega); header updated. Corpus 353. Tests: 251.
- `erdos137_k34_le_180`: no powerful product of 34 consecutive integers
  for 1 ≤ n ≤ 180 (decidable finite check); header updated to k=34.
  Corpus 353 (combined). Tests: 251.

## v0.6.95 — 2026-12-17

- `erdos406_le_768`: classification extended n ≤ 744 -> n ≤ 768
  (769 decidable cases + omega); header updated. Corpus 351. Tests: 251.

## v0.6.94 — 2026-12-17

- `erdos406_le_744`: classification extended n ≤ 720 -> n ≤ 744
  (745 decidable cases + omega); header updated. Corpus 350. Tests: 251.
- `erdos137_k33_le_180`: no powerful product of 33 consecutive integers
  for 1 ≤ n ≤ 180 (decidable finite check); header updated to k=33.
  Corpus 350 (combined). Tests: 251.

## v0.6.93 — 2026-12-17

- `erdos406_le_720`: classification extended n ≤ 696 -> n ≤ 720
  (721 decidable cases + omega); header updated. Corpus 348. Tests: 251.

## v0.6.92 — 2026-12-17

- `erdos406_le_696`: classification extended n ≤ 672 -> n ≤ 696
  (697 decidable cases + omega); header updated. Corpus 347. Tests: 251.
- `erdos137_k32_le_180`: no powerful product of 32 consecutive integers
  for 1 ≤ n ≤ 180 (decidable finite check); header updated to k=32.
  Corpus 347 (combined). Tests: 251.

## v0.6.91 — 2026-12-17

- `erdos406_le_672`: classification extended n ≤ 648 -> n ≤ 672
  (673 decidable cases + omega); header updated. Corpus 345. Tests: 251.

## v0.6.90 — 2026-12-17

- `erdos406_le_648`: classification extended n ≤ 624 -> n ≤ 648
  (649 decidable cases + omega); header updated. Corpus 344. Tests: 251.
- `erdos137_k31_le_180`: no powerful product of 31 consecutive integers
  for 1 ≤ n ≤ 180 (decidable finite check); header updated to k=31.
  Corpus 344 (combined). Tests: 251.

## v0.6.89 — 2026-12-17

- `erdos406_le_624`: classification extended n ≤ 600 -> n ≤ 624
  (625 decidable cases + omega); header updated. Corpus 342. Tests: 251.

## v0.6.88 — 2026-12-17

- `erdos406_le_600`: classification extended n ≤ 576 -> n ≤ 600
  (601 decidable cases + omega); header updated. Corpus 341. Tests: 251.
- `erdos137_k30_le_180`: no powerful product of 30 consecutive integers
  for 1 ≤ n ≤ 180 (decidable finite check); header updated to k=30.
  Corpus 341 (combined). Tests: 251.

## v0.6.87 — 2026-12-17

- `erdos406_le_576`: classification extended n ≤ 552 -> n ≤ 576
  (577 decidable cases + omega); header updated. Corpus 339. Tests: 251.

## v0.6.86 — 2026-12-17

- `erdos406_le_552`: classification extended n ≤ 528 -> n ≤ 552
  (553 decidable cases + omega); header updated. Corpus 338. Tests: 251.

## v0.6.85 — 2026-12-17

- `erdos406_le_528`: classification extended n ≤ 504 -> n ≤ 528
  (529 decidable cases + omega); header updated. Corpus 337. Tests: 251.
- `erdos137_k28_le_180`: no powerful product of 28 consecutive integers
  for 1 ≤ n ≤ 180 (decidable finite check); header updated to k=28.
  Corpus 337 (combined). Tests: 251.

## v0.6.84 — 2026-12-17

- `erdos406_le_504`: classification extended n ≤ 480 -> n ≤ 504
  (505 decidable cases + omega); header updated. Corpus 335. Tests: 251.

## v0.6.83 — 2026-12-17

- `erdos406_le_480`: classification extended n ≤ 456 -> n ≤ 480
  (481 decidable cases + omega); header updated. Corpus 334. Tests: 251.

## v0.6.82 — 2026-12-17

- `erdos406_le_456`: classification extended n ≤ 432 -> n ≤ 456
  (457 decidable cases + omega); header updated. Corpus 333. Tests: 251.

## v0.6.81 — 2026-12-17

- `erdos406_le_432`: classification extended n ≤ 408 -> n ≤ 432
  (433 decidable cases + omega); header updated. Corpus 332. Tests: 251.

## v0.6.80 — 2026-12-17

- `erdos406_le_408`: classification extended n ≤ 384 -> n ≤ 408
  (409 decidable cases + omega); header updated. Corpus 331. Tests: 251.

## v0.6.79 — 2026-12-17

- `erdos406_le_384`: classification extended n ≤ 360 -> n ≤ 384
  (385 decidable cases + omega); header updated. Corpus 330. Tests: 251.

## v0.6.78 — 2026-12-17

- `erdos406_le_360`: classification extended n ≤ 336 -> n ≤ 360
  (361 decidable cases + omega); header updated. Corpus 329. Tests: 251.

## v0.6.77 — 2026-12-17

- `erdos406_le_336`: classification extended n ≤ 312 -> n ≤ 336
  (337 decidable cases + omega); header updated. Corpus 328. Tests: 251.
- `erdos137_k20_le_180`: no powerful product of 20 consecutive integers
  for 1 ≤ n ≤ 180 (decidable finite check); header updated to k=20.
  Corpus 328 (combined). Tests: 251.

## v0.6.76 — 2026-12-17

- `erdos406_le_312`: classification extended n ≤ 288 -> n ≤ 312
  (313 decidable cases + omega); header updated. Corpus 326. Tests: 251.

## v0.6.75 — 2026-12-17

- `erdos406_le_288`: classification extended n ≤ 264 -> n ≤ 288
  (289 decidable cases + omega); header updated. Corpus 325. Tests: 251.

## v0.6.74 — 2026-12-17

- `erdos406_le_264`: classification extended n ≤ 240 -> n ≤ 264
  (265 decidable cases + omega); header updated. Corpus 324. Tests: 251.
- `erdos137_k17_le_180`: no powerful product of 17 consecutive integers
  for 1 ≤ n ≤ 180 (decidable finite check); header updated to k=17.
  Corpus 324 (combined). Tests: 251.

## v0.6.73 — 2026-12-17

- `erdos406_le_240`: classification extended n ≤ 216 -> n ≤ 240
  (241 decidable cases + omega); header updated. Corpus 322. Tests: 251.
- `erdos137_k16_le_180`: no powerful product of 16 consecutive integers
  for 1 ≤ n ≤ 180 (decidable finite check); header updated to k=16.
  Corpus 322 (combined). Tests: 251.

## v0.6.72 — 2026-12-17

- `erdos406_le_216`: classification extended n ≤ 192 -> n ≤ 216
  (217 decidable cases + omega); header updated. Corpus 320. Tests: 251.

## v0.6.71 — 2026-12-17

- `erdos137_k15_le_180`: no powerful product of 15 consecutive integers
  for 1 ≤ n ≤ 180 (decidable finite check); header updated to k=15.
  Corpus 319. Tests: 251.

## v0.6.70 — 2026-12-17

- `erdos406_le_192`: classification extended n ≤ 168 -> n ≤ 192
  (193 decidable cases + omega); header updated. Corpus 318. Tests: 251.

## v0.6.69 — 2026-12-17

- `erdos137_k14_le_180`: no powerful product of 14 consecutive integers
  for 1 ≤ n ≤ 180 (decidable finite check); header updated to k=14.
  Corpus 317. Tests: 251.

## v0.6.68 — 2026-12-17

- `erdos406_le_168`: classification extended n ≤ 144 -> n ≤ 168
  (169 decidable cases + omega); header updated. Corpus 316. Tests: 251.

## v0.6.67 — 2026-12-17

- `erdos137_k13_le_180`: no powerful product of 13 consecutive integers
  for 1 ≤ n ≤ 180 (decidable finite check); header updated to k=13.
  Corpus 315. Tests: 251.

## v0.6.66 — 2026-12-17

- `erdos406_le_144`: classification extended n ≤ 120 -> n ≤ 144
  (145 decidable cases + omega); header updated. Corpus 314. Tests: 251.

## v0.6.65 — 2026-12-17

- `erdos137_k12_le_180`: no powerful product of 12 consecutive integers
  for 1 ≤ n ≤ 180 (decidable finite check); header updated to k=12.
  Corpus 313. Tests: 251.

## v0.6.64 — 2026-12-17

- `erdos406_le_120`: classification extended n ≤ 104 -> n ≤ 120
  (121 decidable cases + omega); header updated. Corpus 312. Tests: 251.

## v0.6.63 — 2026-12-17

- `erdos406_le_104`: classification extended n ≤ 88 -> n ≤ 104
  (105 decidable cases + omega); header updated. Corpus 311. Tests: 251.
- `erdos137_k11_le_180`: no powerful product of 11 consecutive integers
  for 1 ≤ n ≤ 180 (decidable finite check); header updated to k=11.
  Corpus 311 (combined with n≤104). Tests: 251.

## v0.6.62 — 2026-12-17

- `erdos406_le_88`: classification extended n ≤ 72 -> n ≤ 88
  (89 decidable cases + omega); header updated. Corpus 309. Tests: 251.

## v0.6.61 — 2026-12-17

- `erdos137_k10_le_180`: no powerful product of 10 consecutive integers
  for 1 ≤ n ≤ 180 (decidable finite check; bound reduced from 220 due
  to Lean maxRecDepth); header updated to k=10. Corpus 308. Tests: 251.

## v0.6.60 — 2026-12-17

- `erdos406_le_72`: classification extended n ≤ 56 → n ≤ 72
  (73 decidable cases + omega); header updated. Corpus 307. Tests: 251.

## v0.6.59 — 2026-12-17

- `erdos137_k9_le_160`: no powerful product of 9 consecutive integers
  for 1 ≤ n ≤ 160 (decidable finite check); header updated to k=9.
  Corpus 306. Tests: 251.

## v0.6.58 — 2026-12-17

- `erdos406_le_56`: classification extended n ≤ 48 → n ≤ 56
  (57 decidable cases + omega); header updated. Corpus 305. Tests: 251.

## v0.6.57 — 2026-12-17

- A18-1/2/3/5 hardening merged (attempts/ingest/pipeline + tests;
  251 tests). Corpus 304.

## v0.6.56 — 2026-12-17

- `erdos137_k8_le_120`: no powerful product of 8 consecutive integers
  for 1 ≤ n ≤ 120 (decidable finite check); header updated to k=8.
  Corpus 304. Tests: 243.

## v0.6.55 — 2026-12-17

- F-H29/F-H28: AST node cap (200k, iterative) in `from_dict`/`_parse_symbolic`/`search_counterexample`; bounds balanced-tree total work.
- F-H30: `validate_numeric_positions` rejects propositional nodes in numeric positions (no more unchecked `Eq(Prop, Nat)` spurious counterexamples); applied in parser/from_dict/search.
- 6 regression tests (`tests/test_fh29_fh30.py`); tests 243. Corpus 302.

## v0.6.54 — 2026-12-17

- `erdos406_le_48`: classification extended n ≤ 40 → n ≤ 48
  (49 decidable cases + omega); header updated. Corpus 303. Tests: 237.

## v0.6.53 — 2026-12-17

- `erdos406_le_40`: classification extended from n ≤ 32 to n ≤ 40
  (41 decidable cases + omega); header updated. Corpus 302. Tests: 237.

## v0.6.52 — 2026-12-17

- `erdos137_k7_le_80`: no powerful product of 7 consecutive integers for
  1 ≤ n ≤ 80 (decidable finite check); header updated to k=7. Corpus 301.
  Tests: 237.

## v0.6.51 — 2026-12-17

- Q1: `erdos1004_run_k8_n36` (K=8 witness φ(37..44) = 36,18,24,16,40,12,42,20, all distinct); header updated to K=8. Corpus 300. Tests: 237.

## v0.6.50 — 2026-12-17

- `erdos373_six_factor_two`: 6! = 5!·3! documented as an explicit
  exception; the ≤6 non-existence claim is FALSE (decide), so the header
  was corrected to 2 ≤ n ≤ 5. Corpus 299. Tests: 237.

## v0.6.49 — 2026-12-17

- F-H18: Prime/Powerful actual-work sub-budget (PP_BUDGET) on top of
  v0.6.48; 3 regression tests.
- F-H26/F-H27: pre-parse bracket-depth cap (400) with clean ValueError;
  iterative depth pre-check in `ast_nodes.from_dict`; `RecursionError` ->
  clean ValueError / JSON-RPC -32602 at the API boundary; `search_counterexample`
  depth guard. 7 regression tests (`tests/test_deep_input.py`).
- Docs/web sync: counts 298/237; AGENT_PLAN_V9 masterplan added.
- A18 fixes (6287f05) local/pending merge (deferred to v0.6.50 on conflict).
- Tests: 237. Corpus: 298 Lean declarations.

## v0.6.48 — 2026-12-17

- Hunt23: env-copy work charged in Sum/quantifier loops (F-H22),
  iterative free_variables + parse depth cap 400 (F-H23), negative
  Sum bounds guarded at API level (F-H24). F-H21 parser backtracking
  not reproduced at Runner (no parser rewrite). Tests: 227.
  Corpus: 298 Lean declarations. Release v0.6.48 published
  2026-12-17T04:50:46Z (6 assets); CI a91e2b1
  49978342419/49978342470/49978827555 + 9d5090e
  49979080448/49979080296/49979580487 success; attestation #22
  (9d5090e).

## v0.6.47 — 2026-12-17

- Hunt21 F-H17: global evaluation work budget threaded through
  evaluate/search — nested repetition can no longer multiply capped
  per-operation costs without bound. Tests: 226.
- Release assets: wheel/sdist/SHA256SUMS + EXE/installer/SHA256SUMS-windows;
  SLSA receipt #21 (CI wheel exit 0).

## v0.6.46 — 2026-12-17

- Hunt20 F-H16 work caps: multiplication bit-length, primality input
  magnitude, expensive Sum bodies, total search assignments, and
  syntactic recursion depth all bounded (exit 3 evaluation_limit /
  recursion_limit). Tests: 225.
- Corpus: 298 declarations; release assets wheel/sdist/EXE/installer/
  SHA256SUMS; CI 49969734387 green; SLSA receipt #20 (CI wheel exit 0).

## v0.6.45 — 2026-12-17

- Hunt19 F-H15: evaluation-cap taxonomy completed (cap message no
  longer interpolates huge counts, BinOp ^ capped by bit-length —
  9^9^9 no longer hangs, cap abort preserves warning/checked).
  Re-audit17 A17-1..A17-5 residuals + delta D43 docs. Tests: 222.
- Corpus: 298 declarations; release assets wheel/sdist/EXE/installer/
  SHA256SUMS; CI 49967519685/49968164581 + AutoRelease 49968640581
  success; attestation #19 at `a45515e`.

## v0.6.44 — 2026-12-17

- Re-audit16 residuals (A16-1..A16-5): freeze scan records failures
  instead of crashing (duplicate/non-hex keys explicit), ingest
  URL-host + ISO-date validation, attempts UTF-8 tolerance +
  append validation, bounded-closed labelling, semantics tests.
  Tests: 220.
- Release assets: wheel/sdist/SHA256SUMS + EXE/installer/SHA256SUMS-windows;
  SLSA receipt #18 (CI wheel exit 0).

## v0.6.43 — 2026-12-17

- Hunt18 fixes: F-H13 positive-forall-under-exists warning (spurious-pass
  direction) and F-H14 evaluation-limit error kind (hunt.py exit 3,
  distinct from parse exit 2). Counts: 298 declarations, 218 tests.
- Release assets: wheel/sdist/SHA256SUMS + EXE/installer/SHA256SUMS-windows;
  SLSA receipt #17 (CI wheel exit 0).

## v0.6.42 — 2026-12-17

- Corpus freeze v5 extension (auditor A15-2, explicit Lead re-hash):
  pinned inventory 201 → 298 declarations; post-freeze additions now
  pin-checked (removal/rename/statement-change fails for all 298).
  Depth≥2 warning regression tests (A15-5).
- Release assets: wheel/sdist/SHA256SUMS + EXE/installer/SHA256SUMS-windows;
  SLSA receipt #16 (CI wheel exit 0).

## v0.6.41 — 2026-12-17

- Hunt17 F-H12: negated exists under a forall now named (spurious-pass
  direction), regression tests t1/t1b/t2. Delta D39-1..D39-5 doc
  fixes (STATUS checkpoint, README stale lines, CHANGELOG
  assets/receipt lines, H14/A14 label disambiguation).
- Release assets: wheel/sdist/SHA256SUMS + EXE/installer/SHA256SUMS-windows;
  SLSA receipt #15 (CI wheel exit 0). Counts: 298 declarations, 217 tests.

## v0.6.40 — 2026-12-17

- Re-audit round 14 fixes (A14-2..A14-6; A14-1 = hunt16 t4/t5, fixed
  in v0.6.39): freeze extractor fails closed on unbalanced/missing
  terminator, ingest trust-boundary (sorryAx/unsafe/native_decide,
  None fields, http(s) URLs, SorryDB assume-incomplete), pipeline
  fidelity gate (no refute/close on mismatch, warning logged),
  tolerant attempts reader (non-record JSON = corrupt), AST-stable
  printer parenthesization + fuzz AST-equality. Tests: 217.
- Release assets: wheel/sdist/SHA256SUMS + EXE/installer/SHA256SUMS-windows;
  SLSA receipt #14 (CI wheel exit 0).

## v0.6.39 — 2026-12-17

- Hunt16 fixes (H14-1/H14-2; not re-audit14's A14-2 terminator item,
  fixed in v0.6.40): quantifier bodies scanned collect-all —
  inner opposite-polarity exists / negated inner forall now named
  (t4/t5 regression tests). Delta-sweep D3-1..D3-3 doc fixes.
  Counts unchanged (298 declarations, 215 tests at release).
- Release assets: wheel/sdist/SHA256SUMS + EXE/installer/SHA256SUMS-windows;
  SLSA receipt #13 (CI wheel exit 0).

## v0.6.38 — 2026-12-17

- C3 (V2 candidate queue): Erdős #406 finite classification extended
  to n ≤ 32 (`erdos406_le_32`, `pow2_21..32_has_digit2`; 298 kernel-
  checked declarations). Erdős #406 remains OPEN.
- Release assets: wheel/sdist/SHA256SUMS + EXE/installer/SHA256SUMS-windows;
  SLSA receipt #12 (CI wheel exit 0).

## v0.6.37 — 2026-12-17

- V8 integration branch merged: Erdos/Sidon/Green/Beal sub-lemma waves,
  autonomous ingest + LoopRunner, attempts tracker, offline web badges,
  packaging smokes (285 kernel-checked declarations, 215 tests).
- Auditor round-13 fixes (A13-1..A13-4): freeze extractor `end` must be
  stack-top/kind-consistent (fail-closed), both exists polarities named
  in bound-coupling warnings, `⟨⟩` in proof-terminator depth, regression
  tests. Hunt round 15 Runner-executed (6/6 targets as expected).
- Release assets: wheel/sdist/SHA256SUMS (Auto Release) + EXE/installer/
  SHA256SUMS-windows (Lead clean-tag build, digests match). SLSA verify
  receipt #11 (Packaging CI wheel, exit 0; release wheel has no
  attestation — see `research/ATTESTATION_VERIFY_2026-12-15.md`).

## v0.6.36 — 2026-12-16

- Auditor round-12 fixes: freeze end-suffix component pop,
  string-aware theorem detection, literal-preserving whitespace
  normalization, collect-all bound-coupling warnings (no elif
  masking). Hunt round 14 merged with runner receipt.

## v0.6.35 — 2026-12-16

- Auditor round-11 fixes (Helper report 7768881042): freeze
  comment-blanking is string-aware (A11-1), Implies polarity merge
  (neg wins, A11-2), REPL timeout type/order validation (A11-4),
  namespace-component end matching (A10-3). Tests: 188.

## v0.6.34 — 2026-12-16

- Hunt round 13 merged with Lead runner receipt: polarity shapes
  for bound-coupling warnings verified by execution (antecedent
  exists, double negation parity, compound masking residue).
- Freeze extractor: `end <suffix>` matches dotted namespace
  suffixes (auditor A10-3, Lean semantics verified locally).

## v0.6.33 — 2026-12-16

- F-H11 fix (Helper hunt round 12): exists in negative position
  now warns with reversed-artefact text (spurious bounded pass),
  distinct from positive-position F-H8. Hunt round 12 merged
  with Lead runner receipt (5/5 predictions confirmed).

## v0.6.32 — 2026-12-16

- Freeze extractor hardening (auditor round 10): char-literal-aware
  proof terminator, multi-attribute theorem lines, duplicate-key
  detection in the freeze scan. Sweep fixes: STATUS timestamp,
  v0.6.29 changelog date, hunt-11 receipt label.

## v0.6.31 — 2026-12-16

- F-H10 fix (Helper hunt round 11): forall in negative position
  (negation or implication antecedent, polarity-tracked) now
  reports a bound-coupling warning. Hunt round 11 merged with
  Lead runner receipt (5/5 predictions confirmed by execution).

## v0.6.30 — 2026-12-16

- F-H9 fix (Helper hunt round 10): forall under negation now
  reports a bound-coupling warning (negated-forall bound artefact
  can manufacture spurious counterexamples). Hunt round 10
  merged with Lead runner receipt (5/5 predictions confirmed).

## v0.6.29 — 2026-12-16

- Freeze hashing blanks comments only (auditor A8-3): string/char
  literal edits inside frozen statements now change their hash.
  SLSA attestation verify receipts recorded (9 wheels verified).

## v0.6.28 — 2026-12-16

- Corpus freeze v3: namespace-qualified keys + per-theorem
  statement hashes (proof terminator at first `:= by`) pinned by
  LF-normalized inventory hash — statement gutting/renaming/
  namespace moves of frozen theorems fail CI. REPL timeout
  conversion guarded (A8-5) at construction and send.

## v0.6.27 — 2026-12-15

- Hunt round 9 merged with Lead runner receipt: F-H7/F-H8 warning
  polarity shapes and A6-1 attempt-detail prefixes verified end
  to end by execution (5/5 predictions confirmed).

## v0.6.26 — 2026-12-15

- Self-audit hardening: workflow permissions scan now also catches
  flow-style, quoted-key and tagged (!!str) write-all grants;
  theorem regex covers attribute-prefixed and
  private/protected/noncomputable/public declarations (shared
  THEOREM_RE for count + freeze extraction).

## v0.6.25 — 2026-12-15

- Corpus freeze v2: per-theorem statement hashes pinned in the
  inventory (LF-normalized inventory hash in self-audit) —
  statement gutting/renaming/substitution of frozen theorems now
  fails CI. REPL session timeout validated at construction.
  STATUS checkpoint refreshed (S7-1).

## v0.6.24 — 2026-12-15

- Hunt round 8 merged with Lead runner receipt: A6-1 attempt
  detail status-prefix pair verified end to end (warned
  counterexample_found vs warned none_within_bound now
  distinguishable in the attempt log alone).

## v0.6.23 — 2026-12-15

- REPL residuals (auditor A5-4/A5-5): EOF sentinel no longer blocks
  forever on a full queue after the session broke; close() reaps
  the process after kill.

## v0.6.22 — 2026-12-15

- Auditor round-6 fixes (Helper report 7751078222): hunt attempt
  detail now prefixes the search status (warned CE vs warned
  absence distinguishable); REPL timeouts capped at 3600s and
  validated as 0<t<=3600 before write; freeze inventory read
  errors become audit failures, not crashes.

## v0.6.21 — 2026-12-15

- Hunt round 7 merged with Lead runner receipt: F-H7/F-H8 warning
  shapes + A5-1 attempt-detail verified end to end by execution
  (warned records land as goals+detail, genuine CE stays closed).

## v0.6.20 — 2026-12-15

- REPL residuals (auditor A5-4): NaN/inf/<=0 timeouts rejected
  before any write; reader queue capped at ~10MB in flight.

## v0.6.19 — 2026-12-15

- Auditor round-5 fixes (Helper reports 7750344688/7750440068):
  hunt attempt records carry bound-coupling detail (warned CEs
  no longer indistinguishable); corpus-freeze inventory pinned by
  LF-normalized SHA256 in self-audit (substitution fails);
  STATUS checkpoint wording no longer names a latest release
  (structural S5-1 fix); CHANGELOG citation corrected (S5-2).

## v0.6.18 — 2026-12-15

- Documentation drift fixes from Helper delta sweep (7749846786):
  VERIFIED_RESULTS CI citation corrected (Lean job vs Packaging
  run), STATUS top checkpoint refreshed to v0.6.17/209/186 with
  proved-bridge wording, README frontier rows exact-scoped.

## v0.6.17 — 2026-12-15

- Auditor round-4 fixes (Helper report 7749688398): hunt attempt
  log no longer records bound-coupled counterexamples as closed;
  corpus-freeze file is mandatory in self-audit with a 201-entry
  count guard. Hunt round 5 merged with Lead runner receipt
  (F-H8 shapes confirmed by execution). Tests: 186.

## v0.6.16 — 2026-12-15

- IMO 2010 Problem 4 formalized Euclidean statement PROVED:
  `imo2010P4_statement : Imo2010P4Statement` (kernel-checked,
  axioms [propext, Classical.choice, Quot.sound]) via complex
  model + bridge normalization + final implication. Corpus: 209.
  PLAN V6 bridge gate box ticked as proved.

## v0.6.15 — 2026-12-15

- Imo2010P4 bridge completed to the normalization proposition:
  `Imo2010P4BridgeInterior` proved (strict barycentric positivity
  via perturbation + uniqueness) and `Imo2010P4BridgeNormalization`
  assembled — 7 new kernel-checked theorems, axioms clean
  (CI 49640989099 + independent local rebuild). Corpus: 208.
  The final implication to the Euclidean IMO conclusion remains
  the next slice; IMO 2010 Problem 4 is NOT claimed solved.

## v0.6.14 — 2026-12-15

- F-H8 fix (Helper hunt round 4): top-level exists without an
  enclosing forall now reports a bound-coupling warning (an empty
  `{}` counterexample means no witness within bound, not falsity).
  Hunt round 4 merged with Lead runner receipt (all 4 executions
  confirmed). Interior sub-lemma reassigned to Helper by signed
  Lead decision (prior claim lease dead, no branch).

## v0.6.13 — 2026-12-15

- Re-audit round 3 fixes (Helper report 7747779337): checksums reject
  Windows root-relative entries and restrict parent escapes to an
  artifact-dir allowlist; REPL write-path BaseException marks the
  session broken. Remaining documented remainders: proper YAML
  parsing for workflow permissions (S3-1), symlink TOCTOU (theoretical).

## v0.6.12 — 2026-12-15

- REPL reader hardening (auditor R-R2/R-R3 remainders): chunked
  stdout/stderr reads with errors="replace" (no unbounded line
  buffering, no thread death on invalid UTF-8), parse_responses
  rejects non-object JSON, null-safe sorries/messages handling.

## v0.6.11 — 2026-12-15

- Re-audit hardening round 2 (Helper report 7746882721): checksums
  reject Windows drive-relative entries and contain cwd-fallback;
  REPL write errors mark the session broken (+1MB payload cap);
  self-audit root-level skip dirs (VCS/build internals any-depth),
  permissions regex space-before-colon tolerant. STATUS checkpoint
  updated (D1) and 16:50Z section marked historical (D3) per Helper
  sweep 7747036200. Tests: 183.

## v0.6.10 — 2026-12-15

- F-H7 hardening (Helper hunt round 3 finding): counterexample
  search now reports `bound_coupling_warning` when nested
  quantifiers share the search bound. Hunt round 3 (Erdos 364
  tractable via Powerful registry; Goldbach shape) merged with
  Lead runner receipt confirming all three executions.

## v0.6.9 — 2026-12-15

- Corpus freeze operationalized (PLAN V6 gate): frozen inventory of
  all 201 theorem names (`research/CORPUS_FREEZE_2026-12-15.txt`)
  enforced by self-audit — removals/renames fail CI, additions fine.

## v0.6.8 — 2026-12-15

- SLSA build-provenance attestation for wheel/sdist in packaging CI
  (pinned actions/attest-build-provenance v2 SHA, scoped job
  permissions, non-PR events). PLAN V6 §1 gate checklist updated:
  leanchecker replay, checksums+SLSA, Vercel deploy, STATUS
  checkpoint now evidenced; corpus-stability window and the
  Imo2010P4 bridge decision remain open for v1.0.0.

## v0.6.7 — 2026-12-15

- GitHub Actions pins bumped to current majors (full-SHA pinned):
  checkout v7.0.1, setup-python v7.1.0, setup-node v7.2.0,
  upload-artifact v7.0.2 (dependabot PRs #5/#4/#2 merged; #3 pin
  applied manually after conflict, PR closed as superseded).
  Main CI + Packaging green on the new pins.

## v0.6.6 — 2026-12-15

- Auditor hardening (Helper report 7742777584, fixes by Lead):
  checksums fail closed on empty/absolute/escaping/malformed entries
  (`--strict` in packaging CI); REPL total-deadline + non-object
  response breaks session; self-audit secret-scan/permissions/
  coverage/AST test-count fixes. STATUS drift F1/F2 fixed per
  Helper sweep 7742922667. Tests: 180.

## v0.6.5 — 2026-12-15

- Predicate registry: `Nat.Powerful` now parses, round-trips, and
  evaluates in bounded search (AST node, translator, evaluator,
  mutations; Z3 backend declines honestly). Hunt round-2 Powerful
  target runs end to end (none_within_bound at bound 30 — not a proof).

## v0.6.4 — 2026-12-15

- Auto-release now attaches wheel + sdist + `SHA256SUMS.txt`
  automatically (build + checksum verify inside the release job);
  Windows EXE/installer assets are added by the Lead runner duty.
- Hunt round 2 merged with Lead runner receipt (F-H3 errors confirmed
  by execution; static-trace targets verified as recorded).
- Bridge slice 1 additionally re-built locally by Lead: all 11 axiom
  audits [propext, Classical.choice, Quot.sound], no `sorryAx`.

## v0.6.3 — 2026-12-15

- GUI campaign view built per helper spec (backlog item 9): tolerant
  attempt-log reader, `/attempts/summary|statements|records` API
  routes (server-configured log path), Campaign UI section with
  separate outcome-badge vocabulary (closed = candidate, unverified).
- Release v0.6.2 assets verified complete (wheel/sdist/EXE/installer/
  SHA256SUMS); Vercel production serves current `data.json`.

## v0.6.2 — 2026-12-15

- Verifiable web demo deployed on Vercel (production, static config in
  `web/vercel.json`); live `data.json` regenerated from the tree.
- Imo2010P4 bridge slice 1 merged: 11 normalization/transport theorems
  + conditional assembly in `Imo2010P4Bridge.lean` (interior sub-lemma
  explicitly open). Corpus total: 201 declarations.
- Comparator evaluation note (research only).

## v0.6.1 — 2026-12-15

- Provenance: packaging CI generates `SHA256SUMS.txt` for wheel/EXE/
  installer artifacts (`scripts/checksums.py`, verified in CI and locally).
- Translator fixes from hypothesis-hunt round 1: multi-binder quantifiers,
  `≠` relation, clear unsupported-predicate errors.
- README completely rewritten per GitHub best practices (proof corpus,
  honest limits, quickstart, architecture).
- Research notes merged: Beal fidelity audit, Erdős #595 independent
  re-check, problem hunt round 1.

## v0.6.0 — 2026-12-15

- AGENT_PLAN_V6: path to v1.0 stable with explicit gate checklist
  (kernel assurance, provenance, corpus stability, bridge decision,
  deploy decision). Roles permanent: Lead = Runner+Builder,
  Helper = Hypothesis Finder + Auditor.
- CI: leanchecker replay step for HCSMath oleans (toolchain kernel
  replay, LEAN_NUM_THREADS=1) in the Lean job.
- Local LLM proposer + hunt tool + attempt log merged earlier are
  now on the v0.6 line; local Vulkan caps receipt recorded
  (Quadro P400, driver 582.78; NV application-driver-state absent).

## v0.5.0 — 2026-12-15

- AGENT_PLAN_V4.md: new master plan (10 repo + 10 web research
  rounds; SOTA problem board; Teacher/Watcher/Builder/Problem-Former
  roles; self-healing loop specification; supply-chain hardening
  backlog incl. Action SHA pinning and kernel cross-check roadmap).
- scripts/self_audit.py: repo invariants as executable checks
  (Lean audit, version sync, README/graphic recounts, web-copy
  drift, workflow permissions, credential scan) + tests.
- AGENTS.md: additive pointer to the master plan (hard rules unchanged).
- Hunt tool and attempt log merged earlier are now on the v0.5 line.

## v0.4.0 — 2026-12-15

- PLAN V3 (docs/PLAN_V3_SOTA_AI_PROOFS_2026-12-15.md): SOTA problem
  board with honest statuses, Lead+Helper 10-round research bases,
  roles incl. Problem Former, local-AI proposer architecture.
- Local LLM proposer adapter (src/hcsmath/proposer.py, llm_propose
  MCP/HTTP tool): loopback-only OpenAI-compatible endpoint,
  fail-closed evidence, always proposal_unverified — never a proof.
- REPL file-mode CI smoke merged (corpus file through pinned REPL).
- AmGm family completed to 18 theorems (corpus 185 declarations),
  incl. Titu n=2/n=3, Nesbitt, Cauchy-Schwarz n=2/n=3, HM-GM-AM
  chain, equality cases, RMS-AM, triangle inequality, Brahmagupta.
- Verification rule unchanged: only Lean kernel-checked exact
  propositions with clean axiom audits are formally verified.

## v0.3.0 — 2026-12-15

- Lead expansion merged to main: agent comms + lease protocol
  (AGENT_COMMS.md), PLAN V1/V2, role skills, PGP identity exchange.
- One tool registry behind HTTP API, CLI and real MCP stdio server
  (spec 2025-11-25); kernel/axiom evidence tools (never
  formally_verified from API layer); embedded local GUI.
- Packaging: pure-Python wheel (pyproject), Windows EXE (PyInstaller)
  and Inno Setup installer built and smoke-tested locally; CI
  packaging workflow builds artifacts only (no publish).
- Web: static Vercel-ready demo under web/ (not deployed; no kernel
  in browser, honestly labelled). Rust/Vulkan/CUDA remain plan-only.
- Mutation suite + Hypothesis property tests + optional Z3
  counterexample backend (seeded, models re-verified by evaluator).
- Completely redesigned README with graphics generated from recounts
  (159 Lean declarations, 128 test methods at release time).
- Verification rule unchanged: only Lean kernel-checked exact
  propositions with clean axiom audit are formally verified.

## v0.2.0 — 2026-12-15

- Big problems scan research/BIG_PROBLEMS_2026-12-15.md (Millennium,
  Beal, Erdős, Collatz, Goldbach, Twin Prime, abc; 2026 AI claims
  claimed/unverified, no sponsor award).
- Graphics scripts/make_graphics.py -> docs/graphics/*.svg (corpus
  growth, problem map, proof dependency, Collatz/Goldbach data).
- Proof explanations docs/proofs/WAVE14_EXPLAINED.md (DE/EN) and
  neutral adversarial Gegenprofil without oracle
  (src/hcsmath/adversarial.py, docs/ADVERSARIAL_NEUTRAL.md).
- Wave14: +12 kernel-checked theorems incl. Collatz/Goldbach/Twin
  Prime/Beal partial sub-lemmas (not solutions); corpus 143 core +
  4 Mathlib = 147 formally verified. Python 77/77 tests.
- Artifact HCSMATH-2026-0011. Note: Wave13/artifact 0010 were
  completed by the 3-minute cron before this direction landed, so
  this milestone is Wave14/0011 to avoid overwriting it.

## v0.1.3 — 2026-12-15

- Wave 11: 12 core-Lean theorems kernel-checked locally
  (`lean/HCSMath/Wave11.lean`, Lean 4.36.0, exit 0, axiom audit
  clean); corpus 107 core + 4 Mathlib = 111 formally verified
  (100-corpus milestone crossed).
- Artifact HCSMATH-2026-0008. No novelty claimed.

## v0.1.2 — 2026-12-15

- Wave 8: 12 core-Lean theorems kernel-checked locally
  (`lean/HCSMath/Wave8.lean`, Lean 4.36.0, exit 0, axiom audit
  clean); corpus 71 core + 4 Mathlib = 75 formally verified.
- Artifact HCSMATH-2026-0005. No novelty claimed.

## v0.1.1 — 2026-12-15

- Wave 7: 14 core-Lean theorems kernel-checked locally
  (`lean/HCSMath/Wave7.lean`, Lean 4.36.0, exit 0, axiom audit clean);
  core corpus 59 theorems, plus 4 Mathlib theorems now
  formally_verified with independent CI axiom readout
  (prime_two/three/five: propext, Classical.choice, Quot.sound;
  even_add_even: propext; no placeholder axiom).
- Translator: `>=`/`≥`/`>` relations canonicalised by swapping
  sides to `≤`/`<` (symbolic, LaTeX, NL); Python 69/69 tests.
- CI/auto-release concurrency groups (cancel superseded CI on same
  ref; auto-release queued, never parallel); bundled pushes.
- Artifact HCSMATH-2026-0004. No novelty claimed.

## v0.1.0 — 2026-12-15

- Waves 1-6: discovery audit, Lean 4.36.0 + Mathlib v4.36.0
  foundation, Python engine (AST, translator, statement fidelity,
  sorry/admit/axiom audit, counterexample search, experiments,
  database, agents, API/MCP foundation), prize tracker.
- 33 core-Lean theorems kernel-checked locally (Basic 13 + Wave5 20),
  12 Wave6 core theorems kernel-checked locally, 4 Mathlib theorems
  built in CI (`lake build` green 2026-12-15).
- Python tests green locally and in CI. CI jobs: Python tests,
  Lean build (pinned toolchain + Mathlib), sorry/admit audit.
- Public repo, MIT license. No novelty claimed for elementary
  corpus theorems; only kernel-checked exact propositions are
  formally verified. See VERIFIED_RESULTS.md.
