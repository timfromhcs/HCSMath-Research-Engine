# Q-V17-53 — audit discrepancy disposition (2026-12-24)

**Status: DISPOSITION RECORDED. The three mathematical/documentation
discrepancies in `research/Q-V17-53_formalization_audit.md` §7 are already
resolved on current `main`; this is not a new audit and not a SHWTY
attestation.**

## Scope and base

The unsigned audit was performed against base commit
`96b20481fa2455ed43e2c00b765802048f8d7da2`. Its §7 listed:

1. P13 docstring overclaim/incompleteness for twin primes 500..600;
2. documentation claims without Lean twin-prime interval theorems for
   700..800 and 900..1000;
3. resulting twin-prime coverage gaps.

The same integration commit that added the audit, `1903c9b26803b65de8ef2856f2d57d80a7d5fb0c`
(`Q-V17-53: integrate independent audit, generator hardening, and browser
parity`), already corrected those findings through comment/documentation-only
changes. Current `main` at `c34c4dfb97904c30c688e82b8cb389647f4823de`
contains those corrections.

## Independent re-check on 2026-12-24 UTC

Python trial division independently recomputed:

- twin-prime starts in 500..600: exactly `(521,523)`, `(569,571)`, `(599,601)`;
- twin-prime pairs in 700..800: none;
- twin-prime pairs in 900..1000: none.

Current sources match those results and the intended scope:

- `lean/HCSMath/GoldbachExtended600.lean` now labels the two Lean witnesses as
  **non-exhaustive** and explicitly notes that `(599,601)` is also a twin-prime
  pair. `STATUS.md` and `VERIFIED_RESULTS.md` use the same scoped wording.
- `lean/HCSMath/GoldbachExtended800.lean` and
  `lean/HCSMath/GoldbachExtended1000.lean` now state that the absence of pairs
  is a **Python recomputation result**, and that no Lean twin-prime interval
  theorem exists. `STATUS.md` and `VERIFIED_RESULTS.md` likewise mark the
  formal status as `claimed / unverified` or Python-only, not
  `formally_verified`.

## Statement-integrity check

`git diff 96b2048..HEAD -- lean/HCSMath/GoldbachExtended600.lean
lean/HCSMath/GoldbachExtended800.lean lean/HCSMath/GoldbachExtended1000.lean`
shows only comment/docstring changes. A grep for added/removed `theorem` or
`lemma` lines returned no matches. No theorem statement, proof, declaration
count, freeze inventory, generated paper, JSON metadata, or manifest was
changed by this disposition.

## Remaining mathematical boundary

The coverage gaps are still real scope facts: there is no exhaustive Lean
twin-prime interval theorem for 700..800 or 900..1000, and the 500..600 theorem
is non-exhaustive. The full Goldbach and twin-prime conjectures remain **OPEN**.
The documentation no longer presents Python-only absence results as
kernel-checked propositions.

Q-V17-53 remains open for the separate bundle findings F1/F3/F4/F6/F7, PGP
signature, generator/human disposition, and human review. This disposition does
not approve or publish the bundle.
