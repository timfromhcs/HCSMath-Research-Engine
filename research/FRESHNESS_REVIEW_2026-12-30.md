# Freshness Review — 2026-12-30 (OPEN_PROBLEMS_DATA.md / PRIZE_TRACKER_DATA.md)

- **Purpose:** review note only (V23 §1.1 debt item). Lists entries in
  `research/OPEN_PROBLEMS_DATA.md` and `research/PRIZE_TRACKER_DATA.md` whose
  last-checked date is 2026-12-15 (or older) that require live primary-source
  re-verification before any new claim, target selection, or prize-status
  reliance (G22 claim freshness).
- **No data claims were changed** in the data files by this note. No live web
  re-verification was performed in this slice — the "needed live check" column
  states what must be checked before reliance. Per AGENTS.md rule 2, unknown =
  `unverified`.
- Status vocabulary per AGENTS.md; every external fact requires source + date
  checked.

## Prize statuses (sponsor award status)

| File | Entry | Current claim (last checked) | Needed live check |
|---|---|---|---|
| PRIZE_TRACKER_DATA.md | Clay Millennium common terms | CMI rules: US$7M fund, qualifying outlet, ≥2 years elapsed, no direct submissions (2026-12-15) | claymath.org/millennium-problems/rules/ current text |
| PRIZE_TRACKER_DATA.md | Poincaré conjecture | Solved/closed; prize offered 2010, declined by Perelman (2026-12-15) | CMI / Millennium status page — confirm still closed |
| PRIZE_TRACKER_DATA.md | Riemann hypothesis | Not awarded; 2026 proof claims (incl. AI-assisted claim Nov 2026) labelled claimed/unverified (2026-12-15; 2026-12-16 addendum lists Alpöge/Claude 2026-11-20, Liu 603pp./Li 665pp. preprints, CMI statement 2026-12-04) | CMI statement page + primary preprints — confirm no award/acceptance |
| PRIZE_TRACKER_DATA.md | P versus NP | Open/unsolved (2026-12-15) | Millennium status source — confirm still open |
| PRIZE_TRACKER_DATA.md | Hodge conjecture | Open/unsolved; special-case claims unverified as full solution (2026-12-15) | status source (cairn-commons guide) vs primary source |
| PRIZE_TRACKER_DATA.md | Birch–Swinnerton-Dyer | Open/unsolved; partial results only (2026-12-15) | same |
| PRIZE_TRACKER_DATA.md | Navier–Stokes | Not awarded; CMI published a "Navier-Stokes Announcement" (2026) noting the problem "apparently been settled" by a claimed counterexample, evaluation deliberately unhurried (2026-12-15; addendum 2026-12-16: Alpöge/Buckmaster 2026-11-20 claim, OpenAI forced-blowup 2026-09-08 disputed) | claymath.org/news/navier-stokes-announcement/ primary text — **high priority: significant CMI claim** |
| PRIZE_TRACKER_DATA.md | Yang–Mills | Open/not awarded; existence-half claimed (Lean), mass gap open — claimed/unverified (2026-12-15) | status sources (cairn-commons, MathWorld) |
| PRIZE_TRACKER_DATA.md | Beal Prize (AMS) | Not awarded; secondary reports (2026-12-14/15) claim an OpenAI manuscript + Lean formalization proving the conjecture; deadline unverified (2026-12-15; addendum: MIT/Sutherland rebuilt 925 modules/176,218 lines, Lean 4.34.1, no expert review) | AMS prize page (jointmathematicsmeetings.org) + manuscript peer-review status |
| PRIZE_TRACKER_DATA.md | Erdős #595 ($250) | Listed OPEN with prize $250 at Lead web check 2026-12-15; two independent Lean proofs reported (Epoch FrontierMath bc034f9; toktatop 7739bad), not refereed (2026-12-15) | erdosproblems.com/595 live page + google-deepmind/formal-conjectures repo |
| PRIZE_TRACKER_DATA.md | OEIS A231201 | Reported US$1,000 Sun prize for first proof; eligibility/deadline/current validity unverified (2026-12-15) | OEIS A231201 entry + sponsor confirmation |
| PRIZE_TRACKER_DATA.md | OEIS A004001 (Hofstadter–Conway) | Historical Conway prize ($100/$10,000, 1988) claimed by Colin Mallows — closed/historical (2026-12-15) | oeis.org/A004001 — confirm historical status unchanged |

## Open problem statements

| File | Entry | Current claim (last checked) | Needed live check |
|---|---|---|---|
| OPEN_PROBLEMS_DATA.md | Tier 0 summary | Poincaré solved/closed; P vs NP, Hodge, Birch–Swinnerton-Dyer open; Riemann, Navier–Stokes, Yang–Mills (partial), Beal subject to 2026 claimed/unverified solutions with no sponsor award (2026-12-15) | re-verify each against the prize-status live checks above |
| OPEN_PROBLEMS_DATA.md | Tier 1.1 Compfiles olympiad target | Active catalog, contributions welcome; specific open problem unverified — do not assume any named problem is open (2026-12-15; page re-confirmed live 2026-12-30) | reservoir.lean-lang.org/@dwrensha/compfiles dashboard — select a problem whose status is not complete |
| OPEN_PROBLEMS_DATA.md | Tier 1.2 Mathlib missing undergraduate theorem | List exists; linked page is Lean-3-era and partly obsolete; per-item status unverified (2026-12-15) | current Mathlib + open PRs + Zulip discussion, per item |
| OPEN_PROBLEMS_DATA.md | Tier 1.3 Erdős small/no-prize target | Register ~1,221 problems (late Nov 2026); Problem #3 listed open (Lean) with $5,000; Problems #1/#2 listed disproved (2026-12-15) | live erdosproblems register + per-problem pages + literature search |
| OPEN_PROBLEMS_DATA.md | Tier 1.4 OEIS conjecture target | A231201 reported US$1,000 Sun prize (unverified); A004001 prize historical/closed (2026-12-15) | OEIS entries A231201 / A004001 live |
| OPEN_PROBLEMS_DATA.md | Tier 1.5 Known elementary theorem (fidelity exercise) | Internal target; novelty unverified by design until prior-work check recorded (2026-12-15) | prior-work check: Mathlib/Compfiles may already contain it — label as reproduction if so |

## Register counts

| File | Entry | Current claim (last checked) | Needed live check |
|---|---|---|---|
| PRIZE_TRACKER_DATA.md | Erdős problems register | ~1,221 problems listed as of late Nov 2026; 114 carry cash prizes totalling US$59,733 face value (2×$10,000; 1×$5,000; 10×$1,000; 32×$500; 20×$250; 31×$100; 18×$10–$78) — as reported 2026-11-26, explicitly **unverified against the live register** (2026-12-15) | erdosproblems.com live register + teorth/erdosproblems GitHub repo (repo re-fetched 2026-12-30: active, 4,680 commits at fetch — counts not re-derived) |
| OPEN_PROBLEMS_DATA.md | Tier 1.3 register counts | Same ~1,221 problems / 114 prize-carrying figures plus per-problem prize/status examples (#3 open $5,000; #1/#2 disproved) (2026-12-15) | same live register check; re-derive counts before citing them anywhere |

## Notes

- The 2026-12-16 addendum in PRIZE_TRACKER_DATA.md is dated one day after the
  2026-12-15 cutoff; its claims are included above where they affect prize
  status, and are also ~14 days old at this review date.
- OPEN_PROBLEMS_DATA.md already carries a 2026-12-30 page-level review note
  (Compfiles reservoir page and teorth/erdosproblems repo re-fetched); per-item
  openness remains unverified until the per-target re-checks above are done.
- This note performs no live web checks; it records what must be checked and
  by which source. Data files were not modified.
