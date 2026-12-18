# Hardware capability profile — operator machine (2026-12-18)

Measured on the machine that runs this repository's Lead session. All values
are read from WMI/CIM or the installed toolchains at 2026-12-18; nothing here
is a vendor claim unless a source is cited. This profile exists so the plan
(G20 capacity honesty) never assumes capacity the machine does not have.

## 1. Measured inventory

| Component | Measured value | Notes |
|---|---|---|
| CPU | AMD Ryzen 7 7735HS (Family 25 Model 68 Stepping 1), 8 cores / 16 threads, reported max clock 3201 MHz | Zen 3+ mobile APU ("Rembrandt-R"), L2 4 MB, L3 16 MB |
| RAM | 4 × 6 GB LPDDR5 module reports (K3LK7K70BM-BGCP), rated 6400 MT/s, running at 5500 MT/s | 24 GB installed; OS-visible physical memory 19.8 GB (≈4 GB reserved/UMA for the iGPU) |
| iGPU | AMD Radeon 780M (`Radeon(TM) Graphics`, PCI 0x1681, `gfx1103`, 12 CU RDNA3), driver 32.0.21043.12001 | 4 GB reported adapter memory (shared/UMA), current mode 3840×2160 |
| Other display | Parsec Virtual Display Adapter 0.45.0.0 | remote-desktop virtual device, no compute |
| Storage | NVMe SSD 932 GB (C:), 2 × 466 GB SATA (D:, E:) | free: C: 70 GB, D: 63.5 GB, E: 88.3 GB |
| OS | Windows 11 Pro 10.0.26300 (build 26300) | |
| Python | 3.14.6 | CI pins 3.12 — local/CI divergence is deliberate and must be handled in tests (no version-specific syntax without a fallback) |
| Lean/elan | `lean 4.33.1` default + `leanprover/lean4:v4.36.0` installed (v4.36.0 is the repo pin) | `lean/.lake` was **absent** on 2026-12-18 → no local Mathlib oleans yet |
| Git | 2.54.0.windows.1 | |
| GnuPG | Git-for-Windows `gpg` (usable for the agent identity protocol) | new Lead V11 key created 2026-12-18 |

## 2. What this machine can and cannot do

**Can (evidence-backed):**
- Build and kernel-check standalone Lean modules that do not import Mathlib
  (`Basic`, `Wave5..Wave15`, `Erdos406`, `Erdos137`, `Erdos373`, `Erdos1004`,
  `Sidon`, `GreenAdditive`, `BealBounds`) — these need only the pinned
  toolchain. `Erdos406` is 133 KB / 6,555 lines and is the slowest target.
- Run the Python engine, 500+ unit tests, `self_audit`, `axiom_sweep` (the
  sweep shells out to `lake env lean`, so it needs a built corpus), packaging
  (PyInstaller/Inno), and the offline web/observatory build.
- Run small local LLM inference over Vulkan on `gfx1103` (see §3). This is
  **candidate generation only** (G16) and is not required for any gate.

**Cannot / must not assume:**
- No CUDA, no ROCm compute guarantee on Windows for this APU: `gfx1103` is not
  in the ROCm support list; community reports use `HSA_OVERRIDE_GFX_VERSION`
  or Vulkan instead. Treat ROCm-on-this-APU as **unverified** until a dated
  local run is recorded.
- No local training or fine-tuning: 16 GB usable RAM / iGPU is far below any
  training budget, and `LOCAL_AI_TRAINING_GATES_2026-12-15.md` requires
  explicit approval anyway.
- A full local Mathlib build is possible but expensive (needs `lake exe cache
  get`, several GB on E: with 88 GB free). CI remains the authoritative Lean
  gate; a local build is only for debugging a specific module.
- CI runner capacity is *not* this machine's capacity: GitHub's `ubuntu-latest`
  is a 4 vCPU / 16 GB class runner (see `research/CI_ROOT_CAUSE_2026-12-18.md`).

## 3. Local-AI capability (sourced, dated)

Sources checked 2026-12-18 (external, not verified by a local benchmark run):

- `gfx1103` (Radeon 780M) is not in the standard supported list; a
  homelab write-up reports working inference via Mesa RADV Vulkan (~39 tok/s
  prefill, ~4.7 tok/s generation for their test model) and via ROCm 7.1 with
  `HSA_OVERRIDE_GFX_VERSION=11.0.2` (~4.5 tok/s generation), i.e. **decode is
  memory-bandwidth bound** on this class of APU.
  <https://www.k8s.it/posts/running-a-local-llm-on-amd-radeon-780m-gfx1103-rocm-and-the-gpu-that-wasnt-supposed-to-work/>
- A llama.cpp discussion (2026-11) benchmarks the same `gfx1103` class with
  dual-channel DDR5: dense 27B–65B models collapse to ~1.3–4.3 tok/s (DDR5
  bandwidth wall), while sparse MoE models (35B-A3B, 80B-A3B) reach ~18–25
  tok/s decode on Vulkan. ROCm wins prefill, Vulkan wins decode and is more
  stable on exotic quants. <https://github.com/ggml-org/llama.cpp/discussions/32165>
- AMD's ROCm-on-Radeon/Ryzen documentation (accessed 2026-12-18) lists Ryzen
  APUs with up to 128 GB shared memory for ML workflows and PyTorch support on
  Windows for select Radeon 9000/7000 series — this APU is **not** listed as a
  supported Windows target. <https://rocm.docs.amd.com/projects/radeon-ryzen/en/latest/>

Consequence for the plan: local inference is viable for *short* candidate
generation (a few hundred tokens) but not for long tactic-search loops. The
prover workstream therefore stays REPL/kernel-driven with the local model as an
optional proposer behind a timeout, never as a source of truth (G16).

## 4. Engineering consequences (binding for the plan)

1. **Never gate on local Mathlib builds.** CI is authoritative; local Lean work
   is limited to standalone modules plus `lake env lean` probes.
2. **Every long local command gets a timeout and a log file** under
   `%TEMP%\opencode\` and is treated as evidence (timestamped, exit code).
3. **Memory discipline:** do not run parallel Lean compilations of
   Mathlib-importing modules locally either; the same peak-RSS trap that kills
   the 16 GB CI runner applies to a 16 GB-usable laptop.
4. **Disk discipline:** E: has ~88 GB free; `lake exe cache get` plus build
   artifacts for Mathlib are several GB. Clean `lean/.lake` only with a
   recorded reason.
5. **Python 3.14 locally vs 3.12 in CI** means: no `tomllib`-adjacent
   version-specific behaviour assumptions, and the Windows CI job (default
   encoding, no `PYTHONUTF8`) remains mandatory.