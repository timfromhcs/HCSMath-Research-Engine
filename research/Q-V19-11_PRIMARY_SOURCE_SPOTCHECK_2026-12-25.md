# Q-V19-11 — Primary-source spot-check of V18 §4 headline claims (2026-12-25)

Scope: headline SOTA/RSI claims carried from `AGENT_PLAN_V18.md` §4 into V19
as `claimed / unverified`. Method: web search to primary pages (arXiv abs/
html, workshop listing), checked 2026-12-25. Vendor-version claims
(Mathematica 15, Maple 2026, MATLAB R2026b, Magma V2.29/30) were **not**
re-checked here and remain `claimed / unverified`.

## 1. SO-RSI — VERIFIED (primary)
- Paper: "Second-Order Problem Solving for Recursive Self-Improvement in
  Formal Verification", arXiv:2610.05701, published 2026-10-05.
- Primary HTML (arxiv.org/html/2610.05701) confirms exactly the V18 §4.1
  description: monitors traces for recurrence, reversal/opposing edits, and
  expectation mismatch; hypothesis formation + diagnostic probes +
  persistent investigation memory; Lean 4 (92 train/48 test) and Verus.
- Status upgrade: `claimed / unverified` → `verified-primary (existence +
  abstract-level claims)`. Benchmark numbers in the paper were not
  independently reproduced (not needed for V19 gate G38 adoption).

## 2. daVinci-Prover — VERIFIED (primary)
- Paper: "daVinci-Prover: Agent-Native Mid-Training for Formal Theorem
  Proving", arXiv:2611.16433, submitted 2026-11-12 (CC BY 4.0).
- Primary HTML confirms: 33.7B-token agent-native mid-training corpus
  (decomposition, search, self-verification, revision), verifier-grounded
  trajectories, isolated Lean harness; matches V18 §4.1 summary.
- Status upgrade: as §1. Paper-reported benchmark gains not reproduced.

## 3. ProofGym — EXISTS, VENUE CORRECTION
- "ProofGym: Unifying LLM-Based Theorem Proving Across Formal Systems"
  (Li, Ma, Bi, Li, Si, Yang) — confirmed via the 5th MATH-AI Workshop
  (NeurIPS 2025, 2025-12-06) accepted-papers listing (#130) and mirror
  abstract: common Python API over Coq/Isabelle/Lean confirmed.
- **Correction to V18 §4.1:** venue is the NeurIPS **2025** MATH-AI workshop,
  not "NeurIPS 2026". No arXiv listing found in this check.
- Status: existence/content `verified-secondary (workshop listing)`;
  V18's "ProofGym (NeurIPS 2026)" label is wrong and must not be cited.

## 4. ProofCoder — NOT CHECKED
No spot-check performed this slice; remains `claimed / unverified`.

## Consequence for V19
- G38 (SO-RSI bounded diagnostics) stands on verified ground (arXiv:2610.05701).
- No other plan text changes needed; vendor claims stay labelled unverified
  until a dedicated primary-source pass (future slice, not passive waiting).
