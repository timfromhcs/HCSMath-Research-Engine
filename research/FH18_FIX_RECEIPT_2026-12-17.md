# F-H18 fix receipt — 2026-12-17 (branch `agent/lead-fh18-fix`, commit `b5502ef`, on v0.6.48 `9d5090e`; supersedes `f8381d0` which was based on `47426e4`)

Fixes the confirmed F-H18 underweight (hunt22 report `7794896798`,
Runner `research/HUNT22_RUNNER_2026-12-17.md`). Local branch, NOT
pushed (human gate G7). No release/publish.

## Change

`src/hcsmath/counterexample.py` (+ `web/py` mirror):
- Prime/Powerful now charge **actual trial-division iterations** to a
  separate sub-budget `budget[1]` (`PP_BUDGET = 150_000_000`) via new
  `_is_prime_count` / `_is_powerful_count` (short-circuit-aware,
  differential-verified == `_is_prime`/`_is_powerful`).
- The global F-H17 budget (`budget[0]`, 500k) and all other charges are
  unchanged — F-H17 nested `^`/sum/repetition behavior preserved.
- The static `//1000` estimate is retained only as the global (count)
  charge; the sub-budget carries the real-work bound.

## Validation matrix (before/after, `f62e975` old vs branch new)

| case | old (`f62e975`) | new (`b5502ef`, v0.6.48) |
|---|---|---|
| i1p Prime 2^40−87, bound 1000 | TIMEOUT/hang (>40 s, >200 s) | exit3 checked=144, F-H18 budget abort (bounded) |
| i2pexp-Or Powerful 2^40−87 ∨ v=v, bound 1000 (body true) | TIMEOUT/hang (>40 s) | exit3 checked=287, F-H18 budget abort (bounded) |
| h3 Prime 549755813881, bound 100 | exit0 checked=101 | exit0 checked=101 (completes — no over-abort) |
| h1-full/h2-full/h4-full (F-H17 guards) | checked=1/1/2 | checked=1/1/2 (unchanged — pre-existing early abort, not from this change) |
| i1a/i1b/i3p controls | exit0 | exit0 |

The two underweight cases (i1p, i2pexp-Or) converted from unbounded
hang to bounded abort; h3 and the F-H17 guards are unchanged.

Note on hunt22 receipt: its i2p2 row used a *cheap* powerful number
(2^36·3², 2 real iterations), so its checked=476 abort was the static
global charge, not the underweight; the genuine Powerful underweight
evidence is i2pexp-Or (old hang → new bounded checked=287).

## Verification

- suite: 230 OK (1 skipped), incl. 3 new F-H18 regression tests
  (helper differential, sub-budget abort Prime+Powerful, small-prime-completes guard).
- self_audit ok (298/230), axiom sweep OK 298, web/py mirror synced.
- New tests: `test_fh18_count_helpers_match_originals`,
  `test_fh18_sub_budget_bounds_expensive_prime_and_powerful`,
  `test_fh18_small_prime_heavy_search_still_completes`.

## Status

Local branch `agent/lead-fh18-fix` @ `b5502ef`, based on v0.6.48 `9d5090e` (rebuilt; supersedes `f8381d0` on `47426e4`). NOT pushed (human gate G7), no release/publish. Ready for
push + CI (or merge with the A18 `6287f05` follow-up) on human
approval. No v1.0.0/v2.0.0/prize claims.