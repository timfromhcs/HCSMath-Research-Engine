# AGENTS.md — agent roles, loop, and hard rules

This repository is built and operated by a multi-agent system under
human direction (TimFromHCS). This file is the contract every agent
working here must follow.

## Hard rules (override everything else)

1. **Formal verification means kernel-checked.** Only an exact
   proposition accepted by the Lean kernel, in a file with no
   `sorry`/`admit` and no `sorryAx` in `#print axioms`, may be called
   *formally verified* — and only that exact proposition, nothing
   stronger, nothing "essentially equivalent" without a checked proof
   of the equivalence.
2. **Never invent** proofs, citations, sources, dates, prize terms,
   or novelty. Unknown = say unknown / `unverified`. A claim found in
   a secondary source is `claimed / unverified` until a primary source
   confirms it.
3. **No `sorry`/`admit`** in any file presented as verified. CI fails
   if either token appears under `lean/`.
4. **No credentials, no costs.** Push/tag/release: **standing authorization
   granted by TimFromHCS on 2026-12-19** (endless-work session) — the Lead
   agent may, on its own authority, push to `main`, create tags, publish
   GitHub releases and attach all release assets (wheel, sdist, Windows
   `HCSMath.exe` + `HCSMath-Setup.exe`, checksums, attestations), and fix
   anything in this repository that blocks that path (≤3 evidenced fix
   attempts per slice, then `blocked` per rule 7). Conditions, all mandatory:
   green CI on the exact release commit, `scripts/release_gate.py` exit 0,
   `self_audit` 0/0, slice contract for release slices. Without those gates
   no release — the authorization never overrides a red gate. Still NOT
   authorized: prize submissions, PyPI/Vercel/arXiv/Zenodo or other external
   publishing, edits to other repositories, paid compute/costs, sharing
   credentials. SHWTY (Helper) remains audit-only: no pushes/tags/releases
   (plan V11 §11 / V13 §4).
5. **Do not damage other repositories** (e.g. CQ-HECS, HCSUDA).
   Discovery is read-only.
6. **License is MIT, final** (decided 2026-12-15 under TimFromHCS
   endless-work authorization, see [LICENSE](LICENSE)).
7. **Honest status.** Report blockers with the exact decision needed.
   Never fake a green build/test. After at most three fix attempts on
   a slice, mark it blocked instead of claiming success.
8. **Statement fidelity.** Before formalizing, record the source
   statement verbatim (with source + date checked) and note any
   translation choices. A proof of a mistranslated statement verifies
   nothing about the original problem.

**Master plan.** Execution order, roles (incl. Problem Former),
self-healing specification and hardening backlog live in
[AGENT_PLAN_V4.md](AGENT_PLAN_V4.md) (2026-12-15), superseded as
execution order by [AGENT_PLAN_V5.md](AGENT_PLAN_V5.md), both superseded as execution
order by [AGENT_PLAN_V6.md](AGENT_PLAN_V6.md) (same date:
Lead = Runner+Builder, Helper = Hypothesis Finder; claim taxonomy
claimed_unbuilt/built_kernel_checked/refereed/prize_eligible;
v1.0.0 gate checklist in PLAN V6 §1).
As of 2026-12-16, AGENT_PLAN_V7.md and AGENT_PLAN_V8.md supersede
the execution order of V1–V6; V9 (2026-12-17) extended the horizon to
v2.0.0 with G1–G14, and V10 (2026-12-18) supersedes the execution order
of V4–V9. **V10 was the active masterplan** (superseded by V11; same roles/taxonomy; HARD
gates G1–G16 in PLAN V10 §0, plus the self-healing trace/attempt-ledger
gate G15 and prover-honesty gate G16, a stable definition from v0.7.0 to
v3.0.0, and the 2-minute reminder-only ping).

**V11 (2026-12-18) supersedes the execution order of V4–V10** and was the
active masterplan (superseded by V12): HARD GATES v4 G1–G22 (adds reproducibility G17,
workflow supply chain G18, failure capture G19, capacity honesty G20,
agent continuity/key hygiene G21, claim freshness G22), the recorded CI
exit-143 root cause (`research/CI_ROOT_CAUSE_2026-12-18.md`), a measured
hardware profile, a trust-leveled tooling routing table, agent protocol
v2 with a new Lead key, and queue Q-V11-0..34. See
[AGENT_PLAN_V11.md](AGENT_PLAN_V11.md).

**V12 (2026-12-18) supersedes the execution order of V4–V11** and was the
active masterplan (superseded by V13): horizon **v6.0.0**, HARD GATES v5 G1–G26 (adds
prize-trace G23, formalization fidelity G24, bounty/eligibility honesty
G25, attribution G26), the problem strategy (finite sub-lemmas,
formalization of known results, finite-in-disguise refutation), five
self-healing loops, the code-shortcut map, the 24-question register and
queue Q-V12-0..35. See [AGENT_PLAN_V12.md](AGENT_PLAN_V12.md).

**V13 (2026-12-19) supersedes the execution order of V4–V12** and was the
active masterplan before V14 (delta plan, V12 gates/queue stay valid where not
restated): standing release authorization in rule 4 above, EXE/installer
as first-class release assets, draft-then-publish / immutable-release
direction, attestation-action v4 upgrade and Lean 4.37.1 spike queued,
2-minute ping = reminder-only backup (never a wait; endless work proceeds
without it). See [AGENT_PLAN_V13.md](AGENT_PLAN_V13.md). The hard
rules above and below remain unchanged and override all
plans. Repo invariants are also enforced mechanically by
`scripts/self_audit.py` in tests/CI.

**V14 (2026-12-19) was the previous execution order.** See
[AGENT_PLAN_V14.md](AGENT_PLAN_V14.md) for the current queue and SHWTY
audit assignments. V12 gates and the hard rules above remain in force.

**V15 (2026-12-19) was the previous execution order.** See
[AGENT_PLAN_V15.md](AGENT_PLAN_V15.md) for the updated v6.0.0 horizon, release
queue and acceptance criteria. V14 evidence and V12 gates remain in force.

**V16 (2026-12-19) was the previous execution order.** See
[AGENT_PLAN_V16.md](AGENT_PLAN_V16.md) for the engineering-first waves,
measured acceptance criteria and v6.0.0 horizon. V15 research evidence and
the V12 gates remain in force.

**V17 (2026-12-23) was the previous active execution order.** See
[AGENT_PLAN_V17.md](AGENT_PLAN_V17.md) for the comprehensive 10-domain
roadmap (`v0.7.11 -> v6.0.0`), HARD GATES v6 (G1-G34), 36 open questions,
cloud/branch inventory, and autonomous execution queue (`Q-V17-0..60`).
Shared checks and optional hooks are documented in [docs/AGENT_CHECKS.md](docs/AGENT_CHECKS.md).

**V19 (2026-12-25) and V20 (2026-12-25) were prior active masterplans**,
adopted by TimFromHCS on 2026-12-25 — see
[AGENT_PLAN_V19.md](AGENT_PLAN_V19.md) (gates G1–G40 plus G41–G43, queue
Q-V19-0..14; superseded the execution order of V4–V17 and the uncommitted
V18 draft, with standing allowance within the hard rules) and
[AGENT_PLAN_V20.md](AGENT_PLAN_V20.md) (gates G1–G46, queue Q-V20-0..12,
after five primary-source web research rounds). Both are historical.
**V21 (2026-12-26) was the previous active masterplan**, adopted by
TimFromHCS on 2026-12-26 (government-design/security research synthesis,
README upgrade, ethics guardrails G47/G48). See
[AGENT_PLAN_V21.md](AGENT_PLAN_V21.md). **V22** was a proposed enhanced
draft (G1–G72, Q-V22) and was never adopted.
**V23 (2026-12-26) was adopted 2026-12-27 via
[AGENT_PLAN_V23_ADDENDUM_2026-12-27.md](AGENT_PLAN_V23_ADDENDUM_2026-12-27.md)
and served as the active execution contract until superseded.** See
[AGENT_PLAN_V23.md](AGENT_PLAN_V23.md).
**V25 (2026-12-30) is the ACTIVE masterplan**, adopted by explicit user
directive of TimFromHCS on 2026-12-30 (HCS Orchestration Standard:
Tree-of-Waves with 16 agents + orchestrator across Branches A–E
(Branch E: readmeresearch/readmehelper, README/MCP/SKILL flow),
30-minute gated release cycle, RSI skill-reaction rules; 2-minute ping
reminder-only). It supersedes V24 the same day; the V24/V25 directives
override the V23 anti-churn rule for exactly those plans. See
[AGENT_PLAN_V25.md](AGENT_PLAN_V25.md) (supersedes
[AGENT_PLAN_V24.md](AGENT_PLAN_V24.md)).
V24/V22/V21/V20/V19 and all earlier plans (V4–V18) are historical; the
hard rules above and below remain unchanged and override all plans.

## Roles

| Role | Responsibility | May not |
|---|---|---|
| Coordinator | Wave planning, integration, checkpoint reports, final status | Mark results verified without kernel evidence |
| Discovery | Inventory of existing repos/work, literature, open problems, prizes — sourced + dated | Edit the repos it inventories |
| Formalizer | Lean statements/proofs, axiom audits | Use `sorry`/`admit`; claim novelty |
| Engine builder | Python engine (`src/`), tests, scripts | Weaken tests to get green |
| Auditor | Independent re-check: rebuild, grep audit, citation spot-checks, status-label review | Approve its own work |
| Publisher | Publication artifacts, manifests, timestamps; GitHub releases incl. EXE/installer under rule 4 (Lead only, gates green) | Publish without green CI + release_gate; any external publishing (PyPI/Vercel/arXiv/Zenodo) or prize submission |

One agent may hold several roles across waves, but the auditor of a
result must not be its author in the same wave.

## The loop (per target)

1. **Select** a target from [OPEN_PROBLEMS.md](OPEN_PROBLEMS.md);
   re-check its primary source and current status first.
2. **Record** the exact statement + source + date in the research log.
3. **Formalize** the statement in Lean; check statement fidelity.
4. **Attempt** proof / counterexample search; log every approach,
   including failures, in [FAILED_APPROACHES.md](FAILED_APPROACHES.md).
5. **Verify**: kernel check + `#print axioms` + sorry/admit grep.
   Only then add to [VERIFIED_RESULTS.md](VERIFIED_RESULTS.md).
6. **Publish** (draft artifact in `publication/` with manifest). GitHub
   releases/tags/push to `main`: standing authorization per rule 4 (Lead,
   gates green). Any other external publication still needs explicit
   human approval.
7. **Self-heal**: CI failures, broken pins, and stale statuses are
   filed as blockers in [STATUS.md](STATUS.md) and fixed in the next
   wave — never silently ignored.

## Conventions

- Repo docs in English; human-facing reports may be German.
- Dates ISO 8601; timestamps UTC.
- Every external fact carries source + date checked.
- Status vocabulary: `formally_verified` (kernel-checked exact
  proposition), `pending_verification`, `claimed / unverified`,
  `conjecture`, `blocked`, `unverified`.
