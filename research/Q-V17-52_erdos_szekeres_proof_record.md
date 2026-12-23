# Q-V17-52 / P01 — Erdős–Szekeres: statement fidelity + proof record (2026-12-23)

Helper: SHWTY 2 (cloud, not Lead). Signed assignment: Issue #1 comment
8007821879 (Lead V11). Claim: 8007870382. Lead ack: 8007906330.
Branch: `shwty2/p01-erdos-szekeres`. No push to main by the helper;
merge coordination via Issue #1.

## Exact intended proposition

Source statement (verbatim, from `research/Q-V17-51_statement_record.md`;
primary full text not fetched — HTTP 429 — cross-confirmed by Wikipedia and
Wolfram MathWorld as recorded there):

> For any two positive integers r and s, every sequence of distinct real
> numbers with length at least (r−1)(s−1)+1 contains a monotonically
> increasing subsequence of length r or a monotonically decreasing
> subsequence of length s.

Primary source: P. Erdős, G. Szekeres, "A combinatorial problem in
geometry", Compositio Mathematica 2 (1935), 463–470,
https://www.numdam.org/item/CM_1935__2__463_0/

Formal statement proved in `lean/HCSMath/ErdosSzekeres.lean`:

```lean
theorem erdos_szekeres_list {α : Type} [LinearOrder α]
    (r s : ℕ) (hr : 1 ≤ r) (hs : 1 ≤ s)
    (l : List α) (hnodup : l.Nodup)
    (hlen : (r - 1) * (s - 1) + 1 ≤ l.length) :
    (∃ sub, sub <+ l ∧ sub.length = r ∧ StrictlyIncreasing sub) ∨
    (∃ sub, sub <+ l ∧ sub.length = s ∧ StrictlyDecreasing sub)
```

plus the `ℝ` corollary `erdos_szekeres_real` with the same conclusion for
`l : List ℝ`.

Proposition hash (SHA-256 of the statement text above, exactly as written):
`3a548c9a2bccac9259bcfc20599ef8570ea1c1915eee7bb191caa4cfde5de26f`

## Fidelity notes

- `r`, `s` positive integers: `ℕ` with `1 ≤ r`, `1 ≤ s`.
- "distinct real numbers": pairwise distinct, `List.Nodup`; the reals are
  the intended instance (`erdos_szekeres_real`), generalized to any
  `LinearOrder` type (the proof uses only trichotomy/transitivity).
- "monotonically increasing/decreasing": strictly, as adjacent-element
  predicates `StrictlyIncreasing` / `StrictlyDecreasing` (equivalent to
  pairwise strict monotonicity along the subsequence by transitivity).
- "subsequence": order-preserving, `List.Sublist` (`<+`).
- The earlier draft statement with only `[LT α] [DecidableEq α]` was
  over-general (false/unprovable without trichotomy/transitivity) and has
  been replaced by the `LinearOrder` form. The discarded earlier attempt
  was not reused.

## Mathlib duplicate disclosure

Mathlib already has this theorem: `Theorems100.erdos_szekeres` in
`Archive/Wiedijk100Theorems/AscendingDescendingSequences.lean`
(`r * s < Fintype.card α`, injective `f`, `StrictMonoOn`/`StrictAntiOn`
conclusion). This proof does **not** import or use that Archive theorem.
It is an independent formalization of the classical label/pigeonhole
argument for the List formulation, using Mathlib only for general lemmas
(order, list, finiteness/pigeonhole). No novelty is claimed; this is a
formalization of a known published result (Category B).

## Proof outline (step → Lean mapping)

1. Labels: `labels l` computes, right to left, for each position the pair
   (length of longest strictly increasing subsequence starting there,
   length of longest strictly decreasing subsequence starting there)
   (`maxIncLabel` / `maxDecLabel` / `labelAt`).
2. Monotonicity: a later larger element has a strictly smaller inc-label
   (`labelAt_fst_lt_of_lt`); a later smaller element has a strictly
   smaller dec-label (`labelAt_snd_lt_of_gt`).
3. Extraction: each label is realized by an actual monotone subsequence
   starting at that position (`exists_inc_sublist_labelAt`,
   `exists_dec_sublist_labelAt`); prefixes preserve monotonicity
   (`StrictlyIncreasing.take`, `StrictlyDecreasing.take`).
4. Pigeonhole: if no inc-label reaches `r` and no dec-label reaches `s`,
   all labels lie in the `(r-1) × (s-1)` grid; two positions share a
   label (`Fintype.exists_ne_map_eq_of_card_lt`), contradicting
   monotonicity + distinctness (`List.Nodup.get_inj_iff`, trichotomy).

## Evidence (local, cloud, Lean 4.36.0, Mathlib v4.36.0 cache)

- `lake env lean HCSMath/ErdosSzekeres.lean` — exit 0.
- `lake build` (work copy with `HCSMath.lean` importing only
  `HCSMath.ErdosSzekeres`) — "Build completed successfully".
- `#print axioms HCSMath.erdos_szekeres_list` →
  `[propext, Classical.choice, Quot.sound]` (standard axioms only,
  no `sorryAx`); same for `erdos_szekeres_real`.
- No `sorry` / `admit` / `native_decide` in the file (grep clean).
- File SHA-256 at proof time:
  `47c9a8cb4cfd82ea6c9a41610c33ac456d17f88d29c4196a9247408ea50ea50e`
  (556 lines).

`formally_verified` for the exact proposition additionally requires CI
green on the exact branch SHA; until then it is reported as
kernel-checked locally, `formally_verified=false` for release purposes.

## Open points / honest limits

- Primary-source full text still not fetched (Numdam HTTP 429 earlier);
  verbatim statement rests on the two secondary cross-checks recorded in
  Q-V17-51.
- Corpus/recount, STATUS/VERIFIED_RESULTS sync, and merge are Lead-side.
- Adjacent-element monotonicity predicates are used; a bridge to
  Mathlib `StrictMonoOn`/`List.Sorted` formulations is not included.
