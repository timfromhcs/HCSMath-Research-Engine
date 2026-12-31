# AGENT_PLAN_V26 — HCS Orchestration Standard: Claim Policy, Continuous Research, Builder, README, Releaser, 2-min Coordinator

- **Date:** 2026-12-31 (UTC); active by user directive of 2026-12-31.
- **Status:** **ACTIVE** by explicit user directive of 2026-12-31 (TimFromHCS).
  This plan supersedes AGENT_PLAN_V25.md upon this directive.
- **Hard boundary:** `AGENTS.md` hard rules override this plan. Only exact
  Lean-kernel-checked propositions may be called formally verified. No
  `sorry`/`admit`/`sorryAx`, invented proofs, citations, novelty, prize terms,
  or benchmark-competitiveness claims. Blood outputs are computational-only.

## 1. Claim policy — no open-problem solution claims

The following rules are normative for every agent, digest, README, release,
and external statement:

1. **Collatz, Goldbach, twin primes, and all prize-tracked problems remain
   OPEN** unless a kernel-checked proof says otherwise. No agent may announce
   a solution, novelty, prize eligibility, or solved status without the exact
   kernel-checked theorem and a reproducible verification record.
2. **Erdős #153 is OPEN.** A 2026-05-16 proof was withdrawn; a 2026-12-20
   submission is **PARTIAL**, not a accepted proof. HCSMath contains finite
   zero-axiom lemmas for this area, **not** the limit theorem.
3. **Compfiles coverage must be re-read from the live dashboard before any
   external claim.** Live re-check 2026-12-31: the dashboard reports IMO
   **404 total / 404 formalized / 404 solved** and USAMO **306 total / 219
   formalized / 217 solved**. PR #234 remains `claimed / unverified` pending
   independent kernel and community verification. The earlier 177-solved
   figure is superseded; never quote `404+306` as solved.
4. Every mathematical or prize statement used by an agent carries verbatim
   text, primary URL, ISO date, and claim-taxonomy label:
   `verified-kernel` · `reference-claimed` · `partial` · `withdrawn` · `open` ·
   `inferred` · `proposal`.
5. If sources conflict, the live primary source and a fresh local verification
   win. Stale registry rows, chat summaries, and agent memories do not override
   them.

## 2. Value proposition — no benchmark-competitiveness claim

Frontier provers such as AlphaProof and Seed-Prover-class systems operate at
compute budgets and infrastructure this project does not have and does not
imitate. This project makes **no benchmark-competitiveness claim**.

The project's value is an **auditable, kernel-gated corpus at zero marginal
cost**: exact statements, reproducible Lean checks, honest open/partial labels,
and bounded computational experiments. SOTA research is used to find methods
and failure modes, not to imitate frontier compute or claim comparable results.

## 3. Agent roster and responsibilities

| Branch | Agent | V26 role | Boundaries |
|---|---|---|---|
| Orchestrator | main agent | 2-minute coordinator; integrates waves; relays through `bridge`; intervenes on failures | No direct subagent-to-subagent channel; ping is not a gate/push/release |
| A Workbench | `forschen` | Repository/target inventory and rule-8 records | Read-only, dated reports |
| A Workbench | `fixen` | Repo health and documentation debt | Concrete fixes only, no commits |
| A Workbench | `coden` | Blood spikes | Spike dir only; currently API-plan failure unless billing changes |
| B Clone | `klonspec` | Clone specs/status docs | Docs only; quota failure until retry is healthy |
| B Clone | `kloncode` | Clone implementation | src/tests only; currently API-plan failure |
| B Clone | `klontest` | Corpus/reference validation | Corpus only; quota failure until retry is healthy |
| B Clone | `clonefix2` | **Builder:** bounded implementation slices after research | src/tests only, no commits/pushes/releases |
| C Scout | `scout` | Secondary web research on MoE/agent methods | Read-only, primary sources |
| C Bridge | `bridge` | Cross-comms digest + RSI proposals | Proposals only, no skill edits |
| C Verifier | `verifier` | **Independent verification/audit** | No modifications; honest discrepancies; local orchestrator checks are not verifier-approved |
| D Solver | `theoremsolver` | Lean theorem proving attempts | Kernel-checked only, no sorry |
| D Search | `websearcher` | **Permanent research wave:** SOTA frontier, MoE, new ideas, primary sources | Dated notes with sources; no file writes unless explicitly assigned |
| D Coder | `coder` | Program development from others' info | src/tests only; MemoryError failure unless healthy |
| D Release | `releaser` | **Gated 30-minute release cycle** | Release gates in §7; no release spam |
| E Docs | `readmeresearch` | README/MCP/SKILL/release best-practices research | One sourced report file only; no commits |
| E Helper | `readmehelper` | **README agent:** keeps README/docs current, longer and clearer after builder changes | Approved low-risk docs edits only; no commits/pushes |

Failed agents are not retried endlessly. After a quota/billing reset, each
failed agent may be retried once; repeated identical failure is a user-blocker.

## 4. Continuous wave flow

```text
Research (websearcher + scout + readmeresearch)
    → Orchestrator digest + bridge watermark
    → Builder (clonefix2) bounded slice
    → Verifier independent checks
    → README (readmehelper) documentation sync
    → Releaser gated cycle (release or SKIP)
    → Orchestrator 2-minute status/intervention wave
```

- **Research is continuous while the session is live and idle.** `websearcher`
  and `scout` collect new SOTA/frontier/MoE/agent-method sources;
  `readmeresearch` collects README/release best practices. Results are dated,
  sourced, and separated into verified claims, inference, and proposals.
- **Builder slices are bounded.** `clonefix2` receives one slice with explicit
  scope, evidence requirements, and done-criteria. No unbounded autonomous
  coding.
- **Verifier is independent.** `verifier` re-runs claims and reports
  discrepancies. If quota/billing blocks `verifier`, the orchestrator performs
  local checks and labels them **not verifier-approved**.
- **README stays current.** After builder changes, `readmehelper` updates only
  approved documentation so README remains accurate, readable, and longer where
  useful. README edits do not trigger releases by themselves.
- **Releaser is gated.** A 30-minute timer is a cycle, not a forced release.
  Release only with actual changes, green CI on the exact commit, release
  gates, and a new `VERSION` tag; otherwise log `SKIP`.
- **Endless means live-session bounded.** Cron loops run only while this
  session is live and idle; missed runs are not caught up. There is no external
  daemon, no unattended push, and no unattended release.
- **Bounded router slice:** `scripts/wave_router.py` implements deterministic
  route-level keyword routing with `tests/test_wave_router.py`. Multiple
  keywords within one route still select that route; multiple distinct routes,
  unknown, empty, or ambiguous input fall back to `orchestrator`. The slice has
  14 passing tests, Ruff-clean files, and independent `verifier` approval.

## 5. Orchestrator — 2-minute coordinator

Every 120 seconds the orchestrator:

1. Reads `tools.agents.list` and identifies idle, healthy agents.
2. Integrates finished research/builder/verifier/README results.
3. Sends the next bounded slice in parallel to idle healthy agents through
   `tools.agents.send_message`; cross-agent communication always goes through
   the orchestrator and `bridge`.
4. Checks watermarks/close-gates before dependent actions; stale digests are
   re-read.
5. Intervenes on failures: stops duplicate watchers, prevents duplicate
   commits/releases, routes work to healthy agents, and reports blockers to the
   user.
6. Reports a short team status. The ping never waits, gates, pushes, tags, or
   releases.

## 6. SOTA, frontier, and MoE research adoption

Research inputs are collected continuously by `websearcher`, `scout`, and
`readmeresearch`. The 2026-12-31 consolidated report is
`research/SOTA_MOE_AGENT_METHODS_2026-12-31.md`; README/release guidance is in
`research/README_RELEASE_BEST_PRACTICES_2026-12-30.md`.

Source-backed findings (author claims are not independently reproduced):

- The canonical AlphaProof Nature DOI and GitHub repo returned 404 at access
  time; later AlphaProof-class references exist, but this is recorded as a
  source gap, not as a claim about the systems.
- Seed-Prover/Seed-Prover 1.5 report Lean-feedback RL and agentic test-time
  scaling; compute is not stated in the abstracts. NanoProof reports open
  weights/data/pipeline; h1 reports a simple agentic Lean loop; SCOPE reports a
  135M backbone; StepProver reports >20,000 CPU days. None is imitated here.
- Model-level MoE (Switch/GShard) is out of scope for this small local team.
  Bounded analogues are a two-layer Mixture-of-Agents cap (Scout/Research →
  Verifier/Implementer) and Tree-of-Thoughts caps B ≤ 3 branches, D ≤ 2 waves.
- DRAC hardening, Cadence strict-outscore RSI, CRITIC external verification,
  and Blood `pkg/verify` semantics are retained: only `Proved`/kernel-accepted
  results are proofs; `Sampled`/`Bounded` are evidence only.

Bounded HCS adoptions are **[INFERENCE]** until evaluated locally:

1. Kernel-as-oracle corpus loop plus axiom-level `sorryAx` audit.
2. Bounded compiler-guided repair with K candidates and ≤R repairs per step.
3. Budget-aware allocation across heterogeneous local solvers.
4. Two-layer MoA and ToT caps with verifier-only pruning.
5. Eval-driven with/without-skill comparisons; ties/errors/no-run keep incumbent.
6. README/release checklist using the readmeresearch report, including GitHub's
   500 KiB rendered-README truncation limit and long docs in `docs/`.

Adoption requires primary URL and ISO access date, claim taxonomy, honest
compute requirements, and a bounded local evaluation against the unchanged
incumbent. No benchmark-competitiveness claim or frontier-compute imitation is
allowed.

## 7. Release and checkpoint gates

- Documentation-only checkpoints: commit/push allowed after local audits and
  diff checks; **no VERSION bump, tag, or release**.
- Release slices require green CI on the exact release commit,
  `scripts/release_gate.py` exit 0, `self_audit` 0/0, and a slice contract.
- No release spam per commit; no version bump without changes; no force-push
  or tag deletion.
- PyPI, Vercel, arXiv, Zenodo, and prize submissions remain human-gated.
- Commit trailer must include:
  `Generated by Mistral Vibe.` and
  `Co-Authored-By: Mistral Vibe <vibe@mistral.ai>`.

## 8. RSI and cross-communication

- `bridge` maintains `CROSS_COMMS.md` and `SKILL_REACTION_PROPOSALS.md`.
- Skill adoption is proposal-only until verified; RSI promotion requires strict
  outscore against the unchanged incumbent on the same promotion world.
- Digests carry source, command, UTC date, and repo identity for every number.
- No credentials in digests; read-only agents receive no write capabilities.

## 9. Current technical anchor and next bounded slices

- Blood clone stable corpus anchor: R13
  `tests/_validate/clone_114_r13_report.json`, SHA256
  `7c9695d3f00f8e03d52a273a654f8beaeb9ab901dd91077fbd120d4c3d9f35b1`,
  **114/114/0/0** in default and `--effects` modes.
- Current clone unit tests: **749 OK (N38)**, verifier-approved bounded enum
  payload/field type checking (739 + exactly 10 regressions in
  `src/test_typechecker.py`); N38 added `_check_variant_payload` wired into
  all 4 construction paths (real pre-N38 backup
  `C:/Users/hcsme/AppData/Local/Temp/blood_n38_backup/`; N37 resolution, N35/N36
  pattern binding, and Some/Ok/Err behavior preserved). All 10 N38 reference
  artifacts consistent: p_nested_valid/p_annotated_valid accepted; payload
  type/arity mismatches rejected `type_mismatch`; p_field_missing rejected
  `missing_struct_field`; p_field_unknown rejected `unknown_field`. Clone now
  rejects invalid payload/field cases with reference-aligned diagnostic codes;
  all N37/N36 accepted probes and types/003 still pass; unknown variants remain
  conservative without `unknown_field` parity. N38 corpus reports are
  byte-identical to R13 with zero case diffs. N37 (739 OK), N36 (728 OK),
  N35 (721 OK), N33 (717 OK) and audit-only N34 are preserved as historical,
  along with N32 (715 OK), N31 (708 OK) and N30 (692 OK).
- N38 remaining limitations (verifier-confirmed): kind-mismatched unit
  variants with args rejected conservatively (exact reference diagnostic not
  probed); Some/Ok/Err builtin payload checking remains inference-only through
  general annotation compatibility; E41 namespace roots/ambiguity still
  false-accept; E35 loop-body false negatives remain; corpus runner pass path
  still skips the TypeChecker. Full reference equivalence is not claimed.
- Next clone slice: N39 namespace-root/ambiguity soundness (E41), then the E35
  loop-body dataflow work. Fresh post-N38 full reference-compiler runs are not
  claimed unless actually performed.
- HCSMath documentation checkpoints so far: `7ee84a4` (N28), `738e874` (N29),
  `3428585` (V26), `90b2cef` (releaser log), `21baae9` (live re-checks),
  `399a1b5` (E32), `cfa52e4` (N31 anchor sync), `5703bbb` (N32 anchor sync),
  `438e598` (N33 anchor sync), `811a12d` (N34 audit anchor sync),
  `698100d` (N35 anchor sync), `2a1893a` (N36 anchor sync), and
  `6b76265` (N37 anchor sync). N38 is integrated into this V26 checkpoint.

## 10. Open items for owner/auditor sign-off

- IMO 2010 P4 statement-fidelity audit; solved-count 7 vs 6 registry rows;
  v6.0.0 contract re-base at release prep.
- Live primary-source re-checks (Clay/AMS/erdosproblems/OEIS/Compfiles) were
  performed 2026-12-31; PR #234 remains `claimed / unverified`, and future
  external counts require another live dashboard read.
- Erdős #153 remains OPEN; withdrawn/partial submissions must not be reported
  as solutions.

## 11. Exit criteria for V26

- Claim policy in §1 is present in the active masterplan and skill routing.
- Research reports from `websearcher`, `scout`, and `readmeresearch` are
  integrated with sources and dates.
- Builder, verifier, README, releaser, and orchestrator roles are active or
  explicitly on standby with failure handling.
- README/documentation is synchronized after builder changes.
- No regression in HCSMath CI/audit counts; clone corpus remains R13-identical
  unless a new stable anchor is explicitly verified.
- No open-problem solution claim and no benchmark-competitiveness claim appears
  in the masterplan, README, or release notes.
