# Q-V24-3 — Compfiles reselection (2026-12-27)

**Status:** reselection complete; target selected; formalization **next**. No
kernel-checked formalization yet. No 100% or PR-#234 claim.

## Primary-source check

- USAMO dashboard
  `https://dwrensha.github.io/compfiles/usamo.html`: **306** problem names,
  **219** `Usa*.lean` files, **87 missing**, 0 extras.
- IMO dashboard `https://dwrensha.github.io/compfiles/imo.html`: **404**
  names, **404** `Imo*.lean` files, **0 missing**, 0 extras.
- Shallow clone of `dwrensha/compfiles` at
  `4c1009c1d328939f3bb9923ffb62a796356d31da` (2026-12-27): 219 `Usa*.lean`,
  404 `Imo*.lean`.
- Diff method: parse `Compfiles.<Name>` from the dashboard HTML and compare
  with the clone's `Compfiles/*.lean` stems; missing = page names − files.

## Reconciliation

- The 10 candidates in `research/COMPFILES_TARGETS.md` are **not missing**:
  IMO is 404/404 present. That draft's 292/112 and 2026-12-15 counts are
  stale; the file is superseded by this receipt.
- PR #234's 404+306/443-file claim remains `claimed / unverified`; this
  reselection uses the live dashboard + clone, not the PR.
- The `all.html` "177 solved" is not the coverage metric; use the per-year
  IMO/USAMO pages (404/404 and 219/306).

## Selected target

- **Usa1972P2** (earliest missing USAMO problem).
- Next: copy the verbatim statement from the official 1972 USAMO paper/PDF,
  record URL + access date and translation choices, then a statement-only
  Lean formalization, kernel check, axiom sweep, and freeze/fidelity receipt.
  Do not formalize from a secondary paraphrase.

## Missing USAMO targets (87)

Usa1972P2, Usa1972P5, Usa1973P1, Usa1973P3, Usa1974P3, Usa1974P5,
Usa1975P4, Usa1976P2, Usa1976P4, Usa1977P2, Usa1977P4, Usa1978P2,
Usa1978P4, Usa1979P2, Usa1979P4, Usa1980P4, Usa1981P1, Usa1981P3,
Usa1981P4, Usa1982P5, Usa1983P4, Usa1984P3, Usa1985P3, Usa1986P4,
Usa1987P2, Usa1987P4, Usa1989P4, Usa1990P5, Usa1991P1, Usa1991P5,
Usa1992P4, Usa1993P2, Usa1994P3, Usa1995P3, Usa1996P3, Usa1996P5,
Usa1997P2, Usa1997P4, Usa1998P2, Usa1998P6, Usa1999P2, Usa1999P6,
Usa2000P2, Usa2001P2, Usa2001P6, Usa2002P2, Usa2003P2, Usa2003P4,
Usa2004P1, Usa2004P3, Usa2004P6, Usa2005P3, Usa2005P5, Usa2006P6,
Usa2007P2, Usa2007P6, Usa2008P2, Usa2008P4, Usa2009P1, Usa2009P3,
Usa2009P5, Usa2010P1, Usa2010P4, Usa2011P3, Usa2011P5, Usa2012P5,
Usa2013P1, Usa2013P6, Usa2014P5, Usa2015P2, Usa2016P3, Usa2016P5,
Usa2017P3, Usa2018P5, Usa2019P2, Usa2020P1, Usa2021P1, Usa2021P6,
Usa2022P2, Usa2023P1, Usa2023P3, Usa2023P6, Usa2024P3, Usa2024P5,
Usa2025P3, Usa2026P3, Usa2026P5.

## Next reselection

- Current slice: Usa1972P2 statement-only (`be78927`, CI `52182400935` green); proof next.
- Next reselected target: **Usa1972P5** (the other missing 1972 problem). Same fidelity gate: official 1972 USAMO paper/PDF, then statement-only Lean, kernel/axioms, freeze/receipt.
- IMO remains 0 missing. No release/version bump or external action.

### P5 statement and fidelity (2026-12-27 research)

AoPS/prase text: "A given convex pentagon `ABCDE` has the property that the area of each of the five triangles `ABC`, `BCD`, `CDE`, `DEA`, and `EAB` is unity. Show that all pentagons with the above property have the same area, and calculate that area. Show, furthermore, that there are infinitely many non-congruent pentagons having the above area property."

The 1972 USAMO had five problems; the dashboard's `P6` slot for 1972 is not part of the actual paper. Substance: area `= (5+√5)/2`; infinitely many non-congruent pentagons. Status: statement recorded; the Lean statement-only is split into (a) the area theorem (formalizable with Euclidean area) and (b) infinitude/non-congruence (needs a parameterization and a congruence quotient). (a) is the next slice; (b) is a separate formalization decision. The official 1972 paper/PDF was not independently fetched; AoPS/prase cross-check, and prase changes wording only.

## Next

Q-V24-3 formalization of Usa1972P2 (fidelity → Lean statement → kernel →
axioms → freeze/receipt), or reselect another missing USAMO problem. IMO
remains 0 missing. No release/version bump or external action.
