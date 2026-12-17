# Q9 / v2.0.0 candidate queue — 2026-12-16

Status: **research only, no Lean changes, no results claimed.** These are
candidates for a future Q9/v2.0.0 wave (≥10 Tier-1 sub-lemmas + ≥1
benchmark target, kernel-checked, independently audited, assets). Target
selection remains a coordinator + TimFromHCS decision
([OPEN_PROBLEMS.md](../OPEN_PROBLEMS.md) §Tier 1). Every candidate is
`unverified` until a per-target literature/source re-check and a
kernel-checked proof exist. No prize or full-conjecture claim.

Anchors are existing kernel-checked declarations in this repo (Lean
`e1bb45f`, corpus 285); the proposed next step is not yet proved.

## A. Extensions of existing verified patterns (local, pattern-based)

### C1 — Erdos137 k=7 bound extension
- Anchor: `erdos137_k6_le_50` (`lean/HCSMath/Erdos137.lean`; k=6, n≤50,
  all non-powerful), plus `isPowerfulFast` kernel-reducible predicate.
- Proposed next step: establish a k=7 statement (e.g. a concrete n-bound
  or a finite run) with the same powerful-number checker, then a general
  bound if the pattern supports it.
- Why sub-lemma: direct continuation of the k=3..6 ladder already in the
  corpus.
- Risk: bound/feasibility must be found first; no claim that k=7 is true
  for a given range yet. Novelty `unverified`.

### C2 — Erdos1004 k=8 run
- Anchor: `erdos1004_run_k7_n16` (`distinctPhiRun 16 7 = true`) and the
  k=3/k=5/k=6 run examples (`Erdos1004.lean`).
- Proposed next step: test/prove a k=8 run (n=16 or another n) and, if
  stable, a general `distinctPhiRun n 8` statement.
- Why sub-lemma: extends the phi-run ladder already kernel-checked.
- Risk: the k=8 witness may not exist at n=16; search first. Novelty
  `unverified`.

### C3 — Erdos406 digit-2 range extension
- Anchor: `erdos406_le_16`, `erdos406_le_20`,
  `pow2_17..20_has_digit2` (`Erdos406.lean`).
- Proposed next step: extend the checked powers of two beyond 2^20
  (e.g. 2^21..2^24) and, if the bound statement is to move, restate and
  prove a new `erdos406_le_N` with a fidelity record.
- Why sub-lemma: direct extension of the base-3 digit-2 check.
- Risk: the existing `le_20` bound is the current theorem; extending it
  needs a new statement, not a tweak. Novelty `unverified`.

### C4 — Erdos373 factorial identities / two-factor bound
- Anchor: `erdos373_example_10`, `..._10_three_factor`, `..._9`,
  `..._16`, `erdos373_no_two_factor_le_5`, `erdos373_trivial_family`
  (`Erdos373.lean`).
- Proposed next step: add more factorial factorizations (e.g. 12!, 14!)
  and/or extend the two-factor counterexample range, each with a fidelity
  record.
- Why sub-lemma: extends the example/bound family already verified.
- Risk: arithmetic must be kernel-checked; no claim of a new identity.
  Novelty `unverified`.

### C5 — Sidon finite-list extensions
- Anchor: `sidon_1_2_4_8_13`, `sidon_1_2_5_10`,
  `not_sidon_1_2_3_4`, `allDistinctSidon_append_right`
  (`Sidon.lean`).
- Proposed next step: certify new Sidon lists (e.g. size 6/7) and/or
  apply the append lemma to build larger lists; keep the negative
  controls.
- Why sub-lemma: finite combinatorial checks in the existing idiom.
- Risk: list construction/search; `decide`-scale only. Novelty
  `unverified`.

### C6 — GreenAdditive finite Schur/square-difference extensions
- Anchor: `schur_1_4_5`, `schur_1_3_sum_free`,
  `squareDiff_1_5`, `squareDiff_1_2_5`, `squareDiff_1_3`,
  `schur_odd_list_sum_free` (`GreenAdditive.lean`).
- Proposed next step: larger finite lists/triples and applications of
  the sum-free lemma, with negative controls.
- Why sub-lemma: extends the finite verification family.
- Risk: search/construction; no additive-combinatorics claim beyond the
  checked finite cases. Novelty `unverified`.

### C7 — BealBounds bounded-box extension
- Anchor: `beal_no_coprime_le_10`, `beal_example_3_6_3`,
  `beal_example_2_2_2`, `beal_common_factor_dvd_sum`
  (`BealBounds.lean`).
- Proposed next step: extend the coprime bound range and/or add bounded
  boxed cases, keeping the explicit examples.
- Why sub-lemma: extends the bounded verification, not the full Beal
  statement.
- Risk: range/feasibility; no full-Beal claim. Novelty `unverified`.

## B. External/registry targets (need live re-check before any work)

### C8 — Compfiles: formalize one unformalized olympiad problem
- Source: Compfiles dashboard/repo (official); specific open problem
  `unverified` until the live dashboard is re-checked.
- Proposed next step: pick one problem, record provenance/date, re-check
  the dashboard, then formalize in Lean and kernel-check.
- Why Tier 1: explicit formalization target in `OPEN_PROBLEMS.md`.
- Risk: the problem may be formalized elsewhere or the dashboard may
  differ; no selection without the re-check.

### C9 — Mathlib: formalize a missing undergraduate theorem
- Source: Mathlib current tree (re-verify each candidate against the
  pinned v4.36.0/mathlib state); individual items `unverified`.
- Proposed next step: select a specific missing theorem, confirm it is
  absent in the pinned Mathlib, then formalize and kernel-check.
- Why Tier 1: explicit target in `OPEN_PROBLEMS.md`.
- Risk: "missing" is version-dependent; a re-check is mandatory.

### C10 — Erdős small target (statement already formalized)
- Source: live Erdős register + literature (re-check before work);
  openness of any specific target `unverified` until then.
- Proposed next step: choose a small Erdős target whose statement is
  already formalized, re-check the register/literature, then extend/rewrap
  as a Tier-1 sub-lemma with a fidelity record.
- Why Tier 1: explicit target class in `OPEN_PROBLEMS.md`.
- Risk: status changes and prior solutions are common failure modes.

## C. Variants for ladder coverage (if C1/C2 need alternatives)

### C11 — Erdos137 k=7/k=8 alternative bounds
- Same anchor as C1; alternative feasible bounds/ranges to keep the
  ladder moving if the first bound is not tractable.

### C12 — Erdos1004 k=8 alternative n / K=8 variant
- Same anchor as C2; alternative witness n or a K=8 variant.

## Gate note
A future Q9 wave needs ≥10 kernel-checked Tier-1 sub-lemmas + ≥1
SorryDB/Compfiles target, independent audit, release assets and G1–G12
green. This file only queues candidates; it does not satisfy the gate.
No push/CI/publish; no v1.0.0/v2.0.0/prize claims.

## Anchor check 2026-12-16
- All **26/26** anchor names cited above are present in
  `lean/HCSMath/*.lean`; they are existing corpus declarations
  (Lean `e1bb45f`, 285/285 axiom sweep OK, sign-off PASS at `a8c6564`).
- This check verifies name/existence only; it does not add proofs or
  upgrade any candidate's status.