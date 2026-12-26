# P06 — Collatz parity/affine package — statement-fidelity record

Date checked: 2026-12-23 (UTC). Worker: SHWTY 2 (cloud helper, not Lead).
Assignment: standing V11-signed P01–P06 assignment, Issue #1 comment
8007821879; P06 re-offered in Lead V11-signed comments 8012729100 and
8012840017 (VALIDSIG verified exactly
E2D2901827AC617871C4DAF1D1A8A6582458358D). Claim: comment 8012848038
(earliest P06 claim; duplicate 8012850378 withdrawn in 8012912219).
Branch base: main ef4aa56 (after P05).

## Source statement and scope

The Collatz conjecture (open, no prize claim here) concerns iteration of
the halved Collatz map already formalized in
`lean/HCSMath/CollatzPrefix.lean`:

- `halfStep n = n / 2` if `n` is even, else `(3 * n + 1) / 2`.
- `parityPrefix k n` = the list of parities `n % 2` along the first `k`
  iterates.

P06 does **not** claim termination, descent, or any case of the
conjecture. It formalizes the exact affine structure of a fixed-length
parity prefix: shifting the start value by a multiple of `2 ^ k` does
not change the first `k` parities (already `parityPrefix_shift`) and
shifts the `k`-th iterate by `3 ^ (odd count in the prefix) * m`.

## Exact propositions formalized (`lean/HCSMath/CollatzAffine.lean`)

1. `halfStep_of_even`, `halfStep_of_odd` — unfolding formulas.
2. `halfStep_pos`, `iter_pos` — positivity is preserved.
3. `parityPrefix_length` — `parityPrefix k n` has length `k`.
4. `halfStep_shift_pow` — one-step shift by `2 ^ (k+1) * m`.
5. `iter_affine_shift` — the affine law
   `iter k (n + 2 ^ k * m) = iter k n + 3 ^ (oddCount (parityPrefix k n)) * m`.
6. `iter_27_example` — concrete orbit prefix `iter 5 27 = 71`
   (27 → 41 → 62 → 31 → 47 → 71), sanity example only.

Translation choices: `iter` recurses on the first step
(`iter (k+1) n = iter k (halfStep n)`) to match `parityPrefix`;
`oddCount` counts entries equal to `1` (prefix entries are `n % 2`,
hence `0` or `1`).

## Verification status

`formally_verified=false` until CI is green on the exact branch SHA.
Local stub-signature kernel check (Lean 4.36.0, exit 0) and axiom audit
(only propext/Quot.sound, two theorems axiom-free) are reported in the
Issue #1 report comment; only the exact propositions above are claimed,
nothing about the Collatz conjecture itself, which remains open.
Count sync: corpus 469 → 477 (+8 theorems) in web/data.json and
web/observatory.html; README/STATUS/freeze sync is Lead-side on merge.
