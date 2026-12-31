# Web Recheck 2026-12-16 — Erdős #406/#137/#373/#1004 and 2026 prize claims

## 2026-12-31 live primary-source re-check (current freshness addendum)

- **Date checked:** 2026-12-31 (UTC). Earlier 2026-12-16 content below is
  retained as history.
- **Clay:** https://www.claymath.org/millennium-problems/rules/ still requires
  qualifying publication, two years, and general community acceptance, and CMI
  does not accept direct submissions. The Navier–Stokes announcement
  https://www.claymath.org/news/navier-stokes-announcement/ says the problem
  has "apparently been settled" but evaluation is deliberately unhurried; no
  award is inferred. HCSMath status remains `claimed / unverified` / OPEN.
- **Erdős pages:** https://www.erdosproblems.com/406,
  https://www.erdosproblems.com/137, https://www.erdosproblems.com/373, and
  https://www.erdosproblems.com/1004 were re-read. The #137/#373 pages
  explicitly say inclusion of formalisation claims is not an endorsement;
  #1004 says no proof expositions yet and was last edited 12 April 2026.
  These pages do not provide a kernel-checked HCSMath solution; all remain
  OPEN for this repository.
- **Beal:** https://math.mit.edu/~drew/beal/ documents machine verification of
  Lean proof artifacts. It is not an AMS prize award or referee decision. No
  AMS award was found in the accessed sources; status remains
  `claimed / unverified` for prize purposes.
- **Compfiles live dashboard:** https://dwrensha.github.io/compfiles/ and its
  IMO/USAMO pages were re-read on 2026-12-31. Current values are IMO
  **404 total / 404 formalized / 404 solved** and USAMO **306 total / 219
  formalized / 217 solved**. PR #234
  https://github.com/dwrensha/compfiles/pull/234 claims complete
  formalization/solutions but remains `claimed / unverified` until independent
  kernel and community verification. The earlier 177-solved figure is
  superseded by these live values; never quote `404+306` as solved.

- **Date checked:** 2026-12-16 (UTC/local machine date 2026-12-16).
- **Method:** direct `webfetch` of erdosproblems.com pages and search results;
  pages were read as published. A page being "last edited" on a date is not
  evidence of a new proof. No sponsor award was found. All 2026 AI-assisted
  claims remain `claimed / unverified` for prize purposes: machine-checking
  is not refereeing, and a Lean artifact is not a community award.
- **Rule:** external facts carry source + date. Unknown/inaccessible = unknown
  or `unverified`; never upgrade a status without a primary/referee source.

## 1. Erdős problems (erdosproblems.com, accessed 2026-12-16)

| # | Verbatim question (abridged) | Page status / last edited | Key source facts | HCSMath scope | Verdict |
|---|---|---|---|---|---|
| 406 | "Is it true that there are only finitely many powers of 2 which have only the digits 0 and 1 when written in base 3?" | Open; last edited 2026-04-13 | Only examples seem to be 1, 4 = 1+3, 256 = 1+3+3²+3⁵. If only digits 1 and 2 are allowed, 2^15 seems largest. Saye [Sa22] computed that 2^n contains every possible ternary digit for 16 ≤ n ≤ 5.9×10²¹. Narkiewicz [Na80]: N(x) ≤ 1.62 x^{log₃2}. Formal Conjectures has a statement with `sorry`. | `Erdos406.lean`: base-3 digit predicate, shift lemmas, exact classification n ≤ 16 (0, 2, 8 only); **not** the full conjecture. | **OPEN.** The n ≤ 16 file is a finite/structural foundation, not a solution. The 5.9×10²¹ computational bound is external and not formalized here. |
| 137 | "Let k ≥ 3. Can the product of any k consecutive positive integers ever be powerful?" | Open; last edited 2026-12-15 | Erdős–Selfridge proved the product of k ≥ 3 consecutive positive integers is never a perfect power; Erdős conjectured a stronger prime-divisibility statement for fixed k and large n. The page notes: "This formalisation claims a proof of this stronger conjecture (and hence the predicted negative answer to the original question)." Proof expositions 0; proof claims 0. | `Erdos137.lean`: `isPowerfulFast` witnesses (0,1,4,8,9,24), gcd lemmas, k=3 nonexistence 1 ≤ n ≤ 30, k=4 nonexistence 1 ≤ n ≤ 12. **Not** the full conjecture. | **OPEN.** The "formalisation claims a proof" note is not a referee solution; proof claims 0. Treat the stronger-conjecture claim as unverified/sorry-based unless a primary referee source appears. |
| 373 | "Show that n! = a₁!⋯a_k! with n−1 > a₁ ≥ ⋯ ≥ a_k ≥ 2 has only finitely many solutions." | Open; last edited 2026-12-15 | Follows from P(n(n+1))/log n → ∞; Erdős proved a sufficient condition P(n(n−1)) > 4 log n. Hickerson conjectured only non-trivial solutions 9! = 2!3!3!7!, 10! = 6!7!, 10! = 3!5!7!, 16! = 14!5!2!. Luca: finite conditional on ABC, unconditional count bound; the page says the formalised ABC proof makes this unconditional and that "This formalisation claims a proof of Hickerson's stronger conjecture." Proof claims 0. | `Erdos373.lean`: factorial positivity/divisibility/monotonicity, trivial family (k!)! = k!(k!−1)!, examples 9/10/16, no 2-factor solution for 2 ≤ n ≤ 5. **Not** the full finiteness/Hickerson conjecture. | **OPEN.** The ABC/Hickerson formalisation claim is not a referee solution; proof claims 0. Our examples/lemmas are consistent with the page's known data. |
| 1004 | "Let c > 0. If x is sufficiently large then does there exist n ≤ x such that φ(n+k) are all distinct for 1 ≤ k ≤ (log x)^c?" | Open; last edited 2026-04-12 | Erdős–Pomerance–Sárközy [EPS87]: if φ(n+k) are all distinct for 1 ≤ k ≤ K then K ≤ n / exp(c (log n)^{1/3}) for some c > 0. Analogous divisor-function problem in #945. | `Erdos1004.lean`: standalone `phi1004`, bounds/positivity, distinct-totient run witnesses up to K=5. **Not** the full asymptotic question. | **OPEN.** Our run witnesses are finite evidence, not the asymptotic theorem. |

**Notes / gaps:**
- The Formal Conjectures entries for #406 (and likely #137/#373) use `sorry` for the open statements; a `sorry` is a hole, not a proof. The HCSMath files do not copy those `sorry`s.
- The #137/#373 page notes about "formalisation claims" are important for honesty: they may refer to sorry-based Formal Conjectures statements or author claims, not referee proofs. Proof claims = 0 on the pages.
- SorryDB (`https://www.sorrydb.org/`) direct fetch failed with a transport error on 2026-12-16. Later retries same day: `https://sorrydb.org/data/leaderboard.json` returns HTTP 200 with JSON (13 approaches; e.g. Aleph Prover pass@1 57.2; combined 63.2), and the Cloud Run API (`https://myapi-754129481175.us-central1.run.app/leaderboard?limit=5`) is reachable with a 60 s timeout (entries: simp_agent 2 completed challenges, rfl_agent 1). A 20 s client timeout was insufficient. Task endpoint verified: `/sorries/` returns HTTP 200 with `{items,total,limit,offset}` (total 3139; sample fields: id, remote, branch, commit, lean_version, path, start/end line/column, goal, url, blame_email_hash/date, inclusion_date, solved, retired_at; sample is unsolved, TauCetiRoadmap). `/sorries/{sorry_id}` is also routed. A live task was not ingested into the local DB (goal→declaration mapping not performed), so task-level ingestion remains `unverified`; leaderboard/API access is confirmed.

## 2. 2026 prize / Millennium claims (checked 2026-12-16)

| Claim | Date / source | Machine-checking status | Human/referee status | Sponsor/prize status | HCSMath treatment |
|---|---|---|---|---|---|
| Riemann hypothesis + GRH for Dirichlet L-functions (Alpöge, with Claude) | Claim 2026-11-20; Lean FRO + Mathlib Initiative joint statement 2026-11-21; written accounts/preprints (Liu 603 pp.; Li 665 pp.); G.R.H. Polymath from 2026-11-24; CMI statement 2026-12-04 | Machine-checked/certified as to the Lean statement/proof by the Lean FRO + Mathlib Initiative (per secondary trackers); independent rebuilds/replies discussed | No complete human-readable proof; partial/unreviewed preprints; CMI says evaluation unhurried and does not accept/ decide | No CMI award; CMI rules require qualifying publication + 2 years + general acceptance; CMI does not accept direct submissions | Track only. `claimed / unverified` for prize purposes; not a solved target. Our repo has no RH proof; any future work is statement/formalization/sub-lemma work. |
| Navier–Stokes unforced blowup (Alpöge & Buckmaster, heavy AI) | Claim 2026-11-20; 79-page paper + ~600k-line Lean library per trackers; key certificate not released; interval-arithmetic step not formalized; patch not rebuilt at one point | Partial formal proof; computer check/certificate not fully available | Tao: more work needed for a professional proof; no referee report | No CMI award; CMI 2026 announcement says evaluation unhurried | Track only. `claimed / unverified`; not a solved target. |
| Navier–Stokes forced blowup (OpenAI) | Claim 2026-09-08; preprint disputes Lean check (Bastounis–Circelli–Hansen) | Developer claim; Lean check disputed | No referee | No CMI award; OpenAI does not claim the prize | Track only. `claimed / unverified`; the forced case is not the Clay problem. |
| Beal conjecture + Fermat's Last Theorem + Erdős–Mollin–Walsh (OpenAI internal model) | Claim 2026-12-14; MIT/Sutherland verification page 2026-12-15; Euronews 2026-12-16 | Sutherland rebuilt OpenAI's Lean library: 925 modules / 176,218 lines, Lean v4.34.1, Mathlib d13f23b7; sandboxed build, pristine-Mathlib challenge compile (2 sorry warnings in challenge files), leanchecker 925/925, lean4lean 925/925, `lake comparator` with external kernels pass; statements match Formal Conjectures (per the page) | No expert/referee review; Sutherland cautions that whether the proof is "what the papers claim" is separate; the paper route differs from the Lean route | No AMS award; AMS requires refereed publication; unpublished manuscript/direct submission not considered | Track only. Machine-checked ≠ refereed ≠ prize eligible. Our `BealBounds.lean` is bounded structural/non-coprime lemmas only; it does not prove Beal. |

**Sources:** CMI update 2026-12-04 (<https://www.claymath.org/news/millennium-prize-problems-update/>); MIT/Sutherland Beal page 2026-12-15 (<https://math.mit.edu/~drew/beal/>); Euronews 2026-12-16; tracker pages (vibemathlab 2026-11-23, Cairn Commons 2026-12-16) for claim-status context; erdosproblems.com pages above. No new sponsor award found.

## 3. Implications for the repo

1. **Do not change any status to solved/awarded.** The 2026 claims remain `claimed / unverified`; Beal/RH/NS are not prize-eligible without the sponsor process.
2. **#137/#373:** the website's "formalisation claims a proof" notes must not be read as solutions. Proof claims = 0; the formalizations are likely sorry-based/author claims. HCSMath's finite/structural lemmas stay scoped as partial results.
3. **#406:** the Saye bound (16 ≤ n ≤ 5.9×10²¹) is an external computational certificate; our file only proves n ≤ 16 and structural lemmas. Do not claim the full finite classification beyond the kernel-checked range.
4. **SorryDB:** direct fetch initially failed (transport); a later retry reached the root HTTP 200 (SPA, no task/API endpoint identified). Mark task-level status `unverified` until a concrete task/API route is verified; no adapter/claim yet.
5. **PRIZE_TRACKER_DATA.md** should carry a 2026-12-16 addendum with the above; `PRIZE_TRACKER.md` should point to it. `AGENT_PLAN_V8.md` §6 records the same.
6. **No new theorem/proof claims** follow from this web pass; it is a status/literature recheck, not verification.