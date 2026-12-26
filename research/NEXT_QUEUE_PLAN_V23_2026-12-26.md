# Next Queue Plan — V23 Remaining Items (2026-12-26)

- **Status:** plan-only overview. No workflow change, no push, no tag, no
  release, no mathematical status change. Every row cites its evidence file;
  nothing here invents dates, run ids, or claims.
- **Branch:** `text/v23-5` (basis: Release v3.6.0 post-release receipt,
  commit `892fee5`).
- **Queue source:** `AGENT_PLAN_V23.md` §8 (Q-V23-0..21). This document
  covers only the still-open items Q-V23-12, 14, 15, 16, 17, 18, 19, 20, 21.
- **Prioritization rationale:** by decision readiness — items where a
  concrete owner decision unblocks work rank first; human-gated or
  default-blocked items rank last.

## Priority order

1. **Q-V23-12** — PR-scoped Lake-Cache-Experiment (plan ready, needs branch/PR decision)
2. **Q-V23-16 / Q-V23-17** — Lean 4.37.1 adoption decision / Freeze v38 re-hash
3. **Q-V23-14** — WebSite Auditor authorized SEO benchmark (needs authorized target site)
4. **Q-V23-15** — Ranorex authorized UI-test evaluation (needs target app + official CLI/API)
5. **Q-V23-19** — Timed finals Q-V17-50/57 (elapsed-time bound)
6. **Q-V23-18** — PGP signatures / human review packets (key-holder gated)
7. **Q-V23-20** — Release decisions (all release gates green)
8. **Q-V23-21** — Optional SMS integration (**blocked by default**)

---

## 1. Q-V23-12 — PR-scoped Lake-Cache-Experiment

- **Status:** Plan complete, execution deferred. Queue initial status
  "ready as experiment" (`AGENT_PLAN_V23.md` §8).
- **Evidence:**
  - `research/Q-V23-12_PR_LAKE_CACHE_PLAN_2026-12-26.md` — full experiment
    design: hypothesis, proposed `pr-` cache-key schema, risks, rollback,
    explicit deferral of execution (§7).
  - `research/CI_ROOT_CAUSE_2026-12-18.md` — cold-cache chain F3/F10
    (saves restricted to main pushes, ci.yml:278,284).
  - `.github/workflows/ci.yml` — restore lines 162–175, main-only save
    conditions lines 277/283, concurrency lines 16–24.
- **Next action:** Owner decision: authorize an execution slice (ci.yml diff
  + branch CI runs + evidence collection per plan §4) or keep deferred.
  Execution requires its own authorization and re-run of
  `self_audit.py`, `check_change.py`, `validate_workflows.py`,
  `check_toolchain_pins.py` before any workflow change (plan §7).
- **Blocker:** Branch/PR execution authorization — not yet granted. No
  workflow edit, push, or CI run is authorized by the existing plan receipt.

## 2. Q-V23-16 / Q-V23-17 — Lean 4.37.1 adoption / Freeze v38 re-hash

- **Status:** Q-V23-16 "in progress externally"; Q-V23-17 "deferred to
  v3.3.0 prep" (`AGENT_PLAN_V23.md` §8). Main remains pinned on Lean
  `4.36.0`; the 4.37.1 spike is not adopted (`AGENT_PLAN_V23.md` line 30).
- **Evidence:**
  - `AGENT_PLAN_V23.md` line 30 (pin table), line 72 / R3 (v4.37.1 stable,
    v4.38.0-rc2 pre-release per leanprover/lean4 releases, checked
    2026-12-26), lines 203–204 (Wave 5 blockers).
- **Next action:** Collect the spike run ids and record an adoption
  decision (adopt / keep separate) as a decision record; only then prepare
  the v38 re-hash with a G9 receipt or a defer-with-reason.
- **Blocker:** Q-V23-16 spike runs are external/in progress — no run ids
  or decision record exist in this repo yet. Q-V23-17 is explicitly
  deferred until v3.3.0 preparation unless evidence changes.

## 3. Q-V23-14 — WebSite Auditor authorized SEO benchmark

- **Status:** "target site required" (`AGENT_PLAN_V23.md` §8). No
  authorized target site exists; no audit receipt exists.
- **Evidence:**
  - `AGENT_PLAN_V23.md` §2.2 boundary 4 (official desktop UI/docs only; no
    official public CLI/API found — R17), §3 R11/R12/R13 (official product
    and help pages confirmed 2026-12-26), G59 (SEO target consent),
    Wave 4 (line 197).
  - `AGENT_PLAN_V23_ADDENDUM_2026-12-26.md` §7 item 5 (evaluate only when a
    target app/site is available).
- **Next action:** Human provides an authorized target site (owner
  authorization + robots.txt compliance); then run only official WebSite
  Auditor desktop UI workflows within license and record an SEO audit
  receipt.
- **Blocker:** No authorized target site. No official public CLI/API
  exists, so no scripted/CI path may be assumed.

## 4. Q-V23-15 — Ranorex authorized UI-test evaluation

- **Status:** "target app required" (`AGENT_PLAN_V23.md` §8). No target
  app, no CLI/API verification, no test receipt.
- **Evidence:**
  - `AGENT_PLAN_V23.md` §2.2 boundary 3 (official UI/API/samples only;
    CLI/CI usage must be verified in public Ranorex documentation before
    execution), Wave 4 (line 198), §8 queue row.
  - `AGENT_PLAN_V23_ADDENDUM_2026-12-26.md` §7 item 5.
- **Next action:** Human provides a target app for authorized HCSMath UI
  tests; verify public Ranorex CLI/CI documentation first — otherwise use
  Studio UI/samples; record a test receipt.
- **Blocker:** No target app; official CLI/API path unverified. No
  decompilation or license bypass permitted (§2.2 boundaries 1–2).

## 5. Q-V23-19 — Timed finals Q-V17-50/57

- **Status:** "elapsed-time bound" (`AGENT_PLAN_V23.md` §8). Q-V17-50 is a
  14-day unattended bounded-loop stability run; Q-V17-57 is a 30-day
  continuous operating report (`AGENT_PLAN_V17.md` queue lines 580, 587).
  Both runs are still active — interim evidence only.
- **Evidence:**
  - `research/Q-V17-50_interim_log_analysis_2026-12-25.md` — INTERIM,
    run still active; 1150 `exit=` lines, 1 nonzero exit at
    2026-12-25T12:44:55Z (`NameError: IntLit`), so not every iteration green.
  - `research/Q-V17-57_telemetry_receipt.md` — telemetry snapshots only;
    explicitly not the final `research/OPERATING_REPORT_V6.md`.
- **Next action:** Let the elapsed-time windows complete; then produce the
  signed final reports with segmented windows disclosed (per queue exit
  evidence: "Signed reports with segmented windows").
- **Blocker:** Elapsed time — the 14-/30-day windows have not elapsed.
  No early finalization; interim logs must not be presented as finals.

## 6. Q-V23-18 — PGP signatures and human review packets

- **Status:** "key-holder/human bound" (`AGENT_PLAN_V23.md` §8). README
  platform matrix records Windows EXE & Installer as unsigned with PGP
  signing human-gated (`research/DOC_RECONCILIATION_V23_2026-12-26.md`).
- **Evidence:**
  - `AGENT_PLAN_V23.md` line 205 (Wave 5: PGP signatures and human review
    packets remain key-holder/human-gated), line 285 (human/gated list
    includes key-holder actions).
  - `research/Q-V17-53_publication_receipt.md` line 258 ("Requires the
    human key holder").
- **Next action:** Human key holder performs signing/review through the
  approved process; receipts are filed as key-holder/human receipts.
- **Blocker:** Key holder / human availability. No autonomous signing,
  no credential use.

## 7. Q-V23-20 — Release decisions

- **Status:** "gated" (`AGENT_PLAN_V23.md` §8). V23 released v3.3.0,
  v3.4.0, v3.5.0 (and the v3.6.0 post-release receipt is the current
  branch basis); any further release requires all gates green on the
  exact commit.
- **Evidence:**
  - `research/RELEASE_NOTES_V23_2026-12-26.md` — verified release rows for
    v3.3.0/v3.4.0/v3.5.0 (tags, CI run ids, `verify_release.py` exit 0).
  - `AGENT_PLAN_V23_ADDENDUM_2026-12-26.md` §1 — 10-point stable release
    policy (self_audit 0/0, check_change, full tests, lint, Lean gates,
    release_gate, exact-commit CI green, verify_release after tag).
  - `AGENT_PLAN_V23.md` §6 Wave 6 — no tag/release until all gates green.
- **Next action:** When a new slice is ready, run the full gate chain
  (self_audit, check_change, unittest, ruff, Lean gates, release_gate,
  exact-commit CI) and only then decide tag/release.
- **Blocker:** All release gates must be green on the exact commit; any
  red gate means `blocked`, not released. External channels (PyPI,
  Vercel, Pages-live, arXiv, Zenodo, prize submission) remain separately
  human-gated.

## 8. Q-V23-21 — Optional SMS integration

- **Status:** **blocked by default** (`AGENT_PLAN_V23.md` §8, line 199,
  §2.2 boundary 5, G54).
- **Evidence:**
  - `AGENT_PLAN_V23.md` §2.2 boundary 5 (Diafaan SMS excluded by default;
    claimed premium/paid subscription unverified; no SMS sent, no
    credentials used without a separate concrete human instruction),
    G54 (external action consent), line 199 ("SMS remains blocked by
    default").
  - `AGENT_PLAN_V23_ADDENDUM_2026-12-26.md` §1 and §5 (no unattended
    SMS; human-gated).
- **Next action:** None autonomously. Only a separate concrete human
  instruction plus license review can reopen this item.
- **Blocker:** Hard human gate — blocked by default; no credentials, no
  sending, no subscription assumption.

---

## Decision summary for the owner

| # | Item | Decision needed | Gated on |
|---|---|---|---|
| 1 | Q-V23-12 | Authorize execution slice (ci.yml diff + branch CI) or keep deferred | Branch/PR authorization |
| 2 | Q-V23-16/17 | Adopt or keep-separate Lean 4.37.1 spike; then v38 re-hash go/no-go | External spike run ids + decision record |
| 3 | Q-V23-14 | Provide authorized target site | Human target authorization + robots.txt |
| 4 | Q-V23-15 | Provide target app; verify official CLI docs | Human target app + doc verification |
| 5 | Q-V23-19 | Wait for elapsed windows, then sign finals | Elapsed time (14d / 30d) |
| 6 | Q-V23-18 | Key holder signs / reviews | Human key holder |
| 7 | Q-V23-20 | Per-slice release go/no-go | All gates green on exact commit |
| 8 | Q-V23-21 | Remains blocked by default | Separate concrete human instruction + license review |

## Gates for this document

This commit adds one file under `research/` only. Gates run at commit
time: `scripts/self_audit.py`, `scripts/check_change.py`,
`scripts/validate_workflows.py`, `scripts/check_readme_freshness.py`.
