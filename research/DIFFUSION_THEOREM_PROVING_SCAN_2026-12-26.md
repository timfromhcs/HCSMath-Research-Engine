# Diffusion Helpers for Theorem Proving — Read-Only Research Receipt (2026-12-26)

- **Source:** local read-only subagent research; all URLs accessed
  2026-12-26. No files in project repos were edited by the subagent, no
  models were downloaded, no weights trained, no paid compute used.
- **Plan constraint (gate fixed after this deep research):** local
  dLLM/diffusion **training remains blocked on this host**; read-only research
  is allowed, and inference/fine-tune spikes need an owner-named base model,
  download/install approval, and a bounded memory plan. This receipt does not
  authorize downloads, training, or uploads.
- **Honesty:** all performance numbers below are author-reported claims from
  the cited papers, not locally reproduced or kernel-verified results.

## Bottom line

Diffusion language models are a real but early-stage alternative to
autoregressive transformers for Lean theorem proving. Published evidence is
early (one 7B framework, one 4B proof-of-concept). Training any of them
locally is infeasible on this host (Diffusion-Proof: 4× H100, ~1 day/model).
On this AMD iGPU/Vulkan box only small AR inference + proof search +
kernel-in-the-loop verification is conceivable. The most hardware-feasible
local path remains **AR + bounded proof search + Lean kernel/oracle
verification**, with symbolic/CAS/SMT provers as exact oracles.

## Key sources (author-reported claims)

| Work | Claim | URL |
|---|---|---|
| Diffusion-Proof (2026) | dLLM-Prover-7B + Corrector-7B; MiniF2F-Test 50.00% vs 43.85% AR baseline, ProofNet 7.53% vs 5.91% (pass@32); trained on 4× H100 | https://arxiv.org/abs/2606.19315 |
| Pythagoras-Prover (2026) | AR 4B/32B + 4B diffusion prover PoC; weights on HF | https://arxiv.org/abs/2606.12594 |
| LeanContext (2026) | 129,826 Lean whole-proof problems; dependency prioritization +1.40% (LLaDA) / +1.70% (Llama) Pass@32 | https://arxiv.org/abs/2611.08277 |
| Diffusion of Thoughts (2024) | DoT reasoning in dLLMs | https://arxiv.org/abs/2402.07754 |
| LLaDA / Improved LLaDA | Masked-diffusion LLMs, 8B class | https://arxiv.org/abs/2502.09992 , https://arxiv.org/abs/2606.25331 |

## Local-feasible alternatives (research only)

- AR provers: DeepSeek-Prover V1/V1.5/V2, STP, LeanDojo
  (https://arxiv.org/abs/2405.14333 , https://arxiv.org/abs/2502.00212 ,
  https://arxiv.org/abs/2306.15626).
- Proof search / verifier-in-the-loop: best-first/MCTS with policy-value
  models and compiler-error-guided repair (Reap-style,
  https://arxiv.org/abs/2611.02678 , https://arxiv.org/abs/2610.26942).
- Exact oracles: E, Vampire, Z3, Isabelle/Sledgehammer, Aesop, SymPy.
- Benchmark honesty: miniF2F-Lean Revisited reports end-to-end
  informal→formal→proof accuracy ~36% vs individually reported 97%/69% —
  statement fidelity audits are mandatory
  (https://arxiv.org/abs/2511.03108).

## Hardware fit (measured 2026-12-26)

- AMD Ryzen 7 7735HS 8C/16T, 24 GB RAM, AMD Radeon iGPU ~9.5 GiB shared, no
  CUDA dGPU, Vulkan 1.4. Local inference ceiling per prior local report:
  ~3B Q4_K_M GGUF at 50–60 tok/s, max 2 instances.
- 7B dLLM training/inference and 4× H100-class training are infeasible
  locally. B-007 OOM halt remains binding for any Vulkan full-model run.

## Decision for HCSMath V23

- Do **not** start local dLLM/diffusion training; inference/fine-tune spikes
  only under the fixed gate (owner-named base model + download/install
  approval + bounded memory plan).
- Continue the deterministic local theorem searcher + Lean kernel verification.
- Optional future spikes (require separate authorization and already-present
  models): kernel-verified corrector loop using the installed Lean + local
  3B AR endpoint; best-first search spike; claim-vs-evidence audit table.
- Every model output remains untrusted until kernel-checked or
  deterministic-oracle verified.
