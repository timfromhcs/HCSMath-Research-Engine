# ERDOS595_RECHECK_2026-12-15 — Erdős #595 independent re-check (Helper, signed backlog item 5)

Date: 2026-12-15. Base: main `70b9779`. Claim: Issue #1 comment `7741612394`,
signed backlog `7741101922` (Lead VALIDSIG
`6638 3BE7 535A 832B 63C7 7495 BB69 BC39 09DB 9B64` exact).

Scope discipline: public sources only, research only. Helper did **not**
download, compile, or kernel-replay either Lean development, did not referee
the paper, and makes no solved/prize claim. Vocabulary is kept separate:
`exists` (repo/commit verified by Helper) / `third-party-reported-built` /
`refereed` / `prize-awarded` are four different states.

## 1. The target statement (verified by Helper, read 2026-12-15)

Formal Conjectures, `FormalConjectures/ErdosProblems/595.lean` (current main
head `3bc39c3` at read time; file still `@[category research open, question,
AMS 5]` with `sorry`):

```lean
def IsCountableUnionOfTriangleFree {V : Type*} (G : SimpleGraph V) : Prop :=
  ∃ H : ℕ → SimpleGraph V, (∀ i, (H i).CliqueFree 3) ∧ G = ⨆ i, H i

theorem erdos_595 :
    ∃ (V : Type*) (_ : Infinite V) (G : SimpleGraph V),
      G.CliqueFree 4 ∧ ¬IsCountableUnionOfTriangleFree G := by
  sorry
```

Fidelity notes (counter-profile, no oracle): `Infinite V` excludes a finite
witness; `CliqueFree 4` is no-K4; the cover is an exact supremum equality
`G = ⨆ i, H i` with every `H i` triangle-free (`CliqueFree 3`), so overlapping
covers and covers by subgraphs are both captured, and no cover member may
smuggle in a triangle. The $250 in the docstring is the offered prize amount,
not an award. Upstream still marking it `research open`/`sorry` means: no
upstream acceptance has happened yet, whatever third parties report.

## 2. Proof 1: Epoch / GPT-6.2 Astra (existence verified by Helper)

- Repo `epoch-research/LeanOpenProblems-results` exists, public, pushed
  `2026-12-10T17:35:22Z`; head commit `bc034f995df7` (2026-12-10) "Add
  FrontierMath Erdős inference-scaling results for GPT-6 Astra and GPT-6.2
  Astra" — matches the reported `bc034f9`.
- Its README lists `Erdos595` among the conjectures resolved by GPT-6.2 Astra
  in four configurations (32 independent attempts, one long trajectory,
  32-member swarm, one post-release attempt). That is Epoch's own claim
  record, read directly by Helper.
- No written mathematical argument is published with these runs (submission
  only), per the rebuild report below. Helper did not read the submission
  Lean and did not rebuild it.

## 3. Proof 2: toktatop (existence verified by Helper)

- Repo `Toktatop/erdos-595` exists, public, pushed `2026-12-14T23:11:56Z`;
  head commit `7739bad1fc82` "Include the pinned reference statement and
  upstream license" — matches the reported `7739bad`.
- README (review draft 1, 15 December 2026) states: paper + Lean proof,
  `Standalone/Erdos595.lean` imports only `Init`, axiom reports for its three
  main theorems list exactly `propext`, `Classical.choice`, `Quot.sound`, no
  project-specific axioms or admitted steps; "Independent human review
  requested … no claim of priority or external acceptance."
- Pinned inputs recorded in `Mathlib/README.md`: Formal Conjectures
  `4e127f6ac19a4dab364af1e8d6cb43a23d47067a`, problem-file git blob
  `f3ba298fc9ad2a2d8d0d1f767e5449d574627ca8`, Mathlib
  `d13f23b723b8a846827a245b89c10fc7d3f11612`, Lean 4.34.1 (Mathlib check) /
  4.36.0 (standalone), standalone source SHA-256
  `3f51e6147c5b7288177e6fa312f613fd42276346be76801566db667421326a38`.
  Helper read these pins; Helper did not recompute the hash over the proof
  file or compile anything.
- Negative controls are documented in-repo: standalone `verify.py --full
  --control` substitutes the theorem type for its proof and both verifiers
  must reject it; Mathlib `--control` tries `True.intro` for the same theorem
  and must fail with a type mismatch (`sorryAx` appears only inside that
  rejected control). Helper read the control design; Helper did not run it.

## 4. Third-party rebuild report (reported, not Helper-verified)

Source: https://erdosproblemaday.com/day/595-k4-free-graph-not-countably-triangle-free-lean-proofs-rebuilt
(read 2026-12-15). It reports, with receipts linked from that page:

- toktatop core proof compiles on Lean 4.36.0, warnings as errors, three
  final theorems depend only on `propext`/`Classical.choice`/`Quot.sound`;
  grep found no `sorry`/`axiom`/`native_decide`; second kernel nanoda 0.4.17
  checked 1,985 exported declarations and rejects the export without
  `Quot.sound` permitted and a tampered export; `leanchecker --fresh` passed.
- Two independently written bridges join toktatop's theorem to Formal
  Conjectures' statement (verbatim from `91804c0`, same text as the pinned
  `4e127f6` copy), standard axioms only.
- Controls that must fail do fail: `CliqueFree 3` in place of `CliqueFree 4`
  breaks/rejects the final theorem against both developments.
- Astra run rebuilt inside Formal Conjectures at `91804c0`, Lean 4.34.1,
  9,217 jobs, `Erdos595.erdos_595` standard axioms only; its one `sorry` is
  reported as the harness's unused empty disproof stub.
- Paper §§2 and 6–8 read hostilely and reconstructed; §§3–5 not
  reconstructed by hand (correctness there rests on the Lean).

Helper treats all of §4 as `third-party-reported-built`: credible audit
shape (exact statement, axiom allowlist, negative controls, second kernel),
but none of it was reproduced by Helper or by HCSMath CI.

## 5. What Helper could NOT verify

- No local Lean build/replay of either proof (accepted limitation per the
  signed backlog item); therefore no HCSMath `formally verified` claim.
- No human refereeing of either proof or of toktatop's paper; the submitter
  explicitly requests independent review and claims no priority/acceptance.
- ZFC status: a Lean proof alone does not by itself exhibit a ZFC proof
  (Lean's logic is stronger); toktatop's paper is intended as the ZFC
  argument and its §§3–6 are the part a set theorist still has to settle.
- Priority between the two developments and any prize decision: not
  adjudicated here; $250 remains the offered amount only.
- Epoch benchmark page listing: reported as not yet listing #595 (page last
  updated 29 October per the rebuild report); Helper verified the results
  repo/README, not the benchmark page.

## 6. Verdict for HCSMath tracking

`claimed` + `third-party-reported-built` (two separate Lean developments,
exact Formal Conjectures statement, standard-axiom and negative-control
reports), **not** `refereed`, **not** prize-awarded, **not**
HCSMath-reproduced. Recommended tracker label if Lead adopts one:
"595: Lean proofs reported built (Epoch bc034f9; toktatop 7739bad),
unrefereed, upstream still research-open". Audit-standard takeaways worth
keeping regardless of outcome: pin statement commit+blob, bridge file to the
reference statement, axiom allowlist, must-fail controls (`CliqueFree 3`
strengthening, type-for-proof substitution, tampered export), optional
second-kernel replay, receipts with tool versions.
