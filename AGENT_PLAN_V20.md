# AGENT_PLAN_V20 — Research-fed masterplan `v3.1.0 -> v6.0.0` (5-round web research, 2026-12-25)

- **Date:** 2026-12-25 (UTC). **Status:** **Active masterplan, adopted by
  TimFromHCS on 2026-12-25** by explicit directive ("erst 5 Runden Web
  Research, dann Plan als MD, dann autonom abarbeiten"). This owner
  directive supersedes V19's self-imposed anti-churn rule; the reason is
  recorded here rather than silently violated: five primary-source
  research rounds (§2) materially changed the toolchain, proof, and
  packaging decisions. **`AGENTS.md` hard rules override this document.**
- **Supersedes:** execution order of `AGENT_PLAN_V19.md` (whose gates
  G1–G43, queue results, and honesty rules are inherited unchanged) and
  all earlier plans. V19 remains historical evidence.
- **Baseline (verified in-session):** `main` == `origin/main` after
  `fe784d6`; released **v3.1.0** (2026-12-25T21:07:00Z, verify_release
  exit 0); 535 Lean declarations (freeze v37, CI-verified on pinned
  Lean 4.36.0), 839 test methods; SO-RSI detectors landed (`038c0ea`,
  CI success); timed runs Q-V17-50/57 alive (template filed, Q-V19-14).

---

## 1. What V20 changes vs V19 (delta only — everything else inherited)

1. **Toolchain currency (R1):** Lean **4.37.1 is stable** (2026-12-17);
   repo pins 4.36.0 (now "previous-stable" upstream). 4.38.0-rc2 exists.
   V20 schedules a CI-only 4.37.1 adoption spike (Q-V20-1) and evaluates
   `lake check --paranoid` as a second-kernel lane (G11 upgrade path).
2. **Prover-positioning honesty (R2):** benchmark SOTA now reports
   miniF2F ≈99.6% (Seed-Prover, 2025-07-31) and Putnam 87.9%
   (Seed-Prover 1.5, 2025-12-19) at compute budgets of 10–500 GPU/TPU-days
   per problem. HCSMath makes **no benchmark-competitiveness claim**;
   its defensible niche stays kernel-gated corpus + auditable process.
3. **Erdős–Szekeres path sharpened (R3):** two concrete derivation routes
   now documented with exact statements (§2.3); Q-V17-52 retry is
   scheduled as a dedicated slice with the conversion lemmas named.
4. **Release hardening to SPEC 8 (R4):** build/publish job separation,
   GitHub Environments with reviewers, PEP 740 attestations via
   `pypa/gh-action-pypi-publish` defaults — prep checklist Q-V20-8
   (publishing itself stays human-gated, G40/R4).
5. **MCP 2026-07-28 awareness (R5):** stateless spec (`server/discover`,
   per-request `_meta`, no sessions/ping/SSE-resume). Our stdio server is
   largely unaffected; a fixture/compat refresh is queued (Q-V20-5).
6. **Web path confirmed (R5b):** Pyodide-in-Web-Worker is the documented
   pattern (pyodide.org); WebGPU via `navigator.gpu` feature-detect with
   CPU fallback; `SharedArrayBuffer` needs COOP/COEP cross-origin
   isolation — Worker move first, WebGPU probe second (Q-V20-6/7).

## 2. Research rounds (primary sources, checked 2026-12-25)

### R1 — Lean/Mathlib toolchain
- Lean 4.37.0 released 2026-12-14, **4.37.1 on 2026-12-17**; 4.38.0-rc1/rc2
  2026-12-18/19 (lean-lang.org release notes; mathlib4 releases page).
  Upstream `lean-eval` now treats **v4.37.0 as stable**, v4.36.0 as
  previous-stable — our pin is one stable behind, not on an RC.
- 4.37 highlights: `epr` tactic, faster `grind`/`lia` kernel checks,
  ~24% faster Mathlib builds, Lake cache services, `lake check`/`comparator
  --json` reports, axiom pre-check inside `lake check`.
- `lake check --paranoid` (lean-action docs): replays through bundled
  external checkers (`leanchecker-paranoid`, con-leche/con-ron, plus
  lean4lean/nanoda on 4.35–4.37.x); needs bubblewrap user namespaces on
  GitHub-hosted runners (AppArmor note) — a CI job design constraint.
  4.38 drops bundled nanoda/lean4lean: paranoid on ≥4.38 = leanchecker-
  paranoid + con-* only. Local PATH Lean remains 4.33.1 (labelling rule
  unchanged: local ≠ pinned evidence).

### R2 — AI prover SOTA (positioning, not shopping)
- AlphaProof (Nature 2025; doi:10.1038/s41586-025-09833-y): miniF2F-test
  99.6% only at 500 TPU-days/problem average inference budget.
- DeepSeek-Prover-V2 (arXiv:2504.21801): 88.9% miniF2F-test (671B, pass@8192).
- Seed-Prover (arXiv:2507.23726): 99.6% miniF2F-test "medium";
  Seed-Prover 1.5 (arXiv:2512.17260, 2025-12-19): PutnamBench 87.9%,
  Fate-H 80% at 10 H20-days/problem.
- Aristotle (arXiv:2510.01346) exists as IMO-level system.
- **Implication (honest):** these are massive-compute systems. HCSMath's
  local agent loop competes on *verifiable corpus growth, auditability,
  and zero-cost reproducibility*, never on leaderboard claims (new G46).

### R3 — Erdős–Szekeres formalization state (Q-V17-52 retry input)
- Mathlib Archive `Theorems100.erdos_szekeres` (ported, synced):
  `{α β} [Fintype α] [LinearOrder α] [LinearOrder β] {f : α → β}
  (hn : r*s < Fintype.card α) (hf : Injective f) :
  (∃ t : Finset α, r < #t ∧ StrictMonoOn f ↑t) ∨ ∃ t, s < #t ∧ StrictAntiOn f ↑t`.
  Archive code is report-only in Mathlib4 (not an importable library
  dependency for downstream) — derivation must adapt, not `import`.
- CslibFrontier (cslib.io) has a library-form proof via Mirsky's theorem
  (`exists_antichain_coloring_iff`): arbitrary sequences get non-decreasing
  or strictly-decreasing subsequences; injective case as corollary.
  Clean-room use: statement/proof-structure mapping only; we write our
  own Lean proof against our pinned Mathlib (attribution G26).
- Our recorded blockers (`FAILED_APPROACHES.md` 2026-12-23) map exactly:
  (a) `[LinearOrder α]` statement strengthening, (b) Finset→List sublist
  conversion lemma, (c) StrictMonoOn→StrictlyIncreasing bridge,
  (d) exact-size subset extraction. Retry slice Q-V20-2 targets these
  four named lemmas in order, each kernel-checked separately.

### R4 — Python release security (SPEC 8 / PEP 740)
- PyPI docs (checked 2026-12-25): PEP 740 attestations (SLSA Provenance +
  PyPI Publish, max 2/file) generated **by default** by
  `pypa/gh-action-pypi-publish` under Trusted Publishing; verification
  needs Rekor + Fulcio CT inclusion proofs; an attestation proves
  publisher identity, **not trustworthiness**.
- Scientific Python SPEC 8: document process, second-reviewer approval
  via GitHub Environments, separate build/publish jobs, default
  `permissions: {}`, full-SHA action pins, signed commits where feasible.
- Our posture already matches much of this (SHA pins, draft-then-publish,
  manual dispatch). Gaps for Q-V20-8: Environment reviewer gate (human
  config), explicit SPEC-8 checklist doc. Publishing remains human-gated.

### R5 — MCP 2026-07-28 + Pyodide/WebGPU
- MCP spec 2026-07-28 changelog (modelcontextprotocol.io): stateless —
  `server/discover` required, version/capabilities in `_meta` per request,
  sessions/`initialize`/`ping`/SSE-resumability removed, `resultType`
  required, `ttlMs`/`cacheScope` on list results. Backward-compat probe
  pattern documented. Our stdio server: unaffected transport; HTTP side
  is our own API, not MCP Streamable HTTP — fixture refresh only (Q-V20-5).
- Pyodide docs (pyodide.org, v314.0.8 usage/webworker): run Pyodide in a
  Web Worker so sync Python never blocks UI; workers can't touch DOM —
  message-passing bridge required (our `readonly_tools.py` shape fits).
- WebGPU patterns (2026): feature-detect `navigator.gpu`, graceful CPU
  fallback; `SharedArrayBuffer` requires COOP `same-origin` + COEP
  `require-corp` (service-worker injection where hosting can't set
  headers); Dec-2026 browser matrix: only COOP+COEP unlocks SAB in
  Chrome 158/Firefox 159/Safari 27.2 uniformly (DIP is Chromium-only).

## 3. Gates (inherited + 3 new)

**G1–G43 unchanged** (V19 §6 = V17 G1–G34 + V18 G35–G40 + V19 G41–G43).

| Gate | Requirement | Evidence |
|---|---|---|
| **G44 Toolchain currency** | Pinned Lean/Mathlib evaluated against current stable at each minor: adopt, defer-with-reason, or reject recorded; RCs never pinned for releases. Second-kernel lane evaluated (`lake check --paranoid` job design incl. bubblewrap constraint). | spike decision record + CI run ids |
| **G45 Research refresh** | Before any plan supersession: ≥5 research rounds on primary sources, dated, with venue/year corrections applied. Secondary summaries stay `claimed / unverified`. | research log with checked URLs/dates |
| **G46 No benchmark theatre** | No competitiveness/leaderboard claim without a same-budget rerun; compute budgets must be quoted whenever SOTA numbers are cited. | claim review in STATUS/audit |

## 4. Execution queue Q-V20-0..12 (autonomous order; execute immediately)

| ID | Work | Exit evidence | Status |
|---|---|---|---|
| Q-V20-0 | Write V20 from 5 research rounds; adopt pointers (AGENTS/ROADMAP/STATUS) | this file + self_audit 0/0 | **done 2026-12-25** (same commit) |
| Q-V20-1 | Lean 4.37.1 spike **decision**: inspect preserved spike branch read-only; specify CI-only parity build (4.37.1 + paranoid job feasibility incl. bubblewrap); adopt/defer recorded. Dirty spike worktree untouched | `research/LEAN_4371_SPIKE_DECISION_2026-12-25.md` | **done 2026-12-25** (decision: CI spike slice next, no local adoption) |
| Q-V20-2 | Q-V17-52 retry slice 1: `[LinearOrder α]` List-statement + Finset→List conversion lemma `sublist_of_sorted_fin_map_get`, kernel-checked alone | Lean file builds, axiom sweep clean, FAILED_APPROACHES updated either way | **closed 2026-12-25 as premised-stale:** proof already landed via PR #9/`07cc846` (independent labels route, not Theorems100 conversion); see FAILED_APPROACHES supersession entry |
| Q-V20-3 | Q-V17-52 retry slice 2: StrictMonoOn→StrictlyIncreasing bridge + exact-size extraction; assemble full theorem or record `blocked`×3-evidence | theorem or honest blocked receipt | **closed with Q-V20-2:** `erdos_szekeres_list` + `erdos_szekeres_real` kernel-checked (freeze v37, VERIFIED_RESULTS standard axioms). Remaining: Q-V17-53 independent audit/PGP (Q-V20-11) |
| Q-V20-4 | Register SO-RSI report as tool (cascade: registry/schema/tests/web counts) or record defer-with-reason | tool count change synced via G42, or decision note | **done 2026-12-25:** 24th local / 21st browser tool, hash re-pinned, counts synced to 842 |
| Q-V20-5 | MCP 2026-07-28 compat refresh: `server/discover` + `_meta` fixture suite against stdio server; document stateless deltas | fixture tests green | **done 2026-12-26:** `server/discover`, per-request `_meta` (protocolVersion/clientCapabilities, `-32022`/`-32602`), `resultType` + serverInfo on modern results, `tools/list` cache hints; 12 fixture tests (`tests/test_mcp_2026_07_28.py`); `docs/MCP_2026_07_28_COMPAT.md`; legacy 2025-11-25 responses unchanged |
| Q-V20-6 | Pyodide into Web Worker (`web/`): message bridge, DOM stays main-thread; `check_dom.mjs`+smoke green | browser smoke evidence | **done 2026-12-26:** `web/pyodide_worker.js` module worker + main-thread fallback in `demo.js`, check_dom FakeWorker bridge simulation, `tests/test_pyodide_worker.py`; check_dom + smoke green (real browser worker run not exercised locally) |
| Q-V20-7 | WebGPU probe (`navigator.gpu` detect + tiny WGSL matmul, CPU fallback label, no SAB dependency initially) | fallback test + honest UI label | **done 2026-12-26:** `web/webgpu_probe.js` + probe section in `index.html`, check_dom CPU-fallback simulation, `tests/test_webgpu_probe.py`; no SAB/COEP; live GPU run not exercised locally |
| Q-V20-8 | SPEC-8 PyPI prep checklist doc (environment reviewers = human config; build/publish separation review of `pypi-release.yml`) | checklist in `docs/`, twine check | **done 2026-12-26:** `docs/SPEC8_PYPI_CHECKLIST.md` (12 points; human gaps: `pypi` environment reviewers, branch protection, PyPI trusted publisher, actions allow-list); `pypi-release.yml` workflow `permissions: {}` + job-level least privilege; local `twine check` PASSED wheel+sdist (3.1.0). Publish remains human-gated |
| Q-V20-9 | actions/cache v4→v6.1.0 bump slice **after** A07 audit (Q-V17-9) closes | workflow diff + green CI | pending (audit-blocked) |
| Q-V20-10 | Timed finals Q-V17-50/57 when elapsed windows complete, per Q-V19-14 template | signed final reports | elapsed-time-bound |
| Q-V20-11 | PGP signatures: Q-V17-53 bundle + SHWTY acceptance dispositions (key holders only) | signature blocks in issue #1/repo | key-holder-bound |
| Q-V20-12 | Cherry-pick inspections from BRANCH_DISPOSITION_V19 (`lead-v10-20day-draft` first) | per-branch disposition receipt | **done 2026-12-26:** `research/BRANCH_DISPOSITION_Q-V20-12_2026-12-26.md` — v10-draft/codex/rec109/rec110 superseded-archive; P06 CollatzAffine + hunt26 F-H31 are real candidates for own slices (F-H36/F-H37 superseded; cache v6.1.0 stays audit-blocked) |
| Q-V20-13..16 | UI/UX V21 Waves 1-4: deploy hardening, tokens, CSP tightening, Worker bridge | gates per research/UIUX_DEPLOY_MASTERPLAN_V21_2026-12-25.md | **done:** Wave 1 (main `e1a509c`/`cc91906`), Wave 2 (main `6a8aa0f`), Wave 3 CSP (branch `codex/v21-wave3-csp`, CI green), Wave 4 Worker (Q-V20-6) |
| Q-V20-17 | Wave 5 navigation: collapsible sidebar + Cmd/Ctrl+K palette + domain-grouped tool explorer (cockpit + web demo) | keyboard/ARIA pattern tests + check_dom/smoke green | **done 2026-12-26:** cockpit `ui.py` + `web/demo.js`/`index.html`/`demo.css`, check_dom DOM-shim palette/nav tests, `tests/test_navigation_upgrade.py` (8 tests) |
| Q-V20-18 | Wave 6 README rebuild + hero visual (headless light/dark screenshots <200 KB, limits section, current pointers) | README renders, counts synced, alt texts present | **done 2026-12-26:** `scripts/make_readme_hero.py` + `docs/assets/cockpit-{light,dark}.jpg` (67/66 KB), `<picture>` hero, "Limits & non-goals", `tests/test_readme_hero.py` (5 tests) |
| Q-V20-19 | Wave 7 WebGPU probe (≡ Q-V20-7) | fallback test + honest UI label | **done:** see Q-V20-7 |

## 5. Horizons (unchanged definitions, V19 §7 rows carry over)

v3.2.0 audit-debt closure → v4.0.0 proof-factory hardening (now including
Q-V20-2/3 Erdős–Szekeres theorem + Q-V20-1 toolchain decision) → v5.0.0
prize-traceable dry-run (human review Q-V19-13/Q-V20-11) → v6.0.0 signed
30-day operating baseline (Q-V20-10). External channels remain
human-gated options, never horizon blockers (G40).

## 6. Sources (checked 2026-12-25)

- Lean: lean-lang.org releases v4.37.0/v4.37.1/v4.38.0-rc1-2 notes;
  mathlib4 GitHub releases (v4.37.1 2026-12-18); lean-eval supported-
  toolchains (stable=v4.37.0); leanprover/lean-action README (`lake-check:
  paranoid`, bubblewrap/AppArmor notes, nanoda deprecation ≥4.38).
- Provers: Nature doi:10.1038/s41586-025-09833-y (AlphaProof);
  arXiv:2504.21801 (DeepSeek-Prover-V2); arXiv:2507.23726 + arXiv:2512.17260
  (Seed-Prover 1.0/1.5); arXiv:2510.01346 (Aristotle). Numbers quoted are
  source-reported at stated budgets (G46).
- Erdős–Szekeres: Mathlib porting-status page + Archive docs for
  `Theorems100.erdos_szekeres`; cslib.io CslibFrontier ErdősSzekeres page
  (Mirsky route); repo `FAILED_APPROACHES.md` (2026-12-23).
- Packaging: PyPI attestations docs + security model (docs.pypi.org);
  Scientific Python SPEC 8; PEP 740 index-hosted attestations spec.
- MCP/Web: modelcontextprotocol.io/specification/2026-07-28/changelog;
  pyodide.org usage/webworker (v314.0.8); Dec-2026 COOP/COEP browser
  matrix survey (devinside.cloud, 2026-12-08) — secondary, labelled as such.
- Repo evidence: STATUS.md head, BRANCH_DISPOSITION_V19, Q-V19-11 spot-check,
  Q-V19-14 template, issue #1 SHWTY reports (8076339359 et al.).

## 7. Explicit non-claims

No benchmark-competitiveness claim (G46); no claim that 4.37.1 is adopted
(decision ≠ adoption); no claim the Erdős–Szekeres List theorem exists
until kernel-checked (Q-V20-2/3); no PyPI/Vercel/WebGPU/Android shipped
claims; no signature claims without key-holder blocks.
