> **Superseded 2026-12-27** by
> `research/Q-V24-3_COMPFILES_RESELECT_2026-12-27.md`. IMO is 404/404
> present; USAMO is 219/306 with 87 missing. The 10 candidates below are
> not missing; the 292/112 and 2026-12-15 counts are stale. Do not use
> this file for target selection.

# Compfiles targets (Runde B, draft by shwty Helper, 2026-12-15)

Status: draft / claimed-unverified. No theorem here is formalized or
formally verified by this note. Statement fidelity gate: before any
formalization, copy the verbatim statement from the official IMO paper
for that year and record source URL + access date in the Lean file header.

## Method (checked 2026-12-15)

- Dashboard: https://dwrensha.github.io/compfiles/imo.html
  (accessed 2026-12-15): IMO total 404 problems, 292 formalized,
  292 with complete formalized solutions.
- Independent check: shallow clone of dwrensha/compfiles at commit
  fe0c913f8359ad4e812426593e6245be4a21e07e (2026-12-14); listing
  `Compfiles/Imo*.lean` gives 292 files, matching the dashboard.
  Missing IMO problems = 112 by set difference against 1959-2026
  (no IMO 1980; 7 problems in 1960 and 1962).
- Official statements index: https://www.imo-official.org/problems/2007/
  (per-year official pages/PDFs; copy verbatim from there, not from
  secondary summaries).

## 10 candidates (all missing in compfiles at the commit above)

| Candidate | Area | Effort estimate | Fidelity / formalization risk |
|---|---|---|---|
| Imo2022P4 | Geometry | high | configuration/angle setup, diagram conventions |
| Imo2021P4 | Geometry | high | configuration, directed angles |
| Imo2019P6 | Geometry | very high | P6, heavy configuration |
| Imo2018P6 | Geometry | very high | P6, constructed points |
| Imo2016P6 | Combinatorics | high | process/strategy formalization |
| Imo2015P4 | Combinatorics | high | sequence/process invariants |
| Imo2014P3 | Geometry | high | convex quadrilateral configuration |
| Imo2011P6 | Combinatorics | very high | P6, process on a board |
| Imo2010P4 | Geometry | high | configuration: interior point, second intersections, tangent (corrected 2026-12-15; process/boxes is Imo2010P5) |
| Imo2006P6 | Algebra | high | polynomial/real-variable bounds |

Recommendation (corrected 2026-12-15): Imo2010P4 is geometry, not a
process problem — statement-only formalization started in
`lean/HCSMath/Imo2010P4.lean` (see RESEARCH_LOG.md). Then Imo2006P6 (algebra). Geometry P6s last: statement
fidelity (inside/on segment, directed vs undirected angles) is the
main risk, not the proof idea.

## Worked fidelity example (secondary source, re-copy from official PDF)

IMO 1996 Problem 2 is also missing in compfiles. Secondary statement
(https://brain.tamnd.com/practice/maths/imo/1996/2/, accessed
2026-12-15): "Let P be a point inside triangle ABC such that
angle APB - angle ACB = angle APC - angle ABC. Let D, E be the
incenters of triangles APB, APC, respectively. Show that AP, BD, CE
meet at a point." Fidelity risks: "inside" = strict interior,
undirected angle measures, incenter definition. Do not formalize from
this paraphrase; use the official 1996 paper.

Made with love by HCSMEDIA and TimFromHCS.
