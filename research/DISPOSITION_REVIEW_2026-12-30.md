# Disposition Review — 2026-12-30 (research/ old receipts & freeze files)

- **Purpose:** review note only (V23 §1.1 debt: "old receipts and freeze files
  need disposition"). Lists old receipt/freeze files in `research/`, grouped by
  type, each with a keep/archive recommendation and a one-line reason.
- **Nothing was deleted or modified** by this note. Recommendations only — any
  archival move or deletion requires a recorded owner disposition per the
  `research/INDEX.md` disposition backlog and AGENTS.md rule 7 (honest status;
  no silent deletion of historical evidence).
- **Recommendation vocabulary:**
  - `KEEP (active)` — still referenced by ongoing processes, pending reviews,
    or current plans.
  - `KEEP (read-only archive)` — historical evidence; retain unchanged; owner
    may mark accepted / superseded / blocked in the INDEX.md backlog.
  - `ARCHIVE candidate` — superseded; optional move to `research/archive/` in a
    later slice with a recorded disposition. Deletion is never recommended
    without owner sign-off.
- Cross-references: `research/INDEX.md` (disposition backlog + slice-1 topic
  index), `research/FREEZE_V38_DECISION_2026-12-26.md`, STATUS.md entries.

## A. Superseded corpus freeze files (29 files)

| File(s) | Recommendation | Reason |
|---|---|---|
| `CORPUS_FREEZE_2026-12-15.txt` | KEEP (read-only archive) | Earliest dated freeze snapshot; G9 baseline evidence. |
| `CORPUS_FREEZE_v7_2026-12-18.txt` | KEEP (read-only archive) | Explicit G9 re-hash (381 declarations) at the time; superseded by active v37. |
| `CORPUS_FREEZE_v8..v10_2026-12-23.txt` (3 files) | KEEP (read-only archive) | G9 re-hash series; superseded by v37. |
| `CORPUS_FREEZE_v13..v31_2026-12-23.txt` (19 files; v11/v12 not present) | KEEP (read-only archive) | G9 re-hash series; superseded by v37. |
| `CORPUS_FREEZE_v32..v35_2026-12-24.txt` (4 files) | KEEP (read-only archive) | G9 re-hash series; superseded by v37. |
| `CORPUS_FREEZE_v36_2026-12-25.txt` | KEEP (read-only archive) | Immediate predecessor of active v37 (529 declarations). |

Not in scope (keep as-is): `CORPUS_FREEZE_v37_2026-12-25.txt` is the **active
pin** (535 declarations); `CORPUS_FREEZE_v38_2026-12-26.txt` and
`..._2026-12-27.txt` are **candidates, not active** — re-hash deferred to v3.3.0
prep per `FREEZE_V38_DECISION_2026-12-26.md` (Q-V21-5 / PR #13).

## B. HUNT round receipts (25 files, 2026-12-15..17)

| File(s) | Recommendation | Reason |
|---|---|---|
| `HUNT_ROUND3_HELPER/RUNNER_2026-12-15.md` … `HUNT_ROUND15_HELPER_2026-12-16.md` (14 files) | KEEP (read-only archive) | Signed-queue hypothesis-hunt receipts; process evidence, superseded by later plans (V12+). |
| `HUNT15..HUNT25_*_2026-12-17.md` (11 files) | KEEP (read-only archive) | Lead/Runner hunt receipts; `HUNT25_DISPOSITION` is itself a disposition record (Q-H2). |

Owner decision still needed per file (accepted / superseded / blocked) per the
INDEX.md backlog; no silent deletion.

## C. REAUDIT receipts (20 files, 2026-12-17)

| File(s) | Recommendation | Reason |
|---|---|---|
| `REAUDIT16`, `REAUDIT19`, `REAUDIT21..36`, `REAUDIT39`, `REAUDIT40` (20 files) | KEEP (read-only archive) | Re-audit evidence for v0.6.x merge/tag releases; historical record of release verification. |

## D. Q-V17 receipts / audits / dispositions (33 files, 2026-12-23..25)

### D1. KEEP (active) — pending reviews, running processes, or open dispositions (16 files)

| File(s) | Reason |
|---|---|
| `Q-V17-08_audit.md`, `Q-V17-08_baseexception_followup.md`, `Q-V17-08_baseexception_init_followup.md`, `Q-V17-08_compatibility_characterization.md`, `Q-V17-08_semaphore_followup.md` (5) | Q-V17-8 follow-ups IN PROGRESS per STATUS.md (raw `conn`/commit policy documented; SHWTY PGP, Lead V11, human review pending). |
| `Q-V17-09_audit.md`, `Q-V17-09_disposition.md` (2) | Q-V17-9 cache disposition IN PROGRESS (SHWTY PGP signature, Lead V11 review, human review pending). |
| `Q-V17-50_interim_log_analysis_2026-12-25.md` | Interim analysis of the RUNNING Q-V17-50 stability ledger; final report is elapsed-time-bound. |
| `Q-V17-53_audit_discrepancy_disposition.md`, `Q-V17-53_bundle_disposition_proposal.md`, `Q-V17-53_bundle_prereview.md`, `Q-V17-53_documentation_followup.md`, `Q-V17-53_formalization_audit.md`, `Q-V17-53_generator_receipt.md`, `Q-V17-53_publication_receipt.md`, `Q-V17-53_web_parity_receipt.md` (8) | Publication bundle disposition remains DRAFT; PGP signature + human review pending. |
| `Q-V17-55_independent_reaudit_2026-12-25.md`, `Q-V17-55_receipt.md` (2) | Re-audit PASS / dry-run submission package; human review still pending. |
| `Q-V17-57_telemetry_receipt.md` | Q-V17-57 telemetry process running. |
| `Q-V17-59_cleanroom_audit.md`, `Q-V17-59_deterministic_fix_receipt.md`, `Q-V17-59_preparation_receipt.md` (3) | Q-V17-59 preparation receipts; third-party verification remains pending per README. |

### D2. KEEP (read-only archive) — historical receipts (17 files)

| File(s) | Reason |
|---|---|
| `Q-V17-24_statement_records.md`, `Q-V17-24_wsl_receipt.md` (2) | Completed statement records and WSL receipt (2026-12-23). |
| `Q-V17-44_receipt.md` | Category C Benchmark receipt — completed and verified (2026-12-23). |
| `Q-V17-47_cache_recovery_receipt.md` | Cache recovery drill receipt — completed (2026-12-23). |
| `Q-V17-49_blocked_receipt.md` | Circuit-breaker blocked receipt — historical blocked state. |
| `Q-V17-51_statement_record.md` | Erdős–Szekeres statement record — superseded by the landed proof (PR #9). |
| `Q-V17-52_receipt.md`, `Q-V17-52_erdos_szekeres_proof_record.md` (2) | Record the pre-PR #9 blocked state; superseded by the completed kernel-checked proof (see STATUS.md / VERIFIED_RESULTS.md supersession banners, 2026-12-30). |
| `Q-V17-54_receipt.md` | Erdős #406 prize-trace completion receipt (2026-12-24). |
| `Q-V17-56_receipt.md` | G25 eligibility-label reconciliation receipt (2026-12-24); the stale v1.0.0 G25 checkbox is a separate human decision. |
| `Q-V17-58_audit.md` | Independent external audit report — DONE / PASS per STATUS.md. |

## E. RELEASE receipts (15 files)

| File(s) | Recommendation | Reason |
|---|---|---|
| `RELEASE_v0.6.112..v0.7.7_*.md` (14 files, 2026-12-18/19) | ARCHIVE candidate (keep read-only) | Release-gate evidence (G4/G10/G12/G13) for long-superseded versions; current VERSION is 3.18.0 and the tags remain on GitHub. |
| `RELEASE_NOTES_V23_2026-12-26.md` | KEEP (active/recent) | V23-era release notes, recent. |

## F. Newer Q- files — out of old-receipt scope (6 files)

| File(s) | Recommendation | Reason |
|---|---|---|
| `Q-V19-11_PRIMARY_SOURCE_SPOTCHECK_2026-12-25.md`, `Q-V19-14_FINAL_REPORT_TEMPLATE_AND_INTERIM_2026-12-25.md`, `Q-V21-9_SO_RSI_INTERIM_2026-12-27.md`, `Q-V23-9_COVERAGE_TYPECHECK_2026-12-26.md`, `Q-V23-12_PR_LAKE_CACHE_PLAN_2026-12-26.md`, `Q-V24-3_COMPFILES_RESELECT_2026-12-27.md` (6) | KEEP (active) | Recent (2026-12-25..27) and referenced by current plans / timed runs. |

## Execution notes

- This note recommends; it deletes and modifies nothing. No file was touched by
  this slice.
- Suggested next step (later slice, with recorded disposition): owner marks each
  `KEEP (read-only archive)` entry accepted / superseded / blocked in the
  `research/INDEX.md` disposition backlog; `ARCHIVE candidate` entries may be
  moved to `research/archive/` only with a recorded owner disposition.
- Counts: 29 superseded freeze files + 25 HUNT + 20 REAUDIT + 33 Q-V17 +
  15 RELEASE = **122 files** in disposition scope; 6 newer Q- files noted as
  keep-active.
