# Delta45 + re-audit18 disposition — 2026-12-17

Sources: Helper delta sweep v0.6.45 report `7794284594` (signed,
VALIDSIG exact), re-audit18 report `7794207884` (signed, VALIDSIG
exact), hunt20 report `7794155011` (signed, VALIDSIG exact). Delta/re-audit
base `a45515e` v0.6.45; hunt20 Runner executed by Lead on the working
tree (through `353234c`/`1454cf3`, v0.6.46). Nothing here is a proof.

## Delta45 (D45-1..D45-4) — docs drift only
- D45-1 STATUS top checkpoint: **fixed in this disposition** (v0.6.46
  checkpoint added; v0.6.45/`5691dfc` retained below). At the Helper
  base `a45515e` it was still v0.6.44.
- D45-2 CHANGELOG v0.6.45/v0.6.46: **fixed in this disposition**
  (corpus/assets/CI/receipt lines added; attestation #20 pending if the
  release pipeline has not recorded it yet). At base, entries lacked the
  corpus count and assets/receipt lines.
- D45-3 README CI line: **fixed in this disposition** (extended through
  v0.6.46; v0.6.45 `49967519685`/`49968164581`, v0.6.46
  `49969734387`).
- D45-4 release assets: **refuted** — the GitHub API shows 6 assets for
  every published tag v0.6.37..v0.6.46 (wheel, sdist, `HCSMath.exe`,
  `HCSMath-Setup.exe`, `SHA256SUMS(-windows)`). README L269-271 wording
  is accurate; the Helper's "assets=0" did not match the API.

## Re-audit18 (A18-1..A18-5) — static findings, now fixed in ff7d69c
- A18-1 **fixed in `ff7d69c`**: ingest rejects credentials, out-of-range
  ports (`:99999`), invalid hostname labels (`exa_mple.org`,
  `-bad-.org`) and non-IPv4/IPv6 hosts; valid ports/IPv6/localhost pass;
  SorryDB `line=0` is dropped (1-based). Tests added.
- A18-2 **fixed in `ff7d69c`**: `append_attempts` and `_valid_record`
  require complete, typed records (identity/source non-empty, outcome in
  the closed enum, required non-negative depth); `{}`/partial/whitespace/
  `"verified"` records are corrupt, not counted. Unreadable logs return
  `([], 0, False)` instead of an invented `corrupt=1`. Tests added.
- A18-3 **fixed in `ff7d69c`** for the OSError accounting: unreadable log
  is `([], 0, False)` (absent/unreadable), not `corrupt=1`; directory/
  vanishing paths remain `present=False` by the existing `is_file` guard
  (no signature to distinguish them; documented). Strict
  `read_attempts` whole-file decode stays audit-only by design.
- A18-4 **fixed in `5691dfc`** (v0.6.46): explicit unreadable-Lean
  freeze-scan failure, duplicate key keeps first hash.
- A18-5 **fixed in `ff7d69c`**: non-dict ctx/sel/ce, non-str
  `sel.lean`/`warning`/`status`, and bool ids now degrade/skip instead of
  AttributeError/TypeError/refutation; only explicit `warned is False`
  and int (non-bool) ids close/refute. Tests added.

### A18 fix evidence (`ff7d69c`, branch `agent/lead-a18-fixes`)
- Suite **233 OK** (1 skipped, 91.1 s, exit 0); `self_audit`
  **298/233/282 ok** (0 failures/warnings); `axiom_sweep` **OK 298**.
- `web/py` mirrors synced; README/web counts 233. Clean clone at
  `c710874`: self_audit 298/233/273, suite 233 OK (1 skipped, 18.4 s).
  Branch is local and ahead 2 of `main` `4742cc0` (attestation #20);
  not pushed/released; CI/clean release remains the pipeline/human gate.

## Hunt20 Runner corrections (Lead execution)
- c1–c8 exact. f2-512/f3-full/f4-12-tautology TIMEOUT >20 s confirmed;
  f5-1500 RecursionError exit 1 (now exit 3 `recursion_limit` in
  `353234c`).
- f1-full/f1p-full: Runner pre-cap found `counterexample_found` fast —
  both `2^100000+1` and `2^20000+1` are divisible by 641 to exponent 1
  (verified by modular factor check), so the Helper's TIMEOUT prediction
  was wrong for these exact inputs. The 40-bit Prime/Powerful cap in
  `353234c` preempts that shortcut (exit 3): conservative, but not
  small-factor-aware.
- d1/d4 `none_within_bound` (d4 checked=1, F-H7|F-H8|F-H13; d1
  checked=11, F-H7).
- **d2/d3/d5/d6 are `counterexample_found` (n=1 / n=0 / n=0 / n=0), not
  "none" as predicted in the Helper report.** Warnings: d2 F-H7|F-H12,
  d3 F-H7, d5/d6 F-H7|F-H13. All counterexamples are warned, so no false
  closure; F-H13 fires in d4/d5/d6. The `HUNT20_LEAD_2026-12-17.md`
  "d1–d6 all exact" line is inaccurate for d2/d3/d5/d6 relative to the
  Helper predictions; this correction supersedes it.
- f4 chained `=` was a parse error in the first scaled attempt; a 12-var
  tautology confirms the 2M env cap (f4-6 1,771,561 checks passes;
  12-var times out).

## Status
No push/CI/publish/deploy by this session beyond the existing pipeline;
v0.6.46 CI `49969734387` green; clean clone at v0.6.46:
self_audit 298/225/272 ok, suite 225 OK (1 skipped). A18-1/2/3/5 are
fixed in `ff7d69c` (local branch `agent/lead-a18-fixes`, ahead 1 of
`4742cc0`); v0.6.46+ff7d69c is not pushed/released, so CI/clean release
remains the pipeline/human gate. Q8/Q9/SorryDB and v1.0.0 remain
human/agent-gated. No v1.0.0/v2.0.0/prize claims.