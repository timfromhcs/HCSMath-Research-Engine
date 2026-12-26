# AGENT_PLAN_V23 Addendum — Stable releases and endless RSI operation (2026-12-26)

- **Status:** Proposed addendum to V23. It does not create V24 and does not change the anti-churn rule.
- **Hard boundary:** `AGENTS.md` hard rules override this addendum. V21 remains active until V23 is adopted.
- **Purpose:** Continue autonomous work in a stable build → test → fix → research → release cycle without fake green or release spam.

## 1. Stable release policy

A stable push/tag/release is allowed only as a complete gated slice:

1. The intended change is committed; unrelated dirty files are not mixed into the release.
2. Local HEAD and the target commit are recorded explicitly. Any difference from the GitHub release target is reconciled before pushing.
3. `python scripts/self_audit.py` reports 0 failures and 0 warnings.
4. `python scripts/check_change.py` passes.
5. Full test suite passes: `PYTHONPATH=src python -m unittest discover -s tests`.
6. Lint passes: `python -m ruff check src scripts tests`.
7. Lean gates pass as applicable: `lake build`, `AxiomAudit.lean`, and `python scripts/axiom_sweep.py`.
8. `python scripts/release_gate.py` and the slice contract pass.
9. CI is green on the exact release commit.
10. After tagging, `python scripts/verify_release.py <tag>` passes.

The Lead may push/tag/create a GitHub release only when all of the above hold under `AGENTS.md` rule 4. Otherwise the slice is `blocked`, not released. PyPI, Vercel, Pages-live, arXiv, Zenodo, prize submission, SMS, paid compute, and credentials remain separately human-gated.

Cadence: one stable release per verified slice or coherent batch. No release spam and no tag without a green exact-commit CI run.

## 2. Endless RSI cycle

While the session is live and idle, repeat:

```text
SELECT_NEXT_V23_SLICE
-> CHECKPOINT
-> BUILD
-> TEST
-> FIX_ON_FAILURE
-> REBUILD_AND_RETEST
-> SO_RSI_SCAN
-> RESEARCH_NEXT_THEOREM_WHEN_CLEAN
-> VERIFY_KERNEL_AND_FIDELITY
-> RECORD_RESULT
-> COMMIT_IF_AUTHORIZED
-> STABLE_RELEASE_ONLY_IF_ALL_GATES_GREEN
-> NEXT_SLICE
```

Failure handling:

- Capture stdout, stderr, exit code, diff, and duration.
- Extract the exact failing assertion or compiler error.
- Apply one minimal hypothesis and one minimal patch.
- Re-run the affected tests immediately.
- After at most three evidenced fix attempts on one slice, mark it `blocked` with the exact decision needed.
- Never weaken tests or hide a red gate.

Success handling:

- Record the command, exit code, test count, and evidence path.
- Run SO-RSI detectors over the new attempt records.
- Only then select the next theorem or engineering slice.

## 3. Research theorem rules

For every theorem target:

1. Select from `OPEN_PROBLEMS.md` and re-check the primary source and current status.
2. Record the exact source statement verbatim with source and date checked.
3. Record translation choices and statement fidelity before formalization.
4. Formalize in Lean without `sorry`/`admit`.
5. Attempt proof or bounded counterexample search; log every approach, including failures, in `FAILED_APPROACHES.md`.
6. Verify with the Lean kernel, `#print axioms`, and the sorry/admit grep.
7. Add to `VERIFIED_RESULTS.md` only after the exact proposition is kernel-checked.
8. Keep bounded search, Z3, LLM, and REPL output labelled as unverified evidence, never as proof.

## 4. Build-test-fix-result loop

For each code slice:

```text
EDIT -> BUILD -> TEST -> FIX -> BUILD -> TEST -> AUDIT -> RESULT_RECEIPT
```

A result receipt contains:

```text
slice_id, commit_or_dirty_state, command, exit_code, test_count,
so_rsi_counts, evidence_paths, blocker_or_next_slice
```

## 5. 2-minute reminder and autonomy limits

- A 120-second reminder may wake the session to continue the next V23 slice.
- The reminder is not a wait condition, gate, restart, push, tag, or release.
- Scheduled prompts run only while the session is live and idle; missed runs are not caught up.
- No unattended external publishing, SMS, paid service, credential use, or prize submission.

## 6. Operational definition of “Paradise”

“Paradise” means the operational end state of V23:

- All V23 exit criteria are passed or explicitly `blocked` with exact decisions.
- No red build, test, audit, or release gate is hidden.
- Stable releases are verified on exact commits.
- Research ledgers and verified results are current and source-faithful.
- No unauthorized third-party reverse engineering or external action occurred.

This is an engineering state, not a claim that all mathematics or all open problems are solved.

## 7. Immediate next slices

1. Finish the SO-RSI loop integration: full tests, lint, self-audit, and receipt.
2. Q-V23-3/4/5: real-repo freshness, RealLean test lane, workflow YAML validation.
3. Q-V23-1/2: documentation reconciliation and `research/INDEX.md`.
4. Q-V23-11: first pure Rust module with parity tests.
5. Q-V23-14/15: authorized WebSite Auditor and Ranorex evaluations only when a target app/site is available.
6. Continue existing Lean 4.37.1, timed-run, PGP, and human-review blockers without pretending they are complete.
