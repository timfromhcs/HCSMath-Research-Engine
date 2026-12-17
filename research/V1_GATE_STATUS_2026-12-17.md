# v1.0.0 gate status — 2026-12-17 (supersedes the 2026-12-16 M1 matrix review)

Status: **review only; no VERSION bump to v1.0.0, no push/CI/publish/deploy
beyond the existing pipeline.** `v1.0.0` is not claimable.
Updated 2026-12-17 for v0.6.46 (`1454cf3`, F-H16 caps, 225 tests),
v0.6.47 (`f62e975`, F-H17 `2535ce8`, 226 tests, attestation #21, 6
assets, A18 NOT included; prepared A18 merge `6287f05` on
`a18-onto-v0647`, not pushed, re-audit19 blocked on the A18 push),
docs delta46 (`D47-1..3` fixed on `47426e4`, DN-1 on main `1e153da`) and v0.6.48 (`9d5090e`, attestation #22, hunt23 `a5b2897`, F-H18 branch `b5502ef` not pushed) and
hunt22 Runner rounds 1–3 (`research/HUNT22_RUNNER_2026-12-17.md`:
F-H19 not reproduced as a timeout; F-H20 k1/k2 CLI argv limit; `l1`/
`l2` early bound-coupling warning aborts). D45-1..3 fixed, D45-4
refuted, A18-4 fixed in `5691dfc`, A18-1/2/3/5 in `6287f05` (pending
push).

Legend: ✅ locally evidenced · ◐ partial/local evidence only · ⬜ human/CI-gated

## G1 Kernel-exact — ✅
Corpus 298 declarations, axiom sweep OK 298/298 (`scripts/axiom_sweep.py`);
Lean build 18300 jobs green at `7f00e13`/`5691dfc` (Lean unchanged; the
0.6.45 merge `d91a899` and follow-up `5691dfc` add no Lean files).
Formal claims remain the exact kernel-checked propositions only.

## G2 Fidelity — ✅
Per-target fidelity records/tests in place; re-audit17 A17-1 strict
provenance/date and A17-5 pipeline guards fixed in `5691dfc`. No new
statement was formalized in this slice.

## G3 Independent audit — ◐
Helper re-audit17 (signed 7793701744) HELD the A16 core and listed
A17-1..A17-5; `7f00e13` + follow-up `5691dfc` address them (A17-4
unreadable-source residual closed in `5691dfc`). A fresh independent
audit of `5691dfc` is still owed before any v1.0.0 claim.

## G4 CI — ✅ for v0.6.47; ⬜ for the exact A18 follow-up commit
v0.6.47 `f62e975` CI 49973839996 (main) + 49973839988 (Packaging) +
49974270608 (AutoRelease) all success; attestation #21
(`e193a9b`-equivalent content in `f62e975`). Prepared A18 merge
`6287f05` (on `75ee875`) is local-only (not pushed), so no CI run
exists on that exact commit; a push + CI run is a human gate (G7).

## G5 Self-audit — ✅
`scripts/self_audit.py` ok at `f62e975`/after `b3df857`: 298 theorems /
226 tests / 282 files scanned (0.6.47), 0 failures/warnings. The
prepared `6287f05` (with A18) self_audits 298/234/274 ok (local
worktree). README/web counts synced.

## G6 No fake green — ✅
No weakened tests/silenced audits; the new A17-4/F-H15 regressions are
positive (exit 3, unreadable-file failure, duplicate first-hash).
Residual design decision: COUNTEREXAMPLE-stage DB refutation without an
attempt row is documented as by design, not hidden.

## G7 Human gate — ⬜ (unchanged)
No push/tag/release/publish/deploy by this session beyond the existing
pipeline; `5691dfc`/`79423fc` are local-only. Human decisions pending:
Q8 draft deploy vs. offline-only, Q9 v2.0.0 wave, SorryDB live ingestion
or keep `unverified`, v1.0.0 freeze/coverage/SLSA.

## G8 Taxonomy — ✅
All results tagged; no v1.0.0/v2.0.0/prize claims. 298 declarations are
corpus/theorem counts, not 298 discoveries.

## G9 Corpus stability — ✅
Freeze v5 pinned at SHA256
`a1453caaca8a8e74b2dc5164373ec039ce3896f29b1085b717ad032c854e185b`
(298 entries, 298 unique keys); removals/renames/statement changes fail;
additions allowed. Freeze-window policy remains a human decision
(no fixed duration in the plan).

## G10 Artifacts — ◐
0.6.45 CI wheel attested (receipt #19, exit 0); strict checksums/SLSA
pipeline runs in CI. `5691dfc` is local-only, so no new release assets
exist for it. Clean packaging rebuild/checksums were verified for
earlier 0.6.44/0.6.45 prep; a release-asset rebuild for a follow-up
release remains CI/publish-gated.

## G11 Second kernel — ✅ (carries)
leanchecker 19/19 core modules, FAILED empty, at `441cc8d`; Lean
unchanged through `79423fc`, so the replay carries. Mathlib-module
replay remains scoped/explained (upstream segfault).

## G12 Docs sync — ✅
`STATUS.md`, `README.md`, `VERIFIED_RESULTS.md`, `web/data.json`,
graphics match 298/223 at `79423fc`; self_audit 0 failures/warnings.
Old 209/189-style numbers are historical/superseded.

## Update 2026-12-17 (v0.6.46 / delta45 / A18)
- v0.6.46 `1454cf3` (code `353234c`, prep `2ac616a`): F-H16 caps;
  CI `49969734387` green; clean clone self_audit 298/225/272, suite
  225 OK (1 skipped); attestation #20 pending. G1/G5/G11 carry; G4 is
  green for v0.6.46 but not for the local-only docs commit `3216bd7`.
- Delta45: D45-1/2/3 fixed in `3216bd7` (STATUS/CHANGELOG/README);
  D45-4 refuted (API: 6 assets per tag v0.6.37..v0.6.46).
- Re-audit18: A18-4 fixed in `5691dfc` (v0.6.46); A18-1/2/3/5 open
  (static, no code claims). A18-1/2/3/5 fixes, Q8/Q9/SorryDB and v1.0.0
  remain human/agent-gated.
- Hunt20 Runner corrections: d2/d3/d5/d6 are counterexamples (not
  "none"), all warned; f1/f1p pre-cap 641 exponent-1 factor; F-H16 caps
  in `353234c`. See `DELTA45_A18_DISPOSITION_2026-12-17.md`.

## Update 2026-12-17 (v0.6.49 prep / F-H26-F-H27)
- Branch `agent/lead-fh18-fix` @ `6fdfb3c`: v0.6.49 prep (`VERSION` 0.6.49,
  CHANGELOG/README) + F-H26/F-H27 fix `11cc6df` (parser bracket pre-scan,
  iterative `from_dict` guard, RecursionError→ValueError at the API
  boundary, 7 regression tests). Suite 237 OK (1 skipped), self_audit
  298/237/0.6.49 ok (0 failures/warnings), g6 Not-chain exit3
  `recursion_limit` preserved; CLI deep bracket input → exit2
  `parse_error` (documented). MERGED to origin/main @ `1b29e03` (v0.6.49
  merge, 2026-12-17); v0.6.51 released 05:49:29Z (CI green);
  v0.6.52 merged pre-release @ `605b06b` (tag/release pending, G7);
  re-audit21/22 clean (301/237/0.6.52). F-H28 not demonstrated.

## Overall
M1.1/M1.3/G1/G2/G5/G8/G9/G11/G12 are locally evidenced; G4 is green for
v0.6.45 but not for the local-only follow-up; G3/G7/G10 have human/CI
gaps. Remaining before any v1.0.0 claim: push `5691dfc`/`79423fc` +
CI on the exact commit (G4/G7), independent audit of the follow-up
(G3), release assets/checksums/SLSA for that commit (G10), freeze-window
policy, and coverage-by-CI. No v1.0.0/v2.0.0/prize claims.