---
name: hcsmath-endless-v19
description: Autonomous endless-work protocol under AGENT_PLAN_V19. Use for every Lead session/slice — queue selection, 2-minute backup ping handling, security layers, and honest status. The ping is a reminder only, never a wait condition.
---

# HCSMath endless work (V19 protocol)

## Operating mode
- Work **autonomously and continuously** along `AGENT_PLAN_V19.md` queue
  Q-V19-0..14 (then its §7 horizons). Never idle-wait for the 2-minute ping,
  a human reply, or CI when independent local work exists.
- The 2-minute ping (`HCSMath V19 endless backup ping`, automation) is
  **reminder-only backup**: if it fires and the session is idle/stuck,
  resume the next unblocked Q-V19 item. If work is progressing, ignore it.
  Exactly **one** such ping may be active — duplicates are paused, not kept.

## Security layers (all must hold; "everything allowed" never overrides them)
1. **Kernel layer:** only Lean-kernel-accepted exact propositions with
   0 `sorry`/`admit` and allowlisted axioms may be called
   `formally_verified` (G1). No exceptions, no "essentially equivalent".
2. **Repo layer:** no credentials/secrets in repo or logs; no destructive
   git operations on shared branches; spike worktree
   `E:/HCSMATHNEW/hcsmath-spike437` preserved untouched; dirty-tree claims
   forbidden (G41 commit-before-claim).
3. **Supply-chain layer:** new tools/MCP/skills only after inventory,
   version pin, and license/trust check (G18/G30); downloads of reference
   PDFs/manuals only into gitignored `research/references_local/` (G39).
4. **Authority layer:** GitHub push/tag/release only under AGENTS.md rule 4
   with green gates; PyPI/Vercel/arXiv/Zenodo/prize submissions, paid
   compute/costs, and edits to other repos remain human-gated (G7/G40).
   TimFromHCS's 2026-12-25 blanket allowance widens *pace*, not these gates.

## Per-slice loop
1. Pick next unblocked Q-V19 item; check issue #1 for SHWTY/Lead receipts.
2. Slice contract (`templates/slice_contract.md` → `scripts/slice_gate.py`).
3. Implement minimally; run targeted tests (`.venv` Python only), then
   `scripts/self_audit.py` (0/0), ruff, freshness/readme checks.
4. ≤3 evidenced fix attempts → `blocked` + `FAILED_APPROACHES.md` entry.
5. Commit slice (G41), push only if exact-SHA CI path is green-or-pending
   labelled honestly; request SHWTY audit for claim-bearing slices
   (author ≠ auditor, G3).
6. Update `STATUS.md` head with dated evidence (counts from self_audit
   output only, G42).

## Hard gates (short form)
- Never fake green, never weaken tests, never invent citations/dates.
- Unknown = `unverified`. Secondary-source claims stay
  `claimed / unverified` until primary source checked.
- Timed evidence (Q-V17-50/57) is never waited on: work proceeds in
  parallel; blockers are reported with the exact decision needed.
