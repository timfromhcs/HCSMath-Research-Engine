# AGENT_PLAN_V23 Compute Addendum — Efficient Theorem Search and Self-Training (2026-12-26)

- **Status:** Proposed addendum to V23. It does not create V24 and does not change the anti-churn rule.
- **Scope correction / dLLM gate (fixed after deep research 2026-12-26):** local dLLM/diffusion **training remains blocked on this host** — published dLLM provers need datacenter-class training (Diffusion-Proof: 4× H100, ~1 day/model), no text dLLM base weights exist locally, and the HCSMath Python environment has no torch/diffusers stack. Without a further owner decision only read-only research and receipts are allowed. Small dLLM inference or fine-tune spikes require an explicit owner decision naming the exact base model, download/install approval, and a bounded memory plan. The active path remains a local theorem searcher plus gated autoregressive (Qwen-class) base self-training in the RSI loop.
- **Hard boundary:** `AGENTS.md` hard rules override this addendum. V21 remains active until V23 is adopted.
- **Cloud/data boundary:** the cloud teacher may learn only explicitly approved local HCSMath theorem research data after secret/PII scanning and an exact upload manifest. No personal chats, credentials, private logs, or unrelated folders. Actual upload/training is a separate gated slice and is not performed by this plan.

## 0. Coordinator summary

The goal is not “full SOTA despite hardware.” It is a measured, honest improvement path:

1. Keep Lean/Mathlib builds CPU/RAM-safe and cache-efficient.
2. Build a deterministic local theorem searcher whose candidates are always verified by Lean/oracles.
3. Use online Qwen 0.9B base self-training only inside the RSI loop with explicit data, privacy, and checkpoint gates.
4. Use the cloud teacher only on approved local HCSMath theorem research data after scanning and an exact upload manifest.
5. Treat every model output as untrusted until kernel-checked or deterministic-oracle verified.

## 1. Measured hardware and reference constraints

Local profile measured on 2026-12-26:

- CPU: AMD Ryzen 7 7735HS, 8 cores / 16 threads.
- RAM: 24 GB.
- GPU: AMD Radeon integrated graphics, about 9.5 GiB shared memory; no discrete GPU.
- Vulkan: 1.4 available.
- Lean toolchains present locally: 4.33.1, 4.36.0 (project pin), 4.37.0, 4.37.1.
- Lean/Mathlib builds are CPU/RAM-bound; no official GPU acceleration of the Lean kernel was found.

`D:/HCSUDA` is a **read-only reference only**. Its `AGENTS.md` contains an active **B-007 OOM halt**: no Vulkan 9B/full-model run may be started without a bounded memory plan and explicit owner approval. Tiny bounded kernel tests remain the only allowed local GPU experiments under that contract. No files in `D:/HCSUDA` are modified.

## 2. Compute and GPU work packages

| ID | Work | Exit evidence | Status |
|---|---|---|---|
| C-000 | Record hardware, RAM, GPU, toolchain, and baseline timings | Hardware profile + raw baseline file | ready |
| C-001 | Lean cache and memory-profile audit | CI cache ids + peak-RSS report | ready |
| C-002 | Local Lean 4.36.0 vs 4.37.1 A/B on one representative module | Same-command timings and peak RSS | ready; no performance claim before measurement |
| C-003 | CI cold-cache chain audit | Cache hit/miss receipt and blocker if recurring | ready |
| C-004 | Rust compiler cache evaluation (`sccache` or equivalent) | Only after a Rust crate exists; benchmark receipt | blocked on Rust workspace |
| C-005 | Local inference capability probe | Official llama.cpp Vulkan/CPU documentation and capability matrix | research only; no model download |
| C-006 | Tiny bounded Vulkan kernel tests | CPU-oracle parity + memory cap + explicit approval | **blocked by B-007 unless separately approved** |

### Compute rules

- Keep `lake exe cache get` and memory-bounded sequential Lean builds.
- Do not assume ROCm, CUDA, FlashAttention, or PyTorch Vulkan autograd on this Windows/AMD system.
- Do not claim GPU speedup for Lean builds without a local benchmark.
- Do not start model downloads, full-model Vulkan runs, or paid services without separate explicit approval.

## 3. Local theorem searcher

The searcher is a deterministic, bounded engine first. Models are candidate generators only.

```text
SELECT_TARGET
-> RECORD_EXACT_STATEMENT_AND_SOURCE
-> GENERATE_CANDIDATES
-> BOUNDED_SYMBOLIC_OR_NUMERIC_SEARCH
-> LEAN_KERNEL_OR_DETERMINISTIC_ORACLE_CHECK
-> RECORD_SUCCESS_OR_FAILURE
-> SO_RSI_SCAN
-> NEXT_SLICE
```

Required invariants:

- Exact source statement and translation choices are recorded before formalization.
- No `sorry`/`admit` in verified files.
- Bounded search `none_within_bound` is not a proof.
- Z3, LLM, REPL, and cloud-teacher output never upgrade verification status.
- Every failure is logged in `FAILED_APPROACHES.md`; every kernel-checked result goes to `VERIFIED_RESULTS.md` only after evidence.

## 4. Online Qwen 0.9B base self-training in the RSI loop

The self-training path is separate from the deterministic searcher:

```text
LOCAL_SEARCH RECEIPT
-> DATASET_MANIFEST_AND_SECRET_PII_SCAN
-> APPROVED_UPLOAD_MANIFEST
-> CLOUD_TEACHER_TRAINING_SLICE
-> LOCAL_QWEN_0_9B_BASE_SELF_TRAINING_SLICE
-> CHECKPOINT_AND_RECOVERY_TEST
-> HELD_OUT_THEOREM_ORACLE_EVALUATION
-> PROMOTE_ONLY_IF_MEASURED_BETTER
-> RSI_NEXT_SLICE
```

Binding gates:

1. **Dataset gate:** only approved local HCSMath theorem research data; secret/PII scan and exact file list required.
2. **Upload gate:** exact upload manifest with repo, file, size, license, revision, and digest. No upload before this gate.
3. **Training gate:** explicit scoped approval for the selected cloud training slice; no unrelated data or hidden network activity.
4. **Checkpoint gate:** atomic checkpoint, restart, and deterministic recovery tests.
5. **Quality gate:** held-out theorem/oracle evaluation must improve over the untrained control before promotion.
6. **Honesty gate:** no “SOTA”, “full capability”, or speed claim without direct artifact-backed evidence.

## 5. Three-cloud-subagent tree of work

The coordinator synthesis uses three cloud research subagents:

1. Overall compute/SOTA research.
2. Dataset, oracle, privacy, and upload-manifest research.
3. RSI self-training loop, checkpoint, and evaluation research.

Their outputs are research inputs only. The coordinator writes the plan and remains responsible for final verification.

## 6. RSI build-test-fix-research loop

```text
SELECT_NEXT_SLICE
-> BUILD
-> TEST
-> FIX_ON_FAILURE
-> REBUILD_AND_RETEST
-> THEOREM_SEARCH
-> GATED_SELF_TRAINING_WHEN_APPROVED
-> KERNEL_OR_ORACLE_VERIFY
-> RECORD_RESULT
-> STABLE_RELEASE_ONLY_IF_ALL_GATES_GREEN
-> NEXT_SLICE
```

- At most three evidenced fix attempts per slice, then `blocked` with the exact decision needed.
- The 2-minute ping is reminder-only and never a wait, gate, push, tag, or release trigger.
- Stable pushes require clean tree, green full tests, `self_audit` 0/0, `check_change.py`, workflow validation, exact-commit CI, and release gates.

## 7. Benchmark and SOTA honesty

Every performance claim must include:

```text
timestamp_utc, hardware_profile, command, baseline_ms, candidate_ms,
cache_state, peak_ram_gb, exit_code, raw_log_path
```

Report median and dispersion. A single fast run is not a trend. Missing baseline means `unverified`.

## 8. Definition of Done for this addendum

- Hardware and baseline profiles are recorded.
- Lean cache/memory and toolchain A/B receipts exist or are explicitly blocked.
- The deterministic local theorem searcher has kernel/oracle regression tests.
- Dataset, privacy, upload-manifest, checkpoint, and held-out evaluation gates exist.
- No diffusion training, unauthorized upload, full-model Vulkan run, or unverified SOTA claim occurred.
- Stable releases remain gated and exact-commit verified.

## 9. Non-claims

- No claim of full SOTA capability on this hardware.
- No claim that GPU accelerates Lean kernel builds.
- No claim that a cloud teacher improves theorem proving without held-out evidence.
- No claim that model output is a proof.
- No claim that local data was uploaded or models trained by this addendum.
- No claim that D:/HCSUDA was modified.

## 10. Sources and references

- https://github.com/leanprover-community/mathlib4
- https://github.com/leanprover/lake
- https://github.com/leanprover/lean4/releases
- https://github.com/actions/cache
- https://github.com/mozilla/sccache
- https://github.com/Swatinem/rust-cache
- https://github.com/ggml-org/llama.cpp
- https://github.com/ggml-org/llama.cpp/blob/master/docs/build.md
- https://onnxruntime.ai/docs/execution-providers/DirectML-ExecutionProvider.html
- Local read-only reference: `D:/HCSUDA/AGENTS.md` and `D:/HCSUDA/MODEL_TO_DIFFUSION.md` (including B-007 OOM halt)

All source checks: 2026-12-26 UTC.

## 11. Unified HCSUDA kernel — cloud + math as one plan (proposed, 2026-12-26)

- **Status:** Proposed V23 plan content only. It does not create V24, does not
  modify any other repository, and does not authorize uploads, training, or
  releases. V21 remains active until V23 is adopted.
- **Reference:** `timfromhcs/HCSUDA` — local-first Vulkan/CPU compute runtime
  with HCSIR, CUDA-source migration, Studio cockpit, and Android companion
  (https://github.com/timfromhcs/HCSUDA). `D:/HCSUDA` stays **read-only
  reference only**; its **B-007 OOM halt** remains binding.

### Goal

Plan one coordinated **HCSUDA kernel** that combines:

1. **Local compute plane (HCSUDA reference):** Vulkan/CPU runtime, HCSIR,
   CUDA-source migration, Studio cockpit, Android companion. Integration into
   HCSMath is a separate gated slice; today only tiny bounded kernel tests are
   conceivable, and only with a bounded memory plan plus explicit owner
   approval (B-007).
2. **Math plane (HCSMath):** deterministic local theorem searcher with Lean
   4/Mathlib kernel verification as the only source of `formally_verified`.
3. **Cloud plane (optional, gated):** cloud teacher and cloud research
   subagents as candidate generators/learners, used only on explicitly
   approved HCSMath theorem research data after secret/PII scanning and an
   exact upload manifest. No upload or training has been performed.

### Planned data flow

```text
LOCAL_STATEMENT_AND_SOURCE
-> LOCAL_DETERMINISTIC_SEARCH
-> CANDIDATE_GENERATION (local models and/or approved cloud teacher)
-> SECRET_PII_SCAN_AND_UPLOAD_MANIFEST (only if cloud is used)
-> LEAN_KERNEL_OR_DETERMINISTIC_ORACLE_VERIFY (local, authoritative)
-> RSI_LOOP_AND_RESULT_RECEIPT
-> STABLE_RELEASE_ONLY_IF_ALL_GATES_GREEN
```

### Binding rules for the unified kernel

- The Lean kernel remains the single verification authority; cloud or GPU
  output never upgrades verification status.
- The dLLM/diffusion gate above applies: no local dLLM training; inference or
  fine-tune spikes only with an owner-named base model, download/install
  approval, and a bounded memory plan. The active path stays the local theorem
  searcher plus gated autoregressive base self-training in the RSI loop.
- No full-model Vulkan run without a bounded memory plan and explicit owner
  approval (B-007); no assumed ROCm/CUDA support on this AMD Windows host.
- No modification of `D:/HCSUDA` or any other repository from this plan.
- No third-party decompilation, DRM/license bypass, credential inspection, or
  unauthorized crawling/uploading.
- The Android companion remains **not started** in HCSMath until an
  implementation and release evidence exist.

### Definition of Done for section 11

- A separate, explicitly authorized integration slice records the HCSUDA
  kernel boundary, memory plan, and oracle-parity tests before any code.
- Cloud usage remains manifest-gated; local verification remains authoritative.
- All existing release, honesty, and anti-churn rules still apply.

