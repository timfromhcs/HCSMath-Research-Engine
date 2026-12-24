# PRIZE_TRACKER.md

Summary + index. The sourced data lives in
[research/PRIZE_TRACKER_DATA.md](research/PRIZE_TRACKER_DATA.md)
(date checked: 2026-12-15) — that file is authoritative for amounts,
eligibility, deadlines, and status. Amounts/status are only as found
in the sources cited there. Recent (2026) claimed solutions are
`claimed / unverified` — a claim, preprint, or Lean artifact is not a
prize award and not community acceptance. No reward is promised to
HCSMath; eligibility is decided by each sponsor.

## Tracked (as of 2026-12-15, per data file)

- **Clay Millennium Prize Problems** — 7 × US$1,000,000, no time
  limit; qualifying refereed publication + ≥2 years + general
  acceptance required; CMI does not accept direct submissions.
  Poincaré solved/closed; others open or subject to
  `claimed / unverified` 2026 claims with no award.
- **Beal Conjecture Prize** — US$1,000,000 (AMS); proof or
  counterexample must be published in a refereed, respected
  publication. Not awarded; 2026 claims `claimed / unverified`.
- **Erdős Problems prizes** (erdosproblems.com) — many small prizes;
  terms and per-problem status in the data file.

Full tables, sources, and eligibility details:
[research/PRIZE_TRACKER_DATA.md](research/PRIZE_TRACKER_DATA.md).
Re-check primary sources before acting on any entry; Wave 9 adds
scheduled re-checks (see [ROADMAP.md](ROADMAP.md)).

Wave 5 re-check 2026-12-15: no new sponsor award found in literature scan; all 2026 claims remain claimed/unverified. See research/WAVE5_LITERATURE_2026-12-15.md.

## Re-check 2026-12-15 (big problems scan)

No new sponsor award found. Dec 2026 Beal/abc/Riemann/Navier-Stokes
claims remain `claimed / unverified`; Clay/AMS/Erdős payment requires
refereed publication + acceptance/waiting rules. Details and sources:
[research/BIG_PROBLEMS_2026-12-15.md](research/BIG_PROBLEMS_2026-12-15.md).

## Re-check 2026-12-16 (web recheck)

No new sponsor award found. Full details in
[research/WEB_RECHECK_2026-12-16.md](research/WEB_RECHECK_2026-12-16.md):
- RH (Alpöge/Claude, 2026-11-20) machine-checked/certified by the Lean
  FRO + Mathlib Initiative (2026-11-21), written accounts/preprints,
  G.R.H. Polymath; CMI statement 2026-12-04 calls it historically
  significant, evaluation unhurried, no acceptance/award.
- Navier–Stokes (Alpöge/Buckmaster, 2026-11-20) partly checked; key
  certificate not released/interval step not formalized; no award.
  OpenAI forced-blowup claim (2026-09-08) disputed; forced case ≠ Clay.
- Beal (OpenAI, 2026-12-14): MIT/Sutherland checks 2026-12-15 rebuilt
  925 modules/176,218 lines (Lean 4.34.1/Mathlib d13f23b7); leanchecker
  and comparator pass; no expert review; AMS no award.
- Erdős #406/#137/#373/#1004 remain OPEN. The pages' notes that a
  formalisation "claims a proof" of stronger variants are not referee
  solutions; proof claims = 0. Our Lean files prove only the stated
  finite/structural lemmas.
- SorryDB retry 2026-12-16: static leaderboard JSON HTTP 200 (13 approaches; combined 63.2); Cloud Run API reachable with 60 s timeout (`/leaderboard?limit=5`: simp_agent 2, rfl_agent 1); task endpoint `/sorries/` verified (3139 total; schema incl. goal/url/solved), `/sorries/{id}` routed; live task not ingested → task ingestion `unverified`, leaderboard/API accessible.

## G25 eligibility labels (reconciled 2026-12-24, Q-V17-56)

- Erdős #406: `ineligible` — direct primary evidence: the erdosproblems.com
  project source data `data/problems.yaml` lists `prize: "no"` for problem
  406 (checked 2026-12-24) and the problem page displays no prize amount.
  Trace: [research/prize_trace/erdos-406.md](research/prize_trace/erdos-406.md).
  No submission is made; the label stays `ineligible` unless new primary
  evidence appears.
- No `submitted_pending`, `rejected`, or `awarded` label is in use in this
  tracker or the release notes; none may be applied without sponsor evidence
  (G25).
