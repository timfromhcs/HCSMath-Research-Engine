# Documentation Reconciliation — Update Proposal (Q-V23-3, 2026-12-26)

- **Branch:** `text/v23-3` (basis: Release v3.4.0)
- **Supersedes/extends:** `research/DOC_RECONCILIATION_V23_2026-12-26.md` (written against the v3.2.0-era state on branch `v23-consolidated`)
- **Scope:** documentation-only update proposal. No mathematical status, proof, citation, release, or count was invented or changed. No edits to `VERIFIED_RESULTS.md`, `STATUS.md`, `FAILED_APPROACHES.md`, or any Lean source.
- **Hard rule:** `AGENTS.md` overrides; `formally_verified` requires the exact Lean-kernel-checked proposition with no `sorry`/`admit`/`sorryAx`.
- **Note on state drift:** since the V23 doc was written, the release train moved from v3.2.0 to **v3.4.0** (`VERSION`, `pyproject.toml:7`), and the corpus moved from 543/919 to **552 Lean declarations / 948 Python test methods** (README.md:10-12,56; `web/data.json`). All line references below are against the current `text/v23-3` checkout.

## Blocker 1 — Erdős–Szekeres proved-vs-blocked contradiction

### Evidence (exact file:line)

| # | Location | Content |
|---|---|---|
| 1.1 | `VERIFIED_RESULTS.md:257-270` | Section "P01 Erdős–Szekeres theorem (full proof, kernel-checked, 2026-12-23)": `erdos_szekeres_list` + `erdos_szekeres_real` listed as proved, axioms `[propext, Classical.choice, Quot.sound]`, merged via PR #9. |
| 1.2 | `VERIFIED_RESULTS.md:272-276` | Section "Q-V17-52 Erdős–Szekeres definitions": "The full theorem is NOT proved (see FAILED_APPROACHES.md)." |
| 1.3 | `VERIFIED_RESULTS.md:298-303` | "Full Erdős–Szekeres theorem proof: **BLOCKED**"; approach (a) Mathlib-conversion failed, approach (b) not tried. |
| 1.4 | `STATUS.md:1230-1241` | "2026-12-23 — Q-V17-52 / P01 Erdős-Szekeres: **SOLVED ✅** (SHWTY 2, merged PR #9)" — full kernel-checked proof, 556-line file. |
| 1.5 | `STATUS.md:1272-1289` | "2026-12-23 — Q-V17-52 Erdős–Szekeres Theorem Formalization: **BLOCKED ⚠️**" — same date, contradictory status. |
| 1.6 | `STATUS.md:290-303` | "2026-12-25 — Q-V20-2/3 closed as **premised-stale**: Erdős–Szekeres proof already landed (PR #9)"; `FAILED_APPROACHES.md` supersession entry appended. |

### Recommended auditor decision

**RESOLVED — mark as proved.** The 2026-12-25 close-out (1.6) already establishes that the full proof pre-existed via PR #9 (`erdos_szekeres_list` + `erdos_szekeres_real`, independent pigeonhole route, not the blocked Mathlib-conversion approach). The Q-V17-52 "BLOCKED" entries (1.2, 1.3, 1.5) describe an earlier state of the same file and were superseded. The contradiction is documentation staleness, not a mathematical dispute.

### Concrete next action

Auditor decision: confirm `formally_verified` for Erdős–Szekeres per AGENTS.md (kernel-checked `erdos_szekeres_list`/`erdos_szekeres_real`, allowlisted axioms only). Then, in a separate audited slice, annotate the Q-V17-52 section in `VERIFIED_RESULTS.md` (lines 272-303) and the 2026-12-23 BLOCKED entry in `STATUS.md` (lines 1272-1289) as **superseded by P01/PR #9** — pointer edit only, no status rewrite. Not executed in this slice.

## Blocker 2 — IMO 2010 P4 proved-vs-partial contradiction

### Evidence (exact file:line)

| # | Location | Content |
|---|---|---|
| 2.1 | `VERIFIED_RESULTS.md:873-887` | Section "Imo2010P4 final implication: Euclidean statement proved": `HCSMath.imo2010P4_statement : Imo2010P4Statement` in `lean/HCSMath/Imo2010P4Bridge.lean`, kernel-checked by CI run 49643662261, axioms `[propext, Classical.choice, Quot.sound]`, no `sorryAx`. "This is the complete formalized Euclidean statement as recorded in the repository." |
| 2.2 | `VERIFIED_RESULTS.md:630-641` | Earlier entry: power-of-point lemma "does NOT prove Imo2010P4Statement… or IMO 2010 Problem 4." |
| 2.3 | `research/SOLVED_PROBLEMS.md:29` | Registry row 12: "IMO 2010 Problem 4 \| statement + bridge + complex formula \| … \| **partial**". |
| 2.4 | `STATUS.md:1970` | "Imo2010P4 full proof open (complex route in progress); statement-only formalizations are NOT verified results." |
| 2.5 | `README.md:61-62` | "Partial: 9 (… IMO 2010 P4 …)" — counted as partial, not solved. |

### Recommended auditor decision

**PARTIALLY RESOLVED — split the propositions.** The kernel-checked `Imo2010P4Statement` (2.1) is a *formalized* Euclidean statement recorded in the repo, but the registry (2.3) and STATUS (2.4) track the *original IMO 2010 Problem 4* as partial/open. These are not necessarily contradictory: the formalized statement may be a restricted/fidelity-recorded variant. The open question is whether `Imo2010P4Statement` is statement-faithful to the original IMO problem (fidelity record in `lean/HCSMath/Imo2010P4.lean` per AGENTS.md rule 8).

### Concrete next action

Auditor decision: run/confirm the statement-fidelity audit of `Imo2010P4Statement` against the original IMO 2010 Problem 4 text. If faithful → move registry row 12 from "partial" to "solved" (with the exact proved proposition named). If not faithful → keep "partial" and annotate VERIFIED_RESULTS.md:873 that the proved proposition is a variant, not the full IMO problem. Not executed in this slice.

## Blocker 3 — Solved count 7 vs 6 registry rows (+ missing Cauchy-Schwarz/Sum-of-Squares rows, stale registry corpus)

### Evidence (exact file:line)

| # | Location | Content |
|---|---|---|
| 3.1 | `README.md:58-60` | "Solved problems: **7** (AM-GM, Category C, Erdős-Szekeres, Schur S(2)=5, Bernoulli, Chebyshev, Cauchy-Schwarz + Sum of Squares)." |
| 3.2 | `research/SOLVED_PROBLEMS.md:11-17` | "Solved" registry table lists only **6 rows** (AM-GM, Category C, Erdős-Szekeres, Schur S(2)=5, Bernoulli, Chebyshev). No Cauchy-Schwarz or Sum-of-Squares row. |
| 3.3 | `VERIFIED_RESULTS.md:70-73` | "P19 Cauchy-Schwarz for 5 terms (kernel-checked, 2026-12-23)": `HCSMath.CauchySchwarz5`, Lagrange identity, axioms allowlisted. |
| 3.4 | `VERIFIED_RESULTS.md:85-88` | "P16 Sum of Squares inequality (kernel-checked, 2026-12-23)": `HCSMath.SumSquares`, axioms allowlisted. |
| 3.5 | `VERIFIED_RESULTS.md:90-93` | "P15 Cauchy-Schwarz for 4 terms (kernel-checked, 2026-12-23)": `HCSMath.CauchySchwarz4`. |
| 3.6 | `research/SOLVED_PROBLEMS.md:6-7` | Registry header: "Last updated: 2026-12-24. Corpus: **523 declarations (freeze v35), 661 Python test methods**." — stale. |
| 3.7 | `README.md:10-12,56` | Current: **552 Lean declarations / 948 test methods** (badges + prose + `web/data.json` `test_methods: 948`). |

### Recommended auditor decision

**RESOLVED — add the two missing registry rows and refresh the corpus header.** Cauchy-Schwarz (P15/P19) and Sum of Squares (P16) are kernel-checked with allowlisted axioms in `VERIFIED_RESULTS.md` (3.3-3.5); the README already counts them (3.1). The registry is simply missing the rows. The corpus header (3.6) is stale by two freezes (v35 → v37 active, v38 deferred).

### Concrete next action

In one audited commit: add registry rows for Cauchy-Schwarz (4- and 5-term) and Sum of Squares to `research/SOLVED_PROBLEMS.md` "Solved" table (rows 7-8), update "Last updated" to 2026-12-26, and refresh the corpus line to 552 declarations / 948 test methods (freeze v37). This makes the registry consistent with README (7 solved) — but note README counts "Cauchy-Schwarz + Sum of Squares" as one combined item while the registry would list them as separate rows; the auditor should decide whether the count stays 7 (combined) or becomes 8 (split). Not executed in this slice.

## Blocker 4 — Stale primary-source check dates

### Evidence (exact file:line)

| # | Location | Content |
|---|---|---|
| 4.1 | `research/OPEN_PROBLEMS_DATA.md:3` | "Date checked: **2026-12-15**" (file header). |
| 4.2 | `research/OPEN_PROBLEMS_DATA.md:17,24,31,38,45` | Per-item "Date checked: 2026-12-15" for all 5 Tier-1 targets. |
| 4.3 | `research/PRIZE_TRACKER_DATA.md:3` | "Date checked: **2026-12-15**" (file header). |
| 4.4 | `research/PRIZE_TRACKER_DATA.md:11` | Status column header "Status (2026-12-15)" for all Clay Millennium rows. |
| 4.5 | `research/PRIZE_TRACKER_DATA.md:27` | Beal row: "Status (2026-12-15): Not awarded. Secondary reports (14–15 Dec 2026) claim…" |
| 4.6 | `research/INDEX.md:38` | Disposition backlog already flags: "OPEN_PROBLEMS_DATA.md and PRIZE_TRACKER_DATA.md: last checked 2026-12-15; refresh from primary sources before new target claims." |

### Recommended auditor decision

**CONFIRMED STALE — refresh required before any new target/claim.** Both files are 11 days old at the time of writing; per `research/INDEX.md` freshness rule, rows older than 14 days are `stale` for G22. The 2026 claimed-solution landscape (Riemann, Navier–Stokes, Beal, Yang–Mills) is exactly the kind of fast-moving status that must be re-checked against primary sources.

### Concrete next action

Schedule a primary-source re-check of `OPEN_PROBLEMS_DATA.md` and `PRIZE_TRACKER_DATA.md` (Clay, AMS, erdosproblems.com, Compfiles dashboard) and update the "Date checked" fields. This is a documentation refresh only — no status changes to any problem. Not executed in this slice (requires web access to primary sources).

## Blocker 5 — Release-contract drift: `research/contracts/v6.0.0.md` vs V21/V23 release train

### Evidence (exact file:line)

| # | Location | Content |
|---|---|---|
| 5.1 | `research/contracts/v6.0.0.md:1-9` | "Slice contract — v6.0.0: release readiness (DRAFT)" for "Q-V17-60" — old queue naming, DRAFT status. |
| 5.2 | `research/contracts/v6.0.0.md:49` | Required evidence cites "523 theorems, 785 test methods, **version 3.0.1**" — stale counts and version. |
| 5.3 | `AGENT_PLAN_V21.md:1-8` | V21 is the **active masterplan** "`v3.2.0 -> v6.0.0`" (adopted 2026-12-26). |
| 5.4 | `AGENT_PLAN_V23.md:5-8` | V23 is **proposed** only; "V21 remains the active masterplan until TimFromHCS explicitly adopts V23." |
| 5.5 | `VERSION` / `pyproject.toml:7` | Current version: **3.4.0** (release train has moved past v3.2.0). |
| 5.6 | `README.md:67,180-185` | README already points to V21 as active `v3.4.0 → v6.0.0` masterplan; "Current release: **v3.4.0**." |
| 5.7 | `research/INDEX.md:39` | Disposition backlog: "research/contracts/v6.0.0.md: reconcile with the V21/V23 release train before using it as a release contract." |

### Recommended auditor decision

**CONFIRMED DRIFT — contract must be re-based before use.** The v6.0.0 contract (5.1-5.2) references the Q-V17-60 queue, version 3.0.1, and 523/785 counts — all three are two release cycles and two freezes behind. The active plan is V21 (5.3), V23 is proposed-not-active (5.4), and the current release is v3.4.0 (5.5-5.6). The contract is not usable as a release contract in its current form.

### Concrete next action

When v6.0.0 release preparation is actually scheduled: re-base `research/contracts/v6.0.0.md` onto the then-active plan (V21 or adopted V23), refresh the queue references (Q-V17-60 → current queue), version (3.0.1 → current), and corpus counts. Until then, keep it marked DRAFT and do not use it for any release gate. Not executed in this slice.

## Explicitly unchanged in this slice

- `VERIFIED_RESULTS.md`, `STATUS.md`, `FAILED_APPROACHES.md`, `SOLVED_PROBLEMS.md`, `OPEN_PROBLEMS_DATA.md`, `PRIZE_TRACKER_DATA.md`, `research/contracts/v6.0.0.md`, all Lean sources, test counts, README badges, and all release artifacts. No push, tag, or GitHub release was performed.
- This document is a **proposal receipt only**. All auditor decisions above require owner/auditor sign-off before any edit.

## Gates run in this slice (2026-12-26, `text/v23-3`)

| Gate | Command | Result |
|---|---|---|
| self_audit | `python scripts/self_audit.py` | `ok: true`, 0 failures; counts: 552 theorems / 948 tests / version 3.4.0 / 756 files |
| check_change | `python scripts/check_change.py` | `ok: true`, 0 failures; fidelity bridges 5 records 0 failures; readme-freshness OK; freshness OK; lean replay 13 replayed + 57 excluded = full inventory |
| validate_workflows | `python scripts/validate_workflows.py` | `workflows: OK`, exit 0 |
| check_readme_freshness | `python scripts/check_readme_freshness.py` | `readme-freshness: OK`, exit 0
