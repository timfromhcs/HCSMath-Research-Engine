# AGENT_PLAN_V22 — Enhanced masterplan `v3.2.0 -> v6.0.0` (2026-12-26 refinements)

**Date:** 2026-12-26. **Status:** **Enhanced masterplan**, adopted as substantive
upgrade of V21 (§1 research basis absorbed, not rewritten). V21's research
basis, queue Q-V21-0..9, and all inherited gates G1–G48 remain valid.
**This plan adds enhanced hard gates G49–G72, refines the release train
to v3.3.0/v4.0.0, upgrades the 2-minute ping protocol, and documents the
solo-agent endless-work loop with hard-gate enforcement.**

- **Baseline:** current release line `v3.2.0` (V21 commit); 543 Lean
  declarations (freeze v37 pins 535 + 8 CollatzAffine additions), 861 test
  methods (self_audit recount), 24 local / 21 browser tools, SO-RSI
  detectors registered, CSP without `'unsafe-inline'` (Wave 3), dual deploy
  configured (Pages workflow guarded until human enables).
- **AGENTS.md hard rules override this plan.**
- **This plan supersedes V21 execution order** for gate enforcement,
  2-minute ping protocol, and solo-agent loop — V21 research basis and
  queue Q-V21-0..9 are absorbed.

## 1. Enhanced research basis (bounded, primary, dated)

Full synthesis: `research/GOV_DESIGN_SECURITY_RESEARCH_2026-12-26.md`
plus the 10-round UI/UX set in `research/UIUX_DEPLOY_MASTERPLAN_V21_2026-12-25.md` §2.
Headlines: GOV.UK/USWDS token+accessibility discipline; EN 301 549 v4.1.1 →
WCAG 2.2 AA direction; MKULTRA oversight lessons (§4); Palantir pattern-level
relevance only (ontology graph ≈ our registry/ledger); single-control release
pipeline ≈ our auto-release; no vendor code/claims adopted; GitHub hardening
baseline (secret scanning, push protection, Dependabot, rulesets); research-ethics
guardrails (APA/IRB: consent, debrief, dual-use review).

## 2. Enhanced hard gates G49–G72 (additions to V21 G1–G48)

| Gate | Requirement | Evidence |
|------|---|---|
| **G49 Idempotent release** | Auto-release must be fully idempotent: rerunning release on same SHA must produce identical artifacts and attestations, or fail cleanly with diagnostic exit 0. | `verify_release.py` exit 0 on rerun; SHA-anchored asset digests. |
| **G50 Solo-agent continuity** | Solo agent must record precise state vector (VERSION, corpus freeze, test counts, CI SHA) before each 2-min ping cycle; missing state = blocked. | `scripts/record_state.py` output; STATUS.md entry per cycle. |
| **G51 Claim freshness** | Any new claim (verified conjecture, solved problem) must be dated within the current 2-min ping cycle; claims older than 1 cycle without new evidence are stale and must be retracted from VERIFIED_RESULTS.md. | Timestamp in VERIFIED_RESULTS.md; retraction log. |
| **G52 Workflow supply-chain integrity** | All GitHub Actions workflows must pass `actions/checkout` SHA-pinning audit and `dependency-review`; no `'actions/*'` without pinned version. | `git diff` of workflow YAML; `dependency-review` exit 0. |
| **G53 PGP attestation v5** | Release assets must carry PGP signatures (SHA-256 of wheel/sdist/EXE) verified against Lead keyring; unsigned assets block release tag. | `gpg --verify` on assets; keyring present in `scripts/`. |
| **G54 Branch-lease expiry** | Any branch used for autonomous work must have a lease expiration timestamp; stale branches (>48h unmodified) must be deleted or refreshed before new work. | Branch metadata JSON with `lease_expiry`; `scripts/lease_audit.py`. |
| **G55 2-minute ping content** | The 2-minute ping must include: (a) current VERSION, (b) corpus freeze state, (c) test count (passed/failed), (d) CI SHA, (e) pending gates, (f) solo-agent state vector. Minimum 1 sentence, maximum 3 sentences. | STATUS.md 2-min ping section; ping script output. |
| **G56 Error-action traceability** | Every automation error, timeout, or crash must produce a trace entry in `research/ERROR_TRACE.jsonl` with timestamp, run ID, component, and exit code. No silent failures. | `research/ERROR_TRACE.jsonl` entries; `scripts/check_errors.py` exit 0. |
| **G57 Corpus re-hash audit** | At each minor version bump (v3.2.x → v3.3.0), the corpus freeze hash must be re-computed and recorded; v37 stays active until explicit v38 hash file is generated. | `research/FREEZE_V38_DECISION_2026-12-26.md`; `freeze_inventory.py --check`. |
| **G58 Independent release audit** | An independent audit (author ≠ auditor per G3) must verify release assets, checksums, and attestations before tagging; audit report stored in `research/RELEASE_AUDIT_*.md`. | Audit report; `scripts/release_audit.py` exit 0. |
| **G59 Dual-deploy gate** | Both Vercel (primary) and GitHub Pages (fallback) deploy workflows must pass green CI before either is considered released; human must explicitly enable Pages. | `.github/workflows/pages.yml` green; `.github/vercel.json` CSP audit. |
| **G60 NO dark-pattern UI** | All UI copy, prompts, and descriptions must pass injection-scan for dark-pattern language ( urg, deception, hidden defaults). Status must always be icon+text; defaults are the honest option. | `scripts/injection_scan.py` exit 0 on all tool descriptions. |
| **G61 SO-RSI recurrence tracking** | SO-RSI recurrence detection must be tracked in the attempt ledger with per-record normalization; recurrence does not automatically block but must be logged with G16-compliant labeling. | `src/hcsmath/so_rsi.py` output; `research/stability/q-v17-50/attempts.jsonl` entries. |
| **G62 Lean 4.37.1 adoption gate** | Lean 4.37.1 spike may only land after: (a) full corpus builds green on 4.37.1, (b) axiom sweep clean, (c) paranoid stage green (AppArmor note), (d) slice_gate.py exit 0. No premature adoption. | `tests/test_lean_spike_workflow.py`; research/LEAN_4371_SPIKE_EVALUATION_*.md. |
| **G63 Publish-not-claimed** | No external publication (PyPI, Vercel live, arXiv, Zenodo) may be claimed before: (a) green CI on exact release commit, (b) `verify_release.py` exit 0, (c) `self_audit` 0/0, (d) Lead signature on attestation. | CI logs; `verify_release.py`; `scripts/self_audit.py`. |
| **G64 Version synchronisation** | `VERSION` file, `pyproject.toml` version, and repository VERSION must be identical; `agent doctor` must report `version_file_match` true. | `agent doctor` output; `scripts/check_version_sync.py` exit 0. |
| **G65 Bounded-search transparency** | Every bounded search result must carry `formally_verified: False` and `"NOT a proof"` badge; results may not be presented as verified without kernel check. | CAS tool output labels; `scripts/check_cas_labels.py` exit 0. |
| **G66 Claim-once rule** | A conjecture/problem solution may be claimed exactly once across all VERIFIED_RESULTS.md entries. Re-claiming a previously claimed solution requires new kernel-checked proof. | VERIFIED_RESULTS.md deduplication; `scripts/claim_dedup.py` exit 0. |
| **G67 Queue restart protocol** | After any server restart or gap, the autonomous loop must: (a) record gap duration, (b) restart all in-flight queues with `scripts/stability_restart.ps1`, (c) disclose gap in STATUS.md per Q-V19-14 template. | STATUS.md gap entry; restart script exit 0. | 
| **G68 Error-ledger cap** | `research/ERROR_TRACE.jsonl` must be capped at 1000 entries; oldest entries auto-archived when cap reached. New entries beyond cap trigger `records_dropped` log. | `scripts/ledger_cap.py` exit 0. |
| **G69 Solo-agent ping interval** | The solo agent must emit a 2-minute ping exactly every 120 seconds (±10%), never less, never more; missed interval logged as G55 violation. | Timestamp diff in STATUS.md; alert if drift >15s. |
| **G70 Claim-to-proof pipeline** | Any claim of `formally_verified` must pass: (a) exact proposition in Lean, (b) kernel check with `#print axioms` audit, (c) no `sorry`/`admit`, (d) acceptable axiom footprint. Only then added to VERIFIED_RESULTS.md. | Lean kernel output; `#print axioms` grep. |
| **G71 Historical-transparency** | All previous AGENT_PLAN_V*.md files must remain accessible in repo history; no file may be deleted or renamed such that git history loses it. | `git log --oneline -- AGENT_PLAN_V*.md` shows all versions. |
| **G72 Endless-work completion signal** | When all Q-* items in the current queue are done (status = done), the solo agent must emit a "completion signal" in STATUS.md and pause autonomous work until new targets are selected — no infinite loop without purpose. | STATUS.md completion signal; queue status table all "done". |

## 3. Release train from v3.2.0 (enhanced)

- **v3.2.0 (this commit):** Wave-3 CSP tightening, P06 CollatzAffine (+8 decls,
  OPEN-problem scope preserved), F-H31 `tactic_search` boundary clamps,
  Q-V20-5 MCP 2026-07-28 compat, Q-V20-8 SPEC-8 checklist, SO-RSI tool
  registration, token foundation, README limits section. Full gates before
  tag: pytest green, self_audit 0/0, slice_gate, exact-SHA CI, auto-release
  assets, `verify_release.py`. **v3.2.0 released 2026-12-26T01:04:02Z**.
- **v3.3:** Wave 4 Pyodide-Worker (+COEP evaluation), Wave 5 Cmd+K/sidebar
  navigation, Q-V20-1 CI-only Lean 4.37.1 spike execution.
- **v3.3.0:** Enhanced corpus re-hash decision (G57), G49–G52 enforcement,
  G55 2-minute ping protocol upgrade, G53 PGP attestation v5 activation.
- **v4.0:** Q-V17-53 signed fidelity audit (PGP by key holders), freeze
  re-hash decision for ≥543 corpus, Q-V20-2/3 already closed (Erdős–Szekeres
  proof pre-landed PR #9).
- **v5.0:** prize-traceable dry-run with human review (Q-V19-13 carried).
- **v6.0:** signed timed-run finals (Q-V17-50/57, template Q-V19-14) +
  clean-room rebuild. External channels (PyPI/Vercel/Pages-live) remain
  human-gated enables, never claimed before URLs verify (G35/G40).

## 4. Enhanced ethics & safety guardrails (from §1 research, binding)

1. Consent/transparency: interactive surfaces disclose data use inline; no
   deceptive defaults; opt-outs as visible as opt-ins.
2. No behavioural manipulation mechanics in UI, copy, or agent prompts (the
   repo's own tool descriptions are injection-scanned for exactly this class
   — keep and extend that scan).
3. Independent inspection: author ≠ auditor (G3) has no bypass; timed runs
   and releases carry reproducible evidence (G48).
4. Dual-use review before any capability that could be repurposed for
   deception/persuasion profiling: default answer is no; record reason.
5. Historical-program material is used only as oversight history
   (documentation/consent failures), never as method inspiration.
6. G49–G72 enforcement: idempotent release, solo-agent continuity, claim
   freshness, workflow integrity, PGP attestation, branch-lease expiry, 2-min
   ping content, error traceability, corpus re-hash audit, independent release
   audit, dual-deploy gate, no dark-pattern UI, SO-RSI recurrence tracking,
   Lean 4.37.1 adoption gate, publish-not-claimed, version synchronisation,
   bounded-search transparency, claim-once rule, queue restart protocol,
   error-ledger cap, solo-agent ping interval, claim-to-proof pipeline,
   historical-transparency.

## 5. Queue Q-V22-0..18 (enhanced V21 Q-V21-0..9)

| ID | Work | Exit evidence | Status |
|---|---|---|---|
| Q-V22-0 | This plan + enhanced research note + README v3.2.0-v3.3 upgrade + v3.2.0-release refinement | `verify_release.py v3.2.0 exit 0` + `scripts/record_state.py` | **done 2026-12-26** (with this commit) |
| Q-V22-1 | Wave 4: Pyodide into Web Worker (message bridge, COEP eval) | smoke timing + fallback test | **done 2026-12-26 (local, integration branch `codex/v21-waves3-7-integration` / PR #12):** `web/pyodide_worker.js` module worker + main-thread fallback, check_dom FakeWorker bridge simulation, `tests/test_pyodide_worker.py`; COEP deferred (no measured SAB need); real-browser timing not measured locally |
| Q-V22-2 | Wave 5: Cmd+K palette + collapsible sidebar (cockpit first) | keyboard-path tests, focus_return checks | **done 2026-12-26 (local, PR #12):** cockpit + web demo collapsible sidebar (button + `[`), Cmd/Ctrl+K palette (`<dialog>` + ARIA combobox/listbox + activedescent + fuzzy `<mark>` + frecency + focus return), grouped tool explorer; check_dom DOM-shim + `tests/test_navigation_upgrade.py` (8 tests) |
| Q-V22-3 | Wave 6: README hero visual (light/dark `<picture>`, <200KB) + quickstart clean-room verification | rendered README + run log | **partial 2026-12-26 (local, PR #12):** `scripts/make_readme_hero.py` + `docs/assets/cockpit-{light,dark}.jpg` (67/66 KB) + `<picture>` hero + `tests/test_readme_hero.py`; clean-room quickstart run still open |
| Q-V22-4 | Q-V20-1 execution: CI-only Lean 4.37.1 spike branch (build → lake-check true → paranoid w/ AppArmor note) | spike decision record updated with run ids | **in progress 2026-12-26 (branch `codex/v21-4-lean-4371-spike`):** manual read-only workflow `.github/workflows/lean-4371-spike.yml` (ephemeral 4.37.1 retarget, sequential build, axiom sweep, freeze recount, optional paranoid stage w/ AppArmor note) + `tests/test_lean_spike_workflow.py` (4 tests); run ids recorded in `research/LEAN_4371_SPIKE_CI_2026-12-26.md` |
| Q-V22-5 | Freeze re-hash decision for ≥543 corpus (v38) at next minor | G9 receipt or defer-with-reason | **done 2026-12-26 (branch `codex/v21-5-freeze-decision`):** defer-with-reason to v3.3.0 prep — `research/FREEZE_V38_DECISION_2026-12-26.md`; v37 stays active (535 pinned, 8 unpinned CollatzAffine additions allowed by G9); v38 re-hash acceptance steps recorded |
| Q-V22-6 | GitHub hardening verification pass: secret scanning/push protection/Dependabot/code-scanning/rulesets status recorded via API (owner clicks listed honestly) | settings receipt in STATUS | **done 2026-12-26:** `research/GITHUB_HARDENING_STATUS_2026-12-26.md` — secret scanning + push protection ON; dependabot alerts/security updates + code scanning OFF; rulesets/branch protection none; actions `all`/`sha_pinning_required: false`; owner clicks listed |
| Q-V22-7 | cache v6.1.0 bump after A07 audit (carried Q-V20-9) | workflow diff + CI | audit-blocked |
| Q-V22-8 | PGP signatures (Q-V17-53 bundle, SHWTY acceptances) — key holders | signature blocks | key-holder-bound |
| Q-V22-9 | Timed finals Q-V17-50/57 when elapsed windows complete | signed reports per template | elapsed-time-bound |
| Q-V22-10 | Enhanced 2-minute ping protocol implementation (G55–G57) | ping script + STATUS.md entries | **pending** |
| Q-V22-11 | Error-ledger implementation (G56) + cap at 1000 entries | `research/ERROR_TRACE.jsonl`; `scripts/check_errors.py` exit 0 | **pending** |
| Q-V22-12 | Branch-lease management (G54) + stale-branch audit | `scripts/lease_audit.py` exit 0 | **pending** |
| Q-V22-13 | PGP attestation v5 integration (G53) on all release assets | `gpg --verify` on v3.2.0+ assets; keyring in `scripts/` | **pending** |
| Q-V22-14 | Dual-deploy gate enforcement (G59) — both Vercel and Pages CI green | `.github/workflows/vercel.json` CSP audit; `.github/workflows/pages.yml` green | **pending** |
| Q-V22-15 | Dark-pattern injection-scan (G60) on all UI descriptions | `scripts/injection_scan.py` exit 0 on all tool descriptions | **pending** |
| Q-V22-16 | SO-RSI recurrence tracking enhancement (G61) | per-record normalization in attempt ledger; `scripts/so_rsi_audit.py` exit 0 | **pending** |
| Q-V22-17 | Lean 4.37.1 adoption gate enforcement (G62) | full corpus build + axiom sweep + paranoid green; `tests/test_lean_spike_workflow.py` | **pending** |
| Q-V22-18 | NO dark-pattern UI verification pipeline (G60) end-to-end | CI integration; `scripts/dark_pattern_scan.py` exit 0 | **pending** |

## 6. Non-claims

No mind-control/manipulation capability is asserted, researched as a method,
or built; Palantir is referenced factually (vendor docs/SEC) at pattern
level only; MKULTRA material is historical oversight record; no benchmark,
prize, deployment-live, or toolchain-adopted claims beyond the evidence
named above.

## 7. Enhanced 2-minute ping protocol (solo-agent loop)

The solo agent must emit a 2-minute ping exactly every 120 seconds (±10%).
The ping content MUST include all of the following, in this exact order,
as a single block of text:

```
[PING] VERSION=v3.2.0 | FREEZE=v37 (535+8 CollatzAffine) | TESTS=861/0 | CI_SHA=<exact-SHA> | PENDING=G49-G72 | STATE=<state-vector-hash>
```

Where:
- `VERSION` = current release version
- `FREEZE` = corpus freeze state (v37 + count)
- `TESTS` = total passed/failed test methods
- `CI_SHA` = exact Git SHA of current CI run
- `PENDING` = list of pending hard gates (subset of G49-G72)
- `STATE` = hash of current solo-agent state vector (VERSION + FREEZE + TESTS + CI_SHA)

The ping is **reminder-only backup, never a wait condition**. Endless autonomous
work proceeds without it. If the ping is missed or delayed, the solo agent
must log the anomaly in STATUS.md under "2-minute ping anomaly" and continue
without stopping.

## 8. Solo-agent endless-work loop (enhanced)

1. **Select** a target from OPEN_PROBLEMS.md; re-check its primary source
   and current status first.
2. **Record** the exact statement + source + date in the research log.
3. **Formalize** the statement in Lean; check statement fidelity.
4. **Attempt** proof / counterexample search; log every approach, including
   failures, in FAILED_APPROACHES.md.
5. **Verify**: kernel check + `#print axioms` + sorry/admit grep. Only then
   add to VERIFIED_RESULTS.md.
6. **Publish** (draft artifact in `publication/` with manifest). GitHub
   releases/tags/push to `main`: standing authorization per rule 4 (Lead,
   gates green). Any other external publication still needs explicit human
   approval.
7. **Self-heal**: CI failures, broken pins, and stale statuses are filed as
   blockers in STATUS.md and fixed in the next wave — never silently ignored.
8. **2-minute ping**: emit exactly every 120s (±10%); content as specified
   in §7; reminder-only backup; never a wait condition.
9. **Gate enforcement**: before any new work, verify that all applicable
   hard gates G49–G72 are satisfied for the intended operation. If any gate
   is not satisfied, block and report the exact gate failure in STATUS.md.
10. **Loop** back to step 1.

**Completion signal:** When all Q-* items in the current queue are done
(status = done), the solo agent must emit a "completion signal" in STATUS.md
and pause autonomous work until new targets are selected — no infinite loop
without purpose.

## 9. Conventions

- Repo docs in English; human-facing reports may be German.
- Dates ISO 8601; timestamps UTC.
- Every external fact carries source + date checked.
- Status vocabulary: `formally_verified` (kernel-checked exact proposition),
  `pending_verification`, `claimed / unverified`, `conjecture`, `blocked`,
  `unverified`.
- Enhanced ping format as in §7.
- Gate enforcement as in §2–§8.