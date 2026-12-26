# Shared Coordination Space — V23 (2026-12-26)

- **Coordinator:** this session, driven by the 2-minute reminder-only
  `Tree-of-work ping` loop (id `80a82f60`, interval 120 s). The loop runs only
  while the session is live and idle; it is never a wait, gate, push, tag, or
  release trigger.
- **Shared space:** branch `v23-consolidated` in
  `E:/HCSPlans/HCSMATH/HCSMath-Research-Engine` plus dated, evidence-backed
  receipts under `research/`. Every agent result must land here as a
  receipt or committed change — not as unverified chat output.

## Agents and workstreams

1. **Compute/SOTA/HCSUDA-kernel research** (local subagent; cloud unavailable).
2. **Dataset/privacy/upload-manifest research** (local subagent, read-only).
3. **RSI self-training/checkpoint research** (local subagent, read-only).
4. Attached completed sessions: `features`, `bugfixes`, `theorems` — results
   already consolidated into `v23-consolidated`.

Cloud agents are currently unreachable (connection failures; Colab
`authenticated: false`). Until access changes, the three research roles run
as local read-only subagents.

## Coordination and merge rules

```text
PING -> DISPATCH_3_RESEARCH_ROLES -> COLLECT_RECEIPTS_IN_SHARED_SPACE
-> CONSOLIDATE_INTO_v23-consolidated -> FULL_TESTS + self_audit + check_change
-> RELEASE_ONLY_IF_ALL_GATES_GREEN -> NEXT_SLICE
```

- Consolidation means reviewing and integrating evidenced results; it never
  means force-merging unverified or contradictory content.
- Contradictions go to `research/DOC_RECONCILIATION_V23_2026-12-26.md` as
  blockers instead of being silently resolved.
- At most three evidenced fix attempts per slice, then `blocked` with the
  exact decision needed.
- No diffusion training, no uploads without an exact manifest + secret/PII
  scan, no modification of other repositories (`D:/HCSUDA` read-only,
  B-007 OOM halt binding).
- Stable pushes/releases require clean tree, green full tests,
  `self_audit` 0/0, `check_change.py`, workflow validation, exact-commit CI,
  and release gates.

## Ping cycle 1 — subagent receipts (2026-12-26)

- **Compute (`compute_research_v23`):** Q-V23-12 can be prepared as a
  plan-only receipt. PR runs can restore but never save caches (save is
  main-push-only, `ci.yml:278,284`); keys derive from toolchain/manifest
  hashes (`check_toolchain_pins.py`). Execution needs separate push
  authorization.
- **Privacy (`privacy_research_v23`):** 0 secret findings across 203
  research/docs files; OS/GitHub usernames appear in 30+ files, so the exact
  upload-manifest gate is not yet satisfiable without an allowlist policy or
  redaction pass.
- **RSI (`rsi_research_v23`):** checkpoint persists queue/context/attempt_log
  but not circuit-breaker state (`stage_failures`, `blocked_stages`,
  `max_stage_failures`); `recover` is not tolerant of corrupt files;
  `scripts/loop_once.py` checkpoint argument is write-only despite its
  docstring; the checkpoint→recover→SO-RSI-snapshot round-trip lacks a
  regression test. Recommended slice: Q-V23-10 persistence.

## Role model update (owner, 2026-12-26)

- **Reader:** collects attempt logs and finished session results into the
  shared space.
- **Builder:** builds, tests, and fixes the next V23 slice.
- **Theorem:** bounded theorem search with receipts; Lean kernel remains the
  only verification authority.
- **Coordinator (this session):** live logs in the session chat, consolidation
  into `v23-consolidated`, and gate enforcement.
- **Training:** owner authorized diffusion + Jev self-evolution in principle;
  execution is blocked on the concrete decisions listed in
  `research/TRAINING_AUTHORIZATION_V23_2026-12-26.md`. No training, downloads,
  or weight changes have occurred.
