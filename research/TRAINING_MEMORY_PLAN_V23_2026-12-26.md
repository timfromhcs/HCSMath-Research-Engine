# Bounded Training Memory Plan & Dataset Manifest — V23 (2026-12-26)

- **Owner decision:** option A — no-download local 135M/0.5B-class CPU
  fine-tune from approved attempt logs (`TRAINING_AUTHORIZATION_V23_2026-12-26.md`).
- **Deviation recorded:** `peft` is not installed and downloads are not
  approved, so LoRA is implemented as a minimal in-torch low-rank adapter
  (r=8, alpha=16 on q/k/v/o projections) instead of the PEFT library.
  Base weights stay frozen; only LoRA A/B matrices are trained.

## Memory plan (B-007 compliant, CPU-only)

| Bound | Value |
|---|---|
| Device | CPU only (`torch 2.13.0+cpu`, CUDA unavailable) |
| Base model | `D:/HCSUDA/models/train` read-only, ~135M params, float32 |
| Threads | 4 |
| Batch size | 2 sequences, max length 192 tokens |
| Max steps | 30 (single bounded run) |
| Planned peak RAM | < 4 GB; abort threshold 6 GB peak working set (measured via WinAPI) |
| Outputs | `C:/Users/hcsme/AppData/Local/Temp/hcsmath_train/` only — **no writes inside the repo** |
| GPU/Vulkan | not used; no full-model Vulkan run |

## Dataset manifest

| Item | Value |
|---|---|
| Seed log | repo `attempts.jsonl` (6 records, tracked, **read-only, unchanged**) |
| Generated logs | temp copy `C:/Users/hcsme/AppData/Local/Temp/train_attempts.jsonl`, produced by `scripts/loop_once.py --research` with bounds 3/5/8/13/21 (31 additional bounded attempts) |
| Total records | 37 (outcomes: 31 goals, 5 closed, 1 error) |
| Format | plain-text attempt records (tactic/source/outcome/detail) for causal-LM fine-tune |
| Secret scan | 0 findings (API keys, private keys, bearer tokens) |
| PII scan | no OS usernames or personal data in formatted dataset |
| License/authorization | owner-authorized local HCSMath attempt logs |
| Split | fixed seed 42, 80/20 → 29 train / 8 held-out |

## Evaluation gate

- Held-out loss of the untrained control vs the LoRA-trained model on the
  same 8 held-out records.
- Promotion only if held-out loss is lower; otherwise the result is recorded
  as **not promoted**.
- Toy-scale dataset: any result is a smoke test, **not** a theorem-proving
  capability claim and never a `formally_verified` upgrade.
