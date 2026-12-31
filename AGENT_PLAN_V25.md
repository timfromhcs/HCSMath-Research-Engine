# AGENT_PLAN_V25 — HCS Orchestration Standard: Tree-of-Waves, 30-min Release Cycle, Backup Ping (2026-12-30)

- **Date:** 2026-12-30 (UTC).
- **Status:** **ACTIVE** by explicit user directive of 2026-12-30 (TimFromHCS).
  This plan is the standard operating flow and supersedes AGENT_PLAN_V24.md
  upon this directive (the V23/V24 anti-churn rules are overridden exactly
  for this plan by the user).
- **Hard boundary:** `AGENTS.md` hard rules override this plan. Kernel-checked
  exact propositions only; no `sorry`/`admit` in verified files; no invented
  proofs, citations, novelty, or prize terms. All Blood outputs are
  computational-only.
- **Design goals:** better and longer than V24 — full roster, release gates,
  RSI adoption rules, quota/failure handling, and verification duties are
  specified normatively here.

## 0. Executive summary — the standard flow

1. **Orchestrator (main agent)** brokers all waves; subagents have no direct
   agent-to-agent channel, so cross-communication runs through orchestrator
   relay plus the `bridge` digest (`CROSS_COMMS.md`).
2. **Five branches** of agents work in drip waves: Workbench (research /
   repo health / Blood spikes), Blood Clone (specs / implementation /
   corpus), Branch C (scout / bridge / verifier), Branch D (theorem solver /
   web searcher / coder / releaser), and Branch E (README / MCP / SKILL
   best-practices research and implementation helper).
3. **Releaser** runs a 30-minute release cycle with hard gates (green CI,
   actual changes, no existing VERSION tag, no release spam). The orchestrator
   is backup and reports status in the 2-minute ping.
4. **RSI skill reaction** is normative: proposals only, adoption only after
   verification (strict-outscore vs incumbent), versioned with rollback.

## 1. Agent roster (16 agents + orchestrator)

| Branch | Agent | Role | Boundaries |
|---|---|---|---|
| A Workbench | `forschen` | Research, target inventory, rule-8 records | read-only, dated reports |
| A Workbench | `fixen` | Repo health, documentation debt | concrete fixes only, no commits |
| A Workbench | `coden` | Blood spikes (11 targets completed) | spike dir only, `blood test` green |
| B Clone | `klonspec` | Specs and status docs | docs dir only, verified numbers |
| B Clone | `kloncode` | Clone implementation (lexer→ownership) | src/tests only, no commits |
| B Clone | `klontest` | Corpus and reference validation | corpus only, reference-verified cases |
| B Clone | `clonefix2` | Bounded interpreter-fix replacement after coder MemoryError | src/tests only, no commits |
| C Scout | `scout` | Web research (primary sources) | no file writes, sourced reports |
| C Bridge | `bridge` | Cross-comms digest + RSI proposals | proposals only, no skill edits |
| C Verifier | `verifier` | Independent verification/audit | no modifications, honest discrepancies |
| D Solver | `theoremsolver` | Lean theorem proving attempts | kernel-checked only, no sorry |
| D Search | `websearcher` | Web info: Blood ideas, SOTA refs | dated notes with sources |
| D Coder | `coder` | Program development from others' info | src/tests only, green tests |
| D Release | `releaser` | 30-min release cycle (gated) | release gates in §3, no spam |
| E Docs | `readmeresearch` | README/MCP/SKILL best-practices web research | one sourced report file only; no commits |
| E Helper | `readmehelper` | README/MCP/SKILL implementation helper | approved low-risk docs edits only; no commits/pushes |

## 2. Wave mechanics (drip waves / tree of work thought)

- **Broker relay:** all cross-agent information flows orchestrator ↔ bridge ↔
  agents. Digests carry source, command, and UTC date per number (P1 anchor
  rule).
- **Ping cadence:** 120 s watcher status waves; the orchestrator relays
  status/ping information through the orchestrator and `bridge` to every
  branch. Subagents have no direct agent-to-agent channel; do not claim
  otherwise. The ping is reminder-only: never a wait, gate, push, tag, or
  release trigger.
- **Drip:** slices drip branch-by-branch by priority (P0 → P2); not all at
  once. Each slice names its branch, owner, and done-criteria.
- **DRAC hardening (2612.43804):** watermarked digests with re-read before
  dependent action; close-gate covering all prior posts; claim protocol or
  addressed delivery for exclusive assignments; no mid-turn delivery
  assumptions; broker-side digest integrity filtering; harness hardening over
  model upgrades.
- **Handoff hygiene (2612.44870):** no credentials in digests; read-only
  agents get no write capabilities; provenance on every handoff.

## 3. Release cycle (30 minutes, gated)

The `releaser` agent runs a 30-minute cycle:

1. Inspect local/origin state for committed unreleased changes.
2. Require **green CI on origin/main** (`gh run list`).
3. Require **VERSION has no existing tag** (repo rule: no release spam per
   commit). If changes exist but no version bump is warranted, log and skip.
4. On release: bump `VERSION` + `pyproject.toml` patch, add CHANGELOG entry,
   run `scripts/self_audit.py`, commit (Mistral Vibe format), push `main`.
5. The **Auto Release workflow** (`workflow_run` on CI completed, or
   `workflow_dispatch`) creates the GitHub release when VERSION is new and CI
   is green. Verify with `gh release view` and `scripts/verify_release.py`.
6. Log every cycle (release or skip with reason) to
   `research/RELEASER_LOG.md`.

**Non-negotiable gates:** no release without green CI; no release without
changes; no version bump without changes; PyPI upload remains human-gated
Trusted Publishing; no force-push, no tag deletion.

## 4. RSI skill reaction (normative)

- Proposals only from `bridge` (`SKILL_REACTION_PROPOSALS.md`); orchestrator
  decides adoption.
- **Adoption gate (Cadence 2612.46053):** predicate-based local admission +
  strict-outscore promotion against an unchanged incumbent on the same
  promotion world; ties/errors/no-run keep the incumbent. Exam/seeds outside
  the coach's edit scope. Two tempos never authorize each other.
- **Adopted so far:** P1–P4 (hcs-orchestration), P5–P7 (blood, P5 verified
  empirically: `ensures_violation` traps), P8–P9 + DRAC rules
  (hcs-orchestration).
- **Capability erosion:** bridge watchlist E1–E10; regressions are blockers,
  never fake greens.

## 5. Cross-communication and verification

- `bridge` maintains `CROSS_COMMS.md` (roster, watchlist E1–E10, intake log,
  RSI assessment) and relays branch digests.
- `verifier` independently re-runs claims (unit tests, corpus runner,
  reference validation) and reports discrepancies honestly.
- Reference corpus validation is the oracle pattern: every new case verified
  against `blood.exe` in an isolated scratch project before adoption.
- Branch E flow: `readmeresearch` produces a dated, sourced report;
  orchestrator relays it to `readmehelper`; helper implements only approved
  low-risk documentation changes and returns exact verification evidence.
  `bridge` records the handoff and RSI proposals; no skill adoption without
  verification.

## 6. Quotas and failure handling

- Known incidents 2026-12-30: `klontest`, `klonspec`, and `verifier` weekly
  included Vibe usage quota (reset 2027-01-06 15:36 UTC or pay-as-you-go);
  `kloncode` and `coden` organization API plan limit; `coder` MemoryError.
- Policy: failed agents are retried once after a reset; repeated identical
  failures are a **blocker for the user** (billing/quota), not retried
  endlessly. Work is reassigned to healthy agents or implemented and verified
  by the orchestrator directly. The active loop uses `readmehelper`,
  `releaser`, `clonefix2`, and local orchestrator checks while `verifier` is
  quota-blocked.

## 7. Rule-8 and evidence

- Every mathematical/prize statement used by agents carries verbatim text +
  primary URL + ISO date + claim-taxonomy label. Target gaps are closed
  (A231201, #137, #153, #373, #406, #1004); register-level hygiene items
  remain orchestrator-side.
- All Blood measurements are computational-only; Lean remains the
  kernel-checked verification path.

## 8. Open items for owner/auditor sign-off

- IMO 2010 P4 statement-fidelity audit; solved-count 7 vs 6 registry rows;
  v6.0.0 contract re-base at release prep; scheduled live primary-source
  re-checks (Clay/AMS/erdosproblems/OEIS/Compfiles).
- Clone current anchor: the stable R13 report
  `tests/_validate/clone_114_r13_report.json` (blood-clone directory, not a
  git repo; persisted 2026-12-30, SHA256
  `7c9695d3f00f8e03d52a273a654f8beaeb9ab901dd91077fbd120d4c3d9f35b1`;
  SHA256 re-hash and JSON re-parse verified 2026-12-30) verifies
  692 unit tests OK and 114/114 corpus passes with 0 failures,
  0 skipped/error; preserved reference validation remains 114/114 (all 114
  cases carry an expected_outcome reference; no fresh post-N30 full reference
  run is claimed). Per-case comparison vs the preserved R12 report (112/2):
  zero regressions, 2 fixed (`ownership/006-view-to-owned`,
  `ownership/007-linear-consume`). N6/N7 fixed ownership-checker gaps; N8–N26
  added and integrated the Phase 6 effects checker and reference-aligned
  diagnostics; N27 added reference-aligned arm-scope linear consumption and
  RETURNED/yield tracking; N28 added reference-aligned If-then move-form
  scope consumption and corrected `move` parsing precedence; N29 added
  reference-aligned while-is back-edge `use_after_move` handling and
  borrow-form `READ_BORROWED`/`view_escapes` tracking; N30 added fresh-temporary
  if-is/while-is payload binding with reference-aligned consumption rules.
  Unit-test evidence is `tests/_validate/clone_n30_unit_tests.txt` (692 OK),
  and both independently reproduced N30 corpus reports are byte-identical to
  R13 (`C:/Users/hcsme/AppData/Local/Temp/clone_n30_verify_default.json` and
  `clone_n30_verify_effects.json`, SHA256
  `7c9695d3f00f8e03d52a273a654f8beaeb9ab901dd91077fbd120d4c3d9f35b1`).
  N30 reference evidence is
  `C:/Users/hcsme/AppData/Local/Temp/blood_n30/EVIDENCE.md`: fresh-temporary
  if-is yields count, while-is body values are discarded so yield does not
  count, and guard-scope linear bindings remain a documented limitation.
  Next bounded slice: reference audit of guard-form linear scope and remaining
  match/let-else forms.
  Supersedes the R12 anchor (R12 `clone_114_r12_report.json`, SHA256
  `3063953a36382d8a8940b5d47d4aeac10b8be7a7535eed18675c3814bded26f7`,
  112/2; R11 `clone_114_r11_report.json`, SHA256
  `4d03044b66155631dbf23216a06d9f41c286394f07adbab1dcdd6dbcbb4b03d4`,
  109/5; R10 `clone_114_r10_report.json`, SHA256
  `b5f208c34ab62857bb51e5b76d5583089500101d421bab053345ca7ecb62320b`,
  106/8; R9 `clone_114_r9_report.json`, SHA256
  `234dbdb8e19b9c4e4b43525379a29a5767572d955933472eba645c700407b6a9`,
  104/10; R8 `clone_114_r8_report.json`, SHA256
  `b816d13b9e8ae13c94ae37b8c3a1b71778b091e30c7ee2604e6f9f01fb7e6217`,
  103/11; R7 `clone_114_r7_report.json`, SHA256
  `dd4f4413b5e3d63d91c0729021032707a77e48ba563781e40f68fec16d9b6a6e`,
  93/21); do not overwrite the old baseline reports.

## 9. Exit criteria for V25

- All 16 agents rostered with working slices or documented stand-by.
- Releaser completed at least one gated cycle (release or logged skip).
- Backup 2-minute ping reports status without gating any release.
- No regression in HCSMath CI/audit counts; clone corpus reference matches
  stay at 100%.
