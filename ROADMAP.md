# ROADMAP.md

The active masterplan is [V25](AGENT_PLAN_V25.md) (ACTIVE by explicit user
directive of TimFromHCS 2026-12-30; HCS Orchestration Standard:
Tree-of-Waves, 16 agents + orchestrator, Branches A–E). [V24](AGENT_PLAN_V24.md)
was active the same day and is superseded by V25. [V23](AGENT_PLAN_V23.md) was
**adopted 2026-12-27 via
[AGENT_PLAN_V23_ADDENDUM_2026-12-27.md](AGENT_PLAN_V23_ADDENDUM_2026-12-27.md)**
and its execution was superseded by V24. [V22](AGENT_PLAN_V22.md)
is a historical proposed draft and was never active. [V21](AGENT_PLAN_V21.md)
(Gates `G1–G48`) and [V20](AGENT_PLAN_V20.md) (Gates `G1–G46`) are prior
active masterplans, now historical. Operating mode: orchestrator +
forschen/fixen/coden subagents; 2-minute ping = reminder-only backup,
never a wait. Local `VERSION` is `3.18.1`; declaration, test, and tool
counts are generated from `self_audit` rather than maintained as drifting prose.
The `v6.0.0` release line remains blocked on `Q-V17-50/53/55/57/8/9` (see
[V6_0_0_READINESS_2026-12-25.md](research/V6_0_0_READINESS_2026-12-25.md)).
Clean-room SOTA & prize-problem scan:
[SOTA_PRIZE_AND_REFERENCE_SCAN_2026-12-25.md](research/SOTA_PRIZE_AND_REFERENCE_SCAN_2026-12-25.md).
The historical waves below retain their original status at the time of writing.

Waves are sequential gates, not dates. A wave is done only when its
exit criteria are evidenced (build/test/kernel output, sourced data),
not when its files exist. Status vocabulary per [AGENTS.md](AGENTS.md).

| Wave | Scope | Exit criteria | Status |
|---|---|---|---|
| 1 | Discovery: inventory existing repos (CQ-HECS, HCSUDA, prior HCSMath), open problems, prize tracker, literature baseline | Sourced, dated data under `research/`; no repo damaged | Data present; integration pending |
| 2 | Lean foundation (pinned toolchain + Mathlib), root docs, CI, publication scaffolding | Core theorems kernel-checked locally; CI workflows written; docs complete | Done locally 2026-12-15; CI run pending push approval |
| 5a | Endless Wave 5: Lean corpus +20, Sum translator, literature, experiments, artifact 0002 | Kernel exit 0, 57 tests, manifest | Done 2026-12-15 |
| 3 | Core engine hardening: Python pipeline (statement → formalization → check → artifact), DB, audit trail | Unit tests green in CI; end-to-end dry run on a known theorem | Not started |
| 4 | Formalization pipeline: statement fidelity checks, Mathlib search, tactic automation, axiom audit automation | Mathlib build green in CI; audit output recorded automatically | Not started |
| 5 | Literature & novelty checking: per-target prior-art search, citation verification | Every target has a dated novelty report before proof attempts | Not started |
| 6 | Counterexample & computation search: bounded search, SAT/SMT-style experiments, reproducible scripts | Search results reproducible from committed scripts + seeds | Not started |
| 7 | Multi-agent orchestration: role separation (author ≠ auditor), task queue, checkpoint reports | One full loop run with independent audit | Not started |
| 8 | Publication & timestamping: artifact template, SHA256 manifests, external timestamping decision | First real artifact published with human approval | Scaffolding only (Wave 2) |
| 9 | Prize tracker monitoring: scheduled re-checks of prize/open-problem status from primary sources | Dated re-check log; stale entries flagged | Data only (Wave 1) |
| 10 | Self-healing loop hardening: CI failure triage, pin updates, stale-status detection, regression corpus | Loop runs unattended within approved boundaries; failures become blockers, never fake green | Not started |
| 11 | Public release: license finalized, repo public, release notes, contribution intake | Human approval; tagged release; CI green on the tag | Done v0.1.0 2026-12-15, auto-release active |

## Non-goals

- Claiming solutions to prize problems without kernel-checked proof,
  peer-review path, and sponsor process (see [PRIZE_TRACKER.md](PRIZE_TRACKER.md)).
- Novelty claims without a recorded literature search.
- Paid infrastructure or credential use without explicit approval.
