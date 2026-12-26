# Post-Release Receipt — v3.12.0 + Round 11 consolidation (2026-12-26)

## Release v3.12.0 (live-verified)

- **Release commit:** `f67bd8951c7b1b0b2d7bef898c7b900d38bafce7`
- **Tag:** `v3.12.0`, published `2026-12-26T14:37:26Z`, not draft
- **CI run:** `51961581375` — success on `f67bd89…`
- **Auto Release run:** `51962070230` — success on `f67bd89…`
- **Assets:** 8 confirmed via `gh release view` (wheel, sdist tar.gz, HCSMath.exe,
  HCSMath-Setup.exe, SHA256SUMS.txt, SHA256SUMS-windows.txt, 2× SBOM cdx.json)
- **`release_gate.py` (online):** exit 0, OK
- **`verify_release.py v3.12.0`:** exit 0, `failures: []`, `skipped: []`,
  checksums + attestations OK
- **Content:** `SearchReport.kernel_metrics` (in-memory counters, kernel-only
  acceptance unchanged), 18 new regression tests (1038→1056), 8 new zero-axiom
  Erdos153Gap theorems for Sidon sets {1,2,12,15} and {2,4,5,9} (70 total).

## Round 11 subagent results (all committed, merged into main)

| Subagent | Branch | Commit | Result |
|---|---|---|---|
| Build | `build/v23-11` | `2d9b5f7` | `compact_attempt_log` bounded compaction helper + 10 regression tests; tests 1056→1066; kernel-only acceptance unchanged |
| Text | `text/v23-11` | `844dd34` + `f6a5eed` | v3.12.0 release notes section, pending fields filled with live `gh` evidence after publication |
| Theorem | `theorem/v23-11` | `efd0635` | 8 new zero-axiom Erdos153Gap theorems for Sidon sets {1,2,13,16} (sumSqGaps=190) and {2,3,8,11} (sumSqGaps=46); 78 module theorems total, all "does not depend on any axioms" |

## Merge into main (coordinator)

- `theorem/v23-11` merged cleanly (corpus 616→624 declarations)
- `build/v23-11` merged with README conflict resolved by combining counts
  (624 declarations from theorem side + 1066 tests from build side), then
  regenerated via `make_readme_graphics.py` / `build_web_demo.py` / `observatory.py`
- `text/v23-11` merged cleanly (release notes only)

## Post-merge verification on main (commit `cd64971`)

- `PYTHONPATH=src python -m unittest discover -s tests`: **Ran 1063 tests, OK (skipped=17)**
- `ruff check src scripts tests`: All checks passed
- `self_audit.py`: ok:true, 0 failures, 0 warnings (624 theorems / 1066 tests / 3.12.0)
- `check_change.py`: exit 0 (13 replayed + 57 excluded modules, fidelity 0 failures)
- `validate_workflows.py`: OK
- `check_readme_freshness.py`: OK
- `lake build HCSMath.Erdos153Gap` (in `lean/`): exit 0, build successful

## Honest status

- Erdős #153 full conjecture: **OPEN**. All Erdos153Gap theorems are finite
  computational facts (zero axioms), not a proof of the conjecture.
- Android/PWA: not started. PyPI/Vercel: not published (contract non-goals).
- No diffusion/Jev training; LoRA smoke test toy-scale, not promoted.
- The pre-existing environmental RealLean lake-toolchain failure did not
  occur in this run (toolchain materialized in the main checkout).
