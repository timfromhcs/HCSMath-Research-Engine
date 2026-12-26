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
