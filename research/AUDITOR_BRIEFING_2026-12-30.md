# Auditor Briefing — 2026-12-30 (for TimFromHCS)

- **Purpose:** concise briefing of the open items from the V23 documentation
  reconciliation that require auditor / owner sign-off. Documentation only —
  **no changes were made** by agents to mathematical claims, Lean files, or
  registry data.
- **Sources:** `research/FIDELITY_NOTES_2026-12-30.md`,
  `research/V23_DOC_DEBT_COMPLETE_2026-12-30.md` (remaining-items section,
  lines 64–75), `research/DOC_RECONCILIATION_UPDATE_2026-12-26.md`.
- All line references below were verified in this checkout on 2026-12-30.

## Open items requiring sign-off

### 1. IMO 2010 P4 statement-fidelity audit — DECISION NEEDED
- **Evidence pointers:** `research/FIDELITY_NOTES_2026-12-30.md:54-77` (item
  2); `research/V23_DOC_DEBT_COMPLETE_2026-12-30.md:66-68` (open item 1);
  `lean/HCSMath/Imo2010P4Bridge.lean:542` (theorem `imo2010P4_statement`);
  `research/CORPUS_FREEZE_v37_2026-12-25.txt:336` (pinned);
  `VERIFIED_RESULTS.md:883-895` ("Euclidean statement proved" section);
  `research/SOLVED_PROBLEMS.md:29` (row 12 = partial).
- **Decision needed:** run/confirm the statement-fidelity audit of
  `Imo2010P4Statement` against the original IMO 2010 Problem 4 text
  (AGENTS.md rule 8). If faithful → registry row 12 may move partial →
  solved with the exact proved proposition named; if not faithful → keep
  "partial" and annotate `VERIFIED_RESULTS.md:883` as a variant.
- **Why not changed by agents:** the decision is a mathematical fidelity
  judgment (formalized statement vs original problem), reserved for
  auditor/owner sign-off under AGENTS.md rule 8.

### 2. Solved-count 7 vs 6 registry rows — DECISION NEEDED
- **Evidence pointers:** `research/FIDELITY_NOTES_2026-12-30.md:79-98` (item
  3); `research/V23_DOC_DEBT_COMPLETE_2026-12-30.md:69-71` (open item 2);
  `README.md:108` ("Solved problems: 7 … Cauchy-Schwarz + Sum of Squares");
  `research/SOLVED_PROBLEMS.md:13-18` (6 solved rows, no Cauchy-Schwarz /
  Sum-of-Squares row); `VERIFIED_RESULTS.md:70-92` (P15/P16/P19
  kernel-checked 2026-12-23); `research/CORPUS_FREEZE_v37_2026-12-25.txt:23-24,
  59-60, 382-384` (pinned declarations).
- **Decision needed:** add the missing Cauchy-Schwarz / Sum-of-Squares
  registry rows (a mathematical-claim registry change) and decide whether
  the count stays 7 (combined item) or becomes 8 (split rows).
- **Why not changed by agents:** adding registry rows asserts solved status
  (a mathematical claim); the count question (7 combined vs 8 split) is an
  owner decision per DOC_RECONCILIATION Blocker 3.

### 3. `research/contracts/v6.0.0.md` re-base — DEFERRED (keep DRAFT)
- **Evidence pointers:** `research/V23_DOC_DEBT_COMPLETE_2026-12-30.md:72-73`
  (open item 3); `research/contracts/v6.0.0.md:1` (DRAFT title) and `:49`
  (stale "523 theorems, 785 test methods, version 3.0.1");
  `research/DOC_RECONCILIATION_UPDATE_2026-12-26.md` Blocker 5.
- **Decision needed:** none now — keep DRAFT, do not use for any release
  gate; re-base (queue naming, version 3.0.1 → current, counts) only when
  v6.0.0 release preparation is actually scheduled.
- **Why not changed by agents:** re-basing a release contract is a
  release-process decision tied to scheduling v6.0.0 prep, not a
  documentation refresh.

### 4. Live primary-source re-checks — SCHEDULING NEEDED
- **Evidence pointers:** `research/V23_DOC_DEBT_COMPLETE_2026-12-30.md:74-75`
  (open item 4); `research/FRESHNESS_REVIEW_2026-12-30.md` (whole file —
  prize statuses, open problem statements, register counts);
  `research/FIDELITY_NOTES_2026-12-30.md:13-52` (item 1: Erdős #373 header
  vs reported live statement).
- **Decision needed:** schedule primary-source re-checks (Clay / AMS /
  erdosproblems.com / Compfiles dashboard / OEIS) — requires live web
  access, unavailable in the documentation slices; per AGENTS.md rule 2 the
  2026-12-15-dated entries remain `unverified` until re-checked.
- **Why not changed by agents:** no live web access was available in these
  slices; updating dates or claims without re-checking primary sources
  would violate AGENTS.md rule 2.

### 5. Erdős #373 header vs live statement — REVIEW ITEM
- **Evidence pointers:** `research/FIDELITY_NOTES_2026-12-30.md:13-52` (item
  1); `lean/HCSMath/Erdos373.lean:6-16` (header quote, checked 2026-12-16)
  and `:112-116` (theorem `erdos373_six_factor_two` + doc comment).
- **Decision needed:** auditor re-check of `https://erdosproblems.com/373`
  live (primary source) and a fidelity-correction decision for the header
  quote, scope note, and doc comment in a separate audited slice.
- **Why not changed by agents:** Lean file edits are outside documentation
  scope, and the reported live statement was not independently verified
  (no web access in these slices).

## Why agents deliberately did not change these items

AGENTS.md rule 8 (statement fidelity) and rule 2 (never invent; unknown =
`unverified`) reserve mathematical status judgments for kernel evidence
plus auditor/owner sign-off. Every item above involves either a mathematical
claim (registry rows, statement fidelity), a release-process decision
(contract re-base), or live web verification — none is a pure documentation
fix, so all were left untouched and are listed here for sign-off.

## Verification

- `scripts/self_audit.py` (Python 3.14): ok, 0 failures, 0 warnings
  (656 theorems / 1164 test methods / version 3.18.0).
- No Lean files, mathematical claims, or registry data were modified by
  this briefing. Nothing committed or pushed.
