# SOTA, Frontier Provers, MoE and Agent Methods — HCS V26 Research Report

- **Date (UTC):** 2026-12-31.
- **Inputs:** `websearcher` SOTA report (sources accessed 2026-12-30 UTC),
  `scout` MoE/orchestration report (sources accessed 2026-12-31 UTC), and
  `readmeresearch` README/release report
  `research/README_RELEASE_BEST_PRACTICES_2026-12-30.md`.
- **Claim labels:** `[SOURCE-CLAIM]` is an author/source claim, not independently
  reproduced here. `[INFERENCE]` is a bounded recommendation for HCS.
- **Non-claims:** no open problem is claimed solved; no benchmark-competitiveness
  or novelty claim is made. Frontier results remain attributed to their sources.

## 1. Frontier theorem-proving systems

| System | Primary source | Source-claimed method/result | Compute note |
|---|---|---|---|
| AlphaProof class | Canonical Nature DOI `10.1038/s41586-024-07921-3` and GitHub repo returned 404 at access time; later references: arXiv:2610.11605, 2610.35962, 2611.26300 | RL-trained Lean provers; later systems are referenced as AlphaProof/AlphaProof Nexus class | Frontier-scale; not imitated by HCS |
| Seed-Prover | https://arxiv.org/abs/2507.23726 | Lemma-style whole-proof reasoning with Lean feedback and self-summarization; author claims IMO/MiniF2F/PutnamBench results | Not stated in abstract; large-scale RL implied |
| Seed-Prover 1.5 | https://arxiv.org/abs/2512.17260 | Large-scale agentic RL and test-time scaling; author claims Putnam/FATE results | Not stated in abstract |
| NanoProof | https://arxiv.org/abs/2610.11605 | Open factorized execution-guided Lean 4 prover with released data/pipeline/weights; author claims much lower compute than AlphaProof class | “Modest resources” is author claim |
| h1 | https://arxiv.org/abs/2610.35962 | Simple agentic loop with Lean interface, verifier feedback and self-reflection | Not stated |
| SCOPE | https://arxiv.org/abs/2610.08319 | LM policy planner over operator vocabulary plus symbolic engine/compiler | 135M backbone stated |
| Fix, Not Just Resample | https://arxiv.org/abs/2610.26942 | Bounded compiler-guided repair with K candidates and ≤R repairs | Bounded K,R; transferable pattern |
| BudgetPV | https://arxiv.org/abs/2611.26906 | Budget-aware predict-and-verify allocation across heterogeneous solvers | Cost-aware by design |
| Reward-Oracle MCTS | https://arxiv.org/abs/2608.28639 | Three-role MCTS with Lean compiler reward; source reports kernel audit found `sorryAx`-dependent proofs passing compilation | Kernel audit is essential |
| InternLM2.5-StepProver | https://arxiv.org/abs/2410.15700 | Critic-guided best-first search and expert iteration | Explicit source budget: >20,000 CPU days |

`RemProver` and a paper titled exactly `LeanWorkbook` were not found in the
accessed arXiv API searches. “Lean Workbook” exists as a dataset/benchmark
ecosystem in the cited sources; this report does not invent a system name.

## 2. MoE, MoA, ToT, DRAC, RSI and verifier patterns

- **MoE (model level):** Switch Transformers https://arxiv.org/abs/2101.03961
  and GShard https://arxiv.org/abs/2006.16668 use sparse expert routing.
  `[SOURCE-CLAIM]` Adoption is hindered by complexity, communication costs and
  training instability. `[INFERENCE]` Datacenter-scale MoE training is out of
  scope; only agent-level routing is a bounded local analogue.
- **Mixture-of-Agents:** https://arxiv.org/abs/2406.04692 uses layered agents
  where later layers see earlier outputs. `[INFERENCE]` A local two-layer cap
  (Scout/Research → Verifier/Implementer) is possible; benchmark gains are not
  adopted.
- **Tree of Thoughts:** https://arxiv.org/abs/2305.10601 generalizes coherent
  thought exploration and lookahead. `[INFERENCE]` Map waves to thought levels
  with B ≤ 3 branches and D ≤ 2 waves per task; prune only through verification.
- **DRAC communication failures:** https://arxiv.org/abs/2612.43804 describes
  disclosure/delivery/reading/action failure classes and harness hardening.
  `[INFERENCE]` Keep watermarked digests, mandatory re-read, close gates,
  claim/addressed delivery, and broker-side integrity filtering.
- **Self-Refine / Reflexion:** https://arxiv.org/abs/2303.17651 and
  https://arxiv.org/abs/2303.11366 use iterative feedback and episodic
  reflections without weight updates. `[INFERENCE]` Use append-only,
  human-reviewed logs with a size cap; self-feedback can reinforce errors.
- **Cadence RSI:** https://arxiv.org/abs/2612.46053 requires local predicate
  admission and strict outscore against an unchanged incumbent on the same
  promotion world. This matches the existing P8 gate.
- **CRITIC:** https://arxiv.org/abs/2305.11738 uses external tools to critique
  and amend outputs. `[INFERENCE]` Keep an independent verifier/tool gate.
- **LeanDojo / LeanDojo-v2:** https://arxiv.org/abs/2306.15626 and
  https://arxiv.org/abs/2611.09048 provide Lean proof-environment interaction
  and retrieval-augmented proving. `[INFERENCE]` Use local Lean kernel checks;
  skip GPU-heavy fine-tuning.
- **Blood `pkg/verify` v0.0.28:**
  https://github.com/anomalyco/blood/blob/v0.0.28/pkg/verify/README.md provides
  property/differential/model-checking/mutation gates. `[SOURCE-CLAIM]` Only
  `Proved` is a proof; `Sampled`/`Bounded` are evidence, never proof.

## 3. Bounded transfer to HCS — `[INFERENCE]`

1. **Kernel-as-oracle corpus loop:** local Lean 4.37.1 is the only acceptance
   gate; every accepted proof also gets an axiom-level `sorryAx` audit.
2. **Bounded compiler-guided repair:** K candidates and ≤R repairs per step with
   a small local model; predictable and front-loaded.
3. **Budget-aware allocation:** map cheap/medium/strong local solvers onto the
   orchestration tree; predict and verify instead of uniform allocation.
4. **Two-layer MoA cap:** Scout/Research collects and decomposes; Verifier/
   Implementer sees those outputs; one wave only, with verifier gate.
5. **ToT cap:** B ≤ 3 branches, D ≤ 2 waves per task; no unbounded self-iteration.
6. **Open-weight corpus seeds:** NanoProof/SCOPE-style released data and pipeline
   patterns may be evaluated locally after license checks; no weight reuse is
   authorized by this report.
7. **Eval-driven skill changes:** compare with/without skill on a fixed local
   evaluation set; ties/errors/no-run keep the incumbent.
8. **README/release checklist:** use the `readmeresearch` report; keep README
   below GitHub's rendered truncation threshold (500 KiB) and put long material
   in `docs/`; releases remain draft-first, CI-gated and human-approved.

## 4. Explicit compute exclusions

No MoE/GShard training, no cloud MoA endpoints, no LeanDojo fine-tuning, and no
frontier-scale RL are authorized. All recommended patterns are bounded local
CPU/inference/Lean/Git workflows.

## 5. Primary source index

- https://arxiv.org/abs/2507.23726
- https://arxiv.org/abs/2512.17260
- https://arxiv.org/abs/2610.11605
- https://arxiv.org/abs/2610.35962
- https://arxiv.org/abs/2611.26300
- https://arxiv.org/abs/2610.08319
- https://arxiv.org/abs/2610.26942
- https://arxiv.org/abs/2502.07640
- https://arxiv.org/abs/2502.00212
- https://arxiv.org/abs/2502.17925
- https://arxiv.org/abs/2410.15700
- https://arxiv.org/abs/2611.26906
- https://arxiv.org/abs/2608.28639
- https://arxiv.org/abs/2611.16433
- https://arxiv.org/abs/2610.01799
- https://arxiv.org/abs/2611.07962
- https://arxiv.org/abs/2101.03961
- https://arxiv.org/abs/2006.16668
- https://arxiv.org/abs/2406.04692
- https://arxiv.org/abs/2305.10601
- https://arxiv.org/abs/2612.43804
- https://arxiv.org/abs/2303.17651
- https://arxiv.org/abs/2303.11366
- https://arxiv.org/abs/2612.46053
- https://arxiv.org/abs/2305.11738
- https://arxiv.org/abs/2306.15626
- https://arxiv.org/abs/2611.09048
- https://github.com/anomalyco/blood/blob/v0.0.28/pkg/verify/README.md
- https://agentskills.io/skill-creation/evaluating-skills.md

Unverifiable at access time (404): https://doi.org/10.1038/s41586-024-07921-3
and https://github.com/google-deepmind/alphaproof . This is recorded as a source
gap, not as evidence about the systems' existence or results.
