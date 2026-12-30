# V23 Documentation Debt — Final Sweep Closure (2026-12-30)

- **Purpose:** final sweep record for the V23 §1.1 documentation debt. Lists
  what was checked, what was fixed in this sweep, and what remains open with
  reasons. Review note only — no mathematical claims changed, no `lean/`
  files touched, no hard rules in `AGENTS.md` modified.
- **Verification:** `scripts/self_audit.py` (Python 3.14) → ok, 0 failures,
  0 warnings (656 theorems / 1164 test methods / version 3.18.0).

## Checked in this sweep

- Repo-wide grep for stale plan pointers ("active masterplan", "Active
  plan", V21/V22/V23/V24 references) across all root and `research/` docs.
- Same-day contradiction topics (Erdős–Szekeres, IMO 2010 P4, test counts,
  hashes) in `STATUS.md`, `VERIFIED_RESULTS.md`, `research/SOLVED_PROBLEMS.md`,
  cross-checked against `research/DOC_RECONCILIATION_UPDATE_2026-12-26.md`
  (the Q-V23-3 proposal receipt listing the 5 known blockers).
- Current generated data: `VERSION` (3.18.0), `self_audit.py` counts
  (656 theorems / 1164 tests / 3.18.0), freeze v37 pins.

## Fixed in this sweep (2 items)

1. **`ROADMAP.md` intro paragraph** — stale current-state metadata:
   active masterplan was V21 (now V24, ACTIVE by user directive 2026-12-30);
   V23 was "proposed" (now adopted 2026-12-27 via addendum, superseded by
   V24); V20 called "the previous active masterplan" (muddled); local
   `VERSION` was 3.2.0 (now 3.18.0, verified against the `VERSION` file and
   `self_audit.py`).
2. **`AGENT_PLAN_V23.md` status line** — was "Proposed consolidated
   masterplan … V21 remains the active masterplan until … adopts V23"
   (now: ADOPTED 2026-12-27 via the V23 addendum, execution superseded by
   V24 ACTIVE 2026-12-30; verified against the addendum and V24 headers).

## Closed in earlier slices of this debt series

- `README.md` lines 72/114/221/222 — active-plan pointers now cite V24;
  prior-orders list includes the V23 addendum.
- `research/INDEX.md` — topic/date index slice 1 added; Key-documents table
  rows now point to V24 (active) and record V23 adopted-then-superseded.
- `research/SOLVED_PROBLEMS.md` header — stale corpus counts refreshed to
  656 live declarations (freeze v37 pins 535) / 1164 test methods.
- `VERIFIED_RESULTS.md` + `STATUS.md` — same-day Erdős–Szekeres
  proved-vs-blocked contradiction marked SUPERSEDED with dated banners
  (pre-PR #9 state preserved verbatim).
- `AGENTS.md` — plan-chain prose corrected: V24 ACTIVE, V23
  adopted-then-superseded, V22/V21/V20 and earlier historical; hard rules
  untouched.
- `research/FRESHNESS_REVIEW_2026-12-30.md` — review note for the 2026-12-15
  check dates in `OPEN_PROBLEMS_DATA.md` / `PRIZE_TRACKER_DATA.md`.
- `research/DISPOSITION_REVIEW_2026-12-30.md` — disposition review for 122
  old receipt/freeze files.

## Remaining open items — deliberately NOT changed (reasons)

1. **IMO 2010 P4 proved-vs-partial (DOC_RECONCILIATION Blocker 2).**
   `imo2010P4_statement` is a kernel-checked theorem pinned in freeze v37
   (`Imo2010P4Bridge.lean:542`), but whether the formalized
   `Imo2010P4Statement` is statement-faithful to the original IMO 2010
   Problem 4 requires a statement-fidelity audit — a mathematical judgment
   needing auditor sign-off (AGENTS.md rule 8). Not changed.
2. **Solved count 7 vs 6 (Blocker 3).** `README.md` counts 7 solved incl.
   Cauchy-Schwarz + Sum of Squares; `research/SOLVED_PROBLEMS.md` lists 6
   rows. Freeze v37 pins `cauchy_schwarz_two/three/four/five`, so the
   registry is missing rows — but adding them is a mathematical-claim
   registry change, and the count (7 combined vs 8 split) needs an auditor
   decision. Not changed.
3. **`research/contracts/v6.0.0.md` drift (Blocker 5).** Stale counts
   (523/785, version 3.0.1) and old queue naming; per the reconciliation
   recommendation it stays DRAFT and is re-based only when v6.0.0 release
   preparation is scheduled. Not changed.
4. **Plan files V11–V21 headers** ("Status: Active masterplan") record their
   adoption-time status; they are dated historical plan documents, left
   verbatim (the accurate current chain lives in `AGENTS.md` and
   `ROADMAP.md`). `STATUS.md`/`CHANGELOG.md` dated entries are historical
   logs by design.

## Closure statement

The V23 §1.1 documentation debt is **closed for this sweep**: all items that
could be fixed as pure documentation (stale plan pointers, stale generated
counts, same-day Erdős–Szekeres contradiction, missing index/disposition/
freshness records) are fixed. The remaining items are mathematical-claim or
fidelity-audit decisions that require auditor/owner sign-off and were
 deliberately not made here.
