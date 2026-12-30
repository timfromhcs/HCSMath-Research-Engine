# V23 Documentation Debt — COMPLETE (2026-12-30)

- **Purpose:** closing note for the V23 §1.1 documentation reconciliation.
  Summarizes the completed documentation fixes with pointers to each
  artifact. Documentation only — no mathematical claims changed, no `lean/`
  files touched, no hard rules in `AGENTS.md` modified.
- **Final verification (2026-12-30, Python 3.14):**
  `scripts/self_audit.py` → ok, 0 failures, 0 warnings (656 theorems /
  1164 test methods / version 3.18.0); `tests/test_readme_hero.py` → 5
  passed; `git status` → clean (all fixes committed by the orchestrator
  through `077c815`).

## Completed reconciliation, by artifact

### Plan chain reconciled to V24 (ACTIVE, user directive 2026-12-30)
- `AGENTS.md` — master-plan prose corrected: V24 ACTIVE; V23 adopted
  2026-12-27 via addendum then superseded; V22/V21/V20 and earlier
  historical. Hard rules 1–8 untouched.
- `ROADMAP.md` — intro paragraph: active masterplan V24; V23 adopted via
  addendum then superseded; local `VERSION` 3.18.0.
- `README.md` lines 72/114/221/222 — active-plan pointers cite V24; prior
  orders list includes the V23 addendum.
- `research/INDEX.md` — Key-documents table rows (V24 active; V23
  adopted-then-superseded) + topic/date index slice 1.
- `AGENT_PLAN_V23.md` — status line: ADOPTED 2026-12-27 via addendum,
  superseded by V24.

### Release statements reconciled to v3.18.0
- `README.md` line 46 — latest published release v3.18.0 (2026-12-27T21:48:26Z
  per GitHub; local tag `v3.18.0`).
- `README.md` line 52 — `verify_release.py` passed for v3.18.0 (exit 0,
  run 2026-12-30: 8 assets, checksums and attestations all ok).
- `README.md` line 224 — current release v3.18.0 published
  2026-12-27T21:48:26Z (stale "latest is v3.17.0" removed).
- `README.md` lines 117/121/123 — platform matrix heading date 2026-12-30;
  CLI/Python API/MCP and Windows EXE & Installer "Released (`v3.18.0`)".
- Final README cleanliness sweep: no `v3.2.0`, no `v3.17.0`, no
  V21/V22/V23-as-active references remain.

### Corpus counts reconciled
- `research/SOLVED_PROBLEMS.md` header — 656 live Lean declarations
  (freeze v37 pins 535; v38 candidate not active) / 1164 Python test
  methods; last updated 2026-12-30.

### Same-day Erdős–Szekeres contradiction resolved
- `VERIFIED_RESULTS.md` — definitions section marked SUPERSEDED with dated
  banner (pre-PR #9 state preserved verbatim).
- `STATUS.md` — 2026-12-23 BLOCKED entry marked SUPERSEDED with dated
  banner (same-day SOLVED entry via PR #9 preserved).

### Review notes created (for auditor / human sign-off)
- `research/FRESHNESS_REVIEW_2026-12-30.md` — entries in
  `OPEN_PROBLEMS_DATA.md` / `PRIZE_TRACKER_DATA.md` dated 2026-12-15 needing
  live primary-source re-verification (prize statuses, open problem
  statements, register counts).
- `research/DISPOSITION_REVIEW_2026-12-30.md` — 122 old receipt/freeze
  files grouped by type with keep/archive recommendations and reasons.
- `research/FIDELITY_NOTES_2026-12-30.md` — Erdős #373 header quote vs
  reported live statement; IMO 2010 P4 fidelity audit pending; solved-count
  7 vs 6 pending auditor decision.
- `research/V23_DOC_DEBT_CLOSED_2026-12-30.md` — final-sweep closure record.
- `research/INDEX.md` slice 1 — topic/date index of current research files.

## Remaining open items (NOT documentation-fixable; need auditor/owner)

1. IMO 2010 P4 statement-fidelity audit (`Imo2010P4Statement` vs original
   IMO problem) — AGENTS.md rule 8; see FIDELITY_NOTES item 2.
2. Solved-count 7 vs 6 registry rows (Cauchy-Schwarz / Sum of Squares) —
   mathematical-claim registry change + count decision; see FIDELITY_NOTES
   item 3.
3. `research/contracts/v6.0.0.md` re-base — stays DRAFT until v6.0.0
   release preparation is scheduled.
4. Live primary-source re-checks listed in FRESHNESS_REVIEW (no live web
   access was available in the documentation slices).

## Closure statement

All V23 §1.1 documentation debt items that could be closed as pure
documentation are closed and verified green (self_audit 0/0,
test_readme_hero 5 passed, clean git status). The remaining items are
mathematical-claim, fidelity-audit, or live-web re-check decisions that
require auditor/owner sign-off and were deliberately not made here.
