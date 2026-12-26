# AGENT_PLAN_V21 — Fresh consolidated masterplan `v3.2.0 -> v6.0.0` (2026-12-26)

- **Date:** 2026-12-26. **Status:** **Active masterplan**, adopted by
  TimFromHCS directive 2026-12-26 (research → new plan → README upgrade
  → release on current state → uplevelled autonomous continuation).
  Supersedes the execution order of V20 (gates inherited). V20's own
  research-fed deltas and the parallel session's Q-V20-5/8/12 + F-H31 +
  P06 work (committed 2026-12-26) are absorbed, not rewritten.
  **`AGENTS.md` hard rules override this plan.**
- **Baseline at adoption:** current release line `v3.2.0` (this plan
  lands with the v3.2.0 release commit); 543 Lean declarations
  (freeze v37 pins 535 + 8 CollatzAffine additions), 861 test methods
  (self_audit recount), 24 local / 21 browser tools, SO-RSI detectors
  registered, CSP without `'unsafe-inline'` (Wave 3), dual deploy
  configured (Pages workflow guarded until human enables).

## 1. Research basis (bounded, primary, dated — see research note)
Full synthesis: `research/GOV_DESIGN_SECURITY_RESEARCH_2026-12-26.md`
plus the 10-round UIUX set in
`research/UIUX_DEPLOY_MASTERPLAN_V21_2026-12-25.md` §2. Headlines:
GOV.UK/USWDS token+accessibility discipline; EN 301 549 v4.1.1 → WCAG
2.2 AA direction; MKULTRA oversight lessons (documentation, consent,
independent inspection — §4); Palantir pattern-level relevance only
(ontology graph ≈ our registry/ledger; single-control release pipeline
≈ our auto-release; no vendor code/claims adopted); GitHub hardening
baseline (secret scanning, push protection, Dependabot, rulesets);
research-ethics guardrails (APA/IRB: consent, debrief, dual-use review).

## 2. Gates
**G1–G46 inherited unchanged** (V20 §3). Two additions:
| Gate | Requirement | Evidence |
|---|---|---|
| **G47 Consent & non-manipulation** | No dark patterns, deceptive consent, or persuasion mechanics in any UI/copy/tool description; status always icon+text; defaults are the honest option. Threat-model literacy (manipulation/injection patterns) is defensive only. | design review + injection-scan tests on tool descriptions |
| **G48 Oversight legibility** | Every autonomous lane must produce inspectable records (ledger, freeze, CI ids) sufficient for an independent auditor to reproduce claims without trusting the author — the anti-"minimum documentation" rule. | SHWTY-style audit receipts; G42 counts |

## 3. Release train from v3.2.0
- **v3.2.0 (this commit):** Wave-3 CSP tightening, P06 CollatzAffine
  (+8 decls, OPEN-problem scope preserved), F-H31 `tactic_search`
  boundary clamps, Q-V20-5 MCP 2026-07-28 compat, Q-V20-8 SPEC-8
  checklist, SO-RSI tool registration, token foundation, README limits
  section. Full gates before tag: pytest green, self_audit 0/0,
  slice_gate, exact-SHA CI, auto-release assets, `verify_release.py`.
- **v3.3:** Wave 4 Pyodide-Worker (+COEP evaluation), Wave 5 Cmd+K/
  sidebar navigation, Q-V20-1 CI-only Lean 4.37.1 spike execution.
- **v4.0:** Q-V17-53 signed fidelity audit (PGP by key holders),
  freeze re-hash decision for 543+ corpus, Q-V20-2/3 already closed
  (Erdős–Szekeres proof pre-landed PR #9).
- **v5.0:** prize-traceable dry-run with human review (Q-V19-13 carried).
- **v6.0:** signed timed-run finals (Q-V17-50/57, template Q-V19-14)
  + clean-room rebuild. External channels (PyPI/Vercel/Pages-live)
  remain human-gated enables, never claimed before URLs verify (G35/G40).

## 4. Ethics & safety guardrails (from §1 research, binding)
1. Consent/transparency: interactive surfaces disclose data use inline;
   no deceptive defaults; opt-outs as visible as opt-ins.
2. No behavioural manipulation mechanics in UI, copy, or agent prompts
   (the repo's own tool descriptions are injection-scanned for exactly
   this class — keep and extend that scan).
3. Independent inspection: author ≠ auditor (G3) has no bypass; timed
   runs and releases carry reproducible evidence (G48).
4. Dual-use review before any capability that could be repurposed for
   deception/persuasion profiling: default answer is no; record reason.
5. Historical-program material is used only as oversight history
   (documentation/consent failures), never as method inspiration.

## 5. Queue Q-V21-0..9
| ID | Work | Exit evidence | Status |
|---|---|---|---|
| Q-V21-0 | This plan + research note + README upgrade + v3.2.0 release | verify_release.py v3.2.0 exit 0 | **done 2026-12-26** (with this commit) |
| Q-V21-1 | Wave 4: Pyodide into Web Worker (message bridge, COEP eval) | smoke timing + fallback test | **done 2026-12-26 (local, integration branch `codex/v21-waves3-7-integration` / PR #12):** `web/pyodide_worker.js` module worker + main-thread fallback, check_dom FakeWorker bridge simulation, `tests/test_pyodide_worker.py`; COEP deferred (no measured SAB need); real-browser timing not measured locally |
| Q-V21-2 | Wave 5: Cmd+K palette + collapsible sidebar (cockpit first) | keyboard-path tests, focus_return checks | **done 2026-12-26 (local, PR #12):** cockpit + web demo collapsible sidebar (button + `[`), Cmd/Ctrl+K palette (`<dialog>` + ARIA combobox/listbox + activedescendant + fuzzy `<mark>` + frecency + focus return), grouped tool explorer; check_dom DOM-shim + `tests/test_navigation_upgrade.py` (8 tests) |
| Q-V21-3 | Wave 6: README hero visual (light/dark `<picture>`, <200KB) + quickstart clean-room verification | rendered README + run log | **partial 2026-12-26 (local, PR #12):** `scripts/make_readme_hero.py` + `docs/assets/cockpit-{light,dark}.jpg` (67/66 KB) + `<picture>` hero + `tests/test_readme_hero.py`; clean-room quickstart run still open |
| Q-V21-4 | Q-V20-1 execution: CI-only Lean 4.37.1 spike branch (build → lake-check true → paranoid w/ AppArmor note) | spike decision record updated with run ids | **in progress 2026-12-26 (branch `codex/v21-4-lean-4371-spike`):** manual read-only workflow `.github/workflows/lean-4371-spike.yml` (ephemeral 4.37.1 retarget, sequential build, axiom sweep, freeze recount, optional paranoid stage w/ AppArmor note) + `tests/test_lean_spike_workflow.py` (4 tests); run ids recorded in `research/LEAN_4371_SPIKE_CI_2026-12-26.md` |
| Q-V21-5 | Freeze re-hash decision for ≥543 corpus (v38) at next minor | G9 receipt or defer-with-reason | **done 2026-12-26 (branch `codex/v21-5-freeze-decision`):** defer-with-reason to v3.3.0 prep — `research/FREEZE_V38_DECISION_2026-12-26.md`; v37 stays active (535 pinned, 8 unpinned CollatzAffine additions allowed by G9); v38 re-hash acceptance steps recorded |
| Q-V21-6 | GitHub hardening verification pass: secret scanning/push protection/Dependabot/code-scanning/rulesets status recorded via API (owner clicks listed honestly) | settings receipt in STATUS | **done 2026-12-26:** `research/GITHUB_HARDENING_STATUS_2026-12-26.md` — secret scanning + push protection ON; dependabot alerts/security updates + code scanning OFF; rulesets/branch protection none; actions `all`/`sha_pinning_required: false`; owner clicks listed |
| Q-V21-7 | cache v6.1.0 bump after A07 audit (carried Q-V20-9) | workflow diff + CI | audit-blocked |
| Q-V21-8 | PGP signatures (Q-V17-53 bundle, SHWTY acceptances) — key holders | signature blocks | key-holder-bound |
| Q-V21-9 | Timed finals Q-V17-50/57 when elapsed windows complete | signed reports per template | elapsed-time-bound |

## 6. Non-claims
No mind-control/manipulation capability is asserted, researched as a
method, or built; Palantir is referenced factually (vendor docs/SEC) at
pattern level only; MKULTRA material is historical oversight record;
no benchmark, prize, deployment-live, or toolchain-adopted claims
beyond the evidence named above.
