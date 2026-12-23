# P02 — Erdős #137 (powerful consecutive products) — record

Helper: SHWTY 2 (cloud, not Lead). Signed assignment: Issue #1 comment
8007821879, VALIDSIG E2D2901827AC617871C4DAF1D1A8A6582458358D
(re-verified 2026-12-23). Claim: comment 8010024491 (clearsigned),
75 s anti-double recheck clean. Branch: `shwty2/p02-erdos137` from main
`e47de06`. No push to main, no tag/release; merge is Lead-side.

## Statement fidelity (checked 2026-12-23)

Source statement (erdosproblems.com/137 via erdosproblems.ai mirror,
accessed 2026-12-23): "We say that N is powerful if whenever p ∣ N we
also have p² ∣ N. Let k ≥ 3. Can the product of any k consecutive
positive integers ever be powerful?"

Formalization in `lean/HCSMath/Erdos137General.lean`:

- `Powerful n := ∀ p, p.Prime → p ∣ n → p^2 ∣ n`
- `Erdos137Statement := ∀ n k, 3 ≤ k → ¬ Powerful (∏ i ∈ range k, (n+1+i))`

Translation choices: block written as `(n, n+k]` (start `n+1`), matching
the December 2026 Lean formalization reported by the mirror; `n = 0`
allowed (block `1..k`), which only strengthens the statement. The
expected answer is "no", i.e. the negation above. `k ≥ 3` is sharp:
`8 * 9 = 2^3 * 3^2` is powerful (proved in the same file).

## Claim scan (December 2026 claims = claimed / unverified here)

- Xiru An, "Powerful products of consecutive integers", 15 Dec 2026:
  claims every product of ≥ 3 consecutive positive integers has a prime
  factor of multiplicity one. Uses spectral/local estimates from two
  OpenAI preprints of 14 Dec 2026. Adversarial review (22 Dec 2026,
  erdosproblems.ai) verifies deductions from the two global spectral
  inequalities but only parts of their proofs; simultaneous calibration
  and tensor inequalities remain unverified there. Lean proof reported,
  not replayed by that review. Status here: claimed / unverified.
- Danny Plymesser, 16 Dec 2026: explicitly conditional proof assuming
  the same spectral/progression results. Status: conditional claim.
- Minh Khoa Pham, Dec 2026: k = 3 case conditional on OpenAI spectral
  Theorem 10.2 + local estimates. Status: conditional claim.
- Classical, unconditional: Erdős–Selfridge (1975) — product of ≥ 2
  consecutive positive integers is never a perfect power. Weaker than
  #137 (powerful ⊋ perfect power, e.g. 72).

Conclusion: no unconditional, independently verified solution is on
record in this scan. #137 stays open for this repository. None of the
December 2026 claims is used as an oracle or premise below.

## What this slice proves (unconditional, exact scope)

`lean/HCSMath/Erdos137General.lean`, namespace
`HCSMath.Erdos137General`:

1. `not_powerful_of_prime_dvd_not_sq` — a prime dividing `n` exactly
   once (p ∣ n, p² ∤ n) obstructs powerfulness.
2. `powerful_eight_mul_nine` — sharpness of k ≥ 3.
3. `prime_gt_length_dvd_unique` — a prime p > k divides at most one
   term of a length-k block.
4. `not_powerful_block_of_simple_prime` — if p > k divides its unique
   term exactly once, the block product is not powerful (all n, k).
5. `not_powerful_block_of_prime_term` — corollary: a block containing
   a prime term > k has non-powerful product.

These complement the existing finite checks in
`lean/HCSMath/Erdos137.lean` (n ≤ 180 for various k ≤ 48) with the
first general (all-n, all-k) obstruction in the corpus for #137.
They do not prove `Erdos137Statement`: a counterexample block would
need every prime p > k to divide its term with p², and every p ≤ k to
occur with total exponent ≠ 1 — that remaining case is the hard core.

## Next slices (proposed, Lead decides)

- Sylvester–Schur in Lean (prime p > k dividing the product when
  n ≥ k) + combine with (4): counterexample ⇒ p² divides that term
  for every such p. Check Mathlib coverage first; do not duplicate.
- Adversarial audit of the An claim chain: exact dependency list on
  the two OpenAI preprints, which steps are kernel-checked vs paper.
- k = 3 elementary route audit: pairwise-coprime odd case vs even
  case, against existing gcd lemmas in Erdos137.lean.
