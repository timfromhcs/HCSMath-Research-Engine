# P03 — Erdős #406 (ternary digits of powers of two) — record

> **Current scope note (2026-12-24):** `Erdos406G` subsequently extended the
> finite classification to `n ≤ 1200` in seven modules (`Erdos406`–`Erdos406G`).
> The `n ≤ 1152` / `Erdos406F` references below describe the historical P03
> scope and are retained for provenance, not as the current coverage claim.

Helper: SHWTY 2 (cloud, not Lead). Signed assignment: Issue #1 comment
8007821879, VALIDSIG E2D2901827AC617871C4DAF1D1A8A6582458358D
(re-verified 2026-12-23). Claim: comment 8011094961 (clearsigned),
75 s anti-double recheck clean, Lead ack 8011120253 (unsigned).
Branch: `shwty2/p03-erdos406` from main `6f42f8c`. No push to main,
no tag/release; merge is Lead-side.

## Statement fidelity (checked 2026-12-23)

Source statement (as recorded in `lean/HCSMath/Erdos406.lean` from
erdosproblems.com/406, checked there 2026-12-16): "Are there only
finitely many powers of 2 whose base 3 representation contains only
the digits 0 and 1?" Known examples: 2^0 = 1, 2^2 = 4 = 11_3,
2^8 = 256 = 100111_3. Formal Conjectures states the finiteness of the
set of powers of two whose base-3 digits lie in {0, 1}, tagged
research open.

Formalization in `lean/HCSMath/Erdos406General.lean`:

- `CleanPow2 n := hasDigit2 (2 ^ n) = false` (repository digit check
  from `HCSMath.Erdos406`)
- `Erdos406Statement := ∃ N, ∀ n, N < n → ¬ CleanPow2 n` (bounded
  form of finiteness, stated, not proved; no equivalence with other
  formulations is claimed)

## Claim scan (December 2026 claims = claimed / unverified here)

Third-party reports found 2026-12-23 (erdosproblemaday.com reviews of
submitted Lean packages; not replayed or refereed here, erdosproblems.com
itself not read):

- Counting bound: at most 200·X^0.577165 of the first X powers of two
  use only digits 0/1 in base 3 (Jorge Camarero Vera, Lean proof
  reported 17 Dec 2026, rebuilt by the reviewers). Finiteness stays
  open there.
- First-digit-2 location bounds for exponents of special form, and a
  digit-sum/runs bound via Matveev's theorem (Results IV/V, reported
  verified by the reviewers 18–19 Dec 2026). Neither settles
  finiteness.
- Descent / necessary condition for a hypothetical fourth clean
  exponent (Result VI, reported verified 19 Dec 2026): if n ≥ 8 is
  clean and some interior coefficient condition holds, then n−2 or
  n−8 is clean. Does not prove finiteness.

Conclusion: no solution of #406 is on record in this scan; #406 stays
open for this repository. None of these claims is used as an oracle
or premise below.

## What this slice proves (unconditional, exact scope)

`lean/HCSMath/Erdos406General.lean`, namespace
`HCSMath.Erdos406General`, 11 theorems, core Lean only (imports
`HCSMath.Erdos406`):

1. `cleanPow2_zero`, `cleanPow2_two`, `cleanPow2_eight` — the three
   known clean exponents.
2. `pow2_mod3_even`, `pow2_mod3_odd` — `2^(2k) % 3 = 1`,
   `2^(2k+1) % 3 = 2`.
3. `not_cleanPow2_odd` — no odd exponent is clean (units ternary
   digit is 2).
4. `cleanPow2_even` — every clean exponent is even.
5. `cleanPow2_mod9` — clean `n` satisfies `2^n % 9 = 1` or `= 4`.
6. `pow64_mod9`, `pow2_mod9_of_mod6_eq_four` — `64^q % 9 = 1`;
   `n % 6 = 4` gives `2^n % 9 = 7`.
7. `cleanPow2_mod6` — every clean exponent satisfies `n % 6 = 0` or
   `n % 6 = 2`.

These complement the finite classification for `n ≤ 1152`
(`HCSMath.Erdos406`–`Erdos406F`, only 0, 2, 8) with the first general
(all-n) necessary conditions in the corpus for #406: a fourth clean
exponent would have to exceed 1152 and be 0 or 2 modulo 6. They do
not prove `Erdos406Statement`.

Local check before push: proof scripts kernel-checked with Lean
4.36.0 against stub signatures of the four `HCSMath.Erdos406` lemmas
used (`hasDigit2_mod3_eq_two`, `hasDigit2_mul_three_add_one`,
`pow2_0/2/8_no_digit2`); the shipped file itself is checked by CI
(lake build + axiom sweep) on the exact branch SHA. No
`formally_verified` claim before CI green on that SHA.

Count sync: corpus 451 → 462 declarations (+11 theorems);
README badge, `web/data.json`, `web/observatory.html` updated.
Freeze inventory v13 unchanged (additions are allowed by the gate;
Lead decides on a v14 re-hash).

## Next slices (proposed, Lead decides)

- Mod-27 / mod-81 necessary conditions by the same low-digit method
  (clean `n` restricts `n` modulo higher powers of 3 via the order
  of 2 modulo 3^k), narrowing the surviving residue classes.
- Digit-sum parity: a clean `2^n` (n ≥ 1) has an even number of
  ternary ones; formalize via a digit-count function.
- Adversarial audit of one December 2026 claim package: exact
  statement match against `CleanPow2`, axiom list, replay cost.
