# Release Notes V23 — v3.3.0 / v3.4.0 / v3.5.0 / v3.6.0 / v3.7.0 / v3.8.0 / v3.9.0 / v3.10.0 / v3.11.0 / v3.12.0 / v3.13.0 / v3.14.0 / v3.15.0 / v3.16.0 (2026-12-26)

Evidence-based release notes for the fourteen V23 consolidation releases of
HCSMath-Research-Engine. Every row below is either **verified live** during
the creation of this document (2026-12-26, via `git`, `gh`, and
`scripts/verify_release.py` against `timfromhcs/HCSMath-Research-Engine`)
or **contract-stated** from the post-merge receipts in
`research/contracts/v3.3.0.md` … `v3.16.0.md`. Anything not in
the repo or not re-verified is marked **unverified**. The v3.16.0 section
was written **before** publication and is **still PENDING** at time of
writing (2026-12-26T15:37Z): `gh release view v3.16.0` returns "release not
found"; CI run `51969210071` on candidate commit `cb8e198…` is `in_progress`.
All v3.16.0 live-evidence fields are marked **PENDING LIVE VERIFICATION**.
The v3.12.0 section
was written **before** publication and has since been updated with live
`gh` evidence (published `2026-12-26T14:37:26Z`; CI `51961581375` and
Auto Release `51962070230` success on `f67bd89…`; 8 assets;
`verify_release.py` exit 0). The v3.13.0 section was likewise written
**before** publication and has since been updated with live `gh` evidence
(published `2026-12-26T14:55:16Z`; CI `51963290737` and Auto Release
`51964051837` success on `85bd62d…`; 8 assets; `verify_release.py` exit 0). The v3.14.0 section was written **before** publication and has since been updated with live `gh` evidence (published `2026-12-26T15:12:36Z` on release commit `d7ce167…`; CI `51965037252` and Auto Release `51966139296` success; 8 assets; `verify_release.py` exit 0). The v3.15.0 section was written **before** publication and has since been updated with live `gh` evidence (published `2026-12-26T15:29:35Z` on release commit `1350ea3…`; CI `51967205063` and Auto Release `51968092091` success; 8 assets; `verify_release.py` exit 0).

## v3.3.0 — consolidated V23 release

**Slide summary** (from `CHANGELOG.md` / contract v3.3.0):
SO-RSI LoopRunner integration with checkpoint/recover and blocked-exit
fixes (Q-V23-10); CI hardening Q-V23-3..8 (freshness gate, `reallean-tests`
lane, fail-closed workflow YAML validation, dependency pins, Pages
`workflow_run` gate, toolchain pin derivation); Rust workspace
`hcsmath-core` with SO-RSI parity tests (Q-V23-11); research index
backlog (Q-V23-2); kernel-checked Erdős #153 sub-lemma (3 declarations,
axioms `propext` + `Quot.sound` only — full conjecture remains **OPEN**);
documentation/plan receipts; CI release fixes (POSIX `RLIMIT_AS` removal
for Lean subprocesses, README release pointer from `VERSION`);
auto-release race guard.

| Item | Value | Evidence |
|---|---|---|
| Release commit | `ad40895b7e6988fd56ccc9293fabdf6ff5396171` | verified: commit in local history, ancestor of HEAD |
| Tag `v3.3.0` | published, not draft | verified via `gh release view` (created 2026-12-26T11:21:39Z; contract receipt states publish 11:28:12Z) |
| CI run | `51940501720` — success on `ad40895b…` | verified via `gh run view` |
| Auto Release run | `51940970989` — success | verified via `gh run view` |
| `verify_release.py v3.3.0` | exit 0, `failures: []`, checksums `--strict` OK, attestations OK | re-verified live 2026-12-26 (contract receipt also states exit 0) |
| Assets (8) | wheel, sdist (`tar.gz`), `HCSMath.exe`, `HCSMath-Setup.exe`, `SHA256SUMS.txt`, `SHA256SUMS-windows.txt`, 2× SBOM (`cdx.json`) | verified via `gh release view` |
| self_audit | 0 failures / 0 warnings (546 declarations / 924 test methods / 3.3.0) | contract-stated |
| unittest suite | 921 run, OK (17 skipped) | contract-stated |

## v3.4.0 — replay-exclusions gate + Erdős #153 finite checks

**Slide summary** (from `CHANGELOG.md` / contract v3.4.0):
Q-V23-13 machine-checkable Lean replay exclusions —
`lean/replay_exclusions.txt` plus fail-closed
`scripts/check_lean_replay_exclusions.py` (13 replayed + 57 excluded
modules account for the whole `lean/HCSMath/` inventory), wired into
`check_change.py`; six kernel-checked Erdős #153 finite gap-sum
declarations in `lean/HCSMath/Erdos153Gap.lean` by `decide` with **zero
axioms** (full conjecture remains **OPEN**); Q-V23-9 plan-only
coverage/type-check evaluation receipt (no workflow changes).

| Item | Value | Evidence |
|---|---|---|
| Release commit | `00fdfeea658f4e9388ef9bffb44c5225119391fc` | verified: commit in local history, ancestor of HEAD |
| Tag `v3.4.0` | published, not draft | verified via `gh release view` (created 2026-12-26T11:42:45Z; contract receipt states publish 11:49:19Z) |
| CI run | `51942768617` — success on `00fdfeea…` | verified via `gh run view` |
| Auto Release run | `51943251427` — success | verified via `gh run view` |
| `verify_release.py v3.4.0` | exit 0, `failures: []`, checksums `--strict` OK, attestations OK | re-verified live 2026-12-26 (contract receipt also states exit 0) |
| Assets (8) | wheel, sdist, `HCSMath.exe`, `HCSMath-Setup.exe`, `SHA256SUMS.txt`, `SHA256SUMS-windows.txt`, 2× SBOM | verified via `gh release view` |
| self_audit | 0 failures / 0 warnings (552 declarations / 948 test methods / 3.4.0) | contract-stated |
| unittest suite | 945 run, OK (17 skipped) | contract-stated |

## v3.5.0 — deterministic theorem searcher + extended finite checks

**Slide summary** (from `CHANGELOG.md` / contract v3.5.0):
Bounded deterministic local theorem searcher — stdlib-only
`src/hcsmath/theorem_search.py` with exact statement records, bounded
numeric search, deterministic candidate ladder (`by decide` only for
closed quantifier-free decidable statements), optional injected
Lean-kernel check as the **only** acceptance path; `none_within_bound`
remains labelled "not a proof"; 22 regression tests; 8 additional
zero-axiom Erdős #153 finite checks (Sidon sets {1,2,5,11} and
{1,3,7,8}) — all 14 `Erdos153Gap` theorems axiom-free, full conjecture
remains **OPEN**; evidence-based documentation reconciliation update
(`research/DOC_RECONCILIATION_UPDATE_2026-12-26.md`).

| Item | Value | Evidence |
|---|---|---|
| Release commit | `0d10de30fd5c8648ed26fbedf2d5ad1b8c944317` | verified: commit in local history, ancestor of HEAD |
| Tag `v3.5.0` | published, not draft | verified via `gh release view` (created 2026-12-26T12:02:24Z; contract receipt states publish 12:09:04Z) |
| CI run | `51944873162` — success on `0d10de30…` | verified via `gh run view` |
| Auto Release run | `51945320991` — success | verified via `gh run view` |
| `verify_release.py v3.5.0` | exit 0, `failures: []`, checksums `--strict` OK, attestations OK | re-verified live 2026-12-26 (contract receipt also states exit 0) |
| Assets (8) | wheel, sdist, `HCSMath.exe`, `HCSMath-Setup.exe`, `SHA256SUMS.txt`, `SHA256SUMS-windows.txt`, 2× SBOM | verified via `gh release view` |
| self_audit | 0 failures / 0 warnings (560 declarations / 970 test methods / 3.5.0) | contract-stated |
| unittest suite | 967 run, OK (17 skipped) | contract-stated |

## v3.6.0 — theorem searcher hardening + extended finite checks

**Slide summary** (from `CHANGELOG.md` / contract v3.6.0):
Deterministic theorem searcher hardening — bounded `summarize_attempts`
JSONL summary (counts by outcome/tactic, `records_dropped`, tolerant
corrupt-line handling, honest labels) and fail-closed kernel-check
exceptions/timeouts (attempt logged as `error`, candidate unverified);
kernel-only acceptance and `none_within_bound` labels unchanged; 8 new
regression tests, test-method count 970 → 978; 8 additional zero-axiom
Erdős #153 finite checks in `lean/HCSMath/Erdos153Gap.lean` for Sidon
sets {1,2,6,9} and {1,3,4,9} (including Sidon-membership proofs) — all
22 `Erdos153Gap` theorems axiom-free, full conjecture remains **OPEN**;
evidence-based release notes for v3.3.0–v3.5.0
(`research/RELEASE_NOTES_V23_2026-12-26.md`).

| Item | Value | Evidence |
|---|---|---|
| Release commit | `9593a1125ef5df507091b0c98ecec9daa7feaa1d` | verified: commit in local history, ancestor of HEAD |
| Tag `v3.6.0` | published, not draft | verified via `gh release view` (created 2026-12-26T12:46:33Z; published 2026-12-26T12:53:07Z, matches contract receipt) |
| CI run | `51949782296` — success on `9593a112…` | verified via `gh run view` |
| Auto Release run | `51950269535` — success | verified via `gh run view` |
| `verify_release.py v3.6.0` | exit 0, `failures: []`, `skipped: []`, all 8 assets ok | re-verified live 2026-12-26 (contract receipt also states exit 0) |
| Assets (8) | wheel, sdist (`tar.gz`), `HCSMath.exe`, `HCSMath-Setup.exe`, `SHA256SUMS.txt`, `SHA256SUMS-windows.txt`, 2× SBOM (`cdx.json`) | verified via `gh release view` |
| self_audit | 0 failures / 0 warnings (568 declarations / 978 test methods / 3.6.0) | contract-stated |
| unittest suite | 975 run, OK (17 skipped) | contract-stated |

## v3.7.0 — omega candidate step + extended finite checks

**Slide summary** (from `CHANGELOG.md` / contract v3.7.0):
Deterministic `omega` candidate step for closed linear Nat equations in
the theorem searcher (`closed_linear_nat_eq_candidates` emits an `omega`
candidate for closed `Eq` statements over linear Nat expressions);
acceptance remains exclusively via the injected Lean-kernel check;
`none_within_bound` stays labelled "not a proof"; fail-closed when omega
is unavailable; 13 new regression tests, 4 existing tests updated for
the two-candidate (decide + omega) behaviour, test-method count 978 → 991;
8 additional zero-axiom Erdős #153 finite checks for Sidon sets
{1,2,7,10} and {1,4,6,10} — all 30 `Erdos153Gap` theorems axiom-free,
full conjecture remains **OPEN**; prioritized next-queue plan receipt
(`research/NEXT_QUEUE_PLAN_V23_2026-12-26.md`), plan-only.

| Item | Value | Evidence |
|---|---|---|
| Release commit | `482ee502e96a1658f557912ae4722aa4f65cb395` | verified: commit in local history, ancestor of HEAD |
| Tag `v3.7.0` | published, not draft | verified via `gh release view` (created 2026-12-26T13:02:46Z; published 2026-12-26T13:11:56Z, matches contract receipt) |
| CI run | `51951561750` — success on `482ee502…` | verified via `gh run view` |
| Auto Release run | `51952298303` — success | verified via `gh run view` |
| `verify_release.py v3.7.0` | exit 0, `failures: []`, `skipped: []`, all 8 assets ok | re-verified live 2026-12-26 (contract receipt also states exit 0) |
| Assets (8) | wheel, sdist (`tar.gz`), `HCSMath.exe`, `HCSMath-Setup.exe`, `SHA256SUMS.txt`, `SHA256SUMS-windows.txt`, 2× SBOM (`cdx.json`) | verified via `gh release view` |
| self_audit | 0 failures / 0 warnings (576 declarations / 991 test methods / 3.7.0) | contract-stated |
| unittest suite | 988 run, OK (17 skipped) | contract-stated |

## v3.8.0 — omega candidate step for inequalities + extended finite checks

**Slide summary** (from `CHANGELOG.md` / contract v3.8.0):
Deterministic `omega` candidate step for closed linear Nat **inequalities**
in the theorem searcher (`closed_linear_nat_ineq_candidates` emits an
`omega` candidate for closed `Le` statements over linear Nat expressions;
`≥` is canonicalized by swapping sides, strict `<` is excluded
fail-closed); acceptance remains exclusively via the injected Lean-kernel
check; `none_within_bound` stays labelled "not a proof"; 16 new regression
tests, test-method count 991 → 1007; 8 additional zero-axiom Erdős #153
finite checks in `lean/HCSMath/Erdos153Gap.lean` for Sidon sets
{1,2,8,11} and {1,5,6,8} (including Sidon-membership proofs) — all 38
`Erdos153Gap` theorems axiom-free, full conjecture remains **OPEN**;
corpus now 584 declarations.

| Item | Value | Evidence |
|---|---|---|
| Release commit | `323a6ac953174f706d7f4e5d5b199173902b7ef1` | verified: commit in local history, ancestor of HEAD |
| Tag `v3.8.0` | published, not draft | verified via `gh release view` (created 2026-12-26T13:24:44Z; published 2026-12-26T13:30:27Z, matches contract receipt) |
| CI run | `51954057207` — success on `323a6ac9…` | verified via `gh run view` |
| Auto Release run | `51954464183` — success | verified via `gh run view` |
| `verify_release.py v3.8.0` | exit 0, `failures: []`, `skipped: []`, all 8 assets ok, checksums `--strict` OK, attestations OK | re-verified live 2026-12-26 |
| Assets (8) | wheel, sdist (`tar.gz`), `HCSMath.exe`, `HCSMath-Setup.exe`, `SHA256SUMS.txt`, `SHA256SUMS-windows.txt`, 2× SBOM (`cdx.json`) | verified via `gh release view` |
| self_audit | 0 failures / 0 warnings (584 declarations / 1007 test methods / 3.8.0) | verified live 2026-12-26 + contract-stated |
| unittest suite | 1004 run, OK (17 skipped) | contract-stated |

## v3.9.0 — candidate deduplication + extended finite checks

**Slide summary** (from `CHANGELOG.md` / contract v3.9.0):
Deterministic theorem searcher hardening (v23-7 slice) — candidate
deduplication (`deduplicate_candidates`: same `(tactic, detail)` appears at
most once in the ladder, first occurrence wins) plus dedup measurement
fields (`unique_tactic_detail`, `duplicate_records`) in the bounded
`summarize_attempts` helper; duplicates are counted, never merged, and
kernel-only acceptance / `none_within_bound` labels unchanged; 11 new
regression tests, test-method count 1007 → 1018; 8 additional zero-axiom
Erdős #153 finite checks in `lean/HCSMath/Erdos153Gap.lean` for Sidon sets
{1,2,8,12} and {1,3,6,10} (including Sidon-membership proofs) — all 46
`Erdos153Gap` theorems axiom-free, full conjecture remains **OPEN**; corpus
now 592 declarations; release notes extended with the v3.8.0 section.

| Item | Value | Evidence |
|---|---|---|
| Release commit | `179509331898bd20a48a4f5264c664f288eab0ae` | verified: commit in local history, ancestor of HEAD |
| Tag `v3.9.0` | published, not draft | verified via `gh release view` (created 2026-12-26T13:40:38Z; published 2026-12-26T13:47:38Z, matches contract receipt) |
| CI run | `51955811803` — success on `1795093…` | verified via `gh run view` |
| Auto Release run | `51956332622` — success | verified via `gh run view` |
| `verify_release.py v3.9.0` | exit 0, `failures: []`, `skipped: []`, all 8 assets ok, checksums OK, attestations OK | re-verified live 2026-12-26 |
| Assets (8) | wheel, sdist (`tar.gz`), `HCSMath.exe`, `HCSMath-Setup.exe`, `SHA256SUMS.txt`, `SHA256SUMS-windows.txt`, 2× SBOM (`cdx.json`) | verified via `gh release view` |
| self_audit | 0 failures / 0 warnings (592 declarations / 1018 test methods / 3.9.0) | contract-stated |
| unittest suite | 1015 run, OK (17 skipped) | contract-stated |

## v3.10.0 — deterministic candidate ordering + extended finite checks

**Slide summary** (from `CHANGELOG.md` / contract v3.10.0):
Deterministic candidate ordering in the theorem searcher —
`order_candidates` sorts the ladder by ladder rank, origin, tactic and
detail (generic `decide` rank 0 before the omega equation/inequality
steps, unknown origins sort last fail-closed); sorting happens before
deduplication so the lowest-origin candidate wins. Kernel-only
acceptance and `none_within_bound` labels unchanged; 8 new regression
tests, test-method count 1018 → 1026; 8 additional zero-axiom Erdős #153
finite checks in `lean/HCSMath/Erdos153Gap.lean` for Sidon sets
{1,2,10,13} and {1,4,8,13} (including Sidon-membership proofs) — all 54
`Erdos153Gap` theorems axiom-free, full conjecture remains **OPEN**;
corpus now 600 declarations; release notes extended with the v3.9.0
section.

| Item | Value | Evidence |
|---|---|---|
| Release commit | `bcb08f2396cb257b0c10a76b30cb6df4d04617da` | verified: commit in local history, ancestor of HEAD |
| Tag `v3.10.0` | published, not draft | verified via `gh release view` (created 2026-12-26T13:56:34Z; published 2026-12-26T14:02:28Z, matches contract receipt) |
| CI run | `51957570968` — success on `bcb08f2…` | verified via `gh run view` |
| Auto Release run | `51957992994` — success | verified via `gh run view` |
| `verify_release.py v3.10.0` | exit 0, `failures: []`, `skipped: []`, all 8 assets ok, checksums OK, attestations OK | re-verified live 2026-12-26 |
| Assets (8) | wheel, sdist (`tar.gz`), `HCSMath.exe`, `HCSMath-Setup.exe`, `SHA256SUMS.txt`, `SHA256SUMS-windows.txt`, 2× SBOM (`cdx.json`) | verified via `gh release view` |
| self_audit | 0 failures / 0 warnings (600 declarations / 1026 test methods / 3.10.0) | re-verified live 2026-12-26 (`self_audit.py`: ok:true) |
| unittest suite | 1023 run, OK (17 skipped) | contract-stated |

## v3.11.0 — bounded candidate budget + extended finite checks

**Slide summary** (from `CHANGELOG.md` / contract v3.11.0):
Bounded candidate budget per statement in the deterministic theorem
searcher (`search_statement` gains `candidate_budget`, default
`DEFAULT_CANDIDATE_BUDGET = 8`, hard clamp `MAX_CANDIDATE_BUDGET = 100`).
After the canonical ordering and deduplication, at most the first
`candidate_budget` candidates are kernel-checked; further candidates are
labeled `kernel_checked: "not_attempted"` and are neither checked nor
logged as attempts. The budget changes no verification semantics:
kernel-only acceptance, fail-closed behavior and the `none_within_bound`
label are unchanged; a candidate beyond the budget can never be accepted;
12 new regression tests, test-method count 1026 → 1038; 8 additional
zero-axiom Erdős #153 finite checks in `lean/HCSMath/Erdos153Gap.lean`
for Sidon sets {2,3,7,9} and {1,6,7,10} (including Sidon-membership
proofs) — all 62 `Erdos153Gap` theorems axiom-free (contract-stated; live
re-verification via `lake env lean` + `#print axioms` not possible in this
worktree, pinned Lean 4.36.0 toolchain unavailable), full conjecture
remains **OPEN**; corpus now 608 declarations.

| Item | Value | Evidence |
|---|---|---|
| Release commit | `24b37c472bc1610587706cca4ac7ab947fab6f6f` | verified: commit in local history, ancestor of HEAD |
| Tag `v3.11.0` | published, not draft | verified via `gh release view` (created 2026-12-26T14:13:58Z; published 2026-12-26T14:21:07Z, matches contract receipt) |
| CI run | `51959599987` — success on `24b37c4…` | verified via `gh run view` |
| Auto Release run | `51960150755` — success on `24b37c4…` | verified via `gh run view` |
| `verify_release.py v3.11.0` | exit 0, `failures: []`, `skipped: []`, all 8 assets ok, checksums OK, attestations OK | re-verified live 2026-12-26 |
| Assets (8) | wheel, sdist (`tar.gz`), `HCSMath.exe`, `HCSMath-Setup.exe`, `SHA256SUMS.txt`, `SHA256SUMS-windows.txt`, 2× SBOM (`cdx.json`) | verified via `gh release view` |
| self_audit | 0 failures / 0 warnings (608 declarations / 1038 test methods / 3.11.0) | re-verified live 2026-12-26 (`self_audit.py`: ok:true) |
| unittest suite | 1035 run, OK (17 skipped) | contract-stated; live re-run in this worktree: 1035 run, 17 skipped, 1 failure (`test_kernel_check.RealLean.test_lake_project_path_uses_pinned_toolchain` — live pinned Lean 4.36.0 toolchain unavailable in this environment; pre-existing, unrelated to docs) |

## v3.12.0 — kernel-check metrics + extended finite checks (live-verified)

> **STATUS: LIVE-VERIFIED.** The v3.12.0 section was written **before**
> publication and has since been updated with live `gh` evidence (release
> published `2026-12-26T14:37:26Z`; CI `51961581375` and Auto Release
> `51962070230` both success on `f67bd89…`; 8 assets;
> `verify_release.py` exit 0). Contract-stated values are labelled as such.

**Slide summary** (from `CHANGELOG.md` / contract v3.12.0):
Deterministic theorem searcher hardening (v23-10 slice) — bounded
kernel-check metrics on `SearchReport.kernel_metrics`: in-memory measurement
counters `total` / `attempted` / `skipped_not_attempted` / `accepted` /
`rejected` / `error` / `not_checked` over the canonical (ordered +
deduplicated) candidate ladder, computed from the ladder and never from the
JSONL log; pure measurements, never proof — kernel-only acceptance, the
`none_within_bound` label and fail-closed behavior (budget, timeout/error,
no-checker) are unchanged. Invariants: with a kernel check
`total == attempted + skipped_not_attempted` and
`attempted == accepted + rejected + error`; without one
`total == not_checked`; no candidates generated means all zeros. 18 new
regression tests (budget boundaries, dedup-before-budget interaction,
timeout vs rejection split, corrupt JSONL tolerance, metric invariants);
test-method count 1038 → 1056; 8 additional zero-axiom Erdős #153 finite
checks in `lean/HCSMath/Erdos153Gap.lean` for Sidon sets {1,2,12,15} and
{2,4,5,9} (including Sidon-membership proofs) — all 70 `Erdos153Gap`
theorems axiom-free (contract-stated; live `#print axioms` re-verification
not possible in this worktree, pinned Lean 4.36.0 toolchain unavailable),
full conjecture remains **OPEN**; corpus now 616 declarations.

| Item | Value | Evidence |
|---|---|---|
| Release commit | `f67bd8951c7b1b0b2d7bef898c7b900d38bafce7` | verified: commit in local history (main HEAD at time of writing); its push observed via `gh run list` |
| Tag `v3.12.0` | published, not draft | live-verified via `gh release view v3.12.0` 2026-12-26 |
| publishedAt | `2026-12-26T14:37:26Z` | live-verified via `gh release view` |
| CI run | `51961581375` — success on `f67bd8951c7b1b0b2d7bef898c7b900d38bafce7` | live-verified via `gh run list` / `gh run view` |
| Auto Release run | `51962070230` — success on `f67bd89…` | live-verified via `gh run list` / `gh run view` |
| `verify_release.py v3.12.0` | exit 0, `failures: []`, `skipped: []`, checksums + attestations OK | live-verified 2026-12-26 |
| Assets (8) | wheel, sdist (`tar.gz`), `HCSMath.exe`, `HCSMath-Setup.exe`, `SHA256SUMS.txt`, `SHA256SUMS-windows.txt`, 2× SBOM (`cdx.json`) — **8 assets confirmed** | live-verified via `gh release view v3.12.0 --json assets` (length = 8) |
| self_audit | 0 failures / 0 warnings (616 declarations / 1056 test methods / 3.12.0) | re-verified live 2026-12-26 (`self_audit.py`: ok:true, 616/1056/3.12.0; contract v3.12.0.md also states this) |
| unittest suite | 1053 run, OK (17 skipped) | contract-stated (contract v3.12.0.md); full suite not re-run live in this worktree |

## v3.13.0 — attempt-log compaction + extended finite checks (live-verified)

> **STATUS: LIVE-VERIFIED.** The v3.13.0 section was written **before**
> publication and has since been updated with live `gh` evidence (release
> published `2026-12-26T14:55:16Z`; CI `51963290737` and Auto Release
> `51964051837` both success on `85bd62d…`; 8 assets;
> `verify_release.py` exit 0). Contract-stated values are labelled as such.

**Slide summary** (from `CHANGELOG.md` / contract v3.13.0):
Deterministic theorem searcher hardening (v23-11 build slice) — bounded
`compact_attempt_log` helper: keeps only the most recent N valid JSONL
records, counts dropped records honestly, skips corrupt lines tolerantly
and never modifies the source log in place (writes to a separate
`out_path`). Fail-closed `keep` validation (positive int in 1..
`MAX_COMPACTION_KEEP`). Honest labels preserved: closed != kernel-verified,
`none_within_bound` != proof. Kernel-only acceptance unchanged. 10 new
regression tests, test-method count 1056 → 1066; 8 additional zero-axiom
Erdős #153 finite checks in `lean/HCSMath/Erdos153Gap.lean` for Sidon sets
{1,2,13,16} (sumSqGaps=190) and {2,3,8,11} (sumSqGaps=46), all proved by
`decide` — all 78 `Erdos153Gap` module theorems axiom-free (contract-stated;
live `#print axioms` re-verification not possible in this worktree, pinned
Lean 4.36.0 toolchain unavailable), full conjecture remains **OPEN**;
corpus now 624 declarations. Release notes: v3.12.0 section completed with
live `gh` evidence after publication.

| Item | Value | Evidence |
|---|---|---|
| Release commit | `85bd62dedd197ffbe25cce7981ebd658fbb99e3c` | verified: commit in local history (HEAD of this worktree at time of writing) |
| Tag `v3.13.0` | published, not draft | live-verified via `gh release view v3.13.0` 2026-12-26 |
| publishedAt | `2026-12-26T14:55:16Z` | live-verified via `gh release view` |
| CI run | `51963290737` — success on `85bd62dedd197ffbe25cce7981ebd658fbb99e3c` | live-verified via `gh run list` / `gh run view` |
| Auto Release run | `51964051837` — success on `85bd62d…` | live-verified via `gh run list` / `gh run view` |
| `verify_release.py v3.13.0` | exit 0, `failures: []`, `skipped: []`, checksums + attestations OK | live-verified 2026-12-26 |
| Assets (8) | wheel, sdist (`tar.gz`), `HCSMath.exe`, `HCSMath-Setup.exe`, `SHA256SUMS.txt`, `SHA256SUMS-windows.txt`, 2× SBOM (`cdx.json`) — **8 assets confirmed** | live-verified via `gh release view v3.13.0 --json assets` (length = 8) |
| self_audit | 0 failures / 0 warnings (624 declarations / 1066 test methods / 3.13.0) | re-verified live 2026-12-26 (`self_audit.py`: ok:true, 624/1066/3.13.0; contract v3.13.0.md also states this) |
| unittest suite | 1063 run, OK (17 skipped) | contract-stated (contract v3.13.0.md); full suite not re-run live in this worktree |

## v3.14.0 — report serialization + extended finite checks (live-verified)

> **STATUS: LIVE-VERIFIED.** The v3.14.0 section was written **before**
publication and has since been updated with live `gh` evidence (release
published `2026-12-26T15:12:36Z`; CI `51965037252` and Auto Release
`51966139296` both success on release commit `d7ce167…`; 8 assets;
`verify_release.py` exit 0). Contract-stated values are labelled as such.

**Slide summary** (from `CHANGELOG.md` / contract v3.14.0):
Deterministic theorem searcher hardening (v23-12 build slice) —
schema-versioned `SearchReport` export/serialization:
`REPORT_SCHEMA_VERSION = 1` plus `report_to_dict` / `report_from_dict`
with strict fail-closed validation on both sides (exact key sets, types,
ranges, status enum, `kernel_metrics` counter invariants and
candidate-label/metrics consistency; any violation raises `ValueError`,
and `to_dict` never emits a payload `from_dict` would reject). Purely
additive: kernel-only acceptance, honest labels (`formally_verified`
only via an injected kernel check, `none_within_bound` != proof) and
fail-closed behavior unchanged. 21 new regression tests, test-method
count 1066 → 1087; 8 additional zero-axiom Erdős #153 finite checks in
`lean/HCSMath/Erdos153Gap.lean` for Sidon sets {2,5,6,12}
(sumSqGaps=66) and {1,2,14,17} (sumSqGaps=228), all proved by `decide`
— all 86 `Erdos153Gap` module theorems axiom-free (contract-stated;
verified in the theorem worktree per contract v3.14.0.md), full
conjecture remains **OPEN**; corpus now 632 declarations. (Candidate set
{1,3,12,14} was rejected pre-verification: not Sidon, 1+14 = 3+12.)

| Item | Value | Evidence |
|---|---|---|
| Release commit | `d7ce167` (main HEAD at publish time; includes version-bump commit `98b3753` + docs receipt) | live-verified via `gh run list` headSha of CI `51965037252` / Auto Release `51966139296` |
| Tag `v3.14.0` | published, not draft | live-verified via `gh release view v3.14.0` 2026-12-26 |
| publishedAt | `2026-12-26T15:12:36Z` | live-verified via `gh release view` |
| CI run | `51965037252` — success on `d7ce167…` | live-verified via `gh run list` / `gh run view` |
| Auto Release run | `51966139296` — success on `d7ce167…` | live-verified via `gh run list` / `gh run view` |
| `verify_release.py v3.14.0` | exit 0, `failures: []`, `skipped: []`, checksums + attestations OK | live-verified 2026-12-26 |
| Assets (8) | wheel, sdist (`tar.gz`), `HCSMath.exe`, `HCSMath-Setup.exe`, `SHA256SUMS.txt`, `SHA256SUMS-windows.txt`, 2× SBOM (`cdx.json`) — **8 assets confirmed** | live-verified via `gh release view v3.14.0 --json assets` (length = 8) |
| self_audit | 0 failures / 0 warnings (632 declarations / 1087 test methods / 3.14.0) | re-verified live 2026-12-26 in this worktree (`self_audit.py`: ok:true, 632/1087/3.14.0); contract v3.14.0.md also states this |
| unittest suite | 1084 run, OK (17 skipped) | contract-stated (contract v3.14.0.md); full suite not re-run live in this worktree |

## v3.15.0 — candidate-ladder introspection + extended finite checks (live-verified)

> **STATUS: LIVE-VERIFIED.** The v3.15.0 section was written **before**
publication and has since been updated with live `gh` evidence (release
published `2026-12-26T15:29:35Z`; CI `51967205063` and Auto Release
`51968092091` both success on release commit `1350ea3…`; 8 assets;
`verify_release.py` exit 0). Contract-stated values are labelled as such.

**Slide summary** (from `CHANGELOG.md` / contract v3.15.0):
Deterministic theorem searcher hardening (v23-13 build slice) —
`candidate_ladder(text, parser="lean")` — a pure introspection helper
that lists the canonical (ordered + deduplicated) candidate ladder of a
statement (dicts with exactly `rank`/`origin`/`tactic`/`detail`) WITHOUT
executing any kernel check, counterexample search or fidelity check.
Fail-closed by construction: no `kernel_check` parameter exists, unknown
origins get fallback rank 99, parse errors raise `ValueError`. Ladder
construction shared with `search_statement` via the new
`_canonical_ladder` helper (pure refactor, no semantic change). Kernel-only
acceptance and honest labels unchanged. 14 new regression tests,
test-method count 1087 → 1101; 8 additional zero-axiom Erdős #153 finite
checks in `lean/HCSMath/Erdos153Gap.lean` for Sidon sets {1,4,10,14}
(sumSqGaps=82) and {2,3,10,13} (sumSqGaps=78), all proved by `decide`
— all 94 `Erdos153Gap` module theorems axiom-free (contract-stated;
verified in the theorem worktree per contract v3.15.0.md), full
conjecture remains **OPEN**; corpus now 640 declarations.

| Item | Value | Evidence |
|---|---|---|
| Release commit | `1350ea3` (main HEAD at publish time; includes version-bump commit `e08c1f6` + docs receipt) | live-verified via `gh run list` headSha of CI `51967205063` / Auto Release `51968092091` |
| Tag `v3.15.0` | published, not draft | live-verified via `gh release view v3.15.0` 2026-12-26 |
| publishedAt | `2026-12-26T15:29:35Z` | live-verified via `gh release view` |
| CI run | `51967205063` — success on `1350ea3…` | live-verified via `gh run list` / `gh run view` |
| Auto Release run | `51968092091` — success on `1350ea3…` | live-verified via `gh run list` / `gh run view` |
| `verify_release.py v3.15.0` | exit 0, `failures: []`, `skipped: []`, checksums + attestations OK | live-verified 2026-12-26 |
| Assets (8) | wheel, sdist (`tar.gz`), `HCSMath.exe`, `HCSMath-Setup.exe`, `SHA256SUMS.txt`, `SHA256SUMS-windows.txt`, 2× SBOM (`cdx.json`) — **8 assets confirmed** | live-verified via `gh release view v3.15.0 --json assets` (length = 8) |
| self_audit | 0 failures / 0 warnings (640 declarations / 1101 test methods / 3.15.0) | re-verified live 2026-12-26 in this worktree (`self_audit.py`: ok:true, 640/1101/3.15.0); contract v3.15.0.md also states this |
| unittest suite | 1098 run, OK (17 skipped) | contract-stated (contract v3.15.0.md); full suite not re-run live in this worktree |

## v3.16.0 — attempt-log filtering + extended finite checks (PENDING LIVE VERIFICATION)

> **STATUS: PENDING LIVE VERIFICATION.** The v3.16.0 section was written
> **before** publication (2026-12-26T15:37Z). At time of writing:
> `gh release view v3.16.0 --repo timfromhcs/HCSMath-Research-Engine`
> returns "release not found"; CI run `51969210071` on candidate commit
> `cb8e198e1c36eb95a54f3c67cb107822a9fa45f9` is `in_progress`.
> All live-evidence fields below are marked **PENDING**. Contract-stated
> values are labelled as such and will be re-verified after publication.

**Slide summary** (from `CHANGELOG.md` / contract v3.16.0):
Deterministic theorem searcher hardening (v23-14 build slice) —
`filter_attempts(attempt_log, outcome=None, tactic=None, source=None,
limit=DEFAULT_FILTER_LIMIT, offset=0)` — a bounded read-only query/filter
over the JSONL attempt log. Corrupt lines skipped/counted via
`read_attempts_tolerant`; `total_matching` reports the full match count
before limiting; the source log is never modified; fail-closed parameter
validation (`limit` in 1..`MAX_FILTER_LIMIT`, `offset` non-negative,
criteria str-or-None). Purely additive: kernel-only acceptance, honest
labels and fail-closed behavior unchanged. 17 new regression tests,
test-method count 1101 → 1118; 8 additional zero-axiom Erdős #153 finite
checks in `lean/HCSMath/Erdos153Gap.lean` for Sidon sets {1,2,4,17}
(sumSqGaps=282) and {2,4,9,13} (sumSqGaps=62), all proved by `decide`
— all 102 `Erdos153Gap` module theorems axiom-free (contract-stated;
verified in the theorem worktree per contract v3.16.0.md), full
conjecture remains **OPEN**; corpus now 648 declarations. (Candidate set
{1,5,9,14} was rejected pre-verification: not Sidon, 1+9 = 5+5.)

| Item | Value | Evidence |
|---|---|---|
| Release commit | `cb8e198e1c36eb95a54f3c67cb107822a9fa45f9` | verified: commit in local history (candidate commit on `main`, CI run `51969210071` headSha matches) |
| Tag `v3.16.0` | **PENDING** — not yet published | live-checked 2026-12-26T15:37Z: `gh release view v3.16.0` → "release not found" |
| publishedAt | **PENDING** | pending publication |
| CI run | `51969210071` — `in_progress` on `cb8e198…` (live at time of writing); final result **PENDING** | live-verified via `gh run view 51969210071` 2026-12-26T15:37Z |
| Auto Release run | **PENDING** — not yet triggered | pending CI completion + auto-release workflow |
| `verify_release.py v3.16.0` | **PENDING** — cannot run before publication | pending publication |
| Assets (8) | **PENDING** — expected: wheel, sdist (`tar.gz`), `HCSMath.exe`, `HCSMath-Setup.exe`, `SHA256SUMS.txt`, `SHA256SUMS-windows.txt`, 2× SBOM (`cdx.json`) | pending publication; 8 assets per established release pattern |
| self_audit | 0 failures / 0 warnings (648 declarations / 1118 test methods / 3.16.0) | re-verified live 2026-12-26 in this worktree (`self_audit.py`: ok:true, 648/1118/3.16.0); contract v3.16.0.md also states this |
| unittest suite | 1115 run, OK (17 skipped) | contract-stated (contract v3.16.0.md); full suite not re-run live in this worktree |

## Platform matrix (honest)

| Platform / channel | v3.3.0 | v3.4.0 | v3.5.0 | v3.6.0 | v3.7.0 | v3.8.0 | v3.9.0 | v3.10.0 | v3.11.0 | v3.12.0 | v3.13.0 | v3.14.0 | v3.15.0 | v3.16.0 | Evidence |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GitHub Release (wheel) | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | pending | verified via `gh release view` (v3.3.0–v3.15.0); v3.16.0 pending publication |
| GitHub Release (sdist) | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | pending | verified via `gh release view` (v3.3.0–v3.15.0); v3.16.0 pending publication |
| GitHub Release (Windows EXE) | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | pending | verified via `gh release view` (v3.3.0–v3.15.0); v3.16.0 pending publication |
| GitHub Release (installer `HCSMath-Setup.exe`) | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | pending | verified via `gh release view` (v3.3.0–v3.15.0); v3.16.0 pending publication |
| Checksums (`SHA256SUMS*.txt`) | yes, `--strict` verified | yes, `--strict` verified | yes, `--strict` verified | yes, verified | yes, verified | yes, verified | yes, verified | yes, verified | yes, verified | yes | yes | yes | yes | pending | `verify_release.py` exit 0, re-run live (v3.3.0–v3.15.0); v3.16.0 pending publication |
| SBOMs (CycloneDX) | yes (2×) | yes (2×) | yes (2×) | yes (2×) | yes (2×) | yes (2×) | yes (2×) | yes (2×) | yes (2×) | yes (2×) | yes (2×) | yes | yes | pending | verified via `gh release view` (v3.3.0–v3.15.0); v3.16.0 pending publication |
| Attestations | verified | verified | verified | verified | verified | verified | verified | verified | verified | verified | verified | verified | verified | pending | `gh attestation verify` via `verify_release.py`, re-run live (v3.3.0–v3.15.0); v3.16.0 pending publication |
| Android / PWA | not started | not started | not started | not started | not started | not started | not started | not started | not started | not started | not started | not started | not started | not started | contract non-goals (repo-stated) |
| PyPI | not published (human-gated) | not published (human-gated) | not published (human-gated) | not published (human-gated) | not published (human-gated) | not published (human-gated) | not published (human-gated) | not published (human-gated) | not published (human-gated) | not published (human-gated) | not published (human-gated) | not published (human-gated) | not published (human-gated) | not published (human-gated) | contract non-goals; no `pypi-release.yml` run evidence in repo — unverified beyond contracts |
| Vercel / Pages live | not published (human-gated) | not published (human-gated) | not published (human-gated) | not published (human-gated) | not published (human-gated) | not published (human-gated) | not published (human-gated) | not published (human-gated) | not published (human-gated) | not published (human-gated) | not published (human-gated) | not published (human-gated) | not published (human-gated) | not published (human-gated) | contract non-goals |
| arXiv / Zenodo / prize submissions | not submitted | not submitted | not submitted | not submitted | not submitted | not submitted | not submitted | not submitted | not submitted | not submitted | not submitted | not submitted | not submitted | not submitted | contract non-goals |

## Mathematical status (unchanged by these releases)

- Erdős #153 full conjecture: **OPEN** in all fourteen releases (contract
  non-goals, repo-stated).
- Kernel-checked additions only: v3.3.0 Erdős #153 sub-lemma (3 decls,
  `propext` + `Quot.sound`); v3.4.0 six `Erdos153Gap` finite checks (zero
  axioms); v3.5.0 eight more `Erdos153Gap` finite checks (zero axioms,
  14 total); v3.6.0 eight more (zero axioms, 22 total); v3.7.0 eight
  more (zero axioms, 30 total); v3.8.0 eight more (zero axioms, 38 total);
  v3.9.0 eight more (zero axioms, 46 total); v3.10.0 eight more (zero
  axioms, 54 total); v3.11.0 eight more (zero axioms, 62 total,
  contract-stated — live `#print axioms` re-verification not possible in
  this worktree, pinned Lean 4.36.0 toolchain unavailable); v3.12.0 eight
  more (zero axioms, 70 total; module-targeted `lake build HCSMath.Erdos153Gap`
  + `#print axioms` verified live in the theorem worktree 2026-12-26);
  v3.13.0 eight more (zero axioms, 78 total; module-targeted
  `lake build HCSMath.Erdos153Gap` + `#print axioms` on all 78 theorems
  verified live in the theorem worktree 2026-12-26); v3.14.0 eight more
  (zero axioms, 86 total; `#print axioms` on all 94 module theorems
  verified live in the theorem worktree 2026-12-26, not re-verified in
  this text worktree, pinned Lean 4.36.0 toolchain unavailable); v3.15.0
  eight more (zero axioms, 94 total; contract-stated per contract
  v3.15.0.md — verified in the theorem worktree, not re-verified in
  this text worktree, pinned Lean 4.36.0 toolchain unavailable); v3.16.0
  eight more (zero axioms, 102 total; contract-stated per contract
  v3.16.0.md — verified in the theorem worktree, not re-verified in
  this text worktree, pinned Lean 4.36.0 toolchain unavailable).
  No `sorry`/`admit` under `lean/` (contract-stated invariants).
- No diffusion or Jev training; LoRA smoke result toy-scale, not promoted
  (contract-stated).

## Unverified / not claimed

- Local re-execution of the full unittest suites at the exact release
  commits was **not** performed for this document; those numbers are
  contract-stated post-merge receipt values. (`self_audit` was re-run live
  for v3.8.0: 0 failures / 0 warnings at 584/1007/3.8.0, and for v3.10.0:
  0 failures / 0 warnings at 600/1026/3.10.0; for v3.9.0 and earlier
  versions the self_audit/unittest numbers remain contract-stated.)
- PyPI/Vercel publication state is taken from the contract non-goals; no
  independent live check was performed (no publication was attempted or
  found in repo evidence).
- Tag publish timestamps differ slightly between `gh release view`
  `createdAt` and the contract receipt "published" times (draft→publish
  delay); both are reported above. For v3.6.0, v3.7.0 and v3.8.0 the
  `gh release view` `publishedAt` matches the contract receipt exactly
  (also for v3.9.0, v3.10.0 and v3.11.0).
- v3.11.0 live re-run of the full unittest suite in this text worktree
  (2026-12-26): 1035 run, 17 skipped, **1 failure** in
  `test_kernel_check.RealLean.test_lake_project_path_uses_pinned_toolchain`
  because the pinned Lean toolchain `leanprover/lean4:v4.36.0`
  (`lean/lean-toolchain`) is not installed/usable in this environment
  (only Lean 4.33.1 on PATH). This is a pre-existing environmental
  failure unrelated to the documentation change; the contract-stated
  green run (1035 run, OK, 17 skipped) was **not** reproduced live here.
- v3.11.0 Erdos153Gap axiom-freedom (62 theorems, zero axioms) is
  contract-stated; live re-verification via `lake env lean` +
  `#print axioms` was not possible in this worktree for the same
  toolchain reason.
- The v3.12.0 section was written **pre-publication** (2026-12-26) and
  subsequently updated with live evidence: tag `v3.12.0` published
  `2026-12-26T14:37:26Z` (not draft), CI run `51961581375` success and
  Auto Release run `51962070230` success, both on release commit
  `f67bd8951c7b1b0b2d7bef898c7b900d38bafce7`; 8 assets confirmed via
  `gh release view`; `verify_release.py v3.12.0` exit 0 with
  `failures: []` and `skipped: []`.
- v3.12.0 self_audit (616 declarations / 1056 test methods / 3.12.0) was
  re-run live in this worktree 2026-12-26 (`self_audit.py`: ok:true, 0
  failures / 0 warnings); the unittest suite (1053 run, OK, 17 skipped) is
  contract-stated (contract v3.12.0.md) and was not re-run live here.
- v3.12.0 Erdos153Gap axiom-freedom (70 theorems, zero axioms) is
  contract-stated; live re-verification via `lake env lean` +
  `#print axioms` was not possible in this worktree for the same
  toolchain reason.
- The v3.13.0 section was written **pre-publication** (2026-12-26) and
  subsequently updated with live evidence: tag `v3.13.0` published
  `2026-12-26T14:55:16Z` (not draft), CI run `51963290737` success and
  Auto Release run `51964051837` success, both on release commit
  `85bd62dedd197ffbe25cce7981ebd658fbb99e3c`; 8 assets confirmed via
  `gh release view`; `verify_release.py v3.13.0` exit 0 with
  `failures: []` and `skipped: []`.
- v3.13.0 self_audit (624 declarations / 1066 test methods / 3.13.0) was
  re-run live in this worktree 2026-12-26 (`self_audit.py`: ok:true, 0
  failures / 0 warnings); the unittest suite (1063 run, OK, 17 skipped) is
  contract-stated (contract v3.13.0.md) and was not re-run live here.
- v3.13.0 Erdos153Gap axiom-freedom (78 theorems, zero axioms) was
  verified live in the theorem worktree 2026-12-26 via module-targeted
  `lake build HCSMath.Erdos153Gap` + `#print axioms` (all 78 theorems:
  "does not depend on any axioms"); not re-verified in this text worktree
  (pinned Lean 4.36.0 toolchain unavailable here).
- The v3.14.0 section was written **pre-publication** (2026-12-26T15:02Z)
  and subsequently updated with live evidence: tag `v3.14.0` published
  `2026-12-26T15:12:36Z` (not draft) on release commit `d7ce167…` (main
  HEAD at publish time, including version-bump commit `98b3753…`); CI run
  `51965037252` success and Auto Release run `51966139296` success, both on
  `d7ce167…`; 8 assets confirmed via `gh release view`;
  `verify_release.py v3.14.0` exit 0 with `failures: []` and `skipped: []`.
  (An earlier push-triggered Auto Release run skipped cleanly while CI was
  still in flight; the workflow_run trigger then published correctly.)
- v3.14.0 self_audit (632 declarations / 1087 test methods / 3.14.0) was
  re-run live in this worktree 2026-12-26 (`self_audit.py`: ok:true, 0
  failures / 0 warnings); the unittest suite (1084 run, OK, 17 skipped) is
  contract-stated (contract v3.14.0.md) and was not re-run live here.
- The v3.15.0 section was written **pre-publication** (2026-12-26T15:20Z)
  and subsequently updated with live evidence: tag `v3.15.0` published
  `2026-12-26T15:29:35Z` (not draft) on release commit `1350ea3…` (main
  HEAD at publish time, including version-bump commit `e08c1f6…`); CI run
  `51967205063` success and Auto Release run `51968092091` success, both on
  `1350ea3…`; 8 assets confirmed via `gh release view`;
  `verify_release.py v3.15.0` exit 0 with `failures: []` and `skipped: []`.
- v3.15.0 self_audit (640 declarations / 1101 test methods / 3.15.0) was
  re-run live in this worktree 2026-12-26 (`self_audit.py`: ok:true, 0
  failures / 0 warnings); the unittest suite (1098 run, OK, 17 skipped) is
  contract-stated (contract v3.15.0.md) and was not re-run live here;
  Erdos153Gap axiom-freedom (94 module theorems) was verified live in the
  theorem worktree via module-targeted `lake build` + `#print axioms`.
- The v3.16.0 section was written **pre-publication** (2026-12-26T15:37Z)
  and is **still PENDING**: `gh release view v3.16.0` returns "release not
  found"; CI run `51969210071` on candidate commit
  `cb8e198e1c36eb95a54f3c67cb107822a9fa45f9` was `in_progress` at time of
  writing. All v3.16.0 live-evidence fields (publishedAt, Auto Release run
  id, 8 assets, `verify_release.py` exit 0) are marked **PENDING LIVE
  VERIFICATION** and must be filled in after publication. Contract-stated
  values (self_audit 648/1118/3.16.0, unittest 1115 run OK 17 skipped,
  102 Erdos153Gap theorems axiom-free) are labelled as such; self_audit
  was re-run live in this worktree 2026-12-26 (`self_audit.py`: ok:true,
  0 failures / 0 warnings at 648/1118/3.16.0); the unittest suite and
  Erdos153Gap axiom-freedom were not re-verified live in this text
  worktree (pinned Lean 4.36.0 toolchain unavailable here).
