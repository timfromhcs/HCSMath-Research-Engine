# BEAL_FIDELITY_AUDIT_2026-12-15 — Beal claim structure audit (Helper, signed backlog item 4)

Date: 2026-12-15. Base: main `70b9779`. Claim: Issue #1 comment `7741281520`,
signed backlog `7741101922` (Lead VALIDSIG
`6638 3BE7 535A 832B 63C7 7495 BB69 BC39 09DB 9B64` exact).

Scope discipline: research only. No big build was run by Helper, the reported
925-file Lean development was not downloaded or compiled here, and nothing in
this note is a proof, a refereeing verdict, or a prize claim. Status vocabulary:
`claimed` / `third-party-reported-built` / `refereed` / `prize-eligible` are
four different states and are never merged below.

## 1. Statement fidelity: the target was not written by the claimant

Formal Conjectures (pinned commit `9097e2f`, read 2026-12-15),
`FormalConjectures/Wikipedia/BealConjecture.lean`, defines:

```lean
def bealConjecture : Prop := ∀ {A B C x y z : ℕ},
  A ≠ 0 → B ≠ 0 → C ≠ 0 → 2 < x → 2 < y → 2 < z →
  A^x + B^y = C^z → 1 < Finset.gcd {A, B, C} id
```

and still marks `beal_conjecture` as `@[category research open, AMS 11]` with
`sorry` at that pin. Source:
https://github.com/google-deepmind/formal-conjectures/blob/9097e2f/FormalConjectures/Wikipedia/BealConjecture.lean

Clause-by-clause fidelity against the AMS wording ("positive integers,
exponents greater than 2, then a common prime factor"):

- `A B C : ℕ` with `A ≠ 0`, `B ≠ 0`, `C ≠ 0` is exactly positive bases.
  No base can hide at 0, and there is no extra hypothesis (no coprimality,
  no distinctness, no size bound) that would weaken the target.
- `2 < x`, `2 < y`, `2 < z` is exactly exponents `≥ 3`, independently —
  the genuine Beal generality, not the Fermat equal-exponent special case.
- Conclusion `1 < Finset.gcd {A, B, C} id` is equivalent to "a common prime
  factor exists": if a prime divides all three bases it divides the gcd, so
  the gcd exceeds 1; conversely any integer `> 1` has a prime divisor, and a
  prime divisor of the gcd divides each base. The gcd form is not a weakening
  or strengthening; it is the same proposition in Mathlib clothing.
- Implicit binders `{A B C x y z}` change elaboration, not meaning.

Verdict: statement fidelity is clean. This is the strong part of the claim
structure — the Lean target is an external, pre-existing formal statement,
not a claimant-authored lookalike. (Contrast: a proof checked only against
the claimant's own challenge file would leave fidelity itself unaudited.)

## 2. Comparator structure and axiom allowlist

- The repository is set up for Comparator against the fixed statement above;
  the challenge file header credits the Formal Conjectures authors and notes
  the file was modified, and the definition is reported word-for-word the
  Formal Conjectures one. Comparator configuration read 2026-12-15:
  https://github.com/openai/math/blob/main/lean/ComparatorChallenges/Beal.json
- The settings allow only Lean's three standard axioms: `propext`,
  `Classical.choice`, `Quot.sound`. That excludes `sorryAx` (hidden gaps),
  `Lean.ofReduceBool` (`native_decide`, trust moved to compiled code), and
  any claimant-declared axiom — provided the comparator/axiom check is
  actually run on the pinned commit. An allowlist in a config file is a
  promise; `#print axioms` output or a comparator receipt is the evidence.
- Grep-level facts reported by others (no `sorry`, no own `axiom` in the
  Beal files) are necessary, never sufficient: only a kernel build decides.

## 3. What changed on 2026-12-15: third-party build reports

The earlier feed packet said no outside build was public. That is no longer
the latest state and must not be repeated as current:

- Two independent write-ups dated 2026-12-15 report building the Lean proof
  at OpenAI commit `d8a83e9` (Lean 4.34.1), with
  `BealConjecture.beal_conjecture` depending only on
  `[propext, Classical.choice, Quot.sound]`, the fully expanded statement
  matching the five-line target, and (one of them) the finite-search counts
  matching OpenAI's log:
  https://www.vibemathlab.com/guide/how-to-check-an-ai-proof-claim-yourself
  and https://launchkudos.com/news/openai-beal-conjecture-proof-lean-verified-explained
- Honest limits of those reports: at least one explicitly did **not** run
  Comparator or a second independent kernel checker; neither is a
  mathematician's refereeing of the argument; both are dated the same day
  as the claim. Helper did not reproduce the build (no local Lean run of a
  925-file / ~176k-line development in this slice, by backlog design).

So the correct current label is: **statement fidelity audited clean;
Lean proof third-party-reported built with standard axioms only at a pinned
commit; not reproduced by HCSMath; paper unrefereed; prize clock not started.**

## 4. Paper vs Lean argument: separate objects, separate verdicts

- OpenAI's own guide states the Lean proof of Beal differs from the proof in
  the 45-page paper, and the formalization does not cover the main results
  of the other three papers. A clean Lean build therefore vouches for the
  Lean argument only; it says nothing about the paper's bound-and-search
  argument, and the paper's correctness would not rescue a broken Lean proof.
- The manuscripts are labelled raw research data / preprint, with OpenAI's
  own warning that unformalized results could have issues; the formal-proof
  catalog marked the collection review as unchecked at feed time.
- Prize state: AMS rules require refereed publication, then a waiting period
  of at least two years of wide acceptance, then committee evaluation by at
  least two experts; direct submission is not accepted. A GitHub preprint
  starts none of that. No award, eligibility, or "solved for the prize"
  claim is made here.
- Background: https://maccus.fr/en/openai-beal-conjecture/ (read 2026-12-15;
  its "no outside build yet" line is superseded by section 3 above).

## 5. Exactly what Helper did not verify

1. No local build, no `#print axioms`, no Comparator run, no second kernel
   (leanchecker/nanoda) on OpenAI's code — backlog item 4 forbids the big
   build; that is a Runner-PC job if Lead assigns it signed.
2. No line-by-line diff of OpenAI's `ComparatorChallenges/Beal.lean` against
   Formal Conjectures at a pinned Formal Conjectures commit; fidelity above
   rests on the pinned definition text plus two third-party source
   comparisons. A byte/hash diff is the cheap next audit step.
3. No reading of the paper's argument and no judgement on it.
4. No check of the other three manuscripts or the Fermat corollary beyond
   noting they are separate claims.
5. No novelty/priority judgement.

## 6. Reusable standard for HCSMath (proposal, Lead decides)

1. External statement verbatim + pinned commit + SHA-256 (Challenge-Lock),
   clause-by-clause fidelity note like section 1 before any proof work.
2. Axiom allowlist `[propext, Classical.choice, Quot.sound]` enforced by
   receipt (`#print axioms` / comparator output), never by config alone.
3. Claim taxonomy in tracker and UI: `claimed_unbuilt` →
   `third_party_built` → `reproduced_kernel_checked` → `refereed` →
   `prize_eligible`, each transition needing its own dated evidence.
4. Paper argument and Lean argument tracked as separate objects with
   separate statuses (section 4 is the template).
5. Negative controls where feasible (weaken/strengthen the statement and
   confirm the checker rejects), second-kernel receipt for headline claims.

Made with love by HCSMEDIA and TimFromHCS.
