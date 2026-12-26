# Training Authorization & Readiness — V23 (2026-12-26)

- **Authorization recorded:** the owner explicitly authorized diffusion
  training and Jev theorem self-evolution from logs on 2026-12-26, with hard
  gates always on. This receipt records what is locally available and what
  still blocks execution. **No training has been started.**
- **Hard gates (unchanged):** Lean kernel is the only verification authority;
  B-007 OOM halt requires a bounded memory plan plus explicit owner approval
  for full-model runs; no downloads or package installs without separate
  concrete approval; dataset use requires an exact manifest + secret/PII
  scan; no autonomous promotion without held-out evaluation; `D:/HCSUDA`
  remains read-only (its `.venv` and weights may be *read*, outputs go to
  HCSMath only).

## Readiness audit (read-only, 2026-12-26)

| Resource | Finding |
|---|---|
| Training log dataset | `attempts.jsonl` in repo root: 6 records, ~3.5 KB, theorem tactic attempts; secret-pattern scan: 0 findings; no OS usernames in file |
| Small base model | `D:/HCSUDA/models/train/`: ~269 MB safetensors, config = LlamaForCausalLM, hidden 576 / 30 layers / vocab 49152 (≈135M-class), bf16 |
| LoRA adapter example | `D:/HCSUDA/models/qwen25-coder-hcsuda-lora/`: PEFT LoRA r=16 on Qwen2.5-Coder-0.5B-Instruct (proof that LoRA training ran here before) |
| HF cache | Qwen2.5-0.5B-Instruct, Qwen3-4B-Instruct-2507, FLUX.2-VAE (image VAE only, no text diffusion base) |
| Python ML frameworks (HCSMath env) | torch / diffusers / transformers / trl / peft: **not installed** |
| HCSUDA venv | `D:/HCSUDA/.venv` exists (read-only use possible); training scripts present (`scripts/hcs_distill_run.py`, LoRA/distill scripts) |
| Text diffusion (dLLM) base weights | **none found** — only image/video diffusion models (Wan2.1, z-image, flux LoRA) |
| Jev model weights / endpoint | **none found**; no listening ports on 8070/8071/8002 locally right now |
| Qwen 0.9B base | **not present locally** (only 0.5B / 4B classes) |

## Feasible bounded option (no downloads)

A tiny CPU LoRA fine-tune of the existing ≈135M base (or the cached
Qwen2.5-0.5B) on approved theorem-attempt logs, using `D:/HCSUDA/.venv`
read-only and writing checkpoints/eval receipts only into HCSMath. This is a
**135M/0.5B-class** experiment — not Qwen 0.9B and not diffusion. Dataset:
`attempts.jsonl` plus newly generated bounded loop attempts, after manifest +
scan. Exit evidence: held-out theorem/oracle evaluation must beat the
untrained control before any promotion.

## Blocked without further decisions

1. **Diffusion training:** no text dLLM base weights exist locally; only
   image diffusion models. Requires an explicit download decision naming the
   base model, plus diffusers/transformers install approval.
2. **Jev self-evolution:** no Jev weights or reachable endpoint found;
   autonomous weight modification is not part of RSI workflow improvement.
   Needs a concrete Jev model source and an explicit scope decision.
3. **Qwen 0.9B base self-training:** base not present locally; requires a
   download decision (name + revision) and package install approval.
4. **Memory plan:** B-007 requires a written bounded memory plan and explicit
   owner approval before any full-model run; the 135M CPU option needs only a
   small bounded plan (peak RAM cap, sequential single run).

## Exact decisions needed from the owner

- A) Approve the no-download 135M/0.5B CPU LoRA slice (memory cap + dataset
  manifest + held-out eval gate), **or**
- B) Name the exact base model(s) and authorize downloads + package installs
  for diffusion / Qwen 0.9B / Jev, **or**
- C) Keep everything plan-only until a later session.
