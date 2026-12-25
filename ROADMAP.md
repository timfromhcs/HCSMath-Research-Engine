# ROADMAP.md

The active masterplan is [V20](AGENT_PLAN_V20.md) (adopted by TimFromHCS
2026-12-25 after five primary-source research rounds; Gates `G1–G46`,
queue `Q-V20-0..12`). [V19](AGENT_PLAN_V19.md) is the previous execution
order (gates G1–G43 inherited unchanged).
Operating mode: autonomous endless work, 2-minute ping = reminder-only
backup, never a wait. Latest published GitHub release: **`v3.0.1`**
(`2026-12-25T13:19:42Z`). Current working tree adds unreleased clean-room
CAS / linear-algebra / number-theory workbench tools (23 local / 20
browser-safe read-only tools), `Wave17.lean` & `Wave18.lean` (535 Lean
declarations, freeze `v37`), and 831 tests. The `v6.0.0` release line remains
blocked on `Q-V17-50/53/55/57/8/9` (see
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
