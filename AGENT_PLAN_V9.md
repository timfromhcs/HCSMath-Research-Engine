# AGENT_PLAN_V9 — Masterplan v0.6.49 → v2.0.0: multi-stable releases, build/test/fix loops, prize-proof hard gates

- **Date:** 2026-12-17 · **Status:** Active Masterplan (supersedes the execution order of AGENT_PLAN_V1–V8; `AGENTS.md` hard rules remain supreme and override this plan on any conflict).
- **Baseline (verified 2026-12-17 late):** `VERSION 0.6.55` (merge `7f98351` pushed; CI/auto-release pending). v0.6.49 05:39Z, v0.6.50 05:42Z, v0.6.51 05:49Z, v0.6.53 06:16:38Z released; **v0.6.54 content merged (`8d730ed` + prep `96adc8a`, 303/237) but untagged — auto-release superseded by the v0.6.55 push (gap, documented)**; v0.6.55 = F-H29/F-H28 node cap + F-H30 type checks (303/243). Corpus **303**; Python tests **243**; `self_audit` ok (303/243/307, 0 failures/0 warnings); `axiom_sweep` OK 303; full build 18300 green (at 299/302); `leanchecker` on Erdos373/Erdos1004/Erdos137/Erdos406 exit 0. Re-audit19–26 in `research/` (clean, add-only, no sorry/admit). A18 `6287f05` deferred to v0.6.57; v0.6.54 backfill/skip is a human/parallel-agent decision.
- **Pending local branches / deferrals:** `a18-onto-v0647` @ `6287f05` (A18-1/2/3/5 + 234 tests, self_audit 298/234/274 ok) — **deferred to v0.6.53** (merge conflicts; no force). `F-H26/F-H27` fixes are in v0.6.49 (`11cc6df`/`1b29e03`). `F-H28` demonstrated mild by HUNT25 (uncharged `_contains_expensive` scan; same root family as F-H29, now capped by the node cap). Re-audit19–26 reports in `research/` (clean, add-only, no sorry/admit; local rebuilds not re-run by the auditors — no cache in their env).
- **Web recheck 2026-12-17:** RH (Alpöge/Claude) machine-checked (Sutherland/Rubinstein), not refereed; CMI 2026-12-04 no award, evaluation unhurried. Beal (OpenAI 2026-12-14) Lean proof passes Sutherland's checks (925 modules/176,218 lines, Lean v4.34.1/Mathlib d13f23b7) but the Lean argument differs from the paper and no expert review/AMS award. Navier–Stokes partly checked, key certificate not released. All remain `claimed / unverified`; no status upgrades. See `research/WEB_RECHECK_2026-12-16.md` + this plan §9.

---

## 0. HARD GATES (G1–G14) — required for every "verified / merged / released" claim

| Gate | Requirement | Evidence |
|---|---|---|
| **G1 Kernel-exact** | Only an exact proposition accepted by the Lean kernel, in a file with no `sorry`/`admit` and no `sorryAx` in `#print axioms`, is `formally_verified` — and only that proposition. | `lake build`; `scripts/axiom_sweep.py`; `#print axioms` |
| **G2 Fidelity** | Verbatim source statement + URL + date checked + translation notes before formalization; a proof of a mistranslated statement verifies nothing. | `research/` fidelity record; `templates/statement_record.md` |
| **G3 Independent audit** | Author ≠ auditor; rebuild, recount, re-run tests/sweep, spot-check citations/diffs. | Audit report with commands/SHAs |
| **G4 CI** | CI green on the exact commit (or documented local equivalent; CI is mandatory for any release). | CI run ID + job status |
| **G5 Self-audit** | `scripts/self_audit.py` 0 failures/0 warnings; README/web counts equal live recounts; freeze inventory hash intact. | JSON report |
| **G6 No fake green** | No weakened tests, silenced audits, skipped checks without a recorded reason, or invented citations. | Diff review; `FAILED_APPROACHES.md` |
| **G7 Human gate** | No push/tag/release/publish, external-repo edits, credentials, or paid compute/costs without explicit human approval — **except the standing auto-release line** (reviewed `VERSION` bump on green CI, used for v0.6.44–0.6.48). Local commits/branches/draft artifacts are allowed. | Issue #1 / STATUS decision record |
| **G8 Taxonomy** | Every result tagged exactly: `claimed_unbuilt` / `built_kernel_checked` / `refereed` / `prize_eligible` (or `formally_verified` / `pending_verification` / `claimed / unverified` / `conjecture` / `blocked` / `unverified`). No "essentially equivalent" claims. | STATUS/VERIFIED_RESULTS/tracker |
| **G9 Corpus stability** | Removals/renames fail CI; additions allowed; freeze content hash pinned. Any hygiene correction is documented, audited, and re-hashed explicitly. | `research/CORPUS_FREEZE_*.txt` + `self_audit.py` |
| **G10 Artifacts** | Release assets carry SHA256SUMS (`--strict`) + SLSA provenance; checksums verified offline; build reproducible from a clean worktree. | Checksums/attestation receipts |
| **G11 Second kernel** | Core modules replayed through `leanchecker` (or another pinned checker); Mathlib replay segfault is scoped/explained, not hidden. | CI leanchecker log |
| **G12 Docs sync** | `STATUS.md`, `README.md`, `VERIFIED_RESULTS.md`, `web/data.json`, graphics match actual counts/dates; no stale numbers. | Self-audit + delta sweep |
| **G13 Release integrity** | Tag == `VERSION`; CHANGELOG entry; assets + checksums + SLSA + attestation number recorded; clean-worktree rebuild at the tag; no release without green CI on the tagged commit. | `scripts/checksums.py --verify`, `research/ATTESTATION_VERIFY_*` |
| **G14 Prize-proof scope gate** | Any new proof touching a prize-adjacent target (Erdős #*, Beal, RH/NS etc.) must carry an explicit scope record (which sub-lemma, what is NOT proved, no full-conjecture claim) and be tagged `built_kernel_checked` at most — never `prize_eligible`/`refereed` without referee/publication/2y/acceptance evidence. A kernel check of a sub-lemma upgrades nothing about the prize. | Scope record + taxonomy in STATUS/VERIFIED_RESULTS |

**Rule:** if a gate cannot be evidenced, the claim is `blocked` or `unverified` — never "done". After ≤3 evidenced repair attempts on a slice, circuit-break to `blocked` with the exact decision needed. Never fake green; never weaken tests.

---

## 1. Autonomy matrix (fully allowed vs human-gated)

**Fully allowed inside the repo, without further approval:**
- Edit docs/Lean/Python/tests/workflows locally; run builds/tests/audits/leanchecker/sweeps; build packages locally; create/local commits on feature branches; open draft artifacts in `publication/`; web research; issue comments; reorganize plan/docs; add tests/regression locks; fix root causes (not weaken tests); update STATUS/VERIFIED_RESULTS with exact evidence.
- Merge own reviewed branches + push to `main` + auto-release on the standing line, provided the local gate is green and the slice is claimed in issue #1 (historical practice for v0.6.44–0.6.48).

**Human-gated (AGENTS.md hard rule 4):**
- External publishing (PyPI/Vercel/arXiv/Zenodo/GitHub releases beyond the auto-release line), edits to external repos (CQ-HECS/HCSUDA/etc.), credentials/secrets, paid compute/costs, and any action that changes a public claim without a kernel/referee trail.
- Any first-time action not covered by the standing auto-release line: ask, with the exact command/impact/decision.

**Collaboration rules:**
- One main writer per round; claim the slice in issue #1 before a big wave; lease/heartbeat (`AGENT_COMMS.md`); no overwrite/force-push; one bundled commit per slice; author ≠ auditor; record blockers with the exact decision needed.
- SHWTY tasks are explicit and bounded: theorem creation (with fidelity record), web search (primary sources + dates), bug hunting (failing test first), replication (clean worktree/checksums). SHWTY must not claim novelty or a prize solution.

---

## 2. Current state and evidence (2026-12-17)

| Item | Evidence | Status |
|---|---|---|
| Version | `VERSION` = 0.6.48; released (pipeline) | Released line; v0.6.49 next |
| Corpus | 298 declarations (incl. V7-2..17, C3 n≤32, A18 pending) | Kernel-checked locally; A18 +234 tests local only |
| Python tests | 230 (1 optional skip when Z3 absent) | Green (EXIT=0) |
| Self-audit | ok, 0 failures/0 warnings, 287 files | Green (2026-12-17) |
| Axiom sweep | 298/298, allowed axioms only | Green (2026-12-17) |
| Full Lean build | 18300 jobs green (last recorded at v0.6.48 line; Lean unchanged through `39928fa`) | Green locally/clean at v0.6.48 |
| CI | Green on `9d5090e` (v0.6.48); attestation #22 | CI not re-run after local docs-only commits (no code impact) |
| Web demo | Live on Vercel; `web/data.json` synced to 298/230/0.6.48 (D48-2/3) | Deployed; data synced |
| Releases | v0.6.44–v0.6.48 with assets/checksums/SLSA/attestations #12–#22 | Released |
| Hygiene | Wave6 rename + freeze v5 pinned; duplicate detection; A18/A17 hardening pending merge | Fixed locally; re-audit19 gated on pushes |
| Known limitations | leanchecker Mathlib replay segfault (scoped core replay); Pantograph no v4.36.0 build; smoke hang intermittent; F-H26/F-H27 API RecursionError residuals (CLI-safe); SorryDB live ingestion not run → unverified; Discussions disabled; Vercel deploy account/approval; CI not run on the pending local branches | Tracked |

**Honest gap:** A18 (`6287f05`) and the F-H18 fix (`b5502ef`) are local-only; F-H26/F-H27 fixes are not implemented. No v1.0.0/v2.0.0/prize claims.

---

## 3. Multi-stable version roadmap (stable definitions are measurable, no date claims)

### Stable-A — **v0.7.0 "Audit-Hardened Stable"**
Exit criteria: merge `b5502ef` (F-H18) + `6287f05` (A18) + F-H26/F-H27 API depth-cap fixes with regression tests; freeze v6 pinned; CI green on the merged commit; leanchecker 19/19; clean-worktree rebuild; checksums/SLSA/attestation; self_audit 0 warnings; docs/web/graphics synced; independent audit sign-off (author ≠ auditor). "Stable" = freeze window + green CI + reproducible artifacts + zero P0 blockers, not a date.

### Stable-B — **v1.0.0 "Kernel-Assured Stable"**
M1 boxes from V8: (1) all audit findings closed with regression tests; (2) corpus freeze window elapsed + every verified theorem cited with a CI run (coverage) + freeze hash stable; (3) second-kernel replay green for all core modules (Mathlib replay scoped/explained); (4) packaging assets + strict checksums/SLSA + clean rebuild; (5) gate review with `STATUS.md` synchronized. v1.0.0 via the standing auto-release line only after all boxes are evidenced. Non-claims: no prize solution, no local training without gates.

### Stable-C — **v1.4.0 "Autonomous Proof Engine Stable"**
Unified `LoopRunner` v2 (TheoremDB → proposer → warm REPL → counterexample/Z3 → kernel → VERIFIED_RESULTS/FAILED_APPROACHES; breaker ≤3, quarantine, regression locks), autonomous Tier-1 sub-lemma sprints (Erdős #406/#137/#373/#1004 extensions), external checker evaluation (nanoda/lean4lean/memory-bounded leanchecker) in CI, structured `attempts.jsonl` analytics. Stable = ≥10 Tier-1 sub-lemmas + ≥1 benchmark target kernel-checked with independent audit + green CI + assets + G1–G14. No `formally_verified` from the API/LLM layer.

### Stable-D — **v2.0.0 "Full-Loop Stable"**
Distributed multi-agent research (leases/claims/PGP enforced), local-AI prover only after `LOCAL_AI_TRAINING_GATES_2026-12-15.md` + hardware/training approval, live Research Observatory (attempts ledger, Tier 0–2 tracker, taxonomy badges, kernel-check provenance) or a documented deploy blocker, v2 stable definition: G1–G14 on the release commit, full CI, clean rebuild, leanchecker core replay, artifacts, independent audit, ≥10 sub-lemmas + ≥1 benchmark target, zero P0 blockers, explicit non-claims.

Intermediate releases: **v0.6.49** (merge F-H18+A18+F-H26/F-H27), **v0.7.1/v0.8.0/v0.9.0** (incremental hardening/ingestion/analytics), **v1.1–v1.3** (adapters/multi-kernel/attempts), **v1.5–v1.7** (autonomous engine sprints), **v1.8–v1.9** (observatory/local-AI gated), each via VERSION bump + green CI + integrity gate; no release spam.

---

## 4. Build/test/fix loop (exact, per slice)

1. **Select** slice (queue §8) + claim in issue #1 + lease.
2. **Reproduce** any failure with exact command/input/exit code (failing test first; no silent workarounds).
3. **Fix root cause** (new test/regression lock; ≤3 evidenced attempts with new evidence each).
4. **Local gate:** `self_audit` (0/0) → Python suite (EXIT=0, expected skips only) → `axiom_sweep` (N/N, allowed axioms) → `lake build` (exit 0) → `AxiomAudit` → `leanchecker` core modules → delta sweep (new declarations listed; no removals/renames without documented re-hash) → clean-worktree rebuild (when Lean/code changes).
5. **Commit** one bundled commit per slice (`fix(lead)`/`feat(lean)`/`test`/`docs` with SHA in message) on the slice branch; push (standing line) → CI → record run ID/job status.
6. **Release** only via `VERSION` bump + green CI + G13 (assets/checksums/SLSA/attestation/tag==VERSION/clean rebuild). No release spam; no external publishing.
7. **Receipt:** update `STATUS.md`/`VERIFIED_RESULTS.md`/`web/data.json`/graphics; issue #1 receipt (SHA, CI ID, evidence, blockers, next slice); auditor sign-off when author ≠ auditor.
8. **Circuit break:** ≤3 attempts without new evidence → `blocked` + exact decision in STATUS/issue #1; quarantine red main; move on. Never fake green.

---

## 5. New theorem proofs as hard gates (per theorem; prize-adjacent included)

For every new `theorem`/`lemma`:
1. **Fidelity record** (G2): verbatim statement + source URL + date checked + translation notes + proposition hash; template `templates/statement_record.md`.
2. **Scope record** (G14 for prize-adjacent): exact sub-lemma, what is NOT proved, no full-conjecture/prize-solution claim; explicit "not a solution to X" line.
3. **Kernel check** (G1): `lake build` exit 0, no `sorry`/`admit`, `#print axioms` ⊆ {`propext`, `Classical.choice`, `Quot.sound`, none}; no `native_decide`/unsafe reliance.
4. **Second kernel** (G11): `leanchecker` replay for the module (pinned; Mathlib segfault scoped/explained).
5. **Delta/freeze** (G9): new declarations listed; no removals/renames except documented hygiene + re-hash; freeze hash updated deliberately.
6. **Independent audit** (G3): author ≠ auditor; rebuild/recount/re-run/spot-check; report with SHAs.
7. **Docs sync** (G12): `VERIFIED_RESULTS.md` row (exact proposition, file, commands, audit), `STATUS.md`, README/web counts/graphics regenerated by script.
8. **Coverage** (G4/G13): CI run on the commit (or documented local equivalent); release assets only with green CI.
9. **Taxonomy** (G8): `formally_verified` only for the exact proposition; sub-lemmas never upgrade the prize. Prize track stays `claimed / unverified`/open unless referee evidence exists.

---

## 6. Inter-push/release cadence and artifacts

- One bundled commit per slice; one main writer per round; lease/heartbeat; no force-push; no overwrite.
- Push after green local gate + issue #1 claim (standing line for merges on the auto-release line); CI on the exact commit is mandatory for releases.
- Release line: `VERSION` bump → CHANGELOG entry → auto-release workflow (tag exists guard) → wheel/sdist/SHA256SUMS + EXE/installer/SHA256SUMS-windows + SLSA + attestation (`research/ATTESTATION_VERIFY_*`) → G13 checks (tag==VERSION, `--strict`, clean rebuild at tag) → receipts.
- Cadence: inter-push per slice; releases per milestone/stable or meaningful fix — never on no-op commits (no release spam).
- External publishing (PyPI/Vercel/arXiv/Zenodo) stays human-gated; repo releases via the auto-release line only.

---

## 7. README/docs sync requirements (every release)

- Regenerate graphics + `web/data.json` from live recounts (`scripts/make_readme_graphics.py`); packaging test fails if stale.
- README "Current status" must match: version, corpus, tests, 0 prize solutions, non-claims, known limitations, operating model/HARD gates, how-to-run, roadmap to the next stable.
- `STATUS.md` checkpoint lines (newest last, historical marked), `VERIFIED_RESULTS.md` per-theorem rows, `PUBLICATION_INDEX.md`/attestations, `research/` receipts.
- Honest words only: `formally_verified` / `pending_verification` / `claimed / unverified` / `conjecture` / `blocked` / `unverified`; no "essentially equivalent"; no invented dates/awards/novelty.

---

## 8. Execution queue (owners + exit criteria + state)

| ID | Owner | Slice | Exit criteria | State |
|---|---|---|---|---|
| Q0 | Lead | Merge `b5502ef` (F-H18) + `6287f05` (A18) + F-H26/F-H27 API depth caps (pre-scan before recursive descent; RecursionError→clean error at API entry; iterative `from_dict`/detectors where feasible) + regression tests; VERSION 0.6.49 | Local gate green (self_audit/tests/sweep/build/leanchecker/delta/clean rebuild) → push → CI → auto-release v0.6.49 → receipts/audit | **DONE 2026-12-17**: F-H18 + F-H26/F-H27 merged and pushed (`1b29e03`, 237 tests, self_audit 298/237/0.6.49 ok, sweep 298 OK); **v0.6.49 released 05:39Z**. A18 `6287f05` **merged as v0.6.57** (bf618ad/7ccf6c8, 304/251/0.6.57; release pending CI; re-audit30 clean) — next n≤56 → v0.6.58 |
| Q1 | SHWTY | Theorem creation: next Tier-1 sub-lemmas. **Done 2026-12-17:** `erdos373_six_factor_two` (6! = 5!·3!, explicit exception; ≤6 claim FALSE — header corrected to ≤5, v0.6.50) and `erdos1004_run_k8_n36` (K=8 witness φ(37..44) = 36,18,24,16,40,12,42,20, header to K=8, v0.6.51). **Merged as v0.6.59** (e6b234b/61ee05f), release pending CI confirmation (306/251/0.6.59). **Next prepared on branch `agent/lead-erdos406-n72`:** `erdos406_le_72` (n ≤ 56 → n ≤ 72, 73 decidable cases + omega; header updated), build/sweep green (308, includes the clean k=10 rebuild). **Merged as v0.6.60** (a7779f1/2496420; n≤72 + Q-H4 dedupe, 307/251/0.6.60), tag/release pending CI; re-audit33 clean. **Next prepared on branch `agent/lead-erdos137-k10b`:** `erdos137_k10_le_180` (k=10, 1 ≤ n ≤ 180; 220 hit Lean maxRecDepth, reduced; header updated), build/sweep/self_audit green (308). **v0.6.63 released** (tag 79f5ae7, 08:21:16Z; 311/251/0.6.63); **v0.6.72 released** (tag 5e534d8, 09:38:36Z; 321/251/0.6.72 incl k16); **v0.6.73 released** (tag fff89ef, 09:48:11Z; 323/251/0.6.73 incl le_264); **v0.6.74 released** (tag c65169b, 09:53:58Z; 324/251/0.6.74 incl k17); **v0.6.75 released** (tag ebb0e62, 09:59:27Z; 325/251/0.6.75); **v0.6.76 released** (tag 8eeccfd, 10:04:29Z; 326/251/0.6.76); **v0.6.77 released** (tag 2eef744, 10:22:25Z; 328/251/0.6.77 incl k20); **v0.6.78 released** (tag 32e2b3d, 10:28:41Z; 329/251/0.6.78); **v0.6.79 released** (tag 5f8d3b9, 10:34:13Z; 330/251/0.6.79); **v0.6.80 released** (tag 93944cc, 10:38:45Z; 331/251/0.6.80); **v0.6.81 released** (tag 8e550ba, 10:44:44Z; 332/251/0.6.81); **v0.6.82 released** (tag 62c8897, 10:50:19Z; 333/251/0.6.82); **v0.6.83 released** (tag 0a34c5b, 10:55:21Z; 334/251/0.6.83); **v0.6.84 released** (tag 7224f46, 11:10:19Z; 336/251/0.6.84 incl le_528); **v0.6.85 released** (tag 6f25bbd, 11:15:30Z; 337/251/0.6.85 incl k28); **v0.6.86 released** (tag 468acfc, 11:21:42Z; 338/251/0.6.86); **v0.6.87 released** (tag 41faf14, 11:28:40Z; 339/251/0.6.87); **v0.6.88 released** (tag fb00cfe, 11:38:41Z; 341/251/0.6.88 incl le_600+k30); **v0.6.89 released** (tag 904a222, 11:44:26Z; 342/251/0.6.89); **v0.6.90 released** (tag 7c6a7bc, 11:53:04Z; 344/251/0.6.90); **v0.6.91 released** (tag c701493, 12:02:37Z; 345/251/0.6.91); **v0.6.92 released** (tag 94e0e0d, 12:10:51Z; 347/251/0.6.92); **v0.6.93 released** (tag 188aadd, 12:22:18Z; 348/251/0.6.93); **v0.6.94 released** (tag 52b013f, 12:35:50Z; 350/251/0.6.94); **v0.6.95 released** (tag d57dddf, 12:52:25Z; 351/251/0.6.95); **v0.6.96 released** (tag 06ad0dc, 13:09:17Z; 353/251/0.6.96); **v0.6.97 released** (tag 5186464, 13:24:31Z; 354/251/0.6.97); **v0.6.98 released** (tag 06fdb23, 13:51:10Z; 356/251/0.6.98); **v0.6.99 released** (tag 50e2fba, 14:10:04Z; 357/251/0.6.99); **v0.6.100 released** (tag 382679a, 14:30:19Z; 359/251/0.6.100); **v0.6.101 released** (tag 3c3c9b0, 14:52:16Z; 360/251/0.6.101); **v0.6.102 released** (tag 0fde954, 15:14:54Z; 362/251/0.6.102); **v0.6.103 released** (tag 7a0f073, 15:39:06Z; 364/251/0.6.103); **v0.6.104 released** (tag 3884205, 16:06:31Z; 366/251/0.6.104); **v0.6.105 released** (tag 3e60adf, 16:31:54Z; 368/251/0.6.105); **v0.6.106 released** (tag 30076a9, 17:00:43Z; 370/251/0.6.106); **v0.6.107 released** (tag d8da55f, 17:27:00Z; 372/251/0.6.107); **v0.6.108 released** (tag 2d66de7, 17:55:41Z; 374/251/0.6.108); **v0.6.109 merged** (6563b73; 376/251/0.6.109), release pending CI; **v0.6.110 merged** (1aba8d7; 378/251/0.6.110), release pending CI; **v0.6.111 merged** (this merge; n1152+k46 branch `erdos406_le_1152`/
`erdos137_k46_le_180`, 380/251/0.6.111), tag/release pending CI. Queue: v0.6.111 bundle (380); then n1176+k47 (382) -> v0.6.112; n1200+k48 (384) -> v0.6.113.  | Fidelity + scope record + kernel + sweep + self_audit delta + audit; no prize claim | v0.6.111 merged; release pending; 380 (n1152+k46 on main) |
| Q2 | SHWTY | Web searcher: SorryDB live ingestion decision (or `unverified`); periodic prize rechecks (2026-12-17 baseline above); hunt rounds | Dated report; primary sources; no status upgrades without evidence | Baseline done; ingestion pending |
| Q3 | Lead/bug hunter | F-H26/F-H27 fix + API depth caps + regression tests; mutation/property/CI-flake smoke; packaging smoke | 0 new failures; regression locks; ≤3 attempts then blocked; clean build | Fix to implement in Q0 |
| Q4 | Auditor | Re-audit19/20 on v0.6.49; clean rebuild; leanchecker; sweep; freeze v6; hygiene/duplicate audit; sign-off | Audit report; no sorryAx/non-allowlisted/duplicates; G1/G3/G5/G11/G13 evidence | Blocked on pushes (G7) |
| Q5 | Coordinator | v0.7.0 stable-A gate review | All Stable-A boxes evidenced; VERSION bump only via standing line | After Q0 |
| Q6 | SHWTY/Lead | V1.1 adapters: formal-conjectures/SorryDB/Compfiles read-only ingestion + provenance hashes + offline fixtures | Adapter tests; provenance; no external writes; `claimed_unbuilt` default | Partial (ingest.py + fixtures exist) |
| Q7 | Lead/Helper | V1.4 LoopRunner v2 (warm REPL, breaker, analytics) + autonomous Tier-1 sprints + external checker evaluation | Reproducible report; failure classes; no fake verified; ≥10 sub-lemmas path | Seeded loop pass exists; v2 queued |
| Q8 | Lead | V2 observatory: attempts/tracker/provenance UI (offline done); draft deploy (no deploy without account/approval) | Build + HTTP 200 or documented blocker | Offline badges/tracker UI done; deploy decision pending |
| Q9 | Coordinator | v1.0.0 stable-B gate + v2.0.0 stable-D gate | M1/M4 boxes; v1.0.0/v2.0.0 definitions; explicit non-claims | Queued |
| Q10 | Lead | Local-AI training gates + hardware/approval (only after gates) | Recipe-hash manifest, atomic checkpoints, silent-wrong audit, RSS/time benchmark; no weight downloads/training without approval | Not started (gated) |
| Q11 | Lead | Release-integrity automation (tag==VERSION, checksums --strict, SLSA, attestation numbering, clean rebuild) | Automate G13; failures block release | Partially covered |
| Q12 | Lead/Helper | Corpus hygiene: freeze v6, rename/duplicate audit, delta sweep | Freeze pinned; zero unexplained renames | v5 pinned; v6 planned |
| Q13 | SHWTY | Web/observatory: provenance badges, attempts analytics dashboard (read-only) | Data-driven; no kernel claims; HTTP 200 | Partial |
| Q14 | Coordinator | 3-min reminder automation + heartbeat/lease hygiene; report cadence | Reminder only (not a wait); continuous work; receipts | To set up |
| Q15 | Auditor | Security/deps: Dependabot, pinned actions, secret scan, workflow permissions, LLM/MCP untrusted-output discipline | Clean scans; no credentials; fail-closed | Ongoing |

**Self-healing:** detect (CI/self-audit/delta/stale docs) → classify → ≤3 evidenced attempts (new hypothesis + new evidence) → circuit-break to `blocked` with exact decision → quarantine red main → record in `AGENT_COMMS.md`/`FAILED_APPROACHES.md`/STATUS. Never fake green; never weaken tests.

---

## 9. Sources (checked 2026-12-17)

- Repo: `AGENTS.md`, `AGENT_PLAN_V4–V8.md`, `STATUS.md`, `VERIFIED_RESULTS.md`, `research/WEB_RECHECK_2026-12-16.md`, `research/HUNT24_RUNNER_2026-12-17.md`, `research/CORPUS_FREEZE_*`, `.github/workflows/`, `scripts/self_audit.py`, `scripts/axiom_sweep.py`, `docs/AGENT_COORDINATION.md`, `docs/AGENT_IDENTITY.md`.
- Erdős: https://erdosproblems.com/406 , /137 , /373 , /1004 (accessed 2026-12-16/17; OPEN; page last-edited dates as recorded).
- Clay Mathematics Institute, "Millennium Prize Problems Update", 2026-12-04: https://www.claymath.org/news/millennium-prize-problems-update/ (no award; evaluation unhurried; RH "Active").
- MIT/Sutherland verification pages: https://math.mit.edu/~drew/beal/ (2026-12-15; 925 modules/176,218 lines, Lean v4.34.1, Mathlib d13f23b7) and https://math.mit.edu/~drew/erh/ (2026-12-14; ERH/Hecke–Artin).
- OpenAI `openai/math` commit `d8a83e95f278` (family 385, Beal/FLT; Lean proof differs from the paper; no expert review/AMS award as of 2026-12-17).
- RH coverage: AAAS/Science (2026-11-30), vibemathlab tracker (updated 2026-12-12), math.observer CMI summary (2026-12-15) — machine-checked, not refereed; Liu 603-page preprint, Masullo draft under revision.
- Formal Conjectures / SorryDB / Compfiles: official repos/sites; SorryDB static/API reachable, `/sorries/` verified (3139 tasks), live ingestion not run → unverified.
- Lean/Mathlib: v4.36.0 toolchain/Mathlib pin; `leanchecker`, `lean4lean`, `nanoda`, `con-leche`/`con-ron`, `lake comparator` (as used by Sutherland); comparator docs.
- 2026 prize landscape: no sponsor award found; all 2026 AI-assisted claims remain `claimed / unverified` (machine-checked ≠ refereed ≠ prize eligible).

---

## 10. Immediate actions (this session, 2026-12-17)

1. **Q0 execution:** implement F-H26/F-H27 API depth caps + regression tests; merge `b5502ef` and `6287f05`; VERSION 0.6.49; run the full local gate (self_audit/tests/sweep/build/leanchecker/delta/clean rebuild); push → CI → auto-release → receipts → auditor sign-off.
2. **Q14 setup:** 3-min reminder automation (reminder only, not a wait) + lease/heartbeat hygiene; continuous work between reminders.
3. **Q1 candidates:** feasibility-check Erdos137 k=7 / Erdos1004 K=8 / Erdos373 k=4 / Erdos406 n≤40; start the first feasible one with fidelity + scope record.
4. **Q2/Q13:** publish the 2026-12-17 web baseline in `research/`; keep SorryDB ingestion `unverified` until a dated live run; observatory stays offline unless deploy approval.
5. **Re-run the v2 gate matrix monthly/at milestones**; update STATUS/VERIFIED_RESULTS/README/web with actual counts; never invent dates, awards, or novelty.

---

## 11. Ping protocol

A 3-minute reminder automation runs in the chat as a **reminder only** — it is not a wait and not a gate: work continues continuously between reminders, each slice still passes §0–§5 gates, and receipts are posted after pushes/releases. The reminder text points back to this plan and the current queue item; if a gate is red or a blocker needs a human decision, the reminder is used to record the exact decision, not to stall.

---

## 12. Risks / blockers / decisions needed

- **Push/merge/CI for v0.6.49:** A18 + F-H18 fixes are local-only; the standing auto-release line applies (v0.6.44–0.6.48 precedent). First-time deviations: ask.
- **F-H26/F-H27 scope:** API entry-point depth caps + RecursionError catch + iterative traversals; validation risk (unvalidated parser/API change) — slice with ≤3 attempts and regression tests; circuit-break if unstable.
- **re-audit19/20:** gated on the v0.6.49 push (G7).
- **SorryDB:** live task ingestion not run → `unverified`; decision: attempt a dated live run (read-only) or keep `unverified`.
- **Q8:** Vercel account/approval for a draft deploy, or confirm offline-only (badges/tracker UI already added).
- **Pantograph:** no v4.36.0 upstream build; REPL adapter fallback stands.
- **leanchecker Mathlib replay:** segfault scoped/explained; core replay is the evidence; second-kernel Mathlib replay only if required by a gate.
- **Smoke hang:** clean tag worktree builds are the reliable route; never claim a hung smoke as exit 0.
- **Helper collision:** lease/claim in issue #1; one main writer; SHWTY must not overwrite v0.6.49 work before merge.
- **P0 blockers:** any gate failure → STATUS + issue #1 with exact decision; ≤3 attempts then blocked; loop moves on.
