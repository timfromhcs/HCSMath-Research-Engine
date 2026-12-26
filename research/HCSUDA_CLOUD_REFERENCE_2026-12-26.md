# HCSUDA Cloud/Compute Reference — V23 (2026-12-26)

- **Status:** Visible, auditable reference documentation in the HCSMath
  repository. It is intentionally **not hidden**: all references must remain
  scannable by `scripts/self_audit.py` and the change gates.
- **Reference repository:** https://github.com/timfromhcs/HCSUDA — local-first
  Vulkan/CPU compute runtime with HCSIR, CUDA-source migration, Studio
  cockpit, and Android companion.
- **Local reference path:** `D:/HCSUDA` is **read-only reference only**. No
  files there are modified by HCSMath. Its `AGENTS.md` **B-007 OOM halt** is
  binding: no Vulkan 9B/full-model run without a bounded memory plan and
  explicit owner approval; tiny bounded kernel tests only.

## Role in the unified HCSUDA kernel plan

See `AGENT_PLAN_V23_COMPUTE_ADDENDUM_2026-12-26.md` section 11. The planned
unified kernel combines:

1. **Local compute plane:** HCSUDA Vulkan/CPU runtime (HCSIR, CUDA-source
   migration, Studio cockpit, Android companion) as reference architecture.
2. **Math plane:** HCSMath deterministic theorem searcher with Lean
   4/Mathlib kernel verification as the only verification authority.
3. **Cloud plane:** cloud teacher/subagents as optional, gated candidate
   generators/learners. Cloud access is currently unavailable
   (Colab `authenticated: false`; cloud sessions failed with connection
   errors). No cloud upload or training has been performed.

## Binding gates

- Cloud data only after secret/PII scanning and an exact upload manifest
  (repo, file, size, license, revision, digest). No personal chats,
  credentials, private logs, or unrelated folders.
- No diffusion training. Active path: local theorem searcher + gated Qwen
  0.9B base self-training in the RSI loop.
- No third-party decompilation, DRM/license bypass, credential inspection,
  or unauthorized crawling.
- No SOTA/speed claim without artifact-backed local benchmarks.
- Stable pushes/releases only with clean tree, green full tests,
  `self_audit` 0/0, `check_change.py`, workflow validation, exact-commit CI,
  and release gates.

## Non-claims

- HCSUDA was not modified, merged, or deployed by this reference.
- No cloud connection, upload, model download, or training occurred.
- No GPU acceleration of the Lean kernel is claimed.
