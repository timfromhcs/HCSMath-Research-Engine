# Prize Tracker Data

- Date checked: 2026-12-31 (live primary-source re-check; earlier entries retained as history)
- Rule: amounts/status only as found in sources below. Recent (2026) claimed solutions are labelled **claimed / unverified** — a claim, preprint, or Lean artifact is not a prize award and not community acceptance. No reward is promised to HCSMath; eligibility is decided by each sponsor.

## Clay Millennium Prize Problems (7 × US$1,000,000)

Common terms (Clay Mathematics Institute, official rules): US$7M fund divided equally, US$1M per problem, **no time limit**. Before CMI considers a proposed solution: (i) publication in a Qualifying Outlet (refereed mathematics publication of worldwide repute, or approved equivalent), (ii) at least **two years** elapsed since that publication, (iii) general acceptance in the global mathematics community as determined by CMI. CMI does not accept direct submissions.
Sources: https://www.claymath.org/millennium-problems/rules/ ; https://www.claymath.org/resource/book-title-the-millennium-prize-problems/ ; status overview https://en.wikipedia.org/wiki/Millennium_Prize_Problems

| Problem | Reward | Eligibility | Deadline | Status (2026-12-15) | Source |
|---|---:|---|---|---|---|
| Poincaré conjecture | US$1,000,000 | CMI rules above | none | **Solved** (Perelman, 2002–03); prize offered/awarded 2010, declined by Perelman. Closed. | https://en.wikipedia.org/wiki/Millennium_Prize_Problems |
| Riemann hypothesis | US$1,000,000 | CMI rules above | none | **Not awarded.** 2026 proof claims reported in secondary sources (incl. AI-assisted claim, Nov 2026) — **claimed / unverified**, no CMI award; earliest possible consideration ≥2 years after qualifying publication. | https://en.wikipedia.org/wiki/Millennium_Prize_Problems ; https://mathworld.wolfram.com/MillenniumPrizeProblems.html |
| P versus NP | US$1,000,000 | CMI rules above | none | **Open / unsolved**, no accepted solution found in sources. | https://en.wikipedia.org/wiki/Millennium_Prize_Problems |
| Hodge conjecture | US$1,000,000 | CMI rules above | none | **Open / unsolved** (special-case claims reported, unverified as full solution). | https://cairn-commons.com/guides/millennium-prize-problems-status-2026 |
| Birch and Swinnerton-Dyer conjecture | US$1,000,000 | CMI rules above | none | **Open / unsolved**, partial results only per sources. | https://cairn-commons.com/guides/millennium-prize-problems-status-2026 |
| Navier–Stokes existence and smoothness | US$1,000,000 | CMI rules above | none | **Not awarded.** CMI published a "Navier-Stokes Announcement" (2026) noting the problem has "apparently been settled" by a claimed counterexample and that evaluation is deliberately unhurried; secondary sources attribute the claim to OpenAI (Sep 2026), not refereed/accepted — **claimed / unverified**. | https://www.claymath.org/news/navier-stokes-announcement/ ; https://en.wikipedia.org/wiki/Millennium_Prize_Problems |
| Yang–Mills existence and mass gap | US$1,000,000 | CMI rules above | none | **Open / not awarded.** Secondary source reports existence-half claimed (Lean), mass gap open — **claimed / unverified** as a full solution. | https://cairn-commons.com/guides/millennium-prize-problems-status-2026 ; https://mathworld.wolfram.com/MillenniumPrizeProblems.html |

## Beal Conjecture Prize (US$1,000,000, AMS)

- Statement: if A^x + B^y = C^z with positive integers A,B,C and exponents x,y,z all > 2, then A,B,C have a common prime factor.
- Reward: **US$1,000,000**, funded by D. Andrew Beal, held in trust by the American Mathematical Society (AMS); Beal Prize Committee appointed by the AMS president recommends award.
- Eligibility: proof **or counterexample** published in a refereed and respected mathematics publication; unpublished manuscripts / direct submission to AMS are not considered (per AMS and secondary summaries).
- Deadline: none found in sources (**unverified** — AMS page lists "Next Prize: 2028 / Nomination Period: Open", which appears to be generic prize-cycle metadata, not a solution deadline).
- Status (2026-12-15): **Not awarded.** Secondary reports (14–15 Dec 2026) claim an OpenAI manuscript + Lean formalization proving the conjecture — **claimed / unverified**, not peer-reviewed, no AMS award.
- Sources: https://jointmathematicsmeetings.org/prizes-awards/paview.cgi?parent_id=41 ; https://en.wikipedia.org/wiki/Beal_conjecture ; https://officechai.com/ai/openai-beals-conjecture/?ref=aibalkan.ai

## Erdős Problems prizes (erdosproblems.com)

- Register: Thomas Bloom's erdosproblems.com, launched 2023-05-28; secondary sources report 1,221 problems listed as of late Nov 2026, of which **114 carry cash prizes** totalling **US$59,733** face value (2 × $10,000; 1 × $5,000; 10 × $1,000; 32 × $500; 20 × $250; 31 × $100; 18 × $10–$78). Counts are as reported 2026-11-26 — re-check the live site before relying on them (**unverified** against the live register in this pass).
- Reward/eligibility: prizes originally offered by Paul Erdős; now handled by the **Combinatorics Foundation** (administered by Steve Butler per sources), at its discretion (all/part/none). Conditions reported: prize documented in Erdős's own publication; solution confirmed/accepted by the mathematical community, at minimum publication in a reputable peer-reviewed journal with no earlier published solution. The website maintainer does not pay prizes. A GitHub/Lean artifact alone does not qualify per sources.
- Deadline: none found (**unverified**).
- Status: mixed — register contains both open and solved problems; per-problem status must be checked individually before any work (some problems marked open may already be solved in literature; the site warns accordingly per secondary sources).
- Sources: https://secsig.org/research-library/mathematics/erdos-problems/ ; https://claudegpt.si/news/erdos-problems-ai-explained ; https://github.com/teorth/erdosproblems

## OEIS-linked conjecture prize (example)

- OEIS A231201 conjecture (for n > 1, exist x,y > 0 with n = x + y and 2^x + y prime): secondary source reports Zhi-Wei Sun offered **US$1,000** for the first proof. Eligibility/deadline/current validity: **unverified** — must confirm with the sponsor/OEIS entry before treating as an active prize.
- Source: https://math.llm-reading.com/en/open-problems/fc-bb5eea27e38b2f3a
- Hofstadter–Conway $10,000 sequence (OEIS A004001): historical Conway prize ($100 / $10,000, 1988) was claimed by Colin Mallows per OEIS comment — **closed/historical**, not an open prize.
- Source: https://oeis.org/A004001/internal

## No-prize formalization targets (for calibration)

Compfiles (IMO/olympiad Lean formalizations), Mathlib missing undergraduate theorems, and Putnam/IMO formalization carry **no cash reward found** — value is verified, publishable formalization. See OPEN_PROBLEMS_DATA.md. Sources: https://reservoir.lean-lang.org/@dwrensha/compfiles ; https://leanprover-community.github.io/lean3/undergrad_todo.html

## Erdős #595 (added 2026-12-15, Lead; helper packet 7740553214)

- Claim taxonomy (adopted 2026-12-15, applies repo-wide):
  `claimed_unbuilt` (artifact exists, no kernel evidence seen) /
  `built_kernel_checked` (Lean kernel accepts the exact Formal
  Conjectures statement, standard axioms only) /
  `refereed` (independent human review) / `prize_eligible`
  (sponsor process satisfied). Never merge these stages.
- Erdős #595 ($250 listed): K4-free graph not coverable by countably
  many triangle-free graphs. Two independent Lean proofs reported
  (Epoch FrontierMath commit bc034f9; toktatop 7739bad, 2280 lines
  core-only), standard axioms only, extra kernel checks reported
  (leanchecker --fresh, nanoda 0.4.17), negative controls reported.
  Formal Conjectures still lists research open (secondary, via
  helper packet). No human referee yet; the ZFC-status link rests
  on hand-unchecked paper sections. **Status for HCSMath:
  built_kernel_checked (as claimed by authors; not independently
  re-built here) / NOT refereed / NOT a solved target for us.**
  Lead web check 2026-12-15: erdosproblems.com #595 still listed
  OPEN with prize $250 — consistent with not-refereed.
- Sources: https://erdosproblemaday.com/day/595-k4-free-graph-not-countably-triangle-free-lean-proofs-rebuilt ;
  https://www.erdosproblems.com/595 ;
  https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/595.lean

## 2026-12-16 addendum (web recheck)

No new sponsor award. Full source table: [WEB_RECHECK_2026-12-16.md](WEB_RECHECK_2026-12-16.md).
- Riemann hypothesis: Alpöge/Claude claim 2026-11-20; Lean FRO + Mathlib
  Initiative joint certification 2026-11-21; written accounts/preprints
  (Liu 603 pp., Li 665 pp.); G.R.H. Polymath; CMI statement 2026-12-04
  (historic significance, evaluation unhurried, no acceptance/award).
  Status: machine-checked, not refereed → `claimed / unverified` for prize.
- Navier–Stokes: Alpöge/Buckmaster 2026-11-20 unforced-blowup claim,
  partly checked; key certificate not released/interval step not
  formalized; no award. OpenAI forced-blowup 2026-09-08 disputed; forced
  case is not the Clay problem.
- Beal: OpenAI 2026-12-14; MIT/Sutherland checks 2026-12-15 rebuilt
  925 modules/176,218 lines (Lean 4.34.1, Mathlib d13f23b7), leanchecker
  and comparator pass; no expert review; AMS no award. Machine-checked
  ≠ refereed ≠ prize eligible.
- Erdős #406/#137/#373/#1004: OPEN (pages last edited 2026-04-13 /
  2026-12-15 / 2026-12-15 / 2026-04-12). Page notes that a formalisation
  "claims a proof" of stronger variants are not referee solutions;
  proof claims = 0. Our files prove only the stated finite/structural
  lemmas.
- SorryDB retry 2026-12-16: static `data/leaderboard.json` HTTP 200 (13 approaches; Aleph Prover pass@1 57.2; combined 63.2); Cloud Run API reachable with 60 s timeout (`/leaderboard?limit=5`: simp_agent 2, rfl_agent 1); 20 s client timeout insufficient; task endpoint `/sorries/` verified (total 3139; schema id/remote/branch/commit/lean_version/path/lines/goal/url/blame/inclusion_date/solved/retired_at; sample unsolved TauCetiRoadmap), `/sorries/{id}` routed; live task not ingested → task ingestion `unverified`; leaderboard/API accessible.

## 2026-12-31 live primary-source re-check

- Clay rules and the Navier–Stokes announcement were re-read:
  https://www.claymath.org/millennium-problems/rules/ and
  https://www.claymath.org/news/navier-stokes-announcement/. The announcement
  says "apparently been settled" but evaluation is deliberately unhurried;
  no sponsor award or general acceptance is inferred. Status for HCSMath:
  `claimed / unverified`, OPEN.
- Erdős #406/#137/#373/#1004 pages were re-read at erdosproblems.com. The
  #137/#373 formalisation-claim notes expressly are not endorsements; #1004
  lists no proof expositions. No kernel-checked HCSMath solution is claimed;
  all remain OPEN.
- The MIT Beal verification page https://math.mit.edu/~drew/beal/ documents
  machine checks only. No AMS award was found in the accessed sources; the
  Beal claim remains `claimed / unverified` for prize purposes.
- Compfiles live dashboard re-check (2026-12-31):
  https://dwrensha.github.io/compfiles/ reports IMO **404/404/404** and USAMO
  **306 total / 219 formalized / 217 solved**. PR #234
  https://github.com/dwrensha/compfiles/pull/234 remains `claimed / unverified`.
  The earlier 177-solved figure is superseded; `404+306` is never a solved
  count. Full details: [WEB_RECHECK_2026-12-16.md](WEB_RECHECK_2026-12-16.md)
  (2026-12-31 addendum at the top).
