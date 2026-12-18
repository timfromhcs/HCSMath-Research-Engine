# Release receipt — v0.6.112 (2026-12-18, UTC)

Gate coverage: **G4** (CI green on the exact commit), **G10** (artifacts,
checksums), **G12** (docs/counts sync), **G13** (tag == VERSION == commit),
**G17** (clean rebuild — CI rebuilds from a clean checkout), **G18/G19/G20**
(workflow/capture/capacity).

## Identity

| Item | Value |
|---|---|
| Tag | `v0.6.112` |
| Tagged commit | `65a6b8d0600eeb6719da5c0ebb7143b58c1bfa18` |
| `VERSION` at tag | `0.6.112` (verified via `git show v0.6.112:VERSION`) |
| Release published | 2026-12-18T19:20:45Z |
| CI run (exact commit) | `50367811038` — **success**, all jobs |
| Lean job window | 19:07:28 → 19:20:25 (13m) |
| Auto Release run | `50370252792` — success |

## Artifacts

| Asset | Present |
|---|---|
| `hcsmath-0.6.112-py3-none-any.whl` | yes |
| `hcsmath-0.6.112.tar.gz` | yes |
| `SHA256SUMS.txt` | yes (generated + verified by `scripts/checksums.py`) |

Attestation: the wheel/sdist are attested in the packaging workflow
(`actions/attest-build-provenance` on non-PR events). The packaging run for
`65a6b8d` (`50367810912`) failed **only** in `repl-smoke` (the REPL package has
no `cache` executable; the fail-closed check added in F-H663 fired). That job is
not a release prerequisite and the fix (distinguish "no cache exe" from "cache
fetch failed") is staged for the next commit. This is recorded, not hidden.

## Content of the release

- Lean corpus **381** declarations (+`erdos137_k47_le_180`); the Erdős #406
  finite-check chain rewritten to incremental proofs and split into six modules
  (capacity fix; statements unchanged).
- Python suite **262** tests (11 new F-H652 round-trip tests).
- CI: sequential memory-bounded Lean build with olean cache warming, module list
  derived from imports, pushes to `main` queue instead of cancelling.
- Docs: `AGENT_PLAN_V11.md`, CI root-cause record, hardware profile, tooling
  routing, web/prize re-check, CI timing ledger, memory measurement log, Lead V11
  identity, session report.

## Known limitations (honest)

- `self_audit` and the Python suite were green locally on the release content,
  but the axiom audit / full sweep / leanchecker steps ran **only in CI** (no
  local Mathlib build); their CI result is `success` in run `50367811038`.
- The packaging `repl-smoke` failure above is unrelated to the released
  artifacts.
- No prize claim: the Erdős problems touched remain OPEN; the new theorem is a
  finite decidable check (`built_kernel_checked`, not `refereed`).
- Tag `v0.6.109` still points at `5a98f56` (VERSION 0.6.111) — the historical
  anomaly is unchanged and remains human-gated (OQ-2); `v0.6.110`/`v0.6.111`
  tags were never created.

## Reproduce

```
git fetch --tags
git checkout v0.6.112
python -m pip install -r requirements-dev.txt
PYTHONPATH=src python -m unittest discover -s tests     # 262 tests
PYTHONPATH=src python scripts/self_audit.py             # 381/262/0.6.112, 0/0
cd lean && lake exe cache get && lake build             # needs the pinned toolchain
```