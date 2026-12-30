# Research Index

Generated for Q-V23-2 on 2026-12-26 UTC. This index is a navigation aid, not a verification receipt.

## Status and freshness rules

- Use the status vocabulary in `AGENTS.md`: `formally_verified`, `pending_verification`, `claimed / unverified`, `conjecture`, `blocked`, `unverified`.
- External facts require source URL and date checked. Rows older than 14 days are `stale` for G22 freshness review.
- A file existing here does not prove a theorem, benchmark, release, or SOTA claim. Kernel/oracle evidence is required.
- Update this index after each research or engineering slice. Do not delete historical evidence without a recorded disposition.

## Key documents

| Document | Purpose |
|---|---|
| `AGENTS.md` | Supreme hard rules and active-plan contract |
| `AGENT_PLAN_V24.md` | Active masterplan — Blood integration & 3-agent orchestration (ACTIVE by user directive 2026-12-30; prior V21/V23 execution orders now historical) |
| `AGENT_PLAN_V23.md` | Consolidated masterplan — ADOPTED 2026-12-27 via `AGENT_PLAN_V23_ADDENDUM_2026-12-27.md`; execution superseded by V24 (active) |
| `AGENT_PLAN_V23_COMPUTE_ADDENDUM_2026-12-26.md` | Compute, local theorem searcher, and gated self-training plan |
| `STATUS.md` | Latest operational status and blockers |
| `ROADMAP.md` | Current roadmap pointers |
| `VERIFIED_RESULTS.md` | Kernel-checked results only |
| `FAILED_APPROACHES.md` | Failed and blocked research approaches |
| `OPEN_PROBLEMS.md` / `research/OPEN_PROBLEMS_DATA.md` | Open-problem targets and source data |
| `PRIZE_TRACKER.md` / `research/PRIZE_TRACKER_DATA.md` | Prize status and eligibility evidence |
| `research/ERDOS153_TARGET_RECEIPT_2026-12-26.md` | Source-faithful Erdős #153 target receipt |
| `research/CI_ROOT_CAUSE_2026-12-18.md` | Lean CI exit-143 root cause |
| `research/FREEZE_V38_DECISION_2026-12-26.md` | Freeze v38 deferral and acceptance steps |
| `research/LEAN_4371_SPIKE_EVALUATION_2026-12-26.md` | Lean 4.37.1 spike evaluation |
| `research/V6_0_0_READINESS_2026-12-25.md` | v6.0.0 release blockers |

## Topic / date index (slice 1 — 2026-12-30)

Navigation aid only, not a verification receipt. Slice 1 focuses on the
most relevant current files; the full byte-level inventory below is
unchanged. Bulk historical receipts (HUNT/REAUDIT/Q-V17/RELEASE/WEB rounds,
2026-12-15..25) are not individually indexed in this slice — disposition
per the backlog below; do not delete without a recorded disposition.

### Core data registers (freshness-gated, G22)
- `PRIZE_TRACKER_DATA.md` — prize amounts/status/eligibility rules per sponsor; last checked 2026-12-15, refresh from primary sources before new claims.
- `OPEN_PROBLEMS_DATA.md` — open-problem register with per-item source + check date; checked 2026-12-15, page-level re-review 2026-12-30 (Compfiles reservoir, teorth/erdosproblems); per-item status unverified until re-checked.
- `SOLVED_PROBLEMS.md` — registry of kernel-checked solved/partial problems; corpus counts refreshed 2026-12-30 (656 live declarations / 1164 test methods).

### Corpus freeze files (G9 re-hash control)
- `CORPUS_FREEZE_v37_2026-12-25.txt` — ACTIVE pin: 535 declarations (`freeze_inventory.py --check`: 535 pinned vs 656 live).
- `CORPUS_FREEZE_v38_2026-12-26.txt`, `CORPUS_FREEZE_v38_2026-12-27.txt` — v38 candidates (656 declarations), NOT active; re-hash deferred to v3.3.0 prep per `FREEZE_V38_DECISION_2026-12-26.md` (Q-V21-5 / PR #13 decision).
- `CORPUS_FREEZE_2026-12-15.txt`, `CORPUS_FREEZE_v7..v36_*.txt` — historical freezes; read-only.

### Stability / timed-run records
- `stability/q-v17-50/attempts.jsonl` (+ `attempts-initial.jsonl`) — Q-V17-50 stability attempt ledger (JSONL); interim analysis in `Q-V17-50_interim_log_analysis_2026-12-25.md`.
- `stability/q-v17-57/telemetry.jsonl` — Q-V17-57 operating telemetry snapshots (JSONL).

### Lean 4.37.1 spike lane
- `LEAN_4_37_1_EVALUATION_2026-12-23.md`, `LEAN_4371_SPIKE_DECISION_2026-12-25.md`, `LEAN_4371_SPIKE_CI_2026-12-26.md`, `LEAN_4371_SPIKE_EVALUATION_2026-12-26.md`, `LEAN_4371_PARANOID_ADOPTION_2026-12-28.md` — spike evaluation → decision → CI run → evaluation → paranoid-adoption records.

### Documentation reconciliation (V23 debt)
- `DOC_RECONCILIATION_V23_2026-12-26.md` + `DOC_RECONCILIATION_UPDATE_2026-12-26.md` — proposal receipts listing doc-debt blockers with file:line evidence; auditor sign-off required before edits.
- `FREEZE_V38_DECISION_2026-12-26.md` — v38 re-hash deferral decision (Q-V21-5).

### Subdirectories
- `contracts/` — slice/release contracts (v0.6.x–v3.x, `so-rsi-detectors.md`, `Q-V14-*.md`); `contracts/v6.0.0.md` flagged for reconciliation in the disposition backlog.
- `ledger/loop_demo_2026-12-18.jsonl` — loop-demo ledger; `branches/leases.jsonl` — branch lease registry; `calibration/{identity,changed_operator}.json` — calibration records; `fidelity_bridges/*.json` — Collatz/Erdős #137 bridge records; `benchmarks/v0.7.9-windows.json` — Windows benchmark snapshot; `prize_trace/erdos-406.md` — Erdős #406 prize trace.

## Disposition backlog

- `CORPUS_FREEZE_v7` through `v36`: historical freeze files. Keep read-only; v37 is active and v38 re-hash is deferred to v3.3.0 preparation.
- Old `HUNT`/`REAUDIT`/`Q-V17` receipts from 2026-12-15..17: owner must mark accepted, superseded, or blocked; do not silently delete.
- `COMPFILES_TARGETS.md`: stale draft. Supersede with the live compfiles finding recorded in `ERDOS153_TARGET_RECEIPT_2026-12-26.md`.
- `OPEN_PROBLEMS_DATA.md` and `PRIZE_TRACKER_DATA.md`: last checked 2026-12-15; refresh from primary sources before new target claims.
- `research/contracts/v6.0.0.md`: reconcile with the V21/V23 release train before using it as a release contract.
- `research/DOC_RECONCILIATION_V23_2026-12-26.md` + `research/DOC_RECONCILIATION_UPDATE_2026-12-26.md`: 5 remaining blockers (Erdős–Szekeres, IMO 2010 P4, solved-count 7 vs 6, stale check dates, v6.0.0 contract drift) each carry exact file:line evidence, a recommended auditor decision, and a next action. Proposal receipt only — no status changes made; auditor sign-off required before any edit.

## File inventory

| Path | Bytes |
|---|---:|
| `research/ASGI_REMOTE_MODE_RFC_2026-12-23.md` | 4406 |
| `research/ATTESTATION_VERIFY_2026-12-15.md` | 8069 |
| `research/BEAL_FIDELITY_AUDIT_2026-12-15.md` | 7671 |
| `research/benchmarks/v0.7.9-windows.json` | 819 |
| `research/BIG_PROBLEMS_2026-12-15.md` | 6812 |
| `research/BLOCKERS_METHODS_2026-12-20.md` | 3302 |
| `research/BRANCH_DISPOSITION_Q-V20-12_2026-12-26.md` | 5528 |
| `research/BRANCH_DISPOSITION_V17.md` | 3558 |
| `research/BRANCH_DISPOSITION_V19.md` | 4033 |
| `research/BRIDGE_FINAL_IMPLICATION_SCOPE_2026-12-15.md` | 2656 |
| `research/BRIDGE_INTERIOR_SCOPE_2026-12-15.md` | 7705 |
| `research/calibration/changed_operator.json` | 309 |
| `research/calibration/identity.json` | 300 |
| `research/CI_ROOT_CAUSE_2026-12-18.md` | 8015 |
| `research/CI_TIMING_LEDGER.md` | 18441 |
| `research/COMPARATOR_EVALUATION_2026-12-15.md` | 11952 |
| `research/COMPARATOR_LOCAL_PROBE_2026-12-15.md` | 2219 |
| `research/COMPFILES_TARGETS.md` | 2940 |
| `research/contracts/Q-V14-1.md` | 1427 |
| `research/contracts/Q-V14-2.md` | 808 |
| `research/contracts/Q-V14-3.md` | 799 |
| `research/contracts/Q-V14-4.md` | 810 |
| `research/contracts/Q-V14-6-replay.md` | 1001 |
| `research/contracts/so-rsi-detectors.md` | 2362 |
| `research/contracts/v0.6.114.md` | 2650 |
| `research/contracts/v0.6.116.md` | 2243 |
| `research/contracts/v0.6.117.md` | 2703 |
| `research/contracts/v0.6.118.md` | 2256 |
| `research/contracts/v0.7.0.md` | 3010 |
| `research/contracts/v0.7.1.md` | 2516 |
| `research/contracts/v0.7.10.md` | 1666 |
| `research/contracts/v0.7.11.md` | 1852 |
| `research/contracts/v0.7.12.md` | 2607 |
| `research/contracts/v0.7.13.md` | 1936 |
| `research/contracts/v0.7.14.md` | 2906 |
| `research/contracts/v0.7.15.md` | 1464 |
| `research/contracts/v0.7.2.md` | 3342 |
| `research/contracts/v0.7.3.md` | 3113 |
| `research/contracts/v0.7.4.md` | 2868 |
| `research/contracts/v0.7.5.md` | 3013 |
| `research/contracts/v0.7.6.md` | 2379 |
| `research/contracts/v0.7.7.md` | 2627 |
| `research/contracts/v0.7.8.md` | 1677 |
| `research/contracts/v0.7.9.md` | 1550 |
| `research/contracts/v1.0.0.md` | 3923 |
| `research/contracts/v2.0.0.md` | 3314 |
| `research/contracts/v2.1.0.md` | 4456 |
| `research/contracts/v2.1.1.md` | 4833 |
| `research/contracts/v3.0.0.md` | 4615 |
| `research/contracts/v3.0.1.md` | 3857 |
| `research/contracts/v3.1.0.md` | 3342 |
| `research/contracts/v3.2.0.md` | 2560 |
| `research/contracts/v6.0.0.md` | 3580 |
| `research/CORPUS_FREEZE_2026-12-15.txt` | 32852 |
| `research/CORPUS_FREEZE_v10_2026-12-23.txt` | 46755 |
| `research/CORPUS_FREEZE_v13_2026-12-23.txt` | 49399 |
| `research/CORPUS_FREEZE_v14_2026-12-23.txt` | 51587 |
| `research/CORPUS_FREEZE_v15_2026-12-23.txt` | 52055 |
| `research/CORPUS_FREEZE_v16_2026-12-23.txt` | 52267 |
| `research/CORPUS_FREEZE_v17_2026-12-23.txt` | 52625 |
| `research/CORPUS_FREEZE_v18_2026-12-23.txt` | 53062 |
| `research/CORPUS_FREEZE_v19_2026-12-23.txt` | 53429 |
| `research/CORPUS_FREEZE_v20_2026-12-23.txt` | 53745 |
| `research/CORPUS_FREEZE_v21_2026-12-23.txt` | 54112 |
| `research/CORPUS_FREEZE_v22_2026-12-23.txt` | 54479 |
| `research/CORPUS_FREEZE_v23_2026-12-23.txt` | 54846 |
| `research/CORPUS_FREEZE_v24_2026-12-23.txt` | 55213 |
| `research/CORPUS_FREEZE_v25_2026-12-23.txt` | 55327 |
| `research/CORPUS_FREEZE_v26_2026-12-23.txt` | 55661 |
| `research/CORPUS_FREEZE_v27_2026-12-23.txt` | 55906 |
| `research/CORPUS_FREEZE_v28_2026-12-23.txt` | 56273 |
| `research/CORPUS_FREEZE_v29_2026-12-23.txt` | 56387 |
| `research/CORPUS_FREEZE_v30_2026-12-23.txt` | 56636 |
| `research/CORPUS_FREEZE_v31_2026-12-23.txt` | 57011 |
| `research/CORPUS_FREEZE_v32_2026-12-24.txt` | 57386 |
| `research/CORPUS_FREEZE_v33_2026-12-24.txt` | 57761 |
| `research/CORPUS_FREEZE_v34_2026-12-24.txt` | 58136 |
| `research/CORPUS_FREEZE_v35_2026-12-24.txt` | 58511 |
| `research/CORPUS_FREEZE_v36_2026-12-25.txt` | 59063 |
| `research/CORPUS_FREEZE_v37_2026-12-25.txt` | 59676 |
| `research/CORPUS_FREEZE_v7_2026-12-18.txt` | 41628 |
| `research/CORPUS_FREEZE_v8_2026-12-23.txt` | 45252 |
| `research/CORPUS_FREEZE_v9_2026-12-23.txt` | 45701 |
| `research/DELTA45_A18_DISPOSITION_2026-12-17.md` | 4954 |
| `research/DELTA46_REPORT_DISPOSITION_2026-12-17.md` | 2285 |
| `research/DISCOVERY_AUDIT.md` | 17001 |
| `research/DOC_RECONCILIATION_UPDATE_2026-12-26.md` | 12358 |
| `research/DOC_RECONCILIATION_V23_2026-12-26.md` | 4570 |
| `research/ENGINEERING_PRACTICES_2026-12-18.md` | 5451 |
| `research/ENGINEERING_REVIEW_V16.md` | 4130 |
| `research/ERDOS153_TARGET_RECEIPT_2026-12-26.md` | 7107 |
| `research/ERDOS406_MEMORY_2026-12-18.md` | 3482 |
| `research/ERDOS595_RECHECK_2026-12-15.md` | 7194 |
| `research/FH18_FIX_RECEIPT_2026-12-17.md` | 2759 |
| `research/FH26_FH27_FIX_DESIGN_2026-12-17.md` | 4265 |
| `research/fidelity_bridges/collatz-prefix.json` | 876 |
| `research/fidelity_bridges/erdos137-length46.json` | 723 |
| `research/fidelity_bridges/erdos137-length47.json` | 723 |
| `research/fidelity_bridges/erdos137-length48.json` | 784 |
| `research/fidelity_bridges/erdos137-length49.json` | 784 |
| `research/FREEZE_GENERATOR_RECONCILIATION_2026-12-24.md` | 1626 |
| `research/FREEZE_V38_DECISION_2026-12-26.md` | 2126 |
| `research/GITHUB_HARDENING_STATUS_2026-12-26.md` | 3392 |
| `research/GOV_DESIGN_SECURITY_RESEARCH_2026-12-26.md` | 5683 |
| `research/GUI_CAMPAIGN_VIEW_SPEC_2026-12-15.md` | 12493 |
| `research/HARDWARE_PROFILE_2026-12-18.md` | 5904 |
| `research/HELPER_AUDIT_AMGM_BRIDGE_2026-12-15.md` | 4247 |
| `research/HELPER_QUEUE_2026-12-17.md` | 2116 |
| `research/HUNT15_REAUDIT13_LEAD_2026-12-17.md` | 2653 |
| `research/HUNT16_LEAD_2026-12-17.md` | 1999 |
| `research/HUNT17_LEAD_2026-12-17.md` | 2241 |
| `research/HUNT18_LEAD_2026-12-17.md` | 1691 |
| `research/HUNT19_REAUDIT17_LEAD_2026-12-17.md` | 2560 |
| `research/HUNT20_LEAD_2026-12-17.md` | 1678 |
| `research/HUNT21_LEAD_2026-12-17.md` | 1967 |
| `research/HUNT22_RUNNER_2026-12-17.md` | 5256 |
| `research/HUNT23_LEAD_2026-12-17.md` | 1658 |
| `research/HUNT24_RUNNER_2026-12-17.md` | 3999 |
| `research/HUNT25_DISPOSITION_2026-12-17.md` | 3877 |
| `research/HUNT_ROUND10_HELPER_2026-12-16.md` | 12560 |
| `research/HUNT_ROUND11_HELPER_2026-12-16.md` | 12358 |
| `research/HUNT_ROUND12_HELPER_2026-12-16.md` | 13211 |
| `research/HUNT_ROUND13_HELPER_2026-12-16.md` | 14126 |
| `research/HUNT_ROUND14_HELPER_2026-12-16.md` | 12851 |
| `research/HUNT_ROUND15_HELPER_2026-12-16.md` | 9562 |
| `research/HUNT_ROUND3_HELPER_2026-12-15.md` | 7807 |
| `research/HUNT_ROUND3_RUNNER_2026-12-15.md` | 1021 |
| `research/HUNT_ROUND4_HELPER_2026-12-15.md` | 10198 |
| `research/HUNT_ROUND5_HELPER_2026-12-15.md` | 10206 |
| `research/HUNT_ROUND6_HELPER_2026-12-15.md` | 10422 |
| `research/HUNT_ROUND7_HELPER_2026-12-15.md` | 11135 |
| `research/HUNT_ROUND8_HELPER_2026-12-15.md` | 10501 |
| `research/HUNT_ROUND9_HELPER_2026-12-15.md` | 10900 |
| `research/LEAN_4371_SPIKE_CI_2026-12-26.md` | 1534 |
| `research/LEAN_4371_SPIKE_DECISION_2026-12-25.md` | 2435 |
| `research/LEAN_4371_SPIKE_EVALUATION_2026-12-26.md` | 1871 |
| `research/LEAN_4_37_1_EVALUATION_2026-12-23.md` | 9758 |
| `research/ledger/loop_demo_2026-12-18.jsonl` | 2440 |
| `research/LOCAL_AI_TRAINING_GATES_2026-12-15.md` | 7944 |
| `research/LOCAL_WEB_PARITY_MATRIX.md` | 15651 |
| `research/LOOP_DEMO_2026-12-18.md` | 2169 |
| `research/MUTATION_PROBE_2026-12-25.json` | 5772 |
| `research/MUTATION_PROBE_2026-12-25.md` | 6891 |
| `research/OPEN_PROBLEMS_DATA.md` | 6623 |
| `research/OPEN_QUESTIONS_V15.md` | 2831 |
| `research/P02_erdos137_record.md` | 4173 |
| `research/P03_erdos406_record.md` | 4835 |
| `research/P04_schur_s2_receipt.md` | 1841 |
| `research/P06_collatz_affine_record.md` | 2516 |
| `research/P25_receipt.md` | 6058 |
| `research/POWERFUL_PREDICATE_AUDIT_2026-12-19.md` | 3953 |
| `research/PRIZE_LANDSCAPE_2026-12-18.md` | 4737 |
| `research/prize_trace/erdos-406.md` | 4720 |
| `research/PRIZE_TRACKER_DATA.md` | 10350 |
| `research/PROBLEM_HUNT_2026-12-15.md` | 4038 |
| `research/PROBLEM_HUNT_ROUND2_2026-12-15.md` | 10270 |
| `research/PROOF_PAPER_GENERATOR_PLAN.md` | 5923 |
| `research/PYINSTALLER_BENCHMARK_2026-12-23.md` | 944 |
| `research/PYODIDE_SPIKE_2026-12-15.md` | 2955 |
| `research/Q-V17-08_audit.md` | 17566 |
| `research/Q-V17-08_baseexception_followup.md` | 4974 |
| `research/Q-V17-08_baseexception_init_followup.md` | 3076 |
| `research/Q-V17-08_compatibility_characterization.md` | 2473 |
| `research/Q-V17-08_semaphore_followup.md` | 5255 |
| `research/Q-V17-09_audit.md` | 9866 |
| `research/Q-V17-09_disposition.md` | 7123 |
| `research/Q-V17-24_statement_records.md` | 1937 |
| `research/Q-V17-24_wsl_receipt.md` | 1998 |
| `research/Q-V17-44_receipt.md` | 3167 |
| `research/Q-V17-47_cache_recovery_receipt.md` | 2332 |
| `research/Q-V17-49_blocked_receipt.md` | 2106 |
| `research/Q-V17-50_interim_log_analysis_2026-12-25.md` | 1268 |
| `research/Q-V17-51_statement_record.md` | 3666 |
| `research/Q-V17-52_erdos_szekeres_proof_record.md` | 5314 |
| `research/Q-V17-52_receipt.md` | 4575 |
| `research/Q-V17-53_audit_discrepancy_disposition.md` | 2927 |
| `research/Q-V17-53_bundle_disposition_proposal.md` | 5739 |
| `research/Q-V17-53_bundle_prereview.md` | 5759 |
| `research/Q-V17-53_documentation_followup.md` | 3385 |
| `research/Q-V17-53_formalization_audit.md` | 11964 |
| `research/Q-V17-53_generator_receipt.md` | 12512 |
| `research/Q-V17-53_publication_receipt.md` | 14803 |
| `research/Q-V17-53_web_parity_receipt.md` | 7140 |
| `research/Q-V17-54_receipt.md` | 4809 |
| `research/Q-V17-55_independent_reaudit_2026-12-25.md` | 2162 |
| `research/Q-V17-55_receipt.md` | 13764 |
| `research/Q-V17-56_receipt.md` | 4733 |
| `research/Q-V17-57_telemetry_receipt.md` | 3313 |
| `research/Q-V17-58_audit.md` | 14724 |
| `research/Q-V17-59_cleanroom_audit.md` | 6217 |
| `research/Q-V17-59_deterministic_fix_receipt.md` | 5486 |
| `research/Q-V17-59_preparation_receipt.md` | 5796 |
| `research/Q-V19-11_PRIMARY_SOURCE_SPOTCHECK_2026-12-25.md` | 2569 |
| `research/Q-V19-14_FINAL_REPORT_TEMPLATE_AND_INTERIM_2026-12-25.md` | 2932 |
| `research/RE_AUDIT_ROUND11_HELPER_2026-12-16.md` | 6241 |
| `research/RE_AUDIT_ROUND13_HELPER_2026-12-16.md` | 5152 |
| `research/REAUDIT16_LEAD_2026-12-17.md` | 1645 |
| `research/REAUDIT19_2026-12-17.md` | 2029 |
| `research/REAUDIT21_2026-12-17.md` | 2142 |
| `research/REAUDIT22_2026-12-17.md` | 1928 |
| `research/REAUDIT23_2026-12-17.md` | 1849 |
| `research/REAUDIT24_2026-12-17.md` | 1540 |
| `research/REAUDIT25_2026-12-17.md` | 1820 |
| `research/REAUDIT26_2026-12-17.md` | 1940 |
| `research/REAUDIT27_2026-12-17.md` | 1819 |
| `research/REAUDIT28_2026-12-17.md` | 1565 |
| `research/REAUDIT29_2026-12-17.md` | 1370 |
| `research/REAUDIT30_2026-12-17.md` | 1258 |
| `research/REAUDIT31_2026-12-17.md` | 1620 |
| `research/REAUDIT32_2026-12-17.md` | 3931 |
| `research/REAUDIT33_2026-12-17.md` | 1900 |
| `research/REAUDIT34_2026-12-17.md` | 2217 |
| `research/REAUDIT35_2026-12-17.md` | 1704 |
| `research/REAUDIT36_2026-12-17.md` | 1840 |
| `research/REAUDIT39_2026-12-17.md` | 1887 |
| `research/REAUDIT40_2026-12-17.md` | 1809 |
| `research/RELEASE_v0.6.112_2026-12-18.md` | 3096 |
| `research/RELEASE_v0.6.113_2026-12-18.md` | 2872 |
| `research/RELEASE_v0.6.114_2026-12-18.md` | 2227 |
| `research/RELEASE_v0.6.115_2026-12-18.md` | 1895 |
| `research/RELEASE_v0.6.117_2026-12-19.md` | 2611 |
| `research/RELEASE_v0.6.118_2026-12-19.md` | 1720 |
| `research/RELEASE_v0.7.0_2026-12-19.md` | 2364 |
| `research/RELEASE_v0.7.1_2026-12-19.md` | 1182 |
| `research/RELEASE_v0.7.2_2026-12-19.md` | 1453 |
| `research/RELEASE_v0.7.3_2026-12-19.md` | 1082 |
| `research/RELEASE_v0.7.4_2026-12-19.md` | 849 |
| `research/RELEASE_v0.7.5_2026-12-19.md` | 979 |
| `research/RELEASE_v0.7.6_2026-12-19.md` | 797 |
| `research/RELEASE_v0.7.7_2026-12-19.md` | 698 |
| `research/REPL_PANTOGRAPH_SPIKE_2026-12-15.md` | 5738 |
| `research/REPLAY_EVALUATION.md` | 981 |
| `research/SESSION_REPORT_2026-12-18.md` | 4758 |
| `research/SHWTY_DISPOSITION_2026-12-19.md` | 2508 |
| `research/SHWTY_V1_AUDIT_2026-12-23.md` | 14967 |
| `research/SHWTY_V1_REAUDIT_2026-12-23.md` | 10184 |
| `research/SOLVED_PROBLEMS.md` | 5439 |
| `research/SOLVED_PROBLEMS_GATE_DESIGN.md` | 2310 |
| `research/SOTA_PRIZE_AND_REFERENCE_SCAN_2026-12-25.md` | 4790 |
| `research/SQLITE_WAL_BENCHMARK_2026-12-23.md` | 1088 |
| `research/SQLITE_WAL_PROCESS_BENCHMARK_2026-12-25.md` | 1839 |
| `research/stability/q-v17-50/attempts-initial.jsonl` | 2920 |
| `research/stability/q-v17-50/attempts.jsonl` | 860670 |
| `research/stability/q-v17-57/telemetry.jsonl` | 627400 |
| `research/SYSTEM_EXPANSION_PLAN.md` | 3781 |
| `research/TAG_SURGERY_2026-12-18.md` | 2289 |
| `research/TOOLING_EXPANSION_V19_2026-12-25.md` | 3341 |
| `research/TOOLING_ROUTING_2026-12-18.md` | 6738 |
| `research/UIUX_DEPLOY_MASTERPLAN_V21_2026-12-25.md` | 20879 |
| `research/v1.0.0_gate_checklist.md` | 5060 |
| `research/V16_SOURCE_INVENTORY.jsonl` | 24668 |
| `research/V1_GATE_MATRIX_2026-12-16.md` | 3694 |
| `research/V1_GATE_STATUS_2026-12-17.md` | 6355 |
| `research/V2_1_0_RELEASE_PREPARATION.md` | 4080 |
| `research/V2_1_1_RELEASE_PREPARATION.md` | 4253 |
| `research/V2_CANDIDATES_2026-12-16.md` | 6818 |
| `research/V2_ROADMAP.md` | 3310 |
| `research/V3_MAJOR_IMPLEMENTATION_RECEIPT.md` | 3937 |
| `research/V3_MAJOR_PLAN.md` | 4499 |
| `research/V3_MAJOR_RESEARCH.md` | 5561 |
| `research/V6_0_0_READINESS_2026-12-25.md` | 2159 |
| `research/VULKAN_CAPS_2026-12-15.md` | 2259 |
| `research/WAVE5_LITERATURE_2026-12-15.md` | 6044 |
| `research/WEB_RECHECK_2026-12-16.md` | 9778 |
| `research/WEB_RECHECK_2026-12-18.md` | 8047 |
| `research/WEB_ROUNDS_D_2026-12-15.md` | 4054 |
