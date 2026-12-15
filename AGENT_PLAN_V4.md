# AGENT_PLAN_V4 — Master plan: safer, self-healing, autonomous proof research

- Date: 2026-12-15. Supersedes the *execution order* of PLAN V1/V2/V3;
their completed work stands. Hard rules in `AGENTS.md` are unchanged
and override this plan wherever they conflict.
- Authors: Lead (Muse main session, direction) + Helper (shwty,
  auditor/builder) under TimFromHCS. Public summary: `README.md`.

## 0. Non-negotiables (carried over, restated once)

1. Only kernel-checked exact propositions are `formally_verified`.
2. Never invent proofs/citations/novelty; unknown = `unverified`.
3. No placeholder proofs anywhere under `lean/`; CI enforces it.
4. No credentials/costs/push-tag-release without explicit human
   approval (standing auto-release line: VERSION bump in a reviewed
   merge is the approval path used so far).
5. Other repositories are read-only discovery targets.
6. Blockers are reported with the exact decision needed; after at
   most 3 fix attempts a slice is marked blocked, never fake-green.

## 1. What the last research rounds established

### Repo rounds R1–R10 (Lead, 2026-12-15)
R1 Prize/open-problem registers are current and honest (2026 claims
   labelled claimed/unverified; no award). R2 Big-problem slice map
   exists per problem (fidelity entry points + risks). R3 Engine is
   complete proposer→gate pipeline (translator/fidelity/search/Z3/
   audit/DB/kernel/REPL/MCP/GUI). R4 No-oracle discipline is encoded
   in code (`adversarial.py` findings, `db.py` guard, `kernel.py`).
R5 Six role skills exist with hard gates. R6 Plans V1–V3 + ADR-001
   record decisions; Pantograph deferred (no v4.36.0 build).
R7 STATUS/VERIFIED were stale at Wave-15 level — fixed v0.3.0/v0.4.0
   checkpoints; self-audit now guards drift mechanically.
R8 Helper loop produces auditor-grade work (bypass finds, mutation
   gaps) but has no local Lean; CI is his kernel path too.
R9 Sibling HCSUDA (local, read-only): trainer-teacher skill, small
   Qwen base model directory, Inno installer tooling — patterns to
   mirror, never couple builds to.
R10 Sibling cloud repos (HCSInfer/HCScrypt/discovery-studio):
    embedded-UI + one-control-plane pattern, crate-per-layer,
    Playwright/a11y evidence discipline — already adopted selectively.

### Web rounds W1–W10 (Lead, 2026-12-15)
W1 P vs NP open (Clay). W2 Riemann: 2026 formal-proof release +
   amplification; Clay still lists unsolved — audit-don't-trust.
W3 Navier-Stokes: CMI 2026 announcement, claimed counterexample
   unrefereed. W4 AlphaProof: kernel-searched RL, IMO silver —
   train/search against the kernel. W5 DeepSeek-Prover-V2:
   subgoal-decomposition RL (88.9% miniF2F-test). W6 Goedel-Prover-V2:
   open 8B/32B, 88.1% pass@32 — local-size target exists.
W7 Formal Conjectures corpus (DeepMind): statements-only mining
   source (~1029 problems). W8 Real-world open-goal benchmarks
   (SorryDB) — track project goals, not just contests.
W9 Lean Kernel Arena + external checkers (nanoda/lean4lean/
   con-leche/con-ron; comparator gold standard): multi-kernel
   cross-checks are the next trust escalation beyond one kernel.
W10 Supply-chain + agent safety: pin Actions to full SHAs
    (GitHub secure-use reference), SLSA provenance for artifacts,
    MCP tool-poisoning/prompt-injection threat model (treat tool
    descriptions AND outputs as untrusted; human-in-loop for
    destructive actions), deterministic property tests
    (derandomize), CSP `wasm-unsafe-eval` scoping, bounded-retry
    circuit breakers with escalation (self-healing ≠ blind retry).

## 2. Target architecture (end state)

```
sources (papers/registers/repos)
   │ fidelity record (templates/statement_record.md)
   ▼
Problem Former ──▶ statement AST + proposition hash ──▶ TheoremDB
   │                        │
   ├─ tactic ladder (deterministic)      counter-prover (bounded/Z3/LLM-obj)
   ├─ REPL tactic search (budgeted)      re-evaluated independently
   ├─ local LLM proposer (loopback)      │
   └─ premise ranker (Phase E data)      │
   └──────────────┬──────────────────────┘
                  ▼
        kernel_check + axiom_audit (CI, pinned toolchain)
                  ▼
        hash guard ─▶ evidence objects ─▶ GUI/API/MCP/web views
```

Roles: **Teacher** (Lead: targets/gates/plans), **Watcher** (both
loops: CI/claims/literature drift), **Builder** (per-slice owner),
**Auditor** (the other agent, never the author), **Problem Former**
(mining + fidelity records), **Proposer/Counter-Prover** (software,
untrusted by construction).

## 3. Self-healing loop specification (binding)

1. **Detect:** CI, self-audit (`scripts/self_audit.py`), stale-status
   recounts, dead-citation checks, pin drift.
2. **Classify:** build | test | kernel | pin | stale-docs | citation |
   tool-bug. Each class has a named owner role.
3. **Bounded repair:** ≤3 attempts per slice, each attempt a separate
   evidenced step; identical retry without new information is banned.
4. **Circuit break:** after 3 failed attempts → slice `blocked`,
   STATUS/issue entry with exact decision needed; loop moves on to
   the next unblocked slice instead of spinning.
5. **Quarantine:** red main is never papered over — the last green
   checkpoint stays the release base; fixes land on branches.
6. **Record:** every heal attempt (including failures) lands in
   AGENT_COMMS log / FAILED_APPROACHES.md with CI run ids.
7. **Escalate:** anything touching credentials, money, releases,
   or other repos stops at the human gate (TimFromHCS decision).

## 4. Safety hardening backlog (ordered, executable)

S1. **Self-audit in CI** (done this slice): invariants as code,
    warnings for unpinned actions.
S2. **Pin Actions to full SHAs** with a tested update cadence
    (dependabot config for github-actions), one workflow at a time,
    CI-verified per change. Exit: zero unpinned warnings.
S3. **Artifact provenance:** attach SHA-256 manifests to packaging
    artifacts (already the publication pattern); evaluate SLSA
    provenance generator for the wheel job before any PyPI step.
S4. **MCP hardening:** tool descriptions/outputs treated as
    untrusted (they are ours, but the discipline generalizes);
    keep loopback-only HTTP, stdio default, destructive tools
    annotated honestly (`readOnlyHint: false` only where true).
S5. **Kernel cross-check (future):** evaluate comparator/KernelArena
    checkers for milestone releases (export → independent kernel
    re-check in CI) once a v4.36.0-compatible checker pin exists;
    until then single-kernel + axiom audit stands, labelled as such.
S6. **Web CSP** already scoped to jsDelivr + wasm-unsafe-eval;
    re-audit at deploy time. No inline secrets, ever (self-audit S1).

## 5. Execution phases (autonomous, in order)

**P0 Foundation (done):** kernel/fidelity/search/kernel-evidence/
REPL/MCP/GUI/packaging/web-demo/proposer/attempt-log/self-audit.
Exit evidence: CI green on main, v0.4.0 released.

**P1 Hardening:** S2 SHA pinning workflow-by-workflow; self-audit
as a CI job; stale-docs sweep automated into STATUS checks.
Exit: audit warnings trend to zero; no new hard failures.

**P2 Search depth:** REPL tactic search with proposer-ranked
tactics (attempt log feeds ranking); premise dataset export.
Exit: a corpus theorem re-proved end-to-end via guided search in CI
with the attempt log published as evidence.

**P3 Problem mining:** 3-5 Formal-Conjectures/Erdős targets
fidelity-recorded and triaged (Phase C of PLAN V3); at least one
new statement formalized statement-only. Exit: research/FORMAL_TARGETS.md.

**P4 Imo2010P4 completion path:** C=0 derivation (Helper, in
flight) → full complex identity → bridge lemma statement → bridge
proof decision. Exit criteria per lemma as before; the IMO problem
itself is claimed only when Imo2010P4Statement is proved via the
bridge — not before.

**P5 Local model evaluation:** measure proposer acceptance with a
small local GGUF (instruct or prover-tuned 8B-class if available);
publish numbers either way. Exit: dated eval note; adopt only on
measured acceptance > 0 over corpus slices.

**P6 Release cadence:** minor release per completed phase via the
standing auto-release line (VERSION bump in reviewed merge);
patch releases for fixes. No release spam from the loops.

## 6. What "done" means for this plan

- Self-audit green in CI with zero unpinned-action warnings (S2).
- One guided-search proof through the full pipeline (P2).
- Problem-former targets recorded and triaged (P3).
- Imo2010P4 at least at full complex identity (P4), bridge decided.
- Local-model eval published with numbers (P5), adopt-or-reject
  decided on evidence.
Until then the plan stays open as the single execution backlog;
older plans remain as history, not parallel backlogs.
