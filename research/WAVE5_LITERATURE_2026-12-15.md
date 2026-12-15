# Wave 5 Literature Scan — 2026-12-15

Date checked: 2026-12-15. Method: web search (`browser.search`) plus
primary-source fetch for the two arXiv entries below. Status vocabulary
per `AGENTS.md`: nothing here is `formally_verified` by this project;
results reported by others are `claimed / unverified` until we
independently kernel-check the exact proposition ourselves. No prize
amounts are stated (none were verified against a primary source).

## 1. Lean proof refactoring with an open-weight agent (preprint)

- Title: "A Self-Hosted, Time-Budgeted Agent for Lean Proof Refactoring
  with an Open-Weight Model" — Ke Zhang, Pengzhen Lin, Zhouxing Shi,
  Maziar Raissi.
- Source (primary, arXiv abstract page fetched 2026-12-15):
  https://arxiv.org/abs/2611.41820
- Dates on source: submitted 2026-11-30 (v1), revised 2026-12-06 (v2).
- Claimed (abstract, authors' words paraphrased): a general LLM agent
  harness (single open-weight model, no fine-tuning) edits Lean 4
  proofs through compile/score tools; submitted proofs score 79.25
  Combined and are stated to be fully checked by Lean's kernel.
- Status: `claimed / unverified` — preprint; we did not reproduce the
  run or kernel-check the submitted proofs.
- Relevance: template for a self-hosted, time-budgeted refactoring loop
  (discovery + refinement phases, checkpoint-rebuilt contexts) that
  HCSMath could adapt at small scale.

## 2. Agentic autoformalization beyond Mathlib (preprint)

- Title: "Beyond the Library: An Agentic Framework for Autoformalizing
  Research Mathematics" — Arshia Soltani Moakhar, Iman Gholami,
  Max Springer, Mahdi JafariRaviz, MohammadTaghi Hajiaghayi.
- Source (primary, arXiv abstract page fetched 2026-12-15):
  https://arxiv.org/abs/2606.31134v2
- Dates on source: submitted 2026-06-30 (v1), revised 2026-07-01 (v2),
  latest version 2026-08-05 (v3).
- Claimed (abstract): multi-agent pipeline that dynamically extends
  type definitions missing from Mathlib, validated via an "Auxiliary
  Lemma" technique; machine-checked Lean proofs for a random sample of
  32 PutnamBench problems; main theorems of five STOC papers
  formalized, two of them "with no axioms beyond Lean's kernel".
- Status: `claimed / unverified` — preprint; statement fidelity and
  axiom claims not independently audited by us.
- Relevance: directly on-mission (autoformalization + axiom audit);
  the auxiliary-lemma validation idea is a candidate for our
  translator/fidelity pipeline, pending our own tests.

## 3. Lean 4 release line in late 2026 (secondary reporting)

- Source (secondary): https://www.bitfilter.org/issues/0/articles/13/
  (article dated 2026-11-09) and https://aiwiki.ai/wiki/lean
  (search snippet, updated days before 2026-12-15).
- Claimed: Lean 4.35.0 (2026-10-12) then v4.36.0 stable
  (2026-11-16); module system stable since 2026-01; `grind` tactic
  since 4.22 (2025-08); kernel soundness fixes in 4.32.x/4.34.
- Status: `claimed / unverified` — secondary sources only; the
  primary release notes were not fetched in this scan. Before any
  toolchain bump, verify against the official Lean release page and
  re-run our kernel/axiom audit.
- Note: the same secondary pages also carry extraordinary claims
  (e.g. complete Lean proofs of Fermat's Last Theorem / Riemann
  Hypothesis in 2026). Those are recorded here only as
  `claimed / unverified` and must not be cited as established results
  without primary-source + independent kernel verification.

## 4. AI progress on Erdős problems, 2025–2026 (secondary reporting)

- Sources (secondary): https://cairn-commons.com/guides/erdos-problems-solved-by-ai
  (updated 2026-12-13) and https://vidyal.ai/blog/ai-erdos-problems-math/
- Claimed timeline (paraphrased): Oct 2025 GPT-5 "solutions" were
  largely literature rediscoveries; Jan 2026 Problem 728 proof
  (GPT-5.2 Pro, Lean-formalized with Harmonic's Aristotle, arXiv
  2601.07421 as cited there); May 2026 OpenAI announcement of a
  disproof of the 1946 unit-distance conjecture (Problem 90), checked
  by external mathematicians; Sep 2026 Epoch AI benchmark of 68 hard
  Erdős problems in Lean with low solve rates; Oct 2026 large batch
  of AI manuscripts mostly without independent review.
- Status: `claimed / unverified` — secondary syntheses; each problem's
  status must be re-checked on the primary source (erdosproblems.com /
  original paper) before entering OPEN_PROBLEMS / PRIZE_TRACKER.
- Relevance: lesson for HCSMath labelling — "solved" conflates
  literature find, new proof, and Lean-checked proof; our status
  vocabulary already separates these, keep enforcing it.

## 5. Compfiles: IMO/USAMO 2026 problems formalized in Lean (catalog)

- Source (catalog pages, crawled days before 2026-12-15):
  https://dwrensha.github.io/compfiles/problems/Compfiles.Imo2026P4.html
  (also Imo2026P2/P5/P6, Usa2026P1/P2/P4 in the same catalog).
- Claimed: several IMO 2026 and USAMO 2026 problems have complete
  formalized solutions in Compfiles, some imported/adapted from other
  projects (named on each page). The catalog's statement pages show
  `sorry` placeholders for the displayed theorem; the complete proof
  is claimed to live in the linked formalization.
- Status: `claimed / unverified` — we did not build Compfiles or
  audit axioms; a displayed `sorry` means the catalog page alone is
  not kernel evidence.
- Relevance: candidate source of olympiad-grade targets with known
  formal statements for benchmarking our formalizer — after building
  and axiom-auditing locally.

## Takeaways for HCSMath

1. Agentic harnesses around general models + Lean kernel feedback are
   the dominant 2026 pattern (items 1–2); our loop design matches.
2. Toolchain moves monthly (item 3): pin versions, re-audit on bump.
3. Extraordinary claims are frequent and often overstated (items 3–4):
   keep `claimed / unverified` as default for anything not
   kernel-checked by us.
