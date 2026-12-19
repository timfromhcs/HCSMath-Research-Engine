# STATUS.md

Checkpoint: **2026-12-17 (v0.6.52 `10ea801`/`605b06b`: Erdos137 k=7 ≤80 + re-audit21/22 + helper queue + F2/F3 doc-sync)** — v0.6.52 MERGED on origin/main @ `605b06b` (merge `10ea801`; 301 declarations; tag/release PENDING, G7, GitHub 404). re-audit21 post-release (v0.6.51 `8aa12f9`, 05:49:29Z, CI green) and re-audit22 pre-release (v0.6.52: self_audit 301/237/0.6.52 OK, no sorry/admit, Erdos137 add-only k=7≤80) clean. F2/F3 doc-sync executed here (VERIFIED_RESULTS entries + this checkpoint + V1_GATE refresh); V9 refresh deferred to the active parallel Erdos406 WIP (branch `agent/lead-erdos406-n40`). Helper queue Q-H1/H2/H3 signed (`7796680214`); Q-H1 lead-executed. Accidental `gpg_decrypt.err` added in `10ea801` and removed in `605b06b`. A18 `6287f05` still unmerged (deferred; merge conflict, no force). No push/tag/release by this session (G7). No v1.0.0/v2.0.0/prize claims.

Checkpoint: **2026-12-16 (final V8 checkpoint; superseded 2026-12-17 by the checkpoints below)** — V8 masterplan ([AGENT_PLAN_V8.md](AGENT_PLAN_V8.md)) complete and signed off. Code HEAD `10ae85d` (V7-17 tracker UI; Lean `e1bb45f`, corpus **285** declarations, **215** Python tests, 1 skipped); docs-only receipts through `5768517`; last content receipts `bf3a072` (M1 gate matrix `72df5d3`/`4cb092b`, clean packaging rebuild `bf3a072`); current tree is docs-only (STATUS sync commits after `bf3a072`), no Lean/code changes; code HEAD `10ae85d`). Independent sign-off PASS at `a8c6564` (docs-only; audit session `ses_d7f972fffffeivl91YC9QzUemD`). Clean-tree verification: build 18300 jobs green and `self_audit` 285/215/260 at `8b7bbcb`; suite 215 OK (1 skipped, 218.9 s) and sweep 285/285 at `055a295`; docs-only deltas carry. SorryDB final: static/API reachable, `/sorries/` verified (3139 tasks); live task ingestion not run → `unverified`. Q5 packaging review: 0.6.36 wheel + EXE/installer + strict checksums OK, clean `python -m build` rebuild with strict checksums and venv smoke OK; v1.0.0 still blocked (CI/freeze/SLSA/coverage-by-CI). No push/CI/publish/deploy; human-gated Q5 CI/freeze/SLSA/coverage, Q8 (draft deploy vs. offline-only), Q9 (v2.0.0 gate), SorryDB live ingestion/mapping or `unverified`. No v1.0.0/v2.0.0/prize claims.

Checkpoint: **2026-12-17 (v0.6.48 `9d5090e`: hunt23 F-H22/F-H23/F-H24 + attestation #22; DN-1 on main `1e153da`)** — v0.6.48 released (298 declarations; base 227 tests + hunt23; F-H18 branch adds 3 → 230). origin/main `9d5090e` (attestation #22, CI green); hunt23 fixes F-H22 env-copy charges / F-H23 depth cap / F-H24 negative-sum guard in `a5b2897`; DN-1 README removal `1e153da` on main. A18 (`6287f05`) still NOT on origin/main → re-audit19 still gated (G7). F-H18 fix rebuilt on v0.6.48 as branch `agent/lead-fh18-fix` @ `b5502ef` (PP_BUDGET sub-budget; validated: i1p 144 / i2pexp-Or 287 bounded aborts, h3 completes, h1-h4 unchanged; suite 230 OK, self_audit ok, sweep 298 OK) — NOT pushed (G7), ready for v0.6.49 push/CI or merge. Helper delta48 sweep claimed on 9d5090e (7795619038). hunt24 dispositioned (research/HUNT24_RUNNER_2026-12-17.md): F-H25 addressed by F-H18 fix (p2 old TIMEOUT -> new bounded checked=144); F-H26/F-H27 confirmed API-level uncaught RecursionError (CLI clean exit3, API-unsafe; depth-300 control OK) not fixed by F-H18; fix committed (11cc6df) on branch @ 6fdfb3c and merged to origin/main @ 1b29e03 (v0.6.49 merge): parser
bracket pre-scan + iterative from_dict guard + RecursionError→ValueError at
API boundary; suite 237 OK, self_audit OK (298/237/0.6.49), g6 Not-chain
exit3 preserved; CLI deep bracket input → exit2 parse_error (documented);
v0.6.49 prep commit 6fdfb3c; no v0.6.49 tag/release yet (no tag; CI not re-checked by this session); design
`research/FH26_FH27_FIX_DESIGN_2026-12-17.md`; F-H28 not demonstrated. No v1.0.0/v2.0.0/prize claims.

Parallel WIP block SUPERSEDED by the v0.6.52 checkpoint above: the
Erdos373 n=6 WIP was merged in v0.6.50 (`0e1915d`) and v0.6.51
(`8aa12f9`); current parallel WIP = Erdos406 n≤40 (uncommitted, branch
`agent/lead-erdos406-n40`, not touched). A18 `6287f05` deferred
(v0.6.52/current; merge conflict, no force).

Checkpoint: **2026-12-17 (v0.6.47 `f62e975`/`47426e4` + delta46 + hunt22 Runner rounds 1–3 + F-H18 design)** — v0.6.47 released (298 declarations / 226 tests; F-H17 `2535ce8`; attestation #21; 6 release assets; A18 NOT included). origin/main moved to `47426e4` (delta47 D47-1..3 fixes, CI 49974778355 green); my local receipts rebased onto it. Prepared A18 merge `6287f05` (on `75ee875`, branch `a18-onto-v0647`): A18-1/2/3/5 + 234 tests, self_audit 298/234/274 ok, suite 234 OK — local, NOT pushed (human gate G7); re-audit19 blocked on that push (A18 still not on origin/main). delta46 sweep consistent (0.6.47/298/226); D47-1..3 fixed on `47426e4`; disposition `research/DELTA46_REPORT_DISPOSITION_2026-12-17.md`. hunt22 Runner rounds 1–3 on `f62e975`: F-H18 CONFIRMED (Prime bound 1000 TIMEOUT; Powerful cheap-number i2p2 was a static-charge abort (not underweight); genuine evidence i2pexp-Or old hang → new bounded checked=287 (fixed b5502ef); controls fast; small prime 2^31−1 seconds-scale; helper i2 invalid premise — P not powerful — replaced); F-H19 NOT reproduced as a timeout (exponent-cap preempt / fast x=0 counterexample / charged Mul abort checked=6); F-H20 k1/k2 CLI argv limit (WinError 206, >32k chars); l1/l2 early F-H7 warning aborts checked=5/102 (fail-closed, no false closure). F-H18 fix IMPLEMENTED on branch agent/lead-fh18-fix @ `b5502ef` (v0.6.48 base): PP_BUDGET sub-budget, validated (i1p 144 / i2pexp-Or 287 bounded, h3 completes, h1-h4 unchanged; suite 230 OK); supersedes design note `research/FH18_FIX_DESIGN_2026-12-17.md`. Receipts `research/HUNT22_RUNNER_2026-12-17.md`, `research/DELTA46_REPORT_DISPOSITION_2026-12-17.md`, `research/FH18_FIX_DESIGN_2026-12-17.md`; acks 7794996459 (delta46), 7795100990 (ack10 re-post, supersedes BADSIG 7795074762), 7795057650 claim acknowledged. self_audit 298/226/285 ok. No code change this slice. No v1.0.0/v2.0.0/prize claims.

Checkpoint: **2026-12-17 (v0.6.46 `1454cf3`: hunt20 F-H16 work caps)** — release v0.6.46 (298 declarations, 225 tests; code `353234c`, prep `2ac616a`, merge `1454cf3`, branch CI 49969734387 green; attestation #20 not yet recorded). Includes hunt20 F-H16 caps (Mul bit-length, Prime/Powerful 40-bit input, expensive Sum body range>1000, search env cap 2M, RecursionError→exit3 `recursion_limit`) plus `7f00e13`/`5691dfc` A17-4/follow-ups. Clean clone at v0.6.46: self_audit 298/225/272 ok, suite 225 OK (1 skipped); sweep 298/build carry (Lean unchanged). Delta45/re-audit18 dispositioned in `research/DELTA45_A18_DISPOSITION_2026-12-17.md`; D45-4 refuted (6 release assets per tag). Human-gated: A18-1/2/3/5 fixes, Q8/Q9/SorryDB, v1.0.0; no push/publish by this session beyond the existing pipeline.

Checkpoint: **2026-12-17 (v0.6.44: re-audit16 + hunt19/F-H15)** — previous release
v0.6.44 (298 declarations, 220 tests); receipts #12–#18 in
`research/ATTESTATION_VERIFY_2026-12-15.md`. Freeze v5 (298 pinned) in
v0.6.42; hunt18 F-H13/F-H14 in v0.6.43; re-audit16 residuals in v0.6.44.
Previous: **2026-12-17 (v0.6.40: re-audit14 + hunt17/F-H12)** — release
v0.6.40 (298/217); receipts #12/#13/#14. Hunt16 fixes in v0.6.39;
re-audit14 A14-2..A14-6 in v0.6.40; hunt17 F-H12 in v0.6.41.
Previous: **2026-12-17 (C3 Erdős #406 n≤32)** — candidate C3 done locally:
`erdos406_le_32` + `pow2_21..32_has_digit2` kernel-checked (axioms clean,
298 declarations, 215 tests); CI/merge/release follow in this slice.
Previous: **2026-12-17 (hunt15 + re-audit13)** — Helper hunt round 15 and
re-audit round 13 merged; Lead Runner executed all 6 hunt15 targets
(fidelity_ok, `research/HUNT15_REAUDIT13_LEAD_2026-12-17.md`). A13-1..A13-4
fixed: extractor `end` top-suffix/kind fail-closed, both exists polarities
named (F-H8+F-H11), `⟨⟩` proof-terminator depth, regression tests.
`self_audit` corpus freeze still matches. The Lead branch was pushed,
CI-verified, merged to main, and released as **v0.6.37** (2026-12-17;
SLSA verify receipt #11 in `research/ATTESTATION_VERIFY_2026-12-15.md`;
release assets wheel/sdist/SHA256SUMS + EXE/installer/SHA256SUMS-windows,
release-wheel attestation honestly noted there). C3 slice released as
v0.6.38 follow-up in the same pipeline.

Checkpoint: **2026-12-17 (v0.6.43+ / `60f6a87`, re-audit16)** — HEAD `60f6a87` on `agent/lead-a16-fixes` (1 commit after attestation #17 `079d2d0`): re-audit16 A16-1..A16-5 residuals fixed (freeze-scan failures recorded, ingest URL/date validation, attempts UTF-8/validation, bounded-closed labelling, semantics tests), with `research/REAUDIT16_LEAD_2026-12-17.md`; base `079d2d0` v0.6.43, freeze v5 298-pin at `93def71` (A15-2 re-hash `a1453caaca8a8e74b2dc5164373ec039ce3896f29b1085b717ad032c854e185b`), A15-5 depth tests, hunt18 at `4f7256f`. Local: build 18300 green, suite 220 OK (1 skipped, 80.4 s, exit 0), sweep OK 298/298, self_audit 298/220/277 ok; leanchecker 19/19 replay at `441cc8d` (Lean unchanged through `60f6a87`) running; CI 49961840337 green for v0.6.43; tag `v0.6.43` at `4f7256f`; attestation #17 at `079d2d0`. Earlier 285/215/f5a4ed2 receipts are historical and superseded by this line.

Checkpoint: **2026-12-17 (v0.6.44 / `0040299`, attestation #18)** — HEAD
`0040299` on main (1 commit after `c545a6b`, v0.6.44 prep/merge,
CI 49963472620 green; tag `v0.6.44` at `0040299`): attestation #18
docs-only. Clean-tree verification: build 18300 green, self_audit
298/220/269 clean, sweep OK 298/298, suite 220 OK (1 skipped, 121.6 s,
exit 0); leanchecker 19/19 replay at `441cc8d` (Lean unchanged through
`0040299`) completed FAILED empty; working-tree self_audit 298/220/277
ok. Earlier 285/215/f5a4ed2/60f6a87 receipts are historical and
superseded by this line.

Checkpoint: **2026-12-17 (v0.6.45 `d91a899` + follow-up `5691dfc`)** —
v0.6.45 released at merge `d91a899` (prep `8af7d02`, CI
49966839124 green, attestation #19 `a45515e`), including `7f00e13`
(hunt19 F-H15 e1/e2/s4 + re-audit17 A17-1..A17-5 + D43 docs; suite
222 OK, self_audit 298/222/278 ok, build 18300/sweep 298 carry).
Follow-up `5691dfc` (local, not pushed): A17-4 unreadable Lean now an
explicit freeze-scan failure (`_scan_current_theorems`, first hash kept
on duplicate) + regression test; README/web counts 223;
self_audit 298/223/279 ok, suite 223 OK (1 skipped, 88.1 s, exit 0).
Lean unchanged (build/sweep carry). Human decision needed: include
`5691dfc`/`79423fc`/`6d96c8e` in the next release prep/push (G4/G7) or
keep them local-only; no push by this session. Earlier 285/215/
f5a4ed2/60f6a87/0040299 receipts are historical and superseded by this
line.

Checkpoint: **2026-12-17 (A18 fixes `ff7d69c`, branch
`agent/lead-a18-fixes`)** — re-audit18 A18-1/2/3/5 fixed in `ff7d69c`
(ingest provenance: credentials/port/label validation, line=0 dropped;
attempts: complete typed records, outcome enum, required depth, unreadable
log absent-not-corrupt; pipeline: non-dict/non-str/bool-id guards).
Suite 233 OK (1 skipped, 91.1 s, exit 0), self_audit 298/233/282 ok,
sweep OK 298; web/py mirrors and README/web counts 233 synced. Clean
clone at `c710874`: self_audit 298/233/273, suite 233 OK (1 skipped,
18.4 s). Branch local, ahead 2 of main `4742cc0` (attestation #20 for
v0.6.46); not pushed/released, CI/clean release pending. A18-4 fixed in
`5691dfc` (v0.6.46). Earlier receipts are historical and superseded by
this line.

## Wave status

| Wave | Scope | Status |
|---|---|---|
| 1 | Discovery | Done: 36 public repos audited, CQ-HECS/HCScrypt/HCSUDA audited, research/DISCOVERY_AUDIT.md |
| 2 | Lean foundation, Python engine, docs, CI | Done locally: Python 39/39 tests pass, Lean core 13 theorems kernel-checked, loop_once runs |
| 3 | Build/test/fix | Done locally (above); Mathlib build pending CI |
| 4 | Publication | Initial public repo creation + snapshot push attempted 2026-12-15 (Tim authorized); result recorded in PUBLICATION_INDEX.md |
| 3+ | See [ROADMAP.md](ROADMAP.md) | Not started |

Note (2026-12-15T14:20Z): the table above is the Wave-2 snapshot.
Current evidence is the checkpoint at the top of this file and the
"Checkpoint 2026-12-15T16:50Z" section at the end (v0.6.3+, corpus
201). The "Lead expansion + v0.3.0" section below is historical.

## Verified so far

- 13 elementary core-Lean theorems (`lean/HCSMath/Basic.lean`)
  kernel-checked locally 2026-12-15 with Lean 4.36.0, axiom audit
  clean (no `sorryAx`). Details + exact commands:
  [VERIFIED_RESULTS.md](VERIFIED_RESULTS.md). No novelty claimed.
- Mathlib-dependent theorems: `pending_verification` (no local
  Mathlib build in Wave 2; CI will run `lake exe cache get` +
  `lake build`).

## Integration receipt 2026-12-16 (V7-2..9 + hygiene)
- V7-2..9 additions (Erdos406/137/373/1004, Sidon, GreenAdditive,
  BealBounds) are kernel-checked; full `lake build` 18300 jobs green;
  corpus 281 declarations.
- New `scripts/axiom_sweep.py` sweeps all 281 `#print axioms` entries;
  OK with only `propext`/`Classical.choice`/`Quot.sound` (or none), and
  now rejects duplicate qualified names, missing declarations, and
  non-allowlisted axioms.
- `Wave6.lean` duplicate `HCSMath.dvd_add_nat` renamed
  `HCSMath.dvd_add_nat_wave6` (new statement hash; freeze entry and
  pinned freeze hash updated; old name resolves to Wave5's theorem).
  Self-audit green: 281/206, 0 failures/0 warnings.
- Python 206 tests OK (1 skipped, optional Z3 absent).
- CI workflow extended: leanchecker now includes the seven new core
  modules; a full axiom sweep step was added. Both are verified locally.
- Clean-worktree rebuild at HEAD `987a86a` succeeded after a cache
  refresh (18300 jobs, 143 s, including MathlibExamples/Imo2010P4/
  Imo2010P4Complex); `scripts/axiom_sweep.py` → 281/281,
  `scripts/self_audit.py` → 281/206, and the full Python suite → 206 OK
  (135 s, 1 skipped) in the clean worktree. The first attempt at
  `d3a668a` hit a missing `NormLeOne.olean.private` (cache gap);
  `lake exe cache get` re-fetched 9117 files and the retry passed.
  Rerun after dependency/cache changes.
- Seeded autonomous loop: `python scripts/loop_once.py --research --bound 20` → SELECT/COUNTEREXAMPLE/VERIFY ok, exit 0 (attempt log in temp); full autonomous sprints/CI integration queued.
- Third full Python suite run: 214 tests OK (1 skipped; 84–135 s depending on run) — fuzz + offline fixture suites added; flake/regression check.
- Observatory HTTP smoke: `GET /` → 200 (11475 B); `GET /attempts/summary` → 200 with one seeded record (total 1, closed 1, close_rate 1.0). `AxiomAudit` exits 0 with only standard axioms.
- Packaging Q3: wheel `hcsmath-0.6.36-py3-none-any.whl` built, installed in a clean temp venv, `hcsmath translate "n equals n"` exit 0. Found/fixed: `translate` with an implication crashed under Windows cp1252 (`UnicodeEncodeError` on `→`, exit 1); fixed in `987a86a` with `_cli_safe` ASCII fallback + `tests/test_cli_encoding.py` (3 tests). Post-fix wheel install + `translate "n equals n implies n equals 0"` exit 0 (ASCII `(n = n) -> (n = 0)`).
- V7-12: new `erdos373_example_10_three_factor` (`10! = 7!·5!·3!`) in `lean/HCSMath/Erdos373.lean`; `lake build HCSMath.Erdos373` + full `lake build` green; corpus 281; self_audit 281/206/265; sweep 281/281; full Python suite 206 OK (86 s, 1 skipped).
- V7-13: `erdos137_k5_le_20` (k=5, n≤20) and `erdos1004_run_k6_n16` (K=6 witness n=16) kernel-checked; Erdos137 header corrected to k=3≤30/k=4≤12/k=5≤20, Erdos1004 header updated to K=6 n=16. Seeded fuzz (`tests/test_fuzz.py`, 3 tests) and offline fixture suite (`tests/fixtures/*.json` + `tests/test_fixtures.py`, 5 tests) added; full suite 214 OK (1 skipped); self_audit 283/214/269; sweep 283/283; full `lake build` 18300 green.
- V7-13 gate at commit `6b5f9c6`: clean worktree rebuild 18300 jobs green (49 s warm incremental; cold clean at `987a86a` was 143 s), sweep 283/283, self_audit 283/214/260, full suite 214 OK (118 s) in the clean tree; leanchecker 19/19 EXIT=0 at `6b5f9c6`; `AxiomAudit` exit 0 (allowed axioms only); sorry/admit grep clean (exit 1 = no matches).
- V7-14: `erdos137_k6_le_50` (6 consecutive products, n ≤ 50, all non-powerful) and `erdos1004_run_k7_n16` (K=7 witness n=16) kernel-checked; headers updated (k=6≤50; K=7 n=16). Full `lake build` 18300 green; sweep 285/285; self_audit 285/214/268 in the working tree (clean build-less tree 260; working-tree counts can vary with ignored build artifacts); full suite 214 OK. Clean rebuild at `e1bb45f` after cache re-fetch: 18300 jobs green (294 s), sweep 285/285, self_audit 285/214/260, full suite 214 OK (157 s); leanchecker **19/19 EXIT=0** at `e1bb45f` in the clean tree (lc4); main tree 19/19 at `6b5f9c6`, V7-14 modules exit 0 individually.
- V7-15: offline Trust/Provenance badges added to `web/index.html` (data-driven from `data.json`: 285 declarations, 215 tests, external=conjecture only, no sorryAx); no Lean change, no deploy. Full suite 215 OK (1 skipped, 317 s under concurrent load); self_audit 285/215/269 (working; 268 clean archive, 260 clean worktree); sweep 285/285 (Lean e1bb45f). Q8 draft deploy remains decision-pending (Vercel account/approval).
- V7-16: `/attempts/tracker` endpoint (`attempts.summarize_tracker` + `api.attempts_tracker` + GET route) and a tracker test added; web/py copies synced; `.gitignore` now covers `lean/.axiom_sweep*/`; full suite 215 OK (1 skipped), self_audit 285/215/269 (working; 268 clean archive, 260 clean worktree), sweep 285/285; no Lean change, no deploy.
- V7-17: attempts tracker UI added to `web/index.html` (button fetches `/attempts/tracker`, renders JSON, graceful fallback to start the local API; note closed != kernel-verified); packaging test assertion added; suite 215 OK (1 skipped, 209 s), self_audit 285/215/269 (working; 268 clean archive, 260 clean worktree), sweep 285/285; no Lean change, no deploy.
- Not yet done: push/tag/release/publish (human gate); CI run for the exact V7 commit (requires push or human dispatch); v1.0.0 claim (CI green + freeze window + SLSA/coverage-by-CI; local packaging assets present: 0.6.36 wheel, EXE/installer, strict checksums); local-AI/observatory milestones (see AGENT_PLAN_V8.md); Q8 draft deploy queued (blocked without Vercel account/approval); Q9 v2.0.0 wave queued; SorryDB live ingestion/mapping (or keep unverified). Q3 dedicated mutation/property/CI-flake smoke is closed: at `c588149`/`1b6d885` (docs-only) 30/30 OK in 3.2 s, exit 0; full suite 215 OK (1 skipped; 5 green runs at 84–236 s). Q0 clean rebuild/leanchecker receipt at `e1bb45f` is recorded (clean rebuild 18300 green; sweep 285/285; self_audit 285/214/260; suite 214 OK; leanchecker 19/19 EXIT=0 clean) — see Q4/VERIFIED_RESULTS.

## Environment (Wave 2 check, 2026-12-15)

- Initially no `lean`/`lake`/`elan` on the VM. Installed elan 4.5.0
  via the official script into `~/.elan` with default toolchain
  `leanprover/lean4:v4.36.0` (Lean 4.36.0, commit
  `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`; Lake 5.0.0-src).
  v4.36.0 was the latest stable Lean release found by web search on
  2026-12-15 (released 2026-11-16).
- Python 3.12.3 on the VM; CI pins Python 3.12.

## Blockers / open decisions

1. **Mathlib pin unverified locally.** `lean/lakefile.toml` pins
   Mathlib `v4.36.0` to match `lean-toolchain`
   `leanprover/lean4:v4.36.0`. The tag pairing was not verified by a
   local clone/build (deliberately heavy; left to CI). If CI fails on
   the pin, align `rev` + `lean-toolchain` to a matched pair from the
   Mathlib tags page and re-run.
2. **CI on the local-only V7 branch/exact commit never run.** Workflows are written but no push is authorized for that branch/commit, so Python/Lean/audit jobs have no CI evidence. Local evidence only: Lean core check + axiom audit (above).
3. **License MIT final** (decided 2026-12-15 under TimFromHCS endless-work authorization).
4. **No tag/release/Zenodo/preprint** in this wave; `release.yml` is manual-dispatch-only by design.
5. **Push/merge/CI on the exact V7 commit not authorized.** Final local HEAD `10ae85d` (Lean `e1bb45f`, includes V7-17 web/test) is green: full build 18300 jobs, sweep 285/285, self_audit 285/215/269 working (268 clean archive, 260 clean worktree), 215 tests OK (235 s clean), clean leanchecker 19/19 EXIT=0 (lc4), clean rebuild/sweep/self_audit/tests green, AxiomAudit clean, no sorry/admit. Decision needed: authorize push/merge + one CI run on that commit (or `10ae85d`); otherwise G4/G7 stay open and v1.0.0 cannot be claimed. Prior `707287b` (sign-off by audit session ses_d7fc7e50dffeCT0UM0qpsureOF), `079b39f`, `858d4fb`, `6b5f9c6`, `0d3a5ea` and 283-214/214 receipts are historical.
6. **Q8 observatory: offline badges done, draft deploy decision.** Offline Trust/Provenance badges added to `web/index.html` (data-driven, no Lean change, no deploy). HTTP smoke green (`/` 200, `/attempts/summary` 200). Decision needed: (a) provide Vercel account/approval for a draft deploy, or (b) confirm offline-only (no deploy).

## Decisions needed from TimFromHCS

- Confirm CI result / Mathlib pin after first run.
- Confirm Wave 3 target selection from [OPEN_PROBLEMS.md](OPEN_PROBLEMS.md).
- Authorize push/merge + one CI run on final local HEAD `10ae85d` (Q5/G4/G7); sign-off at `a8c6564` (docs-only) is PASS, final clean-tree suite at `5582916` is 215 OK (223 s).
- Choose Q8: Vercel account/approval for draft deploy, or confirm offline-only badges (already added; no deploy).
- Decide Q9: authorize a v2.0.0 wave (≥10 Tier-1 sub-lemmas, benchmark target, audit, assets) or leave it queued.
- Decide SorryDB: perform live task ingestion/mapping, or keep task-level `unverified` (endpoint/schema verified).

## Publication attempt 2026-12-15 (Wave 4)

- `timfromhcs/HCSMath-Research-Engine` did not exist (public API 404).
- GitHub MCP `create_repository` (public, autoInit=false) was approved
  but failed: `403 Resource not accessible by integration` — the Muse
  GitHub App installation cannot create repositories.
- Local repo is push-ready: initial commit `68615ae`, 51 files, clean tree.
- Next step (Tim): create empty public repo `HCSMath-Research-Engine`
  at https://github.com/new (no README/license init), add it to the
  Muse GitHub App installation repository selection, then the snapshot
  push can run. No tag/release/Zenodo/preprint in this wave.

## Publication push attempt 2026-12-15T11:48:24Z
- Repo https://github.com/timfromhcs/HCSMath-Research-Engine public, confirmed empty (branches [], commits 409 empty).
- Snapshot push (61 files, main) approved but failed twice: `403 Resource not accessible by integration` on POST git/trees — Muse GitHub App has no write access to this new repo (not in App repository selection).
- Side effect of initialization: remote main now has Initial commit c6e36f26a64b5d0b688a5641ddac92e516190dca with empty README.md. No snapshot files pushed, no sync record advanced.
- Next: Tim adds HCSMath-Research-Engine to Muse GitHub App repository selection, then re-run snapshot push (README replacement intended). CI cannot run until push succeeds.

## Publication push 2026-12-15T11:51:51Z — SUCCESS (59/61 files)

- TimFromHCS confirmed Muse GitHub App access to all repositories
  2026-12-15 12:49 CET. Snapshot push to
  https://github.com/timfromhcs/HCSMath-Research-Engine (main) succeeded:
  commit `dc118a2e7e662828d144ac6716217328962d3d76`
  (59 files), preceded by README commit
  `e97ff989c404c34cc0611d5f527043a887c80e87` and STATUS commit
  `f9c16914444934c9f059ee828e51db87e74078da` during diagnosis.
- Root cause of earlier 403s identified: `.github/workflows/ci.yml`
  and `.github/workflows/release.yml` cannot be pushed by the Muse
  GitHub App integration (`403 Resource not accessible by integration`
  on POST git/trees when workflow files are included; identical push
  without them succeeds). The App lacks the `workflows` permission.
  Both workflow files remain local-only until TimFromHCS adds them
  via the GitHub web UI or grants the App workflows permission.
- CI status: no workflow files on remote main, therefore no CI runs
  yet. Mathlib pin remains `pending_verification` until CI runs.

## Auto-release + GitHub write 2026-12-15

- CI GREEN: run 49534107621 success (Python, Lean/Mathlib build,
  sorry/admit audit), Mathlib v4.36.0 pin verified by CI lake build.
- Workflows ci.yml/release.yml added via web UI (bccf812, 8c6506a).
- custom.github-write connector verified as timfromhcs (repo+workflow
  scopes present); standard write route from now on, including
  .github/workflows/*.
- Auto-release system: VERSION, CHANGELOG.md, scripts/auto_release.py,
  .github/workflows/auto-release.yml. Release line v0.1.0 foundation,
  v0.1.x patches, v0.2.0 next wave, v1.0.0 only Mathlib CI green +
  stable corpus. Release only on new VERSION tag + CI success.
- Wave6: +12 core theorems kernel-checked locally, core total 45,
  plus 4 MathlibExamples CI-built. Python 64/64 tests local.
- Endless cron hcsmath-endless-loop every 4h continues; auto-release
  and GitHub-write are standard.
- First auto-release CREATED by workflow: v0.1.0
  https://github.com/timfromhcs/HCSMath-Research-Engine/releases/tag/v0.1.0
  published 2026-12-15T12:01:31Z after CI success on main.

## Wave 7 2026-12-15T12:05:40Z
- Concurrency hardening: ci.yml group ci-ref cancel-in-progress,
  auto-release.yml group auto-release-main queued (no parallel
  releases). Bundled pushes: one commit per loop round.
- Mathlib axiom readout from CI log (run 49534107621, job
  152505765848): prime_two/three/five [propext, Classical.choice,
  Quot.sound], even_add_even [propext], no placeholder axiom.
  4 Mathlib theorems formally_verified.
- Wave7: +14 core theorems kernel-checked, core total 59,
  +4 Mathlib = 63 formally verified. Python 69/69.
- Translator >=/> canonicalisation. VERSION 0.1.1, artifact
  HCSMATH-2026-0004. Endless loop every 3 minutes.

## Wave 8 2026-12-15T12:10:14Z
- Wave7 CI 49536186078 success, auto-release v0.1.1 published
  2026-12-15T12:08:17Z.
- Wave8: +12 core theorems kernel-checked (71 core, 75 total
  formally verified), Python 69/69, artifact HCSMATH-2026-0005,
  VERSION 0.1.2.

## Wave 9 2026-12-15T12:13:02Z
- Wave9: +12 core theorems kernel-checked (83 core, 87 total
  formally verified), Python 69/69, artifact HCSMATH-2026-0006.
- VERSION unchanged 0.1.2 (no release spam); Wave8 CI
  49536895886 was pending at slice start.

## Wave 10 2026-12-15T12:17:28Z
- Wave10: +12 core theorems kernel-checked (95 core, 99 total
  formally verified), Python 69/69, artifact HCSMATH-2026-0007.
- VERSION unchanged 0.1.2 (no release spam); Wave9 CI
  49537563843 was in_progress at slice start.

## Wave 11 2026-12-15T12:20:50Z
- Wave11: +12 core theorems kernel-checked (107 core, 111 total
  formally verified, 100-corpus milestone), Python 69/69,
  artifact HCSMATH-2026-0008, VERSION 0.1.3 (milestone release
  via auto-release after CI green).
- Wave9 CI 49537563843 success; Wave10 CI 49538318996 was
  in_progress at slice start.

## Wave 12 2026-12-15T12:24:57Z
- Wave12: +12 core theorems kernel-checked (119 core, 123 total
  formally verified), Python 69/69, artifact HCSMATH-2026-0009.
- VERSION unchanged 0.1.3 (no release spam); Wave11 CI
  49538940014 was in_progress at slice start, v0.1.3 auto-release
  pending its green CI. Wave10 CI 49538318996 success.

## Wave 13 2026-12-15T12:28:07Z
- Wave13: +12 core theorems kernel-checked (131 core, 135 total
  formally verified), Python 69/69, artifact HCSMATH-2026-0010.
- VERSION unchanged 0.1.3 (no release spam); v0.1.3 auto-release
  published 2026-12-15T12:24:08Z after Wave11 CI success.
  Wave12 CI 49539635011 was in_progress at slice start.

## Wave 14 / v0.2.0 2026-12-15T12:30:13Z
- Direction: big problems first, then build out, then prove, with
  graphics, proof explanations, neutral Gegenprofil without oracle.
- research/BIG_PROBLEMS_2026-12-15.md; docs/graphics/*.svg;
  docs/proofs/WAVE14_EXPLAINED.md; src/hcsmath/adversarial.py.
- Wave14 +12 kernel-checked (143 core, 147 total formally verified),
  incl. Collatz/Goldbach/Twin/Beal partial lemmas, not solutions.
  Lean exit 0, axiom audit clean (propext/Quot.sound or none).
- Python 77/77. VERSION 0.2.0, artifact HCSMATH-2026-0011.

## Wave 15 2026-12-15T12:34:39Z
- Wave15: +12 kernel-checked (155 core, 159 total formally verified),
  deeper big-problem finite checks + adversarial traps 91/221,
  bounded Beal box, primeCheck15 no-divisor soundness.
- Python 79/79 (bounded_counterexample_search, absence != proof),
  graphics corpus W15=159, docs/proofs/WAVE15_EXPLAINED.md.
- Artifact HCSMATH-2026-0012. VERSION unchanged 0.2.0 (no release spam).

## Lead expansion + v0.3.0 (2026-12-15, merged to main) — HISTORICAL, superseded by the 16:50Z v0.6.3+ checkpoint above (present-tense statements below describe v0.3.0-era state, NOT current state)
- v0.3.0 released 2026-12-15T13:06:21Z (auto-release after green CI
  49546546596; tag+release verified via API).
- Surfaces: embedded GUI (GET /), versioned tool registry behind
  HTTP/CLI/MCP stdio (spec 2025-11-25), kernel/axiom evidence tools,
  REPL adapter + pinned CI smoke (REPL @1b9fdf8, toolchain v4.36.0).
- Packaging: pyproject wheel, Windows EXE + Inno installer built
  and smoke-tested locally (scripts/build_packaging.ps1); CI
  packaging workflow builds artifacts only, nothing published.
- Web: static demo v2 with real engine via pinned Pyodide
  (web/, v314.0.8) — NOT deployed (needs Tim's Vercel account).
- AM-GM family in lean/HCSMath/AmGm.lean, all kernel-verified with
  clean axiom audits: squared/ratio/product/reciprocal AM-GM,
  HM-GM-AM chain, Titu n=2/n=3, Nesbitt, Cauchy-Schwarz n=2/n=3,
  AM-GM equality case, RMS-AM. Corpus total 190 declarations.
- Helper (shwty): power-of-point identity proved+merged;
  k,l,m formula slice in progress on agent/helper-imo2010p4-formulas
  (one unsolved goal at last CI, author fixing).
- Python tests: 169 methods (unittest + Hypothesis + mutations +
  MCP/UI/packaging contracts), green on Ubuntu and Windows CI.
- Blockers:
  1. Vercel deploy: needs Tim's account/approval (web/ is ready).
  2. GitHub Discussions disabled (has_discussions=false):
     Tim enables in Settings; issue #1 is the channel until then.
  3. Pantograph deferred: no upstream build for Lean v4.36.0
     (max v4.35.0) — see research/REPL_PANTOGRAPH_SPIKE_2026-12-15.md.
  4. Imo2010P4 full proof open (complex route in progress);
     statement-only formalizations are NOT verified results.

## Checkpoint 2026-12-15T16:50Z — v0.6.3, Vercel live, release assets complete — HISTORICAL (superseded by the top-of-file checkpoint; counts below describe v0.6.3-era state)

- Released: v0.6.1 (16:26Z), v0.6.2 (16:38Z), v0.6.3 (16:49Z), each
  auto-release after green main CI; v0.6.2/v0.6.3 verified with full
  assets (wheel, sdist, HCSMath.exe, HCSMath-Setup.exe,
  SHA256SUMS-wheel/windows) built locally, EXE smoke exit 0,
  checksums verified offline (`scripts/checksums.py --verify`).
- Corpus: 201 kernel-checked declarations (bridge slice 1: +11 in
  Imo2010P4Bridge.lean, conditional assembly modulo the open
  Imo2010P4BridgeInterior sub-lemma — NOT proved). Tests: 175 green.
- Web demo DEPLOYED on Vercel (project hcsmediacorp/web, production;
  static config web/vercel.json; live data.json = 201/175/v0.6.3,
  HTTP 200 verified 2026-12-15). Browser has no kernel: demo can
  explore/search, never verify.
- Local Lead machine: elan + Lean/Mathlib v4.36.0 cache installed
  (9117 oleans), Vulkan SDK 1.4.363 + vulkaninfo (Quadro P400,
  driver 582.78; receipt research/VULKAN_CAPS_2026-12-15.md),
  PyInstaller/build/Inno Setup 6.7.3, Vercel CLI 69.2.0 (timfromhcs).
- Helper backlog items 3-9 delivered/merged (hunt round 1 + Lead
  translator fixes F-H1..H3, Beal audit, Erdos #595 re-check,
  comparator evaluation, Local-AI gates, GUI campaign spec built).
  Helper next: bridge interior (priority), hunt round 2, auditor
  pass incl. checksums.py, self-sweep (signed report 7742343282).
- v1.0.0 gate (PLAN V6 §1): Mathlib CI green, self-audit green,
  leanchecker core replay, artifact checksums, web deploy — done.
  Open: corpus-stability window, Imo2010P4 bridge decision
  (proved via interior+final implication, or explicitly descoped).
- Blockers unchanged: GitHub Discussions disabled (Tim, Settings);
  Pantograph no v4.36.0 build upstream.

## Checkpoint 2026-12-17 (v0.6.49/v0.6.50 releases, Q0/Q1, AGENT_PLAN_V9) — CURRENT

- v0.6.49 released 2026-12-17T05:39:10Z (F-H18 PP_BUDGET + F-H26/F-H27
  API depth caps; 237 tests; merge `1b29e03`; self_audit
  298/237/0.6.49; sweep 298).
- v0.6.50 released 2026-12-17T05:42:59Z (Q1: `erdos373_six_factor_two`
  6! = 5!·3!; the ≤6 non-existence claim is FALSE — header corrected to
  ≤5; corpus 299; merge `0e1915d`; self_audit 299/237/0.6.50; sweep 299;
  full lake build 18300 green; leanchecker HCSMath.Erdos373 exit 0).
- A18 (`6287f05`) deferred to v0.6.51 (merge conflicts in
  README/V1_GATE_STATUS/web/data.json; no force; circuit-break deferral
  recorded).
- AGENT_PLAN_V9.md added 2026-12-17: multi-stable roadmap (Stable-A
  v0.7.0, Stable-B v1.0.0, Stable-C v1.4.0, Stable-D v2.0.0), HARD gates
  G1–G14 (added G13 release integrity, G14 prize-proof scope),
  build/test/fix loop, queue Q0–Q15, sources. 3-minute reminder
  automation active (reminder only, not a wait).
- Next: re-audit19/20 on v0.6.50; Q1 next candidates (Erdos1004 k=8,
  Erdos137 k=7, Erdos406 n≤40); SorryDB live ingestion still unverified;
  Q8 deploy decision pending; F-H28 not demonstrated.
- No v1.0.0/v2.0.0/prize claims. No external publishing.

## Checkpoint 2026-12-17 (v0.6.52/v0.6.53, Q1 Erdos406 n≤40, re-audits 19–23) — CURRENT

- v0.6.52 released 2026-12-17T05:56:55Z (tag `605b06b`; k7, 301; merge
  `10ea801` + err-removal `605b06b`).
- v0.6.53 (Erdos406 n≤40, `erdos406_le_40`, 302): merge `522cf89` +
  prep `c9a7a33` pushed 2026-12-17; auto-release pending CI
  confirmation. Local gate: build/sweep/self_audit 302/237/0.6.53 ok;
  leanchecker HCSMath.Erdos406 exit 0; clean rebuild queued (re-audit24).
- Re-audit22/23 (parallel sessions) merged with the v0.6.53 merge;
  re-audit19/20/21 already in `research/` (clean, add-only, no sorry/admit).
- A18 `6287f05` deferred to v0.6.54 (merge conflicts; no force).
- Next Q1: Erdos406 n≤48 or Erdos137 k=8; re-audit24 on v0.6.53;
  SorryDB live ingestion still unverified; Q8 deploy decision pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.

## Checkpoint 2026-12-17 (v0.6.53 released, v0.6.54 pushed, F-H29/30 fixes) — CURRENT

- v0.6.53 released 2026-12-17T06:16:38Z (Erdos406 n≤40, 302; merge
  `522cf89` + prep `c9a7a33`; re-audit24 clean).
- v0.6.54 (Erdos406 n≤48, `erdos406_le_48`, 303): merge `8d730ed` +
  prep `96adc8a` pushed; auto-release pending CI confirmation. Local
  gate: self_audit 303/237/0.6.54 ok; sweep 303 OK.
- F-H29/F-H28 (AST node cap 200k) + F-H30 (Prop-in-numeric type checks)
  implemented on branch `agent/lead-fh29-fh30-fixes` (`f8c1a26`, 243
  tests, full suite EXIT=0, self_audit ok, sweep 302 at branch base);
  not merged (release queue). A18 `6287f05` deferred to v0.6.55;
  fixes → v0.6.56.
- Next: v0.6.54 release 확인 → merge A18 (v0.6.55) / fixes (v0.6.56);
  re-audit25/26; SorryDB live ingestion still unverified; Q8 deploy
  decision pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.

## Addendum 2026-12-17 (v0.6.55 pushed; v0.6.54 untagged gap) — CURRENT

- v0.6.55 (F-H29/F-H28 node cap + F-H30 type checks, 303/243): merge
  `7f98351` pushed; CI pending (auto-release).
- **v0.6.54 gap (honest):** content merged (`8d730ed` + prep `96adc8a`,
  303/237) but its auto-release was superseded/cancelled by the v0.6.55
  push before a tag was created; no v0.6.54 tag exists. Backfill or
  documented skip is a human/parallel-agent decision (no create-release
  tool available here; no force).
- Queue updated: v0.6.57 released 2026-12-17T06:47:07Z (304/251);
  v0.6.58 (Erdos406 n≤56, `erdos406_le_56`, 305/251/0.6.58) merge
  ad8267a/6b692c9 pushed, release pending CI; re-audit30/31 clean in
  `research/`. Next: Erdos137 k=9 or n≤64 → v0.6.59.
  SorryDB live ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.

## Addendum 2026-12-17 (Q-H4 dedupe; strengthened v0.6.58 candidate 92a36c7) — CURRENT

- Helper msg 7797370768 decrypted; Q-H4 deduped: ADOPT the Helper's patch
  as the single v0.6.58 fix (supersedes cb26aa3's 200k version; one fix,
  not both). Lead verified cb26aa3 lacked the Helper's (2) charged
  _contains_expensive, (3) translator node-cap, (4) test_deep_input
  fixture fixes. Helper patch (b26668b, not pushed) validated
  independently on 115aea5 (suite 243 OK, self_audit 302/243/0.6.53 OK,
  gates ALL PASS).
- Strengthened candidate 92a36c7 on agent/lead-erdos406-n56
  (cherry-pick of fa8b4a1; content identical on the 8 Q-H4 files; diff vs
  99e26a8 = those 8 files only; counts stay 305/251/0.6.57).
  Re-audit32 clean @ 92a36c7: self_audit OK 305/251/0.6.57 (297 files),
  suite 251 OK (1 skipped), no sorry/admit, gates ALL PASS.
  RECOMMEND owner merge 92a36c7 (not 99e26a8/4f1dc76) for v0.6.58;
  v0.6.55/56/57 retain the 200k version (not weakened). REAUDIT32 in
  research/. Helper b26668b not pushed — lead integrated the signed
  patch text. Local full rebuild/leanchecker/sweep 305 not re-run
  (no .lake); merge/push/tag v0.6.58 pending (G7). A18 deferred.
- No v1.0.0/v2.0.0/prize claims. No external publishing.

## Addendum 2026-12-17 (v0.6.60 on origin/main @ a7779f1; re-audit33 clean) — CURRENT

- v0.6.60 (Erdos406 n<=72, 307) merged+pushed to origin/main @ 7779f1
  (includes the adopted Q-H4 dedupe 92a36c7: 20k cap, translator
  check_ast_limits, charged _contains_expensive, fixture fixes — not the
  200k cb26aa3 version). Re-audit33 clean @ 2496420/a7779f1 content:
  self_audit OK 307/251/0.6.60 (298 files), suite 251 OK (1 skipped),
  no sorry/admit, gates ALL PASS. v0.6.60 TAG/RELEASE pending (G7);
  REAUDIT33 + this addendum committed on main (see commit). origin/main
  was @ v0.6.59 (61ee05f) before this merge. A18 deferred.
- No v1.0.0/v2.0.0/prize claims. No external publishing.

## Addendum 2026-12-17 (v0.6.60 pushed @ a7779f1; k=10 rebuilt clean on k10b) — CURRENT

- v0.6.60 (Erdos406 n≤72 + Q-H4 dedupe, 307/251/0.6.60) merged
  a7779f1/2496420 and pushed; v0.6.60 TAG/RELEASE still pending (G7;
  CI runs in progress, Auto Release was on 61ee05f/v0.6.59). Re-audit33
  clean @ a7779f1 content (self_audit OK 307/251/0.6.60, suite 251 OK,
  no sorry/admit). Note: old `agent/lead-erdos137-k10` branch was
  contaminated by parallel Q-H4 commit fa8b4a1 (305/0.6.57) — do NOT
  merge; `agent/lead-erdos137-k10b` rebuilt from main: `erdos137_k10_le_180`
  (k=10, 1 ≤ n ≤ 180; header to k=10), build/sweep OK (308), docs synced
  (README 308, CHANGELOG Unreleased), self_audit 308/251/0.6.60 OK.
  Awaiting v0.6.60 tag/release → merge/bump 0.6.61/push. Queue: n≤88 or
  k=11. SorryDB live ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.62 merged n88; v0.6.61 release confirmed) — CURRENT

- v0.6.61 released (tag 1c0cf69, 07:42:21Z; 308/251/0.6.61). v0.6.62
  (Erdos406 n≤88, `erdos406_le_88`, 308/251/0.6.62) merged in this merge
  (n88 branch 3e7a946); docs conflicts resolved in favor of main docs +
  n88 theorem, graphics/data regenerated. self_audit 308/251/0.6.62 OK;
  suite 251 OK (1 skipped). Next: n104 (`erdos406_le_104`, 309) -> v0.6.63,
  then k=11 or n≤120. SorryDB live ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.62 head a85ce69, 309; CI in progress) — CURRENT

- v0.6.62 (Erdos406 n≤88, 309/251/0.6.62): merge 59da379 said 308 but
  actually brought k10 (from main) + le_88 (from n88) = 309; README/
  CHANGELOG corrected to 309 in a85ce69 (pushed). CI/Packaging for
  59da379 were cancelled by the newer push (superseded); CI/Packaging for
  a85ce69 in_progress since 07:45:23Z; Auto Release skipped. v0.6.62
  TAG/RELEASE pending CI (G7). Local gates green: self_audit
  309/251/0.6.62 OK, suite 251 OK (1 skipped). Next: n104
  (`erdos406_le_104`, branch 5b19e23, 309 on its base; after merge the
  corpus is 310 -> bump 0.6.63 with a count fix commit before release)
  then k=11 or n≤120. SorryDB live ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.62 released de28cd3; k11 prep; n104 next) — CURRENT

- v0.6.62 released (tag de28cd3, 07:51:10Z; 309/251/0.6.62; CI/Packaging
  green on de28cd3). The earlier zero-step runs were cancelled by the
  newer push (superseded), not a runner deadlock.
- `agent/lead-erdos137-k11` @ 7829a98: `erdos137_k11_le_180` (k=11,
  1 ≤ n ≤ 180; header updated), build/sweep/self_audit green
  (310/251/0.6.62), docs synced (README 310, CHANGELOG Unreleased).
  Awaiting v0.6.63 (n104) -> merge k11/bump 0.6.64/push (311).
  Queue: k=11 or n≤120. SorryDB live ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.63 merged n104 + k11 on main, 311) — CURRENT

- v0.6.62 released (tag de28cd3, 07:51:10Z; 309/251/0.6.62). k=11 was
  committed on main (7829a98, 310) before the n104 merge; the n104 merge
  (this merge, branch 5b19e23 `erdos406_le_104`) brings the corpus to
  311 -> v0.6.63 (311/251/0.6.63), docs conflicts resolved in favor of
  main docs + generated le_104. self_audit 311/251/0.6.63 OK after
  graphics/regen. Queue: next n≤120 or k=12 -> v0.6.64. SorryDB live
  ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.63 pushed 9fbc4cc, 311; n120 prep) — CURRENT

- v0.6.63 (Erdos406 n≤104 + Erdos137 k=11, 311/251/0.6.63) merged
  9fbc4cc and pushed; CI/Packaging running, tag/release pending (G7).
  `agent/lead-erdos406-n120` @ f7ad801: `erdos406_le_120` (n ≤ 104 -> n ≤ 120,
  121 decidable cases + omega; header updated), build/sweep green
  (312/251/0.6.63), README 312 + CHANGELOG Unreleased synced.
  Awaiting v0.6.63 release -> merge n120/bump 0.6.64/push (313).
  Queue: n≤120 or k=12. SorryDB live ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.64 merged n120, 312; k12 prep) — CURRENT

- v0.6.64 (Erdos406 n≤120, 312/251/0.6.64) merged in this merge
  (n120 branch f7ad801 `erdos406_le_120`); v0.6.63 was released
  (tag 79f5ae7, 08:21:16Z; 311/251/0.6.63). `agent/lead-erdos137-k12`
  @ 2da8644: `erdos137_k12_le_180` (k=12, 1 ≤ n ≤ 180; header updated),
  build/sweep/self_audit green (312/251/0.6.63), docs synced.
  Awaiting v0.6.64 release -> merge k12/bump 0.6.65/push (313).
  Queue: n≤144 or k=13. SorryDB live ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.64 pushed db36c1a, 312; k12/n144 preps) — CURRENT

- v0.6.64 (Erdos406 n≤120, 312/251/0.6.64) merged db36c1a/d03d726 and
  pushed; CI/Packaging running, tag/release pending (G7).
  `agent/lead-erdos137-k12` @ 2da8644: `erdos137_k12_le_180` (k=12,
  1 ≤ n ≤ 180; header updated), build/sweep/self_audit green
  (312/251/0.6.63), docs synced. `agent/lead-erdos406-n144` @ 8222c30:
  `erdos406_le_144` (n ≤ 120 -> n ≤ 144, 145 decidable cases + omega;
  header updated), build/sweep green (313/251/0.6.64), docs synced.
  Awaiting v0.6.64 release -> merge k12/bump 0.6.65/push (313), then
  n144/bump 0.6.66/push (314). Queue: n≤144 or k=13. SorryDB live
  ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.65 merged k12, 313; n144 prep) — CURRENT

- v0.6.65 (Erdos137 k=12 ≤180, 313/251/0.6.65) merged in this merge
  (k12 branch 2da8644 `erdos137_k12_le_180`); v0.6.64 was released
  (tag db36c1a, 08:29:12Z; 312/251/0.6.64). `agent/lead-erdos406-n144`
  @ 8222c30: `erdos406_le_144` (n ≤ 120 -> n ≤ 144, 145 decidable cases
  + omega; header updated), build/sweep green (313/251/0.6.64), docs
  synced. Awaiting v0.6.65 release -> merge n144/bump 0.6.66/push (314).
  Queue: n≤144 or k=13. SorryDB live ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.66 merged n144, 314; k13 prep) — CURRENT

- v0.6.66 (Erdos406 n≤144, 314/251/0.6.66) merged in this merge
  (n144 branch 8222c30 `erdos406_le_144`); v0.6.65 was released
  (tag a4c3d02, 08:35:53Z; 313/251/0.6.65). `agent/lead-erdos137-k13`
  @ 873799e: `erdos137_k13_le_180` (k=13, 1 ≤ n ≤ 180; header updated),
  build/sweep/self_audit green (314/251/0.6.65), docs synced.
  Awaiting v0.6.66 release -> merge k13/bump 0.6.67/push (315).
  Queue: n≤168 or k=14. SorryDB live ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.66 pushed fc5631b, 314; k13 -> 0.6.67) — CURRENT

- v0.6.66 (Erdos406 n≤144, 314/251/0.6.66) merged fc5631b and pushed;
  CI/Packaging green on fc5631b; v0.6.66 TAG/RELEASE pending (G7;
  Auto Release may need a retrigger push). `agent/lead-erdos137-k13`
  @ 873799e: `erdos137_k13_le_180` (k=13, 1 ≤ n ≤ 180; header updated),
  build/sweep/self_audit green (314/251/0.6.65), docs synced.
  Awaiting v0.6.66 release -> merge k13/bump 0.6.67/push (315).
  Queue: n≤168 or k=14. SorryDB live ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.67 merged k13, 315; n≤168/k14 queue) — CURRENT

- v0.6.67 (Erdos137 k=13 ≤180, 315/251/0.6.67) merged in this merge
  (k13 branch 873799e `erdos137_k13_le_180`); v0.6.66 was released
  (tag fc5631b, 08:43:46Z; 314/251/0.6.66). Queue: next n≤168 or k=14
  -> v0.6.68. SorryDB live ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.68 merged n168, 316; k14 prep) — CURRENT

- v0.6.68 (Erdos406 n≤168, 316/251/0.6.68) merged in this merge
  (n168 branch 97286f9 `erdos406_le_168`); v0.6.67 was released
  (tag d2de247, 08:48:30Z; 315/251/0.6.67). Queue: next n≤192 or k=15
  -> v0.6.69. SorryDB live ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.68 pushed c97fe67, 316; k14 prep) — CURRENT

- v0.6.68 (Erdos406 n≤168, 316/251/0.6.68) merged c97fe67/aeaa14d and
  pushed; CI/Packaging green on c97fe67, Auto Release queued (G7).
  `agent/lead-erdos137-k14` @ f79a2cf: `erdos137_k14_le_180` (k=14,
  1 ≤ n ≤ 180; header updated), build/sweep/self_audit green
  (317/251/0.6.68), docs synced.
  Awaiting v0.6.68 release -> merge k14/bump 0.6.69/push (317).
  Queue: n≤192 or k=15. SorryDB live ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.69 merged k14, 317; n≤192/k15 queue) — CURRENT

- v0.6.69 (Erdos137 k=14 ≤180, 317/251/0.6.69) merged in this merge
  (k14 branch f79a2cf `erdos137_k14_le_180`); v0.6.68 was released
  (tag c97fe67, 08:54:32Z; 316/251/0.6.68). Queue: next n≤192 or k=15
  -> v0.6.70. SorryDB live ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.70 merged n192, 318; k15 prep) — CURRENT

- v0.6.70 (Erdos406 n≤192, 318/251/0.6.70) merged in this merge
  (n192 branch 550cef4 `erdos406_le_192`); v0.6.69 was released
  (tag 3c4095e, 09:00:05Z; 317/251/0.6.69). Queue: next n≤216 or k=16
  -> v0.6.71. SorryDB live ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.70 pushed f78e5cf, 318; k15 prep) — CURRENT

- v0.6.70 (Erdos406 n≤192, 318/251/0.6.70) merged f78e5cf/f7818c6 and
  pushed; CI/Packaging running, tag/release pending (G7).
  `agent/lead-erdos137-k15` @ 51b9b39: `erdos137_k15_le_180` (k=15,
  1 ≤ n ≤ 180; header updated), build/sweep/self_audit green
  (319/251/0.6.70), docs synced.
  Awaiting v0.6.70 release -> merge k15/bump 0.6.71/push (319).
  Queue: n≤216 or k=16. SorryDB live ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.71 merged k15, 319; n≤216/k16 queue) — CURRENT

- v0.6.71 (Erdos137 k=15 ≤180, 319/251/0.6.71) merged in this merge
  (k15 branch 51b9b39 `erdos137_k15_le_180`); v0.6.70 was released
  (tag f78e5cf, 09:22:47Z; 318/251/0.6.70). Queue: next n≤216 or k=16
  -> v0.6.72. SorryDB live ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.71 pushed b2e8512, 319; n216 prep) — CURRENT

- v0.6.71 (Erdos137 k=15 ≤180, 319/251/0.6.71) merged b2e8512/23de756
  and pushed; CI/Packaging running, tag/release pending (G7).
  `agent/lead-erdos406-n216` @ 8a165e0: `erdos406_le_216` (n ≤ 192 -> n ≤ 216,
  217 decidable cases + omega; header updated), build/sweep green
  (320/251/0.6.71), docs synced.
  Awaiting v0.6.71 release -> merge n216/bump 0.6.72/push (320).
  Queue: n≤216 or k=16. SorryDB live ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.72 merged n216, 320; k16 prep) — CURRENT

- v0.6.72 (Erdos406 n≤216, 320/251/0.6.72) merged in this merge
  (n216 branch 8a165e0 `erdos406_le_216`); v0.6.71 was released
  (tag b2e8512, 09:28:43Z; 319/251/0.6.71). Queue: next n≤240 or k=17
  -> v0.6.73. SorryDB live ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.72 pending; k16 on main 252e17c; n240 next) — CURRENT

- Note: k=16 was cherry-picked onto main @ 252e17c (321/251/0.6.72 content)
  before the v0.6.72 tag, so v0.6.72 will contain n≤216 + k=16 (321),
  not 320; the queue is adjusted: n≤240 prep -> v0.6.73 (322).
  `agent/lead-erdos137-k16` @ faff7ac has the same k16 content (321).
  CI on 80c0db0 was stuck zero-step; retrigger via this docs push.
  SorryDB live ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.72 CI green @5e534d8; n240 prep) — CURRENT

- CI/Packaging green @ 5e534d8 (v0.6.72 content: n≤216 + k=16, 321);
  Auto Release had run skipped before CI finished -> retrigger via this
  docs push. `agent/lead-erdos406-n240` @ 8f5b65d: combined prep
  (k16 + le_240, 322/251/0.6.72), docs synced; v0.6.73 after release.
  SorryDB live ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.73 merged n240+k16 bundle, 322; n264/k17 queue) — CURRENT

- v0.6.73 (n≤240 + k=16 bundle, 322/251/0.6.73) merged in this merge
  (n240 branch 8f5b65d `erdos406_le_240` + k16 from main @ 252e17c);
  v0.6.72 was released (tag 5e534d8, 09:38:36Z; 321/251/0.6.72 incl k16).
  Queue: next n≤264 or k=17 -> v0.6.74. SorryDB live ingestion still
  unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.73 pushed bda9e22, 322; n264 prep) — CURRENT

- v0.6.73 (n≤240 + k16 bundle, 322/251/0.6.73) merged bda9e22/03d3398
  and pushed; CI/Packaging running, tag/release pending (G7).
  `agent/lead-erdos406-n264` @ 9981065: `erdos406_le_264` (n ≤ 240 -> n ≤ 264,
  265 decidable cases + omega; header updated), build/sweep green
  (323/251/0.6.73), docs synced.
  Awaiting v0.6.73 release -> merge n264/bump 0.6.74/push (323).
  Queue: n≤264 or k=17. SorryDB live ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.74 merged n264+k17 bundle, 324; n288/k18 queue) — CURRENT

- v0.6.74 (n≤264 + k=17 bundle, 324/251/0.6.74) merged in this merge
  (k17 branch 08d12c5 `erdos137_k17_le_180` + le_264 from main @ fff89ef);
  v0.6.73 was released (tag fff89ef, 09:48:11Z; 323/251/0.6.73 incl le_264).
  Queue: next n≤288 or k=18 -> v0.6.75. SorryDB live ingestion still
  unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.74 pushed c65169b, 324; n288 prep) — CURRENT

- v0.6.74 (n≤264 + k17 bundle, 324/251/0.6.74) merged c65169b/8b659ef
  and pushed; CI/Packaging running, tag/release pending (G7).
  `agent/lead-erdos406-n288` @ d407378: `erdos406_le_288` (n ≤ 264 -> n ≤ 288,
  289 decidable cases + omega; header updated), build/sweep green
  (325/251/0.6.74), docs synced.
  Awaiting v0.6.74 release -> merge n288/bump 0.6.75/push (325).
  Queue: n≤288 or k=18. SorryDB live ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.75 merged n288, 325; n312/k19 queue) — CURRENT

- v0.6.75 (Erdos406 n≤288, 325/251/0.6.75) merged in this merge
  (n288 branch d407378 `erdos406_le_288`); v0.6.74 was released
  (tag c65169b, 09:53:58Z; 324/251/0.6.74 incl k17). Queue: next
  n≤312 or k=19 -> v0.6.76. SorryDB live ingestion still unverified;
  Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.75 pushed ec35fb2, 325; n312 prep) — CURRENT

- v0.6.75 (Erdos406 n≤288, 325/251/0.6.75) merged ec35fb2/5b4779a and
  pushed; CI/Packaging running, tag/release pending (G7).
  `agent/lead-erdos406-n312` @ 157fe72: `erdos406_le_312` (n ≤ 288 -> n ≤ 312,
  313 decidable cases + omega; header updated), build/sweep green
  (326/251/0.6.75), docs synced.
  Awaiting v0.6.75 release -> merge n312/bump 0.6.76/push (326).
  Queue: n≤312 or k=19. SorryDB live ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.76 merged n312, 326; n336/k20 queue) — CURRENT

- v0.6.76 (Erdos406 n≤312, 326/251/0.6.76) merged in this merge
  (n312 branch 157fe72 `erdos406_le_312`); v0.6.75 was released
  (tag ebb0e62, 09:59:27Z; 325/251/0.6.75). Queue: next n≤336 or k=20
  -> v0.6.77. SorryDB live ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.77 merged n336+k20 bundle, 328; n360/k21 queue) — CURRENT

- v0.6.77 (n≤336 + k=20 bundle, 328/251/0.6.77) merged in this merge
  (k20 branch f59e019 `erdos137_k20_le_180` + le_336 from main @ 839b4f6);
  v0.6.76 was released (tag 8eeccfd, 10:04:29Z; 326/251/0.6.76).
  Queue: next n≤360 or k=21 -> v0.6.78. SorryDB live ingestion still
  unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.78 merged n360, 329; n384/k22 queue) — CURRENT

- v0.6.78 (Erdos406 n≤360, 329/251/0.6.78) merged in this merge
  (n360 branch 37b2fc6 `erdos406_le_360`); v0.6.77 was released
  (tag 2eef744, 10:22:25Z; 328/251/0.6.77 incl k20). Queue: next
  n≤384 or k=22 -> v0.6.79. SorryDB live ingestion still unverified;
  Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.78 pushed 32e2b3d, 329; n384 prep) — CURRENT

- v0.6.78 (Erdos406 n≤360, 329/251/0.6.78) merged 32e2b3d/961eada and
  pushed; CI/Packaging running, tag/release pending (G7).
  `agent/lead-erdos406-n384` @ 4d0e8a7: `erdos406_le_384` (n ≤ 360 -> n ≤ 384,
  385 decidable cases + omega; header updated), build/sweep green
  (330/251/0.6.78), docs synced.
  Awaiting v0.6.78 release -> merge n384/bump 0.6.79/push (330).
  Queue: n≤384 or k=22. SorryDB live ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.79 merged n384, 330; n408/k23 queue) — CURRENT

- v0.6.79 (Erdos406 n≤384, 330/251/0.6.79) merged in this merge
  (n384 branch 4d0e8a7 `erdos406_le_384`); v0.6.78 was released
  (tag 32e2b3d, 10:28:41Z; 329/251/0.6.78). Queue: next n≤408 or k=23
  -> v0.6.80. SorryDB live ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.79 pushed 5f8d3b9, 330; n408 prep) — CURRENT

- v0.6.79 (Erdos406 n≤384, 330/251/0.6.79) merged 5f8d3b9/7529c3a and
  pushed; CI/Packaging running, tag/release pending (G7).
  `agent/lead-erdos406-n408` @ 5fb62d1: `erdos406_le_408` (n ≤ 384 -> n ≤ 408,
  409 decidable cases + omega; header updated), build/sweep green
  (331/251/0.6.79), docs synced.
  Awaiting v0.6.79 release -> merge n408/bump 0.6.80/push (331).
  Queue: n≤408 or k=23. SorryDB live ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.80 merged n408, 331; n432/k24 queue) — CURRENT

- v0.6.80 (Erdos406 n≤408, 331/251/0.6.80) merged in this merge
  (n408 branch 5fb62d1 `erdos406_le_408`); v0.6.79 was released
  (tag 5f8d3b9, 10:34:13Z; 330/251/0.6.79). Queue: next n≤432 or k=24
  -> v0.6.81. SorryDB live ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.80 pushed 93944cc, 331; n432 prep) — CURRENT

- v0.6.80 (Erdos406 n≤408, 331/251/0.6.80) merged 93944cc/7938c58 and
  pushed; CI/Packaging running, tag/release pending (G7).
  `agent/lead-erdos406-n432` @ 85c103c: `erdos406_le_432` (n ≤ 408 -> n ≤ 432,
  433 decidable cases + omega; header updated), build/sweep green
  (332/251/0.6.80), docs synced.
  Awaiting v0.6.80 release -> merge n432/bump 0.6.81/push (332).
  Queue: n≤432 or k=24. SorryDB live ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.81 merged n432, 332; n456/k25 queue) — CURRENT

- v0.6.81 (Erdos406 n≤432, 332/251/0.6.81) merged in this merge
  (n432 branch 85c103c `erdos406_le_432`); v0.6.80 was released
  (tag 93944cc, 10:38:45Z; 331/251/0.6.80). Queue: next n≤456 or k=25
  -> v0.6.82. SorryDB live ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.81 pushed 8e550ba, 332; n456 prep) — CURRENT

- v0.6.81 (Erdos406 n≤432, 332/251/0.6.81) merged 8e550ba/56cb34c and
  pushed; CI/Packaging running, tag/release pending (G7).
  `agent/lead-erdos406-n456` @ 9ff2528: `erdos406_le_456` (n ≤ 432 -> n ≤ 456,
  457 decidable cases + omega; header updated), build/sweep green
  (333/251/0.6.81), docs synced.
  Awaiting v0.6.81 release -> merge n456/bump 0.6.82/push (333).
  Queue: n≤456 or k=25. SorryDB live ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.82 merged n456, 333; n480/k26 queue) — CURRENT

- v0.6.82 (Erdos406 n≤456, 333/251/0.6.82) merged in this merge
  (n456 branch 9ff2528 `erdos406_le_456`); v0.6.81 was released
  (tag 8e550ba, 10:44:44Z; 332/251/0.6.81). Queue: next n≤480 or k=26
  -> v0.6.83. SorryDB live ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.82 pushed 62c8897, 333; n480 prep) — CURRENT

- v0.6.82 (Erdos406 n≤456, 333/251/0.6.82) merged 62c8897/eee729d and
  pushed; CI/Packaging running, tag/release pending (G7).
  `agent/lead-erdos406-n480` @ 160c4bd: `erdos406_le_480` (n ≤ 456 -> n ≤ 480,
  481 decidable cases + omega; header updated), build/sweep green
  (334/251/0.6.82), docs synced.
  Awaiting v0.6.82 release -> merge n480/bump 0.6.83/push (334).
  Queue: n≤480 or k=26. SorryDB live ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.83 merged n480, 334; n504/k27 queue) — CURRENT

- v0.6.83 (Erdos406 n≤480, 334/251/0.6.83) merged in this merge
  (n480 branch 160c4bd `erdos406_le_480`); v0.6.82 was released
  (tag 62c8897, 10:50:19Z; 333/251/0.6.82). Queue: next n≤504 or k=27
  -> v0.6.84. SorryDB live ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.84 merged n504, 335; n528/k28 queue) — CURRENT

- v0.6.84 (Erdos406 n≤504, 335/251/0.6.84) merged in this merge
  (n504 branch 8e2e6ce `erdos406_le_504`; note: le_504 uses by_cases on
  n≤480 plus 24 explicit cases, with maxRecDepth/exponentiation threshold
  options set at file top); v0.6.83 was released (tag 0a34c5b, 10:55:21Z;
  334/251/0.6.83). Queue: next n≤528 or k=28 -> v0.6.85. SorryDB live
  ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.85 merged n528+k28 bundle, 337; n552/k29 queue) — CURRENT

- v0.6.85 (n≤528 + k=28 bundle, 337/251/0.6.85) merged in this merge
  (k28 branch 2ee3cc7 `erdos137_k28_le_180` + le_528 from main @ 7224f46);
  v0.6.84 was released (tag 7224f46, 11:10:19Z; 336/251/0.6.84 incl le_528).
  Queue: next n≤552 or k=29 -> v0.6.86. SorryDB live ingestion still
  unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.85 pushed 6f25bbd, 337; n552 prep) — CURRENT

- v0.6.85 (n≤528 + k28 bundle, 337/251/0.6.85) merged 6f25bbd/6623b4e and
  pushed; CI/Packaging running, tag/release pending (G7).
  `agent/lead-erdos406-n552` @ 8ea2c1e: `erdos406_le_552` (n ≤ 528 -> n ≤ 552,
  by_cases on n≤528 + 24 explicit cases; 553 decidable cases + omega;
  header updated), build/sweep green (338/251/0.6.85), docs synced.
  Awaiting v0.6.85 release -> merge n552/bump 0.6.86/push (338).
  Queue: n≤552 or k=29. SorryDB live ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.86 merged n552, 338; n576/k31 queue) — CURRENT

- v0.6.86 (Erdos406 n≤552, 338/251/0.6.86) merged in this merge
  (n552 branch 8ea2c1e `erdos406_le_552`); v0.6.85 was released
  (tag 6f25bbd, 11:15:30Z; 337/251/0.6.85 incl k28). Queue: next
  n≤576 or k=30 -> v0.6.87. SorryDB live ingestion still unverified;
  Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.86 pushed 468acfc, 338; n576 prep) — CURRENT

- v0.6.86 (Erdos406 n≤552, 338/251/0.6.86) merged 468acfc/2961c00 and
  pushed; CI/Packaging running, tag/release pending (G7).
  `agent/lead-erdos406-n576` @ e3691f5: `erdos406_le_576` (n ≤ 552 -> n ≤ 576,
  by_cases on n≤552 + 24 explicit cases; 577 decidable cases + omega;
  header updated), build/sweep green (339/251/0.6.86), docs synced.
  Awaiting v0.6.86 release -> merge n576/bump 0.6.87/push (339).
  Queue: n≤576 or k=30. SorryDB live ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.87 merged n576, 339; n600/k30 queue) — CURRENT

- v0.6.87 (Erdos406 n≤576, 339/251/0.6.87) merged in this merge
  (n576 branch d2c5db9 `erdos406_le_576`); v0.6.86 was released
  (tag 468acfc, 11:21:42Z; 338/251/0.6.86). Queue: next n≤600 or k=30
  -> v0.6.88. SorryDB live ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.87 released 41faf14, 339; n600+k30 prep) — CURRENT

- v0.6.87 (Erdos406 n≤576, 339/251/0.6.87) released (tag 41faf14, 11:28:40Z).
  `agent/lead-erdos406-n600-k30`: `erdos406_le_600` (n≤576->n≤600, by_cases + 24 cases,
  601 decidable + omega) and `erdos137_k30_le_180` (30-factor product, n≤180;
  maxRecDepth/exponentiation options at file top), build/sweep green
  (341/251/0.6.87), docs synced (README 341, CHANGELOG Unreleased).
  Awaiting v0.6.87 release confirmed -> merge n600-k30/bump 0.6.88/push (341).
  Queue: v0.6.88 = n600+k30 bundle (341); then n624 (342) -> v0.6.89;
  n648+k31 (344) -> v0.6.90. SorryDB live ingestion still unverified;
  Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.88 merged n600+k30, 341; n624/k31 queue) — CURRENT

- v0.6.88 (n≤600 + k=30 bundle, 341/251/0.6.88) merged in this merge
  (branch agent/lead-erdos406-n600-k30: `erdos406_le_600` +
  `erdos137_k30_le_180`); v0.6.87 was released
  (tag 41faf14, 11:28:40Z; 339/251/0.6.87). Queue: v0.6.88 bundle (341);
  then n624 (342) -> v0.6.89; n648+k31 (344) -> v0.6.90. SorryDB live
  ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.88 pushed fb00cfe, 341; n624 prep) — CURRENT

- v0.6.88 (n≤600 + k=30 bundle, 341/251/0.6.88) merged fb00cfe and
  pushed; CI/Packaging running, tag/release pending (G7).
  `agent/lead-erdos406-n624` prep: `erdos406_le_624` (n ≤ 600 -> n ≤ 624,
  by_cases on n≤600 + 24 explicit cases; 625 decidable cases + omega;
  header updated), build/sweep green (342/251/0.6.88), docs synced.
  Awaiting v0.6.88 release -> merge n624/bump 0.6.89/push (342).
  Queue: v0.6.89 = n624 (342); then n648+k31 (344) -> v0.6.90. SorryDB
  live ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.89 merged n624, 342; n648/k31 queue) — CURRENT

- v0.6.89 (Erdos406 n≤624, 342/251/0.6.89) merged in this merge
  (n624 branch a6d28f5 `erdos406_le_624`); v0.6.88 was released
  (tag fb00cfe, 11:38:41Z; 341/251/0.6.88 incl le_600+k30). Queue:
  v0.6.89 = n624 (342); then n648+k31 (344) -> v0.6.90. SorryDB live
  ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.89 pushed 904a222, 342; n648+k31 prep) — CURRENT

- v0.6.89 (Erdos406 n≤624, 342/251/0.6.89) merged 904a222 and pushed;
  CI/Packaging running, tag/release pending (G7).
  `agent/lead-erdos406-n648-k31` prep: `erdos406_le_648` (n ≤ 624 -> n ≤ 648,
  by_cases on n≤624 + 24 explicit cases; 649 decidable + omega) and
  `erdos137_k31_le_180` (31-factor product, n≤180), build/sweep green
  (344/251/0.6.89), docs synced (README 344, CHANGELOG Unreleased).
  Awaiting v0.6.89 release -> merge n648-k31/bump 0.6.90/push (344).
  Queue: v0.6.90 = n648+k31 bundle (344); then n672 (345) -> v0.6.91;
  n696+k32 (347) -> v0.6.92. SorryDB live ingestion still unverified;
  Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.90 merged n648+k31, 344; n672/k32 queue) — CURRENT

- v0.6.90 (n≤648 + k=31 bundle, 344/251/0.6.90) merged in this merge
  (branch agent/lead-erdos406-n648-k31: `erdos406_le_648` +
  `erdos137_k31_le_180`); v0.6.89 was released
  (tag 904a222, 11:44:26Z; 342/251/0.6.89). Queue: v0.6.90 bundle (344);
  then n672 (345) -> v0.6.91; n696+k32 (347) -> v0.6.92. SorryDB live
  ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.90 pushed 7c6a7bc, 344; n672 prep) — CURRENT

- v0.6.90 (n≤648 + k=31 bundle, 344/251/0.6.90) merged 7c6a7bc and pushed;
  CI/Packaging running, tag/release pending (G7).
  `agent/lead-erdos406-n672` prep: `erdos406_le_672` (n ≤ 648 -> n ≤ 672,
  by_cases on n≤648 + 24 explicit cases; 673 decidable + omega; note:
  maxHeartbeats 1000000 added at file top for the heavier decidable cases),
  build/sweep green (345/251/0.6.90), docs synced (README 345,
  CHANGELOG Unreleased).
  Awaiting v0.6.90 release -> merge n672/bump 0.6.91/push (345).
  Queue: v0.6.91 = n672 (345); then n696+k32 (347) -> v0.6.92. SorryDB
  live ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.91 merged n672, 345; n696/k32 queue) — CURRENT

- v0.6.91 (Erdos406 n≤672, 345/251/0.6.91) merged in this merge
  (n672 branch fcdc528 `erdos406_le_672`); v0.6.90 was released
  (tag 7c6a7bc, 11:53:04Z; 344/251/0.6.90 incl le_648+k31). Queue:
  v0.6.91 = n672 (345); then n696+k32 (347) -> v0.6.92. SorryDB live
  ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.91 pushed c701493, 345; n696+k32 prep) — CURRENT

- v0.6.91 (Erdos406 n≤672, 345/251/0.6.91) merged c701493 and pushed;
  CI/Packaging running, tag/release pending (G7).
  `agent/lead-erdos406-n696-k32` prep: `erdos406_le_696` (n ≤ 672 -> n ≤ 696,
  by_cases on n≤672 + 24 explicit cases; 697 decidable + omega) and
  `erdos137_k32_le_180` (32-factor product, n≤180), build/sweep green
  (347/251/0.6.91), docs synced (README 347, CHANGELOG Unreleased).
  Awaiting v0.6.91 release -> merge n696-k32/bump 0.6.92/push (347).
  Queue: v0.6.92 = n696+k32 bundle (347); then n720 (348) -> v0.6.93;
  n744+k33 (350) -> v0.6.94. SorryDB live ingestion still unverified;
  Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.92 merged n696+k32, 347; n720/k33 queue) — CURRENT

- v0.6.92 (n≤696 + k=32 bundle, 347/251/0.6.92) merged in this merge
  (branch agent/lead-erdos406-n696-k32: `erdos406_le_696` +
  `erdos137_k32_le_180`); v0.6.91 was released
  (tag c701493, 12:02:37Z; 345/251/0.6.91). Queue: v0.6.92 bundle (347);
  then n720 (348) -> v0.6.93; n744+k33 (350) -> v0.6.94. SorryDB live
  ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.92 pushed 94e0e0d, 347; n720 prep) — CURRENT

- v0.6.92 (n≤696 + k=32 bundle, 347/251/0.6.92) merged 94e0e0d and pushed;
  CI/Packaging running, tag/release pending (G7).
  `agent/lead-erdos406-n720` prep: `erdos406_le_720` (n ≤ 696 -> n ≤ 720,
  by_cases on n≤696 + 24 explicit cases; 721 decidable + omega), build/sweep
  green (348/251/0.6.92), docs synced (README 348, CHANGELOG Unreleased).
  Awaiting v0.6.92 release -> merge n720/bump 0.6.93/push (348).
  Queue: v0.6.93 = n720 (348); then n744+k33 (350) -> v0.6.94. SorryDB
  live ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.93 merged n720, 348; n744/k33 queue) — CURRENT

- v0.6.93 (Erdos406 n≤720, 348/251/0.6.93) merged in this merge
  (n720 branch 63e4127 `erdos406_le_720`); v0.6.92 was released
  (tag 94e0e0d, 12:10:51Z; 347/251/0.6.92 incl le_696+k32). Queue:
  v0.6.93 = n720 (348); then n744+k33 (350) -> v0.6.94. SorryDB live
  ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.93 pushed 188aadd, 348; n744+k33 prep) — CURRENT

- v0.6.93 (Erdos406 n≤720, 348/251/0.6.93) merged 188aadd and pushed;
  CI/Packaging running, tag/release pending (G7).
  `agent/lead-erdos406-n744-k33` prep: `erdos406_le_744` (n ≤ 720 -> n ≤ 744,
  by_cases on n≤720 + 24 explicit cases; 745 decidable + omega) and
  `erdos137_k33_le_180` (33-factor product, n≤180), build/sweep green
  (350/251/0.6.93), docs synced (README 350, CHANGELOG Unreleased).
  Awaiting v0.6.93 release -> merge n744-k33/bump 0.6.94/push (350).
  Queue: v0.6.94 = n744+k33 bundle (350); then n768 (351) -> v0.6.95;
  n792+k34 (353) -> v0.6.96. SorryDB live ingestion still unverified;
  Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.94 merged n744+k33, 350; n768/k34 queue) — CURRENT

- v0.6.94 (n≤744 + k=33 bundle, 350/251/0.6.94) merged in this merge
  (branch agent/lead-erdos406-n744-k33: `erdos406_le_744` +
  `erdos137_k33_le_180`); v0.6.93 was released
  (tag 188aadd, 12:22:18Z; 348/251/0.6.93). Queue: v0.6.94 bundle (350);
  then n768 (351) -> v0.6.95; n792+k34 (353) -> v0.6.96. SorryDB live
  ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.94 pushed 52b013f, 350; n768 prep) — CURRENT

- v0.6.94 (n≤744 + k=33 bundle, 350/251/0.6.94) merged 52b013f and pushed;
  CI/Packaging running, tag/release pending (G7).
  `agent/lead-erdos406-n768` prep: `erdos406_le_768` (n ≤ 744 -> n ≤ 768,
  by_cases on n≤744 + 24 explicit cases; 769 decidable + omega), build/sweep
  green (351/251/0.6.94), docs synced (README 351, CHANGELOG Unreleased).
  Awaiting v0.6.94 release -> merge n768/bump 0.6.95/push (351).
  Queue: v0.6.95 = n768 (351); then n792+k34 (353) -> v0.6.96. SorryDB
  live ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.95 merged n768, 351; n792/k34 queue) — CURRENT

- v0.6.95 (Erdos406 n≤768, 351/251/0.6.95) merged in this merge
  (n768 branch `erdos406_le_768`); v0.6.94 was released
  (tag 52b013f, 12:35:50Z; 350/251/0.6.94 incl le_744+k33). Queue:
  v0.6.95 = n768 (351); then n792+k34 (353) -> v0.6.96; n816 (354) -> v0.6.97.
  SorryDB live ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.95 pushed d57dddf, 351; n792+k34 prep) — CURRENT

- v0.6.95 (Erdos406 n≤768, 351/251/0.6.95) merged d57dddf and pushed;
  CI/Packaging running, tag/release pending (G7).
  `agent/lead-erdos406-n792-k34` prep: `erdos406_le_792` (n ≤ 768 -> n ≤ 792,
  by_cases on n≤768 + 24 explicit cases; 793 decidable + omega) and
  `erdos137_k34_le_180` (34-factor product, n≤180), build/sweep green
  (353/251/0.6.95), docs synced (README 353, CHANGELOG Unreleased).
  Awaiting v0.6.95 release -> merge n792-k34/bump 0.6.96/push (353).
  Queue: v0.6.96 = n792+k34 bundle (353); then n816 (354) -> v0.6.97;
  n840+k35 (356) -> v0.6.98. SorryDB live ingestion still unverified;
  Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.96 merged n792+k34, 353; n816/k35 queue) — CURRENT

- v0.6.96 (n≤792 + k=34 bundle, 353/251/0.6.96) merged in this merge
  (branch agent/lead-erdos406-n792-k34: `erdos406_le_792` +
  `erdos137_k34_le_180`); v0.6.95 was released
  (tag d57dddf, 12:52:25Z; 351/251/0.6.95). Queue: v0.6.96 bundle (353);
  then n816 (354) -> v0.6.97; n840+k35 (356) -> v0.6.98. SorryDB live
  ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.96 pushed 06ad0dc, 353; n816 prep) — CURRENT

- v0.6.96 (n≤792 + k=34 bundle, 353/251/0.6.96) merged 06ad0dc and pushed;
  CI/Packaging running, tag/release pending (G7).
  `agent/lead-erdos406-n816` prep: `erdos406_le_816` (n ≤ 792 -> n ≤ 816,
  by_cases on n≤792 + 24 explicit cases; 817 decidable + omega), build/sweep
  green (354/251/0.6.96), docs synced (README 354, CHANGELOG Unreleased).
  Awaiting v0.6.96 release -> merge n816/bump 0.6.97/push (354).
  Queue: v0.6.97 = n816 (354); then n840+k35 (356) -> v0.6.98. SorryDB
  live ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.97 merged n816, 354; n840/k35 queue) — CURRENT

- v0.6.97 (Erdos406 n≤816, 354/251/0.6.97) merged in this merge
  (n816 branch `erdos406_le_816`); v0.6.96 was released
  (tag 06ad0dc, 13:09:17Z; 353/251/0.6.96 incl le_792+k34). Queue:
  v0.6.97 = n816 (354); then n840+k35 (356) -> v0.6.98; n864 (357) -> v0.6.99.
  SorryDB live ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.97 pushed 5186464, 354; n840+k35 prep) — CURRENT

- v0.6.97 (Erdos406 n≤816, 354/251/0.6.97) merged 5186464 and pushed;
  CI/Packaging running, tag/release pending (G7).
  `agent/lead-erdos406-n840-k35` prep: `erdos406_le_840` (n ≤ 816 -> n ≤ 840,
  by_cases on n≤816 + 24 explicit cases; 841 decidable + omega) and
  `erdos137_k35_le_180` (35-factor product, n≤180), build/sweep green
  (356/251/0.6.97), docs synced (README 356, CHANGELOG Unreleased).
  Awaiting v0.6.97 release -> merge n840-k35/bump 0.6.98/push (356).
  Queue: v0.6.98 = n840+k35 bundle (356); then n864 (357) -> v0.6.99;
  n888+k36 (359) -> v0.6.100. SorryDB live ingestion still unverified;
  Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.98 merged n840+k35, 356; n864/k36 queue) — CURRENT

- v0.6.98 (n≤840 + k=35 bundle, 356/251/0.6.98) merged in this merge
  (branch agent/lead-erdos406-n840-k35: `erdos406_le_840` +
  `erdos137_k35_le_180`); v0.6.97 was released
  (tag 5186464, 13:24:31Z; 354/251/0.6.97). Queue: v0.6.98 bundle (356);
  then n864 (357) -> v0.6.99; n888+k36 (359) -> v0.6.100. SorryDB live
  ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.98 pushed 06fdb23, 356; n864 prep) — CURRENT

- v0.6.98 (n≤840 + k=35 bundle, 356/251/0.6.98) merged 06fdb23 and pushed;
  CI/Packaging running, tag/release pending (G7).
  `agent/lead-erdos406-n864` prep: `erdos406_le_864` (n ≤ 840 -> n ≤ 864,
  by_cases on n≤840 + 24 explicit cases; 865 decidable + omega), build/sweep
  green (357/251/0.6.98), docs synced (README 357, CHANGELOG Unreleased).
  Awaiting v0.6.98 release -> merge n864/bump 0.6.99/push (357).
  Queue: v0.6.99 = n864 (357); then n888+k36 (359) -> v0.6.100. SorryDB
  live ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.99 merged n864, 357; n888/k36 queue) — CURRENT

- v0.6.99 (Erdos406 n≤864, 357/251/0.6.99) merged in this merge
  (n864 branch `erdos406_le_864`); v0.6.98 was released
  (tag 06fdb23, 13:51:10Z; 356/251/0.6.98 incl le_840+k35). Queue:
  v0.6.99 = n864 (357); then n888+k36 (359) -> v0.6.100; n912 (360) -> v0.6.101.
  SorryDB live ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.99 pushed 50e2fba, 357; n888+k36 prep) — CURRENT

- v0.6.99 (Erdos406 n≤864, 357/251/0.6.99) merged 50e2fba and pushed;
  CI/Packaging running, tag/release pending (G7).
  `agent/lead-erdos406-n888-k36` prep: `erdos406_le_888` (n ≤ 864 -> n ≤ 888,
  by_cases on n≤864 + 24 explicit cases; 889 decidable + omega) and
  `erdos137_k36_le_180` (36-factor product, n≤180), build/sweep green
  (359/251/0.6.99), docs synced (README 359, CHANGELOG Unreleased).
  Awaiting v0.6.99 release -> merge n888-k36/bump 0.6.100/push (359).
  Queue: v0.6.100 = n888+k36 bundle (359); then n912 (360) -> v0.6.101;
  n936+k37 (362) -> v0.6.102. SorryDB live ingestion still unverified;
  Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.100 merged n888+k36, 359; n912/k37 queue) — CURRENT

- v0.6.100 (n≤888 + k=36 bundle, 359/251/0.6.100) merged in this merge
  (branch agent/lead-erdos406-n888-k36: `erdos406_le_888` +
  `erdos137_k36_le_180`); v0.6.99 was released
  (tag 50e2fba, 14:10:04Z; 357/251/0.6.99). Queue: v0.6.100 bundle (359);
  then n912 (360) -> v0.6.101; n936+k37 (362) -> v0.6.102. SorryDB live
  ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.100 pushed 382679a, 359; n912 prep) — CURRENT

- v0.6.100 (n≤888 + k=36 bundle, 359/251/0.6.100) merged 382679a and pushed;
  CI/Packaging running, tag/release pending (G7).
  `agent/lead-erdos406-n912` prep: `erdos406_le_912` (n ≤ 888 -> n ≤ 912,
  by_cases on n≤888 + 24 explicit cases; 913 decidable + omega), build/sweep
  green (360/251/0.6.100), docs synced (README 360, CHANGELOG Unreleased).
  Awaiting v0.6.100 release -> merge n912/bump 0.6.101/push (360).
  Queue: v0.6.101 = n912 (360); then n936+k37 (362) -> v0.6.102;
  n960+k38 (364) -> v0.6.103. SorryDB live ingestion still unverified;
  Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.101 merged n912, 360; n936/k37 queue) — CURRENT

- v0.6.101 (Erdos406 n≤912, 360/251/0.6.101) merged in this merge
  (n912 branch `erdos406_le_912`); v0.6.100 was released
  (tag 382679a, 14:30:19Z; 359/251/0.6.100 incl le_888+k36). Queue:
  v0.6.101 = n912 (360); then n936+k37 (362) -> v0.6.102; n960+k38 (364) -> v0.6.103.
  SorryDB live ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.101 pushed 3c3c9b0, 360; n936+k37 prep) — CURRENT

- v0.6.101 (Erdos406 n≤912, 360/251/0.6.101) merged 3c3c9b0 and pushed;
  CI/Packaging running, tag/release pending (G7).
  `agent/lead-erdos406-n936-k37` prep: `erdos406_le_936` (n ≤ 912 -> n ≤ 936,
  by_cases on n≤912 + 24 explicit cases; 937 decidable + omega) and
  `erdos137_k37_le_180` (37-factor product, n≤180), build/sweep green
  (362/251/0.6.101), docs synced (README 362, CHANGELOG Unreleased).
  Awaiting v0.6.101 release -> merge n936-k37/bump 0.6.102/push (362).
  Queue: v0.6.102 = n936+k37 bundle (362); then n960+k38 (364) -> v0.6.103;
  n984+k39 (366) -> v0.6.104. SorryDB live ingestion still unverified;
  Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.102 merged n936+k37, 362; n960/k38 queue) — CURRENT

- v0.6.102 (n≤936 + k=37 bundle, 362/251/0.6.102) merged in this merge
  (branch agent/lead-erdos406-n936-k37: `erdos406_le_936` +
  `erdos137_k37_le_180`); v0.6.101 was released
  (tag 3c3c9b0, 14:52:16Z; 360/251/0.6.101). Queue: v0.6.102 bundle (362);
  then n960+k38 (364) -> v0.6.103; n984+k39 (366) -> v0.6.104. SorryDB live
  ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.102 pushed 0fde954, 362; n960+k38 prep) — CURRENT

- v0.6.102 (n≤936 + k=37 bundle, 362/251/0.6.102) merged 0fde954 and pushed;
  CI/Packaging running, tag/release pending (G7).
  `agent/lead-erdos406-n960-k38` prep: `erdos406_le_960` (n ≤ 936 -> n ≤ 960,
  by_cases on n≤936 + 24 explicit cases; 961 decidable + omega) and
  `erdos137_k38_le_180` (38-factor product, n≤180), build/sweep green
  (364/251/0.6.102), docs synced (README 364, CHANGELOG Unreleased).
  Awaiting v0.6.102 release -> merge n960-k38/bump 0.6.103/push (364).
  Queue: v0.6.103 = n960+k38 bundle (364); then n984+k39 (366) -> v0.6.104;
  n1008+k40 (368) -> v0.6.105. SorryDB live ingestion still unverified;
  Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.103 merged n960+k38, 364; n984/k39 queue) — CURRENT

- v0.6.103 (n≤960 + k=38 bundle, 364/251/0.6.103) merged in this merge
  (branch agent/lead-erdos406-n960-k38: `erdos406_le_960` +
  `erdos137_k38_le_180`); v0.6.102 was released
  (tag 0fde954, 15:14:54Z; 362/251/0.6.102). Queue: v0.6.103 bundle (364);
  then n984+k39 (366) -> v0.6.104; n1008+k40 (368) -> v0.6.105. SorryDB live
  ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.103 pushed 7a0f073, 364; n984+k39 prep) — CURRENT

- v0.6.103 (n≤960 + k=38 bundle, 364/251/0.6.103) merged 7a0f073 and pushed;
  CI/Packaging running, tag/release pending (G7).
  `agent/lead-erdos406-n984-k39` prep: `erdos406_le_984` (n ≤ 960 -> n ≤ 984,
  by_cases on n≤960 + 24 explicit cases; 985 decidable + omega) and
  `erdos137_k39_le_180` (39-factor product, n≤180), build/sweep green
  (366/251/0.6.103), docs synced (README 366, CHANGELOG Unreleased).
  Awaiting v0.6.103 release -> merge n984-k39/bump 0.6.104/push (366).
  Queue: v0.6.104 = n984+k39 bundle (366); then n1008+k40 (368) -> v0.6.105;
  n1032+k41 (370) -> v0.6.106. SorryDB live ingestion still unverified;
  Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.104 merged n984+k39, 366; n1008/k40 queue) — CURRENT

- v0.6.104 (n≤984 + k=39 bundle, 366/251/0.6.104) merged in this merge
  (branch agent/lead-erdos406-n984-k39: `erdos406_le_984` +
  `erdos137_k39_le_180`); v0.6.103 was released
  (tag 7a0f073, 15:39:06Z; 364/251/0.6.103). Queue: v0.6.104 bundle (366);
  then n1008+k40 (368) -> v0.6.105; n1032+k41 (370) -> v0.6.106. SorryDB live
  ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.104 pushed 3884205, 366; n1008+k40 prep) — CURRENT

- v0.6.104 (n≤984 + k=39 bundle, 366/251/0.6.104) merged 3884205 and pushed;
  CI/Packaging running, tag/release pending (G7).
  `agent/lead-erdos406-n1008-k40` prep: `erdos406_le_1008` (n ≤ 984 -> n ≤ 1008,
  by_cases on n≤984 + 24 explicit cases; 1009 decidable + omega) and
  `erdos137_k40_le_180` (40-factor product, n≤180), build/sweep green
  (368/251/0.6.104), docs synced (README 368, CHANGELOG Unreleased).
  Awaiting v0.6.104 release -> merge n1008-k40/bump 0.6.105/push (368).
  Queue: v0.6.105 = n1008+k40 bundle (368); then n1032+k41 (370) -> v0.6.106;
  n1056+k42 (372) -> v0.6.107. SorryDB live ingestion still unverified;
  Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.105 merged n1008+k40, 368; n1032/k41 queue) — CURRENT

- v0.6.105 (n≤1008 + k=40 bundle, 368/251/0.6.105) merged in this merge
  (branch agent/lead-erdos406-n1008-k40: `erdos406_le_1008` +
  `erdos137_k40_le_180`); v0.6.104 was released
  (tag 3884205, 16:06:31Z; 366/251/0.6.104). Queue: v0.6.105 bundle (368);
  then n1032+k41 (370) -> v0.6.106; n1056+k42 (372) -> v0.6.107. SorryDB live
  ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.105 pushed 3e60adf, 368; n1032+k41 prep) — CURRENT

- v0.6.105 (n≤1008 + k=40 bundle, 368/251/0.6.105) merged 3e60adf and pushed;
  CI/Packaging running, tag/release pending (G7).
  `agent/lead-erdos406-n1032-k41` prep: `erdos406_le_1032` (n ≤ 1008 -> n ≤ 1032,
  by_cases on n≤1008 + 24 explicit cases; 1033 decidable + omega) and
  `erdos137_k41_le_180` (41-factor product, n≤180), build/sweep green
  (370/251/0.6.105), docs synced (README 370, CHANGELOG Unreleased).
  Awaiting v0.6.105 release -> merge n1032-k41/bump 0.6.106/push (370).
  Queue: v0.6.106 = n1032+k41 bundle (370); then n1056+k42 (372) -> v0.6.107;
  n1080+k43 (374) -> v0.6.108. SorryDB live ingestion still unverified;
  Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.106 merged n1032+k41, 370; n1056/k42 queue) — CURRENT

- v0.6.106 (n≤1032 + k=41 bundle, 370/251/0.6.106) merged in this merge
  (branch agent/lead-erdos406-n1032-k41: `erdos406_le_1032` +
  `erdos137_k41_le_180`); v0.6.105 was released
  (tag 3e60adf, 16:31:54Z; 368/251/0.6.105). Queue: v0.6.106 bundle (370);
  then n1056+k42 (372) -> v0.6.107; n1080+k43 (374) -> v0.6.108. SorryDB live
  ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.106 pushed 30076a9, 370; n1056+k42 prep) — CURRENT

- v0.6.106 (n≤1032 + k=41 bundle, 370/251/0.6.106) merged 30076a9 and pushed;
  CI/Packaging running, tag/release pending (G7).
  `agent/lead-erdos406-n1056-k42` prep: `erdos406_le_1056` (n ≤ 1032 -> n ≤ 1056,
  by_cases on n≤1032 + 24 explicit cases; 1057 decidable + omega) and
  `erdos137_k42_le_180` (42-factor product, n≤180), build/sweep green
  (372/251/0.6.106), docs synced (README 372, CHANGELOG Unreleased).
  Awaiting v0.6.106 release -> merge n1056-k42/bump 0.6.107/push (372).
  Queue: v0.6.107 = n1056+k42 bundle (372); then n1080+k43 (374) -> v0.6.108;
  n1104+k44 (376) -> v0.6.109. SorryDB live ingestion still unverified;
  Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.107 merged n1056+k42, 372; n1080/k43 queue) — CURRENT

- v0.6.107 (n≤1056 + k=42 bundle, 372/251/0.6.107) merged in this merge
  (branch agent/lead-erdos406-n1056-k42: `erdos406_le_1056` +
  `erdos137_k42_le_180`); v0.6.106 was released
  (tag 30076a9, 17:00:43Z; 370/251/0.6.106). Queue: v0.6.107 bundle (372);
  then n1080+k43 (374) -> v0.6.108; n1104+k44 (376) -> v0.6.109. SorryDB live
  ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.107 pushed d8da55f, 372; n1080+k43 prep) — CURRENT

- v0.6.107 (n≤1056 + k=42 bundle, 372/251/0.6.107) merged d8da55f and pushed;
  CI/Packaging running, tag/release pending (G7).
  `agent/lead-erdos406-n1080-k43` prep: `erdos406_le_1080` (n ≤ 1056 -> n ≤ 1080,
  by_cases on n≤1056 + 24 explicit cases; 1081 decidable + omega) and
  `erdos137_k43_le_180` (43-factor product, n≤180), build/sweep green
  (374/251/0.6.107), docs synced (README 374, CHANGELOG Unreleased).
  Awaiting v0.6.107 release -> merge n1080-k43/bump 0.6.108/push (374).
  Queue: v0.6.108 = n1080+k43 bundle (374); then n1104+k44 (376) -> v0.6.109;
  n1128+k45 (378) -> v0.6.110. SorryDB live ingestion still unverified;
  Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.108 merged n1080+k43, 374; n1104/k44 queue) — CURRENT

- v0.6.108 (n≤1080 + k=43 bundle, 374/251/0.6.108) merged in this merge
  (branch agent/lead-erdos406-n1080-k43: `erdos406_le_1080` +
  `erdos137_k43_le_180`); v0.6.107 was released
  (tag d8da55f, 17:27:00Z; 372/251/0.6.107). Queue: v0.6.108 bundle (374);
  then n1104+k44 (376) -> v0.6.109; n1128+k45 (378) -> v0.6.110. SorryDB live
  ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.109 merged n1104+k44, 376; n1128/k45 queue) — CURRENT

- v0.6.109 (n≤1104 + k=44 bundle, 376/251/0.6.109) merged in this merge
  (branch agent/lead-erdos406-n1104-k44: `erdos406_le_1104` +
  `erdos137_k44_le_180`); v0.6.108 was released
  (tag 2d66de7, 17:55:41Z; 374/251/0.6.108). Queue: v0.6.109 bundle (376);
  then n1128+k45 (378) -> v0.6.110; n1152+k46 (380) -> v0.6.111. SorryDB live
  ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.109 pushed 6563b73, 376; n1128+k45 prep) — CURRENT

- v0.6.109 (n≤1104 + k=44 bundle, 376/251/0.6.109) merged 5b66d8d and pushed;
  CI/Packaging running, tag/release pending (G7).
  Next prep n1128+k45 (378) -> v0.6.110: generator gen_n1128_k45.py written
  (`erdos406_le_1128` + `erdos137_k45_le_180`); build/sweep/docs after release.
  Queue: v0.6.110 = n1128+k45 bundle (378); then n1152+k46 (380) -> v0.6.111;
  n1176+k47 (382) -> v0.6.112. SorryDB live ingestion still unverified; Q8
  deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.110 merged n1128+k45, 378; n1152/k46 queue) — CURRENT

- v0.6.110 (n≤1128 + k=45 bundle, 378/251/0.6.110) merged in this merge
  (branch agent/lead-erdos406-n1128-k45: `erdos406_le_1128` +
  `erdos137_k45_le_180`); v0.6.109 was merged
  (tag 6563b73; 376/251/0.6.109), release pending CI. Queue: v0.6.110 bundle
  (378); then n1152+k46 (380) -> v0.6.111; n1176+k47 (382) -> v0.6.112.
  SorryDB live ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.110 pushed 1aba8d7, 378; n1152+k46 prep) — CURRENT

- v0.6.110 (n≤1128 + k=45 bundle, 378/251/0.6.110) merged and pushed;
  CI/Packaging running, tag/release pending (G7).
  Next prep n1152+k46 (380) -> v0.6.111: generator gen_n1152_k46.py written
  (`erdos406_le_1152` + `erdos137_k46_le_180`); build/sweep/docs after release.
  Queue: v0.6.111 = n1152+k46 bundle (380); then n1176+k47 (382) -> v0.6.112.
  SorryDB live ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.111 merged n1152+k46, 380; n1176/k47 queue) — CURRENT

- v0.6.111 (n≤1152 + k=46 bundle, 380/251/0.6.111) merged in this merge
  (branch agent/lead-erdos406-n1152-k46: `erdos406_le_1152` +
  `erdos137_k46_le_180`); v0.6.110 was merged
  (tag PENDING_SHA/TIME; 378/251/0.6.110), release pending CI. Queue: v0.6.111
  bundle (380); then n1176+k47 (382) -> v0.6.112; n1200+k48 (384) -> v0.6.113.
  SorryDB live ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (v0.6.111 merged via prep 266f9a6, 380; n1176+k47 prep) — CURRENT

- v0.6.111 (n≤1152 + k=46 bundle, 380/251/0.6.111) merged and pushed;
  CI/Packaging running, tag/release pending (G7).
  Next prep n1176+k47 (382) -> v0.6.112: generator gen_n1176_k47.py to be
  written (le_1176 + k47); build/sweep/docs after release.
  Queue: v0.6.112 = n1176+k47 bundle (382); then n1200+k48 (384) -> v0.6.113.
  NOTE: v0.6.109/v0.6.110 tags missing (see recovery); workflow fixed — merge
  commits are final (prep SHA in STATUS), no post-merge fix commits.
  SorryDB live ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-17 (BLOCKER: heavy-corpus CI Lean-build hang) â€” CURRENT

- The CI `lean-build` job for the heavy corpus (378/380/382: n<=1128/1152/1176
  + k45/46/47) HANGS on GitHub runners: the job stays in_progress past the
  60m timeout with a stale run updatedAt (~1h), while local builds PASS
  (v0.6.112 prep 382 warm green; n1200+k48 384 local build 18300 jobs OK).
  ci.yml now has 60m job/step timeout; the earlier `-j 1` flag was invalid
  (`lake`: "unknown short option -j") and was removed.
- Decision needed (release G4 gate blocked): (a) larger runner (more CPU/RAM)
  for the lean-build job; (b) split build into fast-core + heavy
  Erdos406/137 jobs (<60m each); (c) gate exception (local verification
  only â€” not preferred); (d) runner/infra investigation. v0.6.111/110/112
  releases blocked pending resolution. Local builds are green.
## Addendum 2026-12-17 (v0.6.111 release commit M111 â€” supersedes the BLOCKER addendum) â€” CURRENT

- CORRECTION (evidence-based; confirmed by this commit's clean CI): the
  heavy-corpus CI Lean build is NOT hanging. Run 50161982244 (main 380,
  ci.yml 60m + plain `lake build`) reached [18294/18300]
  Built HCSMath.Erdos137 (135s) and was canceled at 6m44s only by a NEW
  dispatch on the same ref (concurrency group ci-main
  cancel-in-progress), not by the 60m timeout. The other ">60m" observations
  were superseded/cancelled runs or the invalid `lake build -j 1` commit
  (be5abbd). Heavy build ~7m warm; the 60m job/step timeout is sufficient.
  No human decision (a)-(d) needed.
- v0.6.111 release commit: content 380 (n<=1152 + k46); Lean identical to
  111 prep 45248e6 (prep VERSION 0.6.110, main 0.6.111; diff vs 9a6b042
  empty). This commit is FINAL for v0.6.111; auto-release tags it on green
  CI. No post-merge fix commits.
- 112 prep ce7bc66 (382, n1176+k47) rebased onto this commit; merge112.py
  -> v0.6.112. 113 scratch bbf5041 (384) ready.
- SorryDB live ingestion still unverified; Q8 deploy pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-18 (Plan V10 created; main CI red exit 143; tag/release anomaly) CURRENT

- **Plan V10** (`AGENT_PLAN_V10.md`) created and committed locally: active masterplan
  superseding the execution order of V4-V9; HARD GATES v3 (G1-G16) with
  self-healing trace/attempt-ledger gate G15 and prover-honesty gate G16;
  long horizon v0.6.111 -> v3.0.0 (stable definitions, no dates); prover +
  attempts/try ledger specification; self-healing exit-143 playbook (<=3
  evidenced attempts then `blocked`); Q-V10-0..Q-V10-14 queue. `AGENTS.md`
  pointer updated to V10 active. **2-minute reminder automation created**
  (id `aut_287a9772f001ZUlqXoaiS4oLAi`, reminder only, never a wait/gate).
- **Baseline confirmed:** main = `4ba1860085e917dfcf1147aab14f664f45db5b84`
  (v0.6.111, 380/251); `self_audit` ok 380/251/0.6.111, 323 files,
  0 failures / 0 warnings. Toolchain v4.36.0, Mathlib
  `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`.
- **CI CURRENT STATE (P0):** run `50218720132` on `4ba1860` = failure.
  Python tests (Linux/Windows) and sorry/admit audit green; Lean job
  "Fetch Mathlib oleans and build" started 03:40:23Z, terminated 03:52:07Z
  (~11m44s) with exit 143 (SIGTERM, no compile error) at
  `[18294/18300] Built HCSMath.Erdos137`; Axiom audit/sweep/leanchecker
  steps and auto-release (`50220373495`, skipped) not reached. Earlier
  green run 50161982244 and the M111 clean-CI note remain historical;
  the red rerun is the current status. Prior run `50200292681` on
  `84d1b37` also failed exit 143. Q-V10-1: <=3 evidenced diagnosis
  attempts (runner/cancel/timing -> split + warm cache -> rerun), else
  `ci_infra` blocked with exact decision; no release on red CI.
- **Tag/release anomaly (open):** latest GitHub release v0.6.109 published
  2026-12-17T19:25:51Z targets `6563b73` (VERSION 0.6.109); tag v0.6.109
  points to `5a98f56` (VERSION 0.6.111); tags v0.6.110/v0.6.111 missing.
  Forward release allowed after green CI; moving/deleting the existing tag
  is human-gated (G7) - decision needed if tag surgery is desired.
- **Local hardening stack:** branch `agent/lead-z3-mcp-agents-hardening`
  tip `0ca24c5` = F-H193..F-H195 + 7 tests, counts 521 (previous tips
  `7e3aa45` 514 F-H181..F-H183 accepted/implemented; `89112eb` 494);
  NOT pushed; merge-vs-hold decision pending (ack234/238). Other parallel
  worktrees/branches preserved; no force-push/overwrite.
- **SHWTY dispositions pending:** F-H184..F-H186 (`adversarial.py`),
  F-H187..F-H189 (`build_packaging.ps1`), F-H190..F-H192 (`status_page.py`),
  F-H196..F-H198 (`experiments.py`), hunt78 claim on `kernel.py`
  (F-H199+); F-H193..F-H195 implemented locally on `0ca24c5`.
- **Next work (Q-V10-1/2/3/5):** CI diagnosis -> release/tag decision
  record -> hardened stack review + full local gate -> v0.6.112 prep
  `2a52519` (382: n<=1176+k47) release after CI green, then v0.6.113
  prep `bbf5041` (384). Q8 Vercel deploy and SorryDB live ingestion
  remain decisions (`unverified` until dated live run).
- **V10 Q-V10-3 evidence (2026-12-18):** hardened stack
  `agent/lead-z3-mcp-agents-hardening` @ `0ca24c5` — self_audit OK
  (380/521/0.6.111, 326 files), unittest 521 tests OK (skipped=6,
  36.6s), `test_packaging` 11/11 OK. The log lines "FAIL unexpected
  artifacts: ['b.txt']" / "FAIL path escapes artifact roots:
  ../dist-exe/app.exe" are expected negative-test output of the hardened
  `scripts/checksums.py` (it must reject unexpected artifacts/parent
  escapes), not gate failures. Remaining Q-V10-3 gate: Lean
  build/sweep/leanchecker on 0ca24c5; owner merge-vs-hold (ack234/238)
  pending. No merge.
- **Local pipeline:** M442–M555 (0.6.442–0.6.555, 1042–1268) prep/final
  built locally, self_audit OK, NOT pushed; no tags/releases past
  v0.6.109. CI on main still red 50218720132 (exit 143); decision
  (a) larger runner vs (c) documented gate exception still pending.
- No v1.0.0/v2.0.0/prize claims. No external publishing.
## Addendum 2026-12-18T05:48Z (hunt80-82 findings; CI rerun; stack dirty) CURRENT

- **Main Python gate green:** 251 tests OK (skipped=1, 124.7s) on `4ba1860`;
  `self_audit` ok 380/251/0.6.111, 323 files, 0/0. (Log:
  `%TEMP%\opencode\tests_main.log`.)
- **CI rerun of 50218720132:** rerun started 2026-12-18T05:40:51Z, Lean job
  started 05:40:55Z; at ~06:00Z still `in_progress` with a stale
  `updatedAt` (~05:40:56Z). This is NOT a second failed observation and
  NOT green: no conclusion until the run finishes. If it fails again with
  exit 143, that is evidenced attempt 2 of Q-V10-1 (split + warm cache).
- **Hardening stack:** committed tip `97b626d` (F-H196..F-H198, counts 519);
  worktree `z3mcaph` has UNCOMMITTED changes (`M src/hcsmath/kernel.py`,
  `?? tests/test_kernel_hardening2.py`, 526 tests in dirty tree, 2 packaging
  failures from the dirty kernel change) -> not gate-able and NOT to be
  merged; the branch is moving, so merge review must pin a committed tip.
  Earlier tip `0ca24c5` had 521 committed tests. No force-push/overwrite.
- **New SHWTY findings (awaiting Lead disposition, add to Q-V10-4):**
  hunt80 `ci.yml` -> F-H205 (cache key/restore-keys/unpinned elan installer/
  cached-toolchain trust), F-H206 (declaration coverage: hardcoded core lists
  vs leanchecker list, default-target-only build, sorry scan fails open),
  F-H207 (persist-credentials + floating pip/build supply chain in jobs that
  execute repo code); hunt81 `packaging.yml` -> F-H208 (attestation scope only
  wheel/sdist, floating build tools, attestation on any non-PR event),
  F-H209 (smoke weak: no version/count/formal assertion, glob wheel, hung EXE),
  F-H210 (workflow trigger scope, credential persistence, packaging on all
  branches/tags); hunt82 `auto-release.yml` -> F-H211..F-H213 reserved
  (report pending). These directly affect the CI/release integrity workstream;
  implementation must not weaken the exit-143 diagnosis or G4/G13.
- **v0.6.112 prep:** `2a52519` (382 = n<=1176 + k47) `self_audit` ok
  382/251/0.6.111, 304 files, commit "docs sync; v0.6.112 prep queued".
  Full local gate (build/sweep/leanchecker/delta/clean rebuild) still to be
  run; release blocked until CI green (G4/G13).
- **Decisions still open:** tag surgery for v0.6.109 (human-gated); Q8 Vercel
  deploy; SorryDB live ingestion vs `unverified`; merge-vs-hold of the moving
  hardening stack at a pinned committed tip.
## Addendum 2026-12-18T05:52Z (claim posted; stack snapshot; rerun attempt 2; gate112) CURRENT

- **Q-V10-1/2 claim posted and signature-verified:** Lead clearsigned comment
  7831659623 on issue #1 (claim for the CI exit-143 diagnosis and the
  tag/release anomaly record; no tag move/release/external publishing; <=3
  evidenced attempts then blocked). Plan/STATUS commits: 13a36a9, 9cfbd68.
- **Stack snapshot `97b626d` (committed, clean):** `self_audit` ok
  380/519/0.6.111 (326 files); 519 Python tests OK (skipped=5, 37.4s).
  Diff vs main contains 0 `.lean`/`.toml`/`.yml` files, so Lean/CI are
  unaffected by the stack; Python/self_audit gate green at this pinned tip.
  The worktree `z3mcaph` is dirty (`M kernel.py`, untracked
  `test_kernel_hardening2.py`) -> not gate-able/mergeable; pin 97b626d
  for any merge review. Branch still moving (new commits expected).
- **CI rerun attempt 2:** previous attempt (05:40:51Z) was stale and
  canceled at 05:50:19Z without a conclusion; rerun `50218720132` started
  05:51:25Z. No conclusion yet; not red/green. If it exits 143 again ->
  attempt 3 = split fast-core/heavy + pinned elan-installer SHA
  (`4E745B036B1B79A11C88EFD607032CF10BF81ED51EADA7A8428078975CB26727`
  fetched 2026-12-18) + cache key includes `lake-manifest.json`, no prefix
  restore-key, toolchain version check, `persist-credentials: false`.
- **v0.6.112 prep gate:** clean detached worktree at `2a52519` (382) is
  running `gate112.ps1` (self_audit -> 251 tests -> lake cache/get/build
  -> AxiomAudit -> axiom sweep -> leanchecker core); log
  `%TEMP%\opencode\gate112.log`. Release still blocked on CI green.
## Addendum 2026-12-18T05:58Z (CI split pushed; fast core green; heavy pending) CURRENT

- **CI split + pin fixes pushed** (`64badf91` split; `f0a8f928` version-grep
  fix). First split run `64badf91` failed in ~20s because my guard grepped
  for `v4.36.0` but Lean prints `version 4.36.0`; fixed in `f0a8f928`.
  This is a workflow bug fix, not an infrastructure attempt.
- **Run `50235883539` on `f0a8f928`:** `lean-core` GREEN (05:55:26-43Z,
  validates pinned elan installer SHA + toolchain check), Python
  Linux/Windows + sorry audit GREEN; `lean-build` (full Mathlib corpus)
  started 05:55:27Z and is still running. Fast core + isolated heavy
  job is the attempt-2/3 split+warm-cache configuration from Q-V10-1.
- **gate112 (prep `2a52519`, 382):** `self_audit` ok, 251 tests OK,
  `lake exe cache get` complete (cache tool 62/62); full `lake build`
  running. Log `%TEMP%\opencode\gate112.log`.
- **Next:** if heavy green -> auto-release v0.6.111 on `f0a8f928`
  (VERSION 0.6.111, tags 0.6.110/111 missing; release backlog partially
  cleared) and prepare v0.6.112 from `2a52519` (382) with VERSION bump;
  if heavy exits 143 again -> `ci_infra` blocked with the exact decision
  (larger runner / GitHub support / documented gate exception), no release.
## Addendum 2026-12-18T13:57Z (heavy runner shutdown; circuit breaker; local gate rerun) CURRENT

- **Heavy-build failure evidence (run `50235883539`, `f0a8f928`):** the split
  workflow's fast-core job is GREEN and Python/audit are GREEN, but
  `lean-build` failed: build reached `[18294/18300] Built HCSMath.Erdos137`
  at 05:59:58Z, then the runner received a shutdown signal at 06:07:45Z
  with exit 143 (no compile error; ~7m47s silence after the last build).
  This is the second heavy-build runner shutdown at ~18294/18300 after
  ~11m (the original 03:52 run also stopped at 18294/18300 with exit 143).
  The split+warm-cache change did not prevent the external runner
  termination; it is not a compile failure.
- **Circuit breaker (G15):** 3+ evidenced heavy-build failures without a
  code fix; Q-V10-1 is `ci_infra` BLOCKED for release purposes. Exact
  decision needed: (a) larger runner, (b) identify/build only the remaining
  6 modules in a separate job/step with its own 60m budget (tail split),
  (c) GitHub support/runner investigation, (d) documented local-only gate
  exception (not preferred). No v0.6.111/v0.6.112 release; Auto Release
  `50237488388` was skipped.
- **Environment note:** server restart/time gap - this session resumed at
  13:57Z; the earlier gate112 background build was cancelled. The clean
  prep worktree at `2a52519` (382) still has a warm `.lake`; a full local
  `lake build` was restarted to complete the gate and identify the remaining
  tail modules. Log `%TEMP%\opencode\gate112_build.log`.
- **Parallel work preserved:** local pipeline note advanced to M538
  (0.6.538, 1234) by another agent; STATUS/plan commits are local/pushed
  as recorded; no force-push/overwrite.
## Addendum 2026-12-18T14:00Z (stack tip 28c3267; new hunt findings F-H466+; CI blocked) CURRENT

- **Hardening stack committed tip `28c3267`** (F-H199..F-H201 kernel
  follow-up, 7 tests, counts 526; previous 97b626d 519). The worktree
  `z3mcaph` is dirty (`M scripts/loop_once.py`, `M src/hcsmath/agents.py`,
  `M web/py/hcsmath/agents.py`, `?? tests/test_loop_once_hardening.py`),
  so the committed tip is the reviewable snapshot; the branch is still
  moving and the dirty worktree is not gate-able/mergeable.
- **New helper findings awaiting Lead disposition** (issue #1 comments
  ~929-943, hunts ~165-174): F-H466..F-H487 across `search.py`,
  `__init__.py`, `counterexample.py`, `z3backend.py` (e.g. F-H478 search
  evidence unbound to theorem_cmd/hash; F-H481 stale `__version__`
  provenance; F-H484 counterexample evidence unbound/mutable; plus
  F-H466..F-H477). Q-V10-4 extended to F-H466..F-H487; all are candidates
  only, no status upgrades, no helper pushes/tags/releases.
- **CI/main state:** main `f0a8f928` unchanged; heavy build still
  `ci_infra` blocked (runner shutdown at 18294/18300, 06:07:45Z); Auto
  Release skipped; helper reports CI total 1516 with the known lead-owned
  failures (CI 50235883539, Packaging 50235883488, AutoRelease
  50237488388). No release; exact decision (a-d) as recorded 13:57Z.
- **gate112 local build** (prep `2a52519`, 382) restarted with a warm
  `.lake`; full-build log `%TEMP%\opencode\gate112_build.log`; remaining
  sweep/audit/leanchecker/tests after it completes.
## Addendum 2026-12-18T14:05Z (stack 28c3267 review, old ci.yml conflict, prep build running) CURRENT

- **Q-V10-1 blocked `ci_infra`:** signed blocker comment 7842561511 posted
  on issue #1 with options (a) larger runner, (b) tail-split job for the
  remaining 6 modules with its own 60m budget, (c) GitHub support/runner
  investigation, (d) local-only exception (not preferred). No release;
  Auto Release skipped. Three heavy failures; G15 circuit breaker.
- **Stack review `28c3267` (F-H199..F-H201, 526 tests):** clean worktree
  `lead-review-28c3267`: self_audit ok 380/526/0.6.111 (327 files);
  526 tests OK (skipped=5, 110.7s). 78-file diff vs main, 0 `.lean`
  files, BUT the old pre-split `ci.yml` (no `lean-core`, old `~/.elan`
  cache, no installer SHA, no `persist-credentials: false`) -> merging as-is
  would revert the CI split; rebase/merge with main and re-apply the split
  first. Worktree `z3mcaph` dirty (`loop_once.py`, `agents.py`, web copy,
  new test) -> not gate-able; branch moving.
- **Prep `2a52519` (382):** full local `lake build` restarted 13:58Z
  (14:58 local) with warm `.lake`, still running (CPU-active); log
  `%TEMP%\opencode\gate112_build.log`. Remaining sweep/audit/leanchecker/
  tests after completion.
- **Helper backlog:** F-H466..F-H487 (hunts ~165-174) awaiting disposition;
  Q-V10-4 extended; no status upgrades.
## Addendum 2026-12-18T14:08Z (disposition batch, hunt174 F-H487-489, prep build running) CURRENT

- **Lead disposition batch posted:** signed comment 7842794127 on issue #1.
  hunt174 (z3backend.py) F-H487..F-H489 accepted as candidates and queued
  in Q-V10-4; bulk F-H466..F-H489 accepted as candidates (search/__init__
  /counterexample/z3backend/repl_adapter), each fix needing regression
  tests + independent audit; duplicates/cross-references acknowledged;
  no status upgrades, no helper pushes/tags/releases. hunt175
  (repl_adapter.py) in flight; next batch on report.
- **Commits:** plan/STATUS addenda 7e022cfd (14:05Z); blocker comment
  7842561511; disposition 7842794127. Main `f0a8f928` (CI split) unchanged;
  no release; Q-V10-1 still `ci_infra` blocked.
- **prep `2a52519` (382):** local `lake build` still running (warm `.lake`,
  CPU-active lean since ~13:59Z); log `%TEMP%\opencode\gate112_build.log`;
  remaining sweep/audit/leanchecker/tests after completion.
- **Stack `28c3267`:** clean review green (526 tests OK, self_audit
  380/526/327), old pre-split ci.yml -> rebase/merge with main and
  re-apply CI split before any merge.
## Addendum 2026-12-18T14:20Z (parallel v0.6.112 branch; our ci-base prep; build still running) CURRENT

- **Parallel branch `agent/lead-v06112` @ `859ac4ed`:** local-only
  "release(v0.6.112) final commit M112 — prep 2a52519 (382), ci split
  fix" + docs addendum; VERSION 0.6.112, but it does NOT include the
  CI-split commits `f0a8f928`/`64badf91` and still has the old pre-split
  ci.yml. Not pushed; do not duplicate-push. Owner/parallel lead to decide
  which local v0.6.112 to use.
- **Our clean prep `agent/lead-v06112-ci-base` @ `b9003f51`:** based on
  `f0a8f928` (CI split) + cherry-picked 382 content (`2a52519`) +
  VERSION/pyproject/CHANGELOG 0.6.112; `self_audit` ok
  382/251/0.6.112 (305 files). Not pushed; ready to merge/push only when
  CI is green (or on explicit owner decision). Local build for the Lean
  content is being re-verified in `prep112-review` (`2a52519`).
- **prep112-review build (`2a52519`, 382):** still running (warm `.lake`,
  lean CPU-active since ~13:59Z); log `%TEMP%\opencode\gate112_build.log`;
  no BUILD_EXIT yet. Remaining sweep/audit/leanchecker/tests after it.
- **No release; Q-V10-1 still `ci_infra` blocked; blocker 7842561511 and
  disposition 7842794127 posted.**
## Addendum 2026-12-18T14:30Z (disposition batch 2, hunt176, prep build) CURRENT

- **Disposition batch 2 posted:** signed comment 7842944863. hunt175
  (repl_adapter.py) F-H490..F-H492 accepted as Q-V10-4 candidates; bulk
  F-H466..F-H492 accepted as candidates with the standing no-status-upgrade
  rules; hunt176 (translator.py) claim acknowledged, report pending next
  batch. No release; Q-V10-1 still `ci_infra` blocked.
- **prep112-review build (`2a52519`, 382):** still running (warm `.lake`,
  lean CPU-active); log `%TEMP%\opencode\gate112_build.log`; no BUILD_EXIT
  yet. The parallel `agent/lead-v06112` @ `859ac4ed` also has a v0.6.112
  prep (old ci.yml); our `agent/lead-v06112-ci-base` @ `b9003f51` carries
  the CI split and self_audit 382/251/0.6.112. Owner to choose one release
  candidate; no push until CI green or explicit decision.
- **Local main** has parallel commit `700d6c75` (M545–M548 docs) on top of
  our docs; `origin/main` remains `f0a8f928`; no force-push.
## Addendum 2026-12-18T14:35Z (prep build aborted by operator kill; not a code failure) CURRENT

- **prep112-review build (`2a52519`, 382):** reached
  `[18290/18300] Building HCSMath.Erdos406` after 1037s, then was aborted
  by an operator `Stop-Process` on the lean child (exit 4294967295) -
  **not a code failure**; ~10 modules remained. Resource contention with
  parallel builds in other worktrees. The Lean content is identical to the
  parallel M112 branch `859ac4ed` and to our ci-base `b9003f51`; their
  build/CI evidence will cover it. Do not retry the full build while
  parallel builds run; resume later only if needed.
- **hunt176 (translator.py) report pending**; disposition batch 3 on
  receipt. Q-V10-1 still `ci_infra` blocked; no release; decision a-d
  still requested from Tim/owner (7842561511).
## Addendum 2026-12-18T14:50Z (disposition batch 3, local parallel commit) CURRENT

- **Disposition batch 3 posted:** signed comment 7843138779. hunt176
  (translator.py) F-H493..F-H495 accepted as Q-V10-4 candidates (bounded
  parsers/input caps, reserved-word/AST validation before Lean emission,
  NL/LaTeX round-trip); bulk F-H466..F-H495 accepted as candidates with
  standing no-status-upgrade rules. hunt177 in flight; batch 4 on report.
- **Local main** has parallel unpushed commit `d34d53fe` (M551 docs) on top
  of our docs; `origin/main` remains `f0a8f928`; no force-push. Next main
  writer/owner to coordinate pushes (parallel commits include M545–M551
  pipeline notes and Q-V10-3 notes).
- **Stack `6139ec2b`** non-Lean gate green (562 tests OK, self_audit
  380/562/329), old pre-split ci.yml -> merge must re-apply the CI split.
  **No release; Q-V10-1 still `ci_infra` blocked.**
## Addendum 2026-12-18T14:28Z (disposition batch 4, timestamp note) CURRENT

- **Disposition batch 4 posted:** signed comment 7843300022. hunt177
  (api.py) F-H496..F-H498 accepted as Q-V10-4 candidates (schema-enforcing
  dispatch, fail-closed HTTP/body caps/bind guard/timeouts, envelope
  provenance + honest annotations); bulk F-H466..F-H498 accepted as
  candidates with standing no-status-upgrade rules. hunt178 in flight;
  batch 5 on report.
- **Timestamp note:** some addendum headings are local Berlin time or
  approximate; commit `%cI` (UTC) is authoritative. Parallel addenda headed
  15:35Z/15:50Z correspond to commits at 14:17Z/14:18Z (+01:00 local).
- **No owner decision on Q-V10-1 yet** (blocker 7842561511); CI still
  `ci_infra` blocked; no release; Auto Release skipped.
## Addendum 2026-12-18T14:30Z (ci-base non-Lean gate green) CURRENT

- **Our v0.6.112 ci-base `b9003f51`:** non-Lean gate green - 251 Python
  tests OK (skipped=1, 34.2s) and `self_audit` ok 382/251/0.6.112
  (305 files). Lean content is the same 382 as the parallel M112 branch
  `859ac4ed`; the full local build reached 18290/18300 (Erdos406) before
  an operator kill (not a code failure). ci-base carries the CI split
  (`f0a8f928`) and is ready to push/merge when CI is green or the owner
  decides; no push yet.
- **No hunt178 report and no owner decision** in issue #1 yet; Q-V10-1
  still `ci_infra` blocked (7842561511). No release; Auto Release skipped.
## Addendum 2026-12-18T14:35Z (stack-merge integration branch; hunt178 claim) CURRENT

- **Integration branch `agent/lead-stack-merge` @ `64047bf5`:** merge of
  stack `6139ec2b` (F-H160..F-H171, 562 tests) with `f0a8f928` (CI split
  + docs). Clean worktree gate: `self_audit` ok 380/562/0.6.111 (330
  files); **562 Python tests OK (skipped=7, 42.2s)**; `ci.yml` contains
  the split (`lean-core`, pinned elan SHA, exact cache key,
  `persist-credentials: false`); 0 Lean/lakefile changes. Not pushed;
  candidate for the parallel Lead/owner merge review (it resolves the old
  pre-split ci.yml conflict by taking main's split). The parallel Lead
  still owns the stack branch; no overwrite/force-push.
- **hunt178 claim** on `src/hcsmath/attempts.py` (comment 957, F-H499..F-H501
  expected) - report pending -> disposition batch 5. Q-V10-1 still
  `ci_infra` blocked; no owner decision yet; no release.
## Addendum 2026-12-18T14:40Z (CI checkpoint draft branch; stack-merge ready) CURRENT

- **Draft branch `agent/lead-ci-checkpoint` @ local commit:** `ci.yml`
  split the heavy build into a 5-min bulk step (`timeout 300 lake build`,
  artifacts persist) plus a 60-min resume step (`lake build`), job timeout
  90m. YAML valid; **not pushed, no CI run**. It is a draft for owner
  approval (b) only; if the shutdown is a global ~11m job cap, it is
  insufficient and (a)/(c) are required. No release/claim.
- **Integration branch `agent/lead-stack-merge` @ `64047bf5`** (stack
  6139ec2b + f0a8f928 CI split/docs): self_audit 380/562/330, 562 tests
  OK (skipped=7, 42.2s), ci.yml split present, 0 Lean changes; not pushed,
  candidate for parallel Lead/owner merge review.
## Addendum 2026-12-18T14:37Z (disposition batch 5, hunt178) CURRENT

- **Disposition batch 5 posted:** signed comment 7843575049. hunt178
  (attempts.py) F-H499..F-H501 accepted as Q-V10-4 candidates (strict
  record identity/hash validation, field allow-listing/duplicate-key
  detection, bounded streaming reads/limits, fail-closed clamping); bulk
  F-H466..F-H501 accepted as candidates with standing no-status-upgrade
  rules. hunt179 in flight; batch 6 on report. No release; Q-V10-1 still
  `ci_infra` blocked; checkpoint draft and stack-merge branches ready but
  not pushed.
## Addendum 2026-12-18T14:42Z (gate112 kill clarification; parallel M552-M554) CURRENT

- **Clarification posted:** signed comment 7843618217. The gate112
  `HCSMath.Erdos406` exit -1 / BUILD_EXIT=1 was caused by an operator
  `Stop-Process` on lean PID 14312 at ~18290/18300 after ~1037s, **not** a
  Lean compile error or a 382-prep code defect. The parallel
  `LEAN_NUM_THREADS=1` retry is not evidence of a failing build; do not
  record it as one. Lean gate for 382 remains open until a clean build/CI.
- **Parallel local commits** `bcf1aceb`/`730d7bdd` (M552–M554,
  1262–1266 declarations) are integrated in local main; no push/tag/
  release; local pipeline continues. `origin/main` still `f0a8f928`.
- **hunt179 claim** on `src/hcsmath/fidelity.py` (comment 959,
  F-H502..F-H504 expected) - report pending -> disposition batch 6.
- No owner decision on Q-V10-1; no release.
## Addendum 2026-12-18T14:45Z (stack 6139ec2b non-Lean gate green; prep abort noted) CURRENT

- **Stack review at committed tip `6139ec2b`** (F-H160..F-H171 loop_once +
  graphics hardening, 36 tests, counts 562): clean worktree
  `lead-review-6139ec2b` -> `self_audit` ok 380/562/0.6.111 (329 files);
  **562 Python tests OK (skipped=7, 75s)**. Diff vs main: 0 `.lean`/
  lakefile/manifest changes, but the old pre-split `ci.yml` (no
  `lean-core`, no installer SHA, no `persist-credentials: false`) -> any
  merge must re-apply the CI split (or merge main into the stack first).
  The parallel Lead is implementing F-H160+ on this branch; pin 6139ec2b
  for review, do not commit/duplicate their work.
- **Prep build abort:** the `2a52519` (382) local build reached
  `[18290/18300] Building HCSMath.Erdos406` (1037s) and was aborted by an
  operator `Stop-Process` (exit 4294967295) - **not a code failure**;
  ~10 modules remained. Parallel M112 `859ac4ed` and our ci-base `b9003f51`
  remain the v0.6.112 candidates; no push until CI green/owner decision.
- **hunt176 (translator.py) report pending**; disposition batch 3 on
  receipt. Q-V10-1 still `ci_infra` blocked; no release; decision a-d
  requested from Tim/owner (7842561511).
## Addendum 2026-12-18T14:25Z (parallel local commit 700d6c75/M548; prep build running) CURRENT

- **Parallel local commit `700d6c75`** (not pushed): local pipeline M545–M548
  (0.6.545–0.6.548, 1248–1254 declarations) prep/final chain, plus Q-V10-3
  non-Lean gate note at committed tip `28c3267`. Local main is 8 commits
  ahead of `origin/main` (`f0a8f928`), including our docs/CI commits and
  theirs; no force-push, no overwrite. Pushing will include both; owner to
  coordinate the next main writer.
- **v0.6.112 local preparations (both unpushed):**
  - parallel `agent/lead-v06112` @ `859ac4ed` (382, VERSION 0.6.112,
    old pre-split ci.yml, based on 2a52519/4ba1860);
  - our `agent/lead-v06112-ci-base` @ `b9003f51` (based on `f0a8f928`
    CI split + 382 content + VERSION/pyproject/CHANGELOG 0.6.112,
    self_audit ok 382/251/0.6.112, 305 files).
  Owner/parallel lead to choose one for the eventual release; our ci-base
  carries the CI split and is ready when CI is green.
- **prep112-review build (`2a52519`, 382):** still running (warm `.lake`,
  lean CPU-active); log `%TEMP%\opencode\gate112_build.log`; no BUILD_EXIT
  yet. Remaining sweep/audit/leanchecker/tests after completion.
- **No release; Q-V10-1 still `ci_infra` blocked; blocker 7842561511 and
  disposition 7842794127 posted.**
## Addendum 2026-12-18T16:50Z (local pipeline M545–M556; Q-V10-3 non-Lean gate at 28c3267; gate112 Lean build failed at Erdos406) CURRENT

- **Local prep/final chain (not pushed):** M545 prep `41c55762`/final
  `567cf50c` (1248/251/0.6.545); M546 prep `d8d15a0`/final `e7d2d21a`
  (1250/0.6.546); M547 prep `749b86e`/final `2253dd16` (1252/0.6.547);
  M548 prep `41b1698`/final `5e7547ba` (1254/0.6.548); M549 prep
  `ae30fc7d`/final `d5663e2a` (1256/0.6.549); M550 prep `bb6c0b5f`/final
  `e52dae8d` (1258/0.6.550); M551 prep `53bc5ff`/final `9fb46046`
  (1260/0.6.551); M552 prep `76404e0`/final `9b6339f7` (1262/0.6.552);
  M553 prep `439edd5`/final `34927d43` (1264/0.6.553);
  M554 prep `28fd291`/final `99ba40dc` (1266/0.6.554);
  M555 prep `879d117`/final `182ba211` (1268/0.6.555). Each: self_audit
  OK (0 warnings, 304 files), README/web/CHANGELOG synced, branches
  `agent/lead-erdos406-n*` / `agent/lead-v0654*`; no push/tag/release;
  no tags/releases past v0.6.109.
- **Q-V10-3 non-Lean gate at committed tip `28c3267`:** clean worktree
  `z3mcaph_clean` — self_audit OK 380/526/0.6.111 (327 files, 0
  warnings); unittest 526 OK (skipped=5, 151.4s, exit 0). Diff vs main:
  78 files, 0 `.lean`/`lakefile*`/`lean-toolchain`. Lean
  build/sweep/leanchecker therefore carry from the v0.6.111 Lean gate; a
  full fresh rebuild at `28c3267` was not re-run (no Lean delta; warm
  `.lake` absent in the clean worktree; main heavy CI red is a runner
  shutdown at 18294/18300, not a compile error). Merge-vs-hold still
  pending (ack234/238); no merge. Before any merge: rebase/merge with
  main and re-apply the CI split (stack has the old pre-split ci.yml).
- **gate112 (prep `2a52519`, 382):** full local `lake build` FAILED:
  after all other targets built (to ~18295/18300), `HCSMath.Erdos406`
  exited -1 (4294967295, no Lean compile error); `lake build` exit 1
  (`BUILD_EXIT=1`, log `gate112_build.log`). Retry of the single module
  with `LEAN_NUM_THREADS=1` started 16:05Z in background (PID 10148),
  no conclusion yet; the module took ~1037s in the parallel build, so a
  full retry is hours on 1 CPU. Not a fake green; Lean gate remains
  open. The hardened stack has 0 Lean delta vs main, so this does not
  block the Q-V10-3 non-Lean gate; a green build would complete the
  Lean carry evidence for 382; the 380 Lean corpus is a subset.
- **Q-V10-4:** unchanged — F-H466..F-H489 candidates only (disposition
  batch 7842794127), no status upgrades, no helper pushes/tags/releases.
- **Q-V10-1/2:** unchanged — Q-V10-1 `ci_infra` blocked (decision a-d
  pending, blocker 7842561511); Q-V10-2 tag/release anomaly documented
  (v0.6.109 mis-pointed at `5a98f56`; v0.6.110/111 tags missing), no
  surgery. No release.
## Addendum 2026-12-19 (V11 transition; V10 retired) CURRENT

- V11 supersedes V10 from 2026-12-18T18:30Z (`AGENT_PLAN_V11.md`, Lead
  V11 `E2D2…358D`). Main `61670ce8`, `VERSION 0.7.10`, releases
  v0.7.0–v0.7.10, CI green (`50535898443` / Auto Release
  `50536176242`). V10 `ci_infra` blocker obsolete on the V11 mainline;
  local V10 docs commits are unpushed (26 ahead / 71 behind origin) and
  must not be pushed.
- Helper reports: V15-R20 PASS WITH NOTES; V16 A01–A10 (comment 1211)
  = A01–A08/A10 PASS WITH NOTES, A09 BLOCKED (duplicate DOM id `audit`
  in `ui.py`), A11–A14 pending fixes. V11 owns dispositions.
- OQ-13 open: Tim plaintext authorization for the V11 key/queue; V11
  private key not on this machine, so this V10 session cannot sign V11
  tasks. Draft queue `docs/SHWTY_V11_20DAY_QUEUE_DRAFT.md` (not issued)
  ready for V11/Tim. No V11 execution, no push/tag/release.
