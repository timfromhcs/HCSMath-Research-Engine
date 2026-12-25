# AGENT_PLAN_V19 — Consolidated Masterplan `v3.0.1 -> v6.0.0` (evidence-based supersession of V4–V18)

- **Date:** 2026-12-25 (UTC). **Status:** **Active masterplan — adopted by
  TimFromHCS on 2026-12-25** ("adoptieren, all allowance, autonom, 2-min
  endless ping nur als Backup ohne Wait"). Adoption scope: everything this
  plan permits within `AGENTS.md` hard rules; the ping consolidation,
  Q-V19-0/Q-V19-1 receipts, and the tooling-expansion inventory are recorded
  in `STATUS.md` (2026-12-25 V19 adoption entry) and
  `research/TOOLING_EXPANSION_V19_2026-12-25.md`.
  Supersedes the *execution order* of `AGENT_PLAN_V4.md` … `AGENT_PLAN_V17.md`
  and the uncommitted draft `AGENT_PLAN_V18.md` (see §2.3 — V18 exists only in
  the dirty working tree, never committed, never CI-verified; its useful
  content is absorbed here, its unverified claims are demoted to
  `claimed / unverified`). Earlier plans remain historical evidence; none is
  deleted or rewritten. **`AGENTS.md` hard rules override this document on
  any conflict.** Repo docs stay in English per `AGENTS.md` conventions.
- **Owner:** Lead Agent (Runner+Builder+Coordinator) + SHWTY/SHWTY2 Helper
  (audit-only, PGP `ECDE…82D9`) + human gate (TimFromHCS).
- **Anti-churn rule (new, binding for this plan):** No `AGENT_PLAN_V20.md`
  until V19's exit criteria (§7) are recorded as passed or `blocked`.
  Amendments go into this file as dated addenda — the V4→V18 proliferation
  (15 plan files in 10 days) is treated as a defect, not a workflow (§5, W7).

---

## 1. Verified baseline (checked 2026-12-25, this session)

Two different baselines exist and must never again be conflated:

| Baseline | Commit / state | Lean decl. | Test methods | Version |
|---|---|---|---|---|
| **Committed `main` == `origin/main`** | `8b997e9` "Q-V17-50: record interim stability-log analysis" | 523 | 785 | `3.0.1` (`VERSION` == `pyproject.toml`) |
| **Dirty working tree (previous Lead session WIP)** | `main` + 28 modified files (**+2746/−63**) + 17 untracked files | 535 (freeze `v37`) | 831 (`scripts/self_audit.py` run 2026-12-25: `ok:true`, 0 failures, 0 warnings, 687 files) | still `3.0.1` |
| **Latest published release** | GitHub `v3.0.1`, `2026-12-25T13:19:42Z`, tag `9d7c724` | — | — | 8 assets (see §4) |

- Local gates re-run this session on the dirty tree: `self_audit.py` → `ok:true`
  0/0; targeted new tests via `.venv` Python → **46 passed, 41 subtests**;
  `ruff` on new modules → clean; `grep sorry|admit` under `lean/` → **no matches**.
  System-Python `pytest` fails collection (`No module named hcsmath`) — `.venv`
  is the only valid local interpreter (§5, W9).
- Toolchain mismatch persists: PATH Lean **4.33.1** vs pinned **4.36.0**
  (`lean/lean-toolchain`). Dirty-tree Lean (`Wave17/18.lean`) is therefore
  `pending_verification` until exact-SHA CI on 4.36.0 — exactly as V18 §Q-V18-6
  honestly states, and exactly why the dirty tree may not be called released.
- Local tags are stale: local `git tag` ends at `v2.0.0`, while
  `git ls-remote --tags` shows `v2.1.0…v3.0.1` on origin. Any local
  `v3.0.1..HEAD` diff fails until `git fetch --tags` (§5, W8).
- CI on committed `main`: latest runs (2026-12-25) CI / Packaging /
  Auto-Release all `success` (e.g. run 51840190637). Green CI evidences the
  *committed tree only*, never the dirty tree.

## 2. Plan archaeology — what V4–V18 actually were

| Plan | Date | Size | Real contribution | Why superseded |
|---|---|---|---|---|
| V4 | 2026-12-15 | 172 ln | Self-healing loop spec, safety backlog | Foundation only |
| V5 | 2026-12-15 | 126 ln | Permanent Lead/Helper roles, hypothesis hunting | Absorbed by V6/V8 |
| V6 | 2026-12-15 | 106 ln | `v1.0.0` gate checklist, provenance | Absorbed by V8/V9 |
| V7 | 2026-12-16 | 119 ln | Open-problem portfolio, loop v1→v2 | Portfolio stale |
| V8 | 2026-12-16 | 196 ln | First HARD gates G0–G12, autonomy matrix | Gates renumbered in V9+ |
| V9 | 2026-12-17 | 201 ln | Multi-stable roadmap, prize-proof gates G1–G14 | Absorbed by V10 |
| V10 | 2026-12-18 | 345 ln / 48 KB | Attempt ledger, prover honesty, G1–G16 | Absorbed by V11/V12 |
| V11 | 2026-12-18 | 745 ln / 56 KB | G1–G22, CI exit-143 root cause, hardware profile | Absorbed by V12 |
| V12 | 2026-12-19 | 733 ln / 49 KB | G1–G26, problem strategy A/B/C, prize/fidelity gates | **Still the gate backbone** |
| V13 | 2026-12-19 | 100 ln | Standing release authorization (EXE), attest v4, draft-then-publish | Δ-plan; rules now in `AGENTS.md` R4 |
| V14 | 2026-12-19 | 135 ln | Evidence/research queue, SHWTY queue | Queue executed or carried into V17 |
| V15 | 2026-12-19 | 68 ln | Evidence-led path to v6.0.0 | Checkpoint notes, not a plan |
| V16 | 2026-12-19 | 52 ln / 4 KB | Emergency engineering sprint (A01–A11 fixes) | Too terse; executed via V17 Wave A |
| V17 | 2026-12-23 | 648 ln / 94 KB | G1–G34, 10-domain blueprint, Q-V17-0..60, OQ-1..36 | **Largely executed** (§3); residual items carried into V19 queue |
| V18 | 2026-12-25 | 234 ln, **uncommitted** | G35–G40, platform matrix, SO-RSI/WebGPU/Android roadmap | Draft only; several claims rest on secondary web summaries (§5, W5) |

Net assessment: the *gate lineage* V8→V12→V17 is sound and retained verbatim.
The *plan-file lineage* is churn: V13–V16 were delta/checkpoint notes wearing
masterplan titles, and V17→V18 repeated the pattern within 48 hours.

## 3. Previous agents' work — evidence, not anecdotes

### 3.1 Authorship (last 500 commits)
`timfromhcs` 238 · `Muse Lead Agent` 199 · `HCSMath Lead V11` 48 ·
`Tim 👾🌹` 14 · `HCSMath Lead` 1. I.e. two Lead identities + human + cloud
helper — consistent with the Lead/SHWTY protocol in issue #1.

### 3.2 What actually shipped (committed `main`, V17 era)
- Transport/parity hardening (Wave A/B): strict JSON on all transports,
  bounded discard, MCP `allow_nan=false`, canonical Host/Origin, schema
  bounds, error-code enum; `api.py` modularized (`registry.py` …).
- v0.7.12 → v0.7.15, **v1.0.0** (2026-12-23), **v2.0.0 / v2.1.0 / v2.1.1**
  (2026-12-24), **v3.0.0** (clean-room CAS workbench, 2026-12-25),
  **v3.0.1** (SHWTY-audit patch: oversized sum bounds, negative literals).
- Q-V17-36..49, 51–52, 54, 56, 58–59 recorded `done` in V17 §8 with receipts;
  Q-V17-53/55 in progress; Q-V17-50/57 timed runs running; Q-V17-60 draft
  contract `DRAFT / NOT RELEASED`.
- PRs #9/#10/#11 (SHWTY2: Erdős–Szekeres full proof, Erdős #137 obstruction
  lemmas, Erdős #406 necessary conditions) merged 2026-12-23.
  Dependabot PRs #6/#7/#8 (actions/cache, checkout 7.0.1) **closed unmerged**;
  #2/#4/#5 merged earlier.

### 3.3 Comments & audits (issue #1, `gh issue view 1 --comments`, checked 2026-12-25)
- SHWTY2 cloud helper: repeated **PASS WITH NOTES** reports, PGP-signed
  (`ECDE…82D9`), `formally_verified=false`, exact-SHA CI ids cited per diff.
  Recurring notes, all accepted by Lead V11 (signed ACK 2026-12-25):
  1. Lead-recorded telemetry/stability values are **not independently
     reproducible from repo state alone** (logs not in diff) — final signed
     Q-V17-50/57 reports must carry the evidence.
  2. Q-V17-50 attempt-count wording (1149 records vs 1150 `exit=` lines; the
     one nonzero exit `2026-12-25T12:44:55Z NameError: IntLit` must stay in
     the final report; no all-green claim).
  3. Q-V17-55 manifest hashes match only CRLF-normalized blobs at baseline
     `3a73ba8`; manifest must be regenerated from LF blobs before any
     human-review acceptance, else acceptance blesses a CRLF convention.
- Lead V11 → SHWTY signed queue: decryption receipt requested for encrypted
  comment 8013568861 (A12/A13/A14), re-issued encrypted: **A12** recheck
  `6567f93`, **A13** schema-compat review, **A14** resource-budget audit list,
  plus Q-V17-53 independence checklist prep. Outstanding: SHWTY receipt
  confirmation is not in the visible thread — **open item Q-V19-4**.
- Lead V11 explicitly: *"Dirty working-tree CAS slice on main is another Lead
  session WIP: do not audit it until it lands committed with CI."* — V19
  adopts this as gate G41.

### 3.4 Diff to `main` (this session, measured)
- **Working tree:** 28 modified (+2746/−63: `cas.py` +765 ×2 mirrors,
  `registry.py` +218 ×2, `ui.py` +170 ×2, `readonly_tools.py` +210, docs/web/tests)
  + 17 untracked (`AGENT_PLAN_V18.md`, `Wave17/18.lean`, `linalg.py`,
  `numtheory.py` + mirrors/tests, freezes v36/v37, SOTA scan, stability logs).
- **Branches:** 213 local+remote refs; **27 branches ahead of their merge-base**
  with unique work. Largest: `origin/agent/lead-v10-20day-draft` (32 ahead,
  3 files, +517/−7), `codex/v17-q32-port-fallback` (10 ahead, 32 files,
  +1002/−81), `helper-imo2010p4-*` series (1–7 ahead each, 886–1001 behind),
  `shwty2/p06-collatz-affine` (5 ahead, 107 behind), `shwty2/p04-prize-scan`
  (1 ahead). The remaining ~186 refs are merged/ancestor or empty.
  Disposition already recorded in `research/BRANCH_DISPOSITION_V17.md`
  (173 remote heads, 26 unmerged at that date) — V19 requires a refresh, not
  a re-invention (Q-V19-9). Spike worktree `spike/lean-4-37-1` (dirty,
  `E:/HCSMATHNEW/hcsmath-spike437`) remains **preserve-untouched**.

## 4. Releases — strengths and the failures that taught them

| Release | Date (UTC) | Assets | Note |
|---|---|---|---|
| v0.7.2 | 2026-12-19 | 6 | First EXE/installer; defects F-H222 (no wheel/sdist attestation) + F-H223 (manifest `../` paths) found post-release, fixed in v0.7.3 |
| v0.7.5 | 2026-12-19 | 6 | Draft-flip job failed (`GH_REPO` unset) — fail-closed proven; published manually after API assert |
| v0.7.6–0.7.15 | 2026-12-19…23 | 7 | 3-job draft-then-publish + SBOM attested end-to-end |
| v1.0.0 | 2026-12-23 | 8 | Kernel-assured stable per V17 Phase IV |
| v2.0.0 / v2.1.0 / v2.1.1 | 2026-12-24 | 8 | Multi-agent/benchmark train, patch fixes |
| v3.0.0 | 2026-12-25 13:02 | 8 | Clean-room CAS workbench (formally_verified: False throughout) |
| v3.0.1 | 2026-12-25 13:19 | 8 | Audit-driven patch (`9d7c724`); CI 51790590120 / Packaging / Auto-Release green; `verify_release.py` + clean-clone gate passed |

Every recent release: `whl + sdist + EXE + Setup + 2×SHA256SUMS + 2×SBOM`
CycloneDX, SLSA attestations, `verify_release.py` exit 0. **Discrepancy:**
Q-V17-60 contract still says "7 attested assets" — asset-count drift is
exactly the class of error G12 exists to catch; fix in Q-V19-2.

## 5. Strengths, weaknesses, errors (severity-ordered)

**Strengths (keep, do not re-plan):**
S1 Kernel discipline is real: 0 `sorry/admit` (re-grepped), axiom allowlist,
freeze hashes, second-kernel replay; failures logged in `FAILED_APPROACHES.md`
incl. honest `blocked` rows (Erdős–Szekeres conversion chain, Q-V17-52).
S2 Release engineering is proven under failure: draft-then-publish fail-closed
(v0.7.5), attestation/SBOM/checksum verification post-release (v0.7.3+).
S3 Audit independence works: SHWTY PASS-WITH-NOTES ×4 on 2026-12-25 alone,
notes accepted into final-report requirements instead of being argued away.
S4 Honest labelling everywhere: CAS results `formally_verified: False`,
dirty-tree Lean `pending_verification`, v6.0.0 `DRAFT / NOT RELEASED`,
historical nonzero stability exit disclosed.
S5 Stdlib-only runtime, single tool registry, transport parity tests,
offline WCAG cockpit — architecture survived 3 major releases unchanged.

**Weaknesses / errors:**
- **W1 (high) Dirty-tree-as-baseline.** The largest uncommitted slice in repo
  history (+2746/−63 + 17 files) sat on `main` while STATUS/V18 described it
  in present tense. self_audit passes on dirt, so no gate forced commit-or-
  stash. → G41.
- **W2 (high) Count drift.** `CHANGELOG.md` Unreleased says **825** tests;
  self_audit says **831**; committed main is 785. V18 says 831. Three numbers,
  one repo. → G42 (single-source counts, generated not hand-typed).
- **W3 (medium) Timed-evidence debt.** Q-V17-50 (14-day) and Q-V17-57 (30-day)
  cannot complete before ~2026-01-08 / ~2026-01-24 at earliest; until then
  v6.0.0 is definitionally blocked regardless of code. Plans keep promising
  horizons as if code were the blocker. → §7 makes timed runs the critical path.
- **W4 (medium) Open audit debt.** Q-V17-8/9/10..13 (V16-A06…A11 rechecks),
  A12/A13/A14 queue receipt unconfirmed, Q-V17-53 PGP/LF-manifest finish,
  Q-V17-55 human accept/reject. All individually small, collectively they are
  the actual v6.0.0 gate. → Wave 2 queue.
- **W5 (medium) Draft-plan claims outran verification.** V18 §4 cites 2026
  SOTA (SO-RSI, daVinci-Prover, vendor majors) from search summaries — by its
  own epistemic note `claimed / unverified`. V19 adopts G35–G40 as *process*
  gates but treats every §4 factual claim as unverified until primary-source
  checked (Q-V19-11). Same for `SOTA_PRIZE_AND_REFERENCE_SCAN_2026-12-25.md`.
- **W6 (medium) Doc bloat.** `STATUS.md` 3149 lines / 205 KB append-only;
  `CHANGELOG.md` contains mis-pasted historical addenda inside the v3.0.0
  section; plan pointers must be re-derived per release. → Q-V19-3 (archive
  STATUS >30 days to `research/status_archive_2026.md`, keep head current).
- **W7 (medium) Plan proliferation.** 15 plan files; each supersession reset
  queue numbering (Q-V12→V13→V17→V18), burning orientation. → anti-churn rule.
- **W8 (low) Local clone hygiene.** Stale tags (no v2.1+/v3 tags locally),
  PATH Lean ≠ pinned Lean, system Python ≠ `.venv`. Each already bit once.
  → Q-V19-1 fetch + doctor checks (partly done in Q-V17-21).
- **W9 (low) Coverage honesty is partial.** 83% combined is measured only for
  the 3 new workbench modules (1,066 statements, 52 tests) — not repo-wide.
  V18's "≥95%" target is fine as a target, fake as a current claim. → G37 kept.
- **W10 (low) Platform roadmap ahead of demand.** WebGPU/Android/PyPI/Vercel/
  code-signing are all human-gated or unbuilt; V18 Wave 2–3 spends effort
  there before the core timed/audit gates close. → reprioritized to Waves 4–5.

## 6. Gates (consolidated — no renumbering)

**G1–G34** (V17 §1, = V12 G1–G26 + V17 G27–G34): kernel-exact, fidelity,
independent audit, exact-SHA CI, self-audit 0/0, no-fake-green, authorization
boundary, taxonomy, corpus stability, artifacts/SBOM/attestation, second
kernel, docs sync, release integrity, prize scope, self-healing ledger,
prover honesty, reproducibility, supply-chain pinning, observability,
capacity honesty, agent continuity, claim freshness, prize-trace,
formalization fidelity, eligibility honesty, attribution, slice contract,
lint, test-oracle discipline, dependency verification, transport parity,
packaging honesty, WCAG 2.2 AA offline, branch hygiene. **Unchanged.**

**G35–G40** (V18 §1): platform-parity matrix, WebGPU/Worker isolation,
coverage/mutation honesty, bounded SO-RSI diagnostics, reference copyright
hygiene (gitignored `research/references_local/`), multi-channel publish
separation. **Adopted as process gates; V18 §4 factual SOTA claims are
`claimed / unverified` per W5.**

**New in V19:**
| Gate | Requirement | Evidence |
|---|---|---|
| **G41 Commit-before-claim** | No plan/STATUS/README may describe uncommitted work as baseline. WIP >1 slice must land as its own slice-contract commit or be stashed/worktreed with a receipt. | `git status` clean at every release/plan claim; SHWTY may refuse audit of dirty trees (precedent 2026-12-25) |
| **G42 Single-source counts** | Theorem/test/version numbers in docs are generated from `self_audit.py` output or fail CI; hand-typed counts are defects. | `self_audit` JSON diffed against README/STATUS/CHANGELOG headers in CI |
| **G43 Branch-lease expiry** | `ahead>0` branches older than 30 days get an explicit disposition (`cherry-pick` / `archive-as-ref` / `delete-after-merge-base-check`) in one Lead-owned slice per quarter — never silent accumulation (213 refs today). | `research/BRANCH_DISPOSITION_*` refreshed; no deletion without Tim/Lead slice |

## 7. Roadmap & exit criteria (no date promises; timed runs are elapsed-time)

| Horizon | Definition of done (all must hold) | Blocking evidence today |
|---|---|---|
| **v3.1.0** "Consolidated workbench" | Dirty CAS/linalg/numtheory slice committed as slice(s) with contract; exact-SHA CI green incl. Lean 4.36.0 (Wave17/18 → `built_kernel_checked`); G42 counts; 23 CLI/MCP tools + 20 web tools parity re-verified; SHWTY audit of the *committed* slice PASS-WITH-NOTES-or-better | W1/W2, Lean pin |
| **v3.2.0** "Audit-debt closure" | Q-V17-8/9 closed or `blocked`×3-evidence; A12/A13/A14 receipts filed; Q-V17-53 LF-manifest + PGP finish; Q-V19-10 dependabot disposition (checkout-7.0.1 et al. pinned-tested or closed-with-reason) | W4 |
| **v4.0.0** "Proof factory hardening" | Q-V17-53 signed fidelity audit; corpus freeze window + clean rebuild + second-kernel replay; SO-RSI detectors (V18 Q-V18-18) only if Q-V19-11 primary-source check passes | W5 |
| **v5.0.0** "Prize-traceable dry-run" | Q-V17-55 human accept/reject **signed**; eligibility labels reconciled; code-signing decision recorded (signed or documented-unsigned) | human-gated |
| **v6.0.0** "Autonomous operating baseline" | Q-V17-50 final signed 14-day report incl. historical nonzero exit; Q-V17-57 final signed 30-day report with reproducible logs committed; Q-V17-60 contract amended to 8 assets and fully checked at exact tag SHA; third-party clean-room rebuild receipt | W3 (elapsed time), W4 |

External channels (PyPI OIDC, Vercel, Android APK/PWA, WebGPU) are **Wave 4+,
optional, human-gated** per G40 — they never block the horizons above, and no
horizon claim may cite them until artifacts exist and are hashed (G35).

## 8. Execution queue Q-V19-0..14 (priority order is the plan)

| ID | Work | Exit evidence | Owner |
|---|---|---|---|
| Q-V19-0 | Adopt this plan: point `AGENTS.md`/`ROADMAP.md` active-plan links to V19; mark V18 file `superseded-draft` header (do not delete) | links + self_audit green | Lead |
| Q-V19-1 | `git fetch --tags`; record local-vs-remote tag/Lean/Python doctor state in STATUS | fetch receipt; doctor `version_match` | Lead |
| Q-V19-2 | Fix count drift (W2): regenerate counts from self_audit; correct CHANGELOG 825→actual, Q-V17-60 "7 assets"→8; add G42 CI check | CI diff-check green | Lead | **done 2026-12-25:** G42 enforcement pre-existed in `self_audit.py` (README badges + data.json vs recount) with tests (42 passed); CHANGELOG 825→831 fixed in v3.1.0 commit |
| Q-V19-3 | STATUS archive prune (W6): move pre-2026-12-24 entries to `research/status_archive_2026.md`, keep head ≤ ~400 lines | self_audit + links intact | Lead |
| Q-V19-4 | Confirm SHWTY decryption receipt for A12/A13/A14 queue (issue #1); file receipt or re-issue unencrypted task text | signed receipt in issue #1 | SHWTY/Lead | **done 2026-12-25:** receipt claim 8076339359; A12/A13/A14 reports exist (2026-12-24); Lead-signed acceptance still owed under Q-V19-8 |
| Q-V19-5 | **Land the dirty workbench slice** (G41): slice contract → commit(s) → exact-SHA CI (Python 3.12+3.14, Lean 4.36.0) → SHWTY audit request. Freeze v37 + Wave17/18 only via this slice | CI run ids; `built_kernel_checked` or honest `pending` | Lead → SHWTY |
| Q-V19-6 | If Q-V19-5 CI fails on Lean 4.36.0: ≤3 evidenced attempts, then `blocked` + FAILED_APPROACHES entry (AGENTS loop rule) | ledger entries | Lead |
| Q-V19-7 | v3.1.0 release iff §7 row 1 fully green (`release_gate.py` 0, `verify_release.py` 0, 8 assets) | release receipt | Lead (R4) |
| Q-V19-8 | Close Q-V17-8/9 (A06/A07) + A12/A13/A14 findings or mark `blocked` with evidence | PGP reports in issue #1 | SHWTY (audit-only) |
| Q-V19-9 | Refresh branch disposition (G43): classify the 27 ahead-branches; cherry-pick candidates named, rest archive refs; spike worktree decision recorded | disposition file refreshed | Lead | **done 2026-12-25:** `research/BRANCH_DISPOSITION_V19.md` (208 refs, 23 unmerged remote after deletion) |
| Q-V19-10 | Dependabot disposition: test-or-close checkout-7.0.1 / cache-6.x branches with SHA pins | workflow diff + CI | Lead | **done 2026-12-25:** checkout/setup-node/upload-artifact already adopted; superseded branch deleted; cache v6.1.0 deferred post-A07 (see disposition file) |
| Q-V19-11 | Primary-source verification pass over V18 §4 + SOTA scan claims worth keeping (SO-RSI etc.); unverified items stay labelled or are dropped | dated check log in `research/` | Lead | **done (spot-check scope) 2026-12-25:** SO-RSI + daVinci-Prover verified-primary; ProofGym venue corrected (NeurIPS 2025); ProofCoder/vendor claims remain unverified — see `research/Q-V19-11_PRIMARY_SOURCE_SPOTCHECK_2026-12-25.md` |
| Q-V19-12 | Q-V17-53 finish: regenerate bundle manifest from LF blobs, PGP-sign, independence checklist (per Lead's signed queue item 4) | signed receipt | Lead+SHWTY | **LF-regeneration done 2026-12-25** (6/6 hashes, cross-checked, regression test added); **PGP signature pending** — no Lead key in session, recorded honestly in manifest note. Independence checklist filed by SHWTY (issue #1, prep only) |
| Q-V19-13 | Q-V17-55 human review packet to Tim (accept/reject signature); no submission regardless | signed human disposition | Tim (human-gated) |
| Q-V19-14 | Keep Q-V17-50/57 timed runs running untouched; prepare final-report templates that *require* the nonzero-exit disclosure + reproducible log artifacts | templates filed; runs uninterrupted | Lead | **template+interim done 2026-12-25** (`research/Q-V19-14_FINAL_REPORT_TEMPLATE_AND_INTERIM_2026-12-25.md`); runs continue untouched — finals remain elapsed-time-bound |

Deferred (post-v6.0.0 or human-triggered): Web Worker Pyodide move, WebGPU
probe, PWA manifest, Capacitor/Flet APK spike, PyPI Trusted Publisher setup,
Vercel deploy, Azure code signing — each needs its own slice contract and,
where external, explicit Tim approval (G40, AGENTS.md R4).

## 9. Human decisions needed from TimFromHCS

1. Adopt V19 as active masterplan (superseding V17 order + V18 draft)? — this
   file is inert until you say so; `AGENTS.md` still points at V17.
2. Approve landing the dirty workbench slice as v3.1.0 prep (Q-V19-5)?
3. Q-V17-55 packet: accept or reject (signature) — blocks v5.0.0 row.
4. External channels when ready: PyPI Trusted Publisher, Vercel deploy,
   code-signing purchase — each is a separate explicit yes (G40).
5. Confirm you received/read the SHWTY A12/A13/A14 queue (decryption receipt
   is open on SHWTY side, Q-V19-4).

## 10. References (all checked 2026-12-25 unless noted)

- `AGENTS.md` hard rules R1–R8 (esp. R4 standing release authorization,
  R7 ≤3 attempts → `blocked`); `AGENT_PLAN_V12.md` (gate backbone G1–G26);
  `AGENT_PLAN_V17.md` §1/§8 (G27–G34, Q-V17 queue state);
  `AGENT_PLAN_V18.md` (draft, dirty tree; G35–G40 adopted, §4 claims unverified).
- `STATUS.md` head (2026-12-25 entries), `CHANGELOG.md` Unreleased + v3.0.1,
  `FAILED_APPROACHES.md`, `research/BRANCH_DISPOSITION_V17.md`,
  `research/V6_0_0_READINESS_2026-12-25.md`, `research/contracts/v6.0.0.md`.
- GitHub (checked via `gh` 2026-12-25): releases v3.0.1/v3.0.0/v2.1.1 (8 assets
  each); PRs #2–#11; issue #1 comment thread (SHWTY PASS-WITH-NOTES reports
  8069859442, 8074697149, 8074779771, 8075238043; Lead V11 ACK + A12–A14 queue);
  Actions runs on `main` (CI/Packaging/Auto-Release success, latest
  51840190637); `git ls-remote --tags origin` (v3.0.1 = `9d7c724`).
- Local measurements this session: `git status/diff --stat` (28 files
  +2746/−63, 17 untracked), branch ahead/behind script over 213 refs,
  `self_audit.py` (535/831/3.0.1, ok 0/0), `.venv pytest` targeted (46 passed),
  `ruff` clean, Lean PATH 4.33.1 vs pin 4.36.0, author counts (500 commits).
- External SOTA cited in V18 §4 (SO-RSI, daVinci-Prover, ProofCoder/ProofGym,
  Wolfram/Mathematica 15, Maple 2026, MATLAB R2026b, Magma V2.29/30, PyPI
  OIDC, WebGPU/WGSL, Capacitor/Flet/Briefcase/Chaquopy): **not re-verified
  against primary sources in this session** — status
  `claimed / unverified`; Q-V19-11 owns verification. No URL is asserted here
  that was not already in the repo.

## 11. Explicit non-claims

No claim of solving any Millennium/Erdős prize problem; no claim of 100%
coverage (83% measured on 3 new modules); no claim of shipped PyPI/Vercel/
Android/WebGPU; no claim that dirty-tree Lean/Python is CI-verified; no claim
that v6.0.0 is imminent — its critical path is elapsed timed-run evidence
(Q-V17-50/57) plus signed audit/human dispositions, not code volume.
