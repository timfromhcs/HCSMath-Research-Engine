# Release receipt — v0.6.113 (2026-12-18, UTC)

Gates: **G4** (CI green on the released commit), **G10** (artifacts), **G12**
(docs), **G13** (tag/VERSION), **G17–G20** (reproducibility, workflow integrity,
failure capture, capacity), and the new **G22** freshness tooling.

## Identity

| Item | Value |
|---|---|
| Tag | `v0.6.113` |
| Tagged commit | `480484abf3ca9fb282b5f5b31da75253fac4a3c2` |
| `VERSION` at tag | `0.6.113` |
| Release published | 2026-12-18T20:14:32Z |
| CI on the tagged commit | `50379503675` = **success** (completed after the release was created — see anomaly) |
| Auto Release run | `50379732230` (checked out `8a36d03`, the validated CI commit) |
| Assets | `hcsmath-0.6.113-py3-none-any.whl`, `hcsmath-0.6.113.tar.gz`, `SHA256SUMS.txt` |

## Process anomaly (recorded, fixed as F-H220)

The auto-release job correctly checked out and asserted the **validated** commit
`8a36d03` (F-H217 fix), but `gh release create` was called **without
`--target`**, so GitHub placed the tag on the **default-branch HEAD** at that
moment (`480484a`) instead of the validated commit. CI for `480484a` concluded
*success* afterwards, so the released tag now satisfies G4 — but the ordering
was wrong.

Fix (in `.github/workflows/auto-release.yml`, committed after the release):
* a step now asserts that CI for the checked-out SHA concluded `success`
  **before** any release is created;
* `gh release create … --target "$(git rev-parse HEAD)"` pins the tag to the
  validated commit.

## Content

- F-H217 (release pinned to the validated `head_sha`), F-H219 (elan installer
  retry/backoff), F-H220 (release target pinning + pre-release CI assertion).
- `scripts/release_gate.py` (7 fail-closed checks, 8 tests),
  `scripts/check_freshness.py` (G22, 7 tests), `scripts/ci_ledger.py`
  (G19/G20, 7 tests).
- F-H672/F-H673 (axiom sweep cannot silently drop declarations), F-H675
  (attempt-ledger `source`/digest validation, strict-reader failure), F-H664/F-H665/
  F-H666/F-H667 (workflow budgets/caps, header drift).
- Plan V12 (horizon v6.0.0, gates G1–G26) and the prize-landscape baseline.

## Known limitations

- The GitHub connectivity incident 20:03–20:10Z caused the first auto-release
  attempt to fail at checkout; the release succeeded on the retry path.
- Corpus **381**, tests **330**, `self_audit` 381/330/0.6.113 (0/0) — all local
  checks green; the Lean axiom audit/sweep/leanchecker ran only in CI (green in
  `50379503675`).
- No prize claim; the Erdős problems touched remain open.

## Reproduce

```
git fetch --tags && git checkout v0.6.113
PYTHONPATH=src python -m unittest discover -s tests     # 330 tests
PYTHONPATH=src python scripts/self_audit.py             # 381/330/0.6.113
python scripts/release_gate.py --offline                # gate dry run
```