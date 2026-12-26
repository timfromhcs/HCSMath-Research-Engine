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

---

# Addendum — v3.13.0 + Round 12 consolidation (2026-12-26)

## Release v3.13.0 (live-verified)

- **Release commit:** `85bd62dedd197ffbe25cce7981ebd658fbb99e3c`
- **Tag:** `v3.13.0`, published `2026-12-26T14:55:16Z`, not draft
- **CI run:** `51963290737` — success on `85bd62d…`
- **Auto Release run:** `51964051837` — success on `85bd62d…`
  (an earlier push-triggered run `51963295481` skipped cleanly while CI was
  still in flight; the workflow_run trigger then published correctly)
- **Assets:** 8 confirmed via `gh release view`
- **`release_gate.py` (online):** exit 0, OK
- **`verify_release.py v3.13.0`:** exit 0, `failures: []`, `skipped: []`,
  checksums + attestations OK
- **Content:** `compact_attempt_log` bounded helper + 10 tests (1056→1066),
  8 new zero-axiom Erdos153Gap theorems for Sidon {1,2,13,16} and {2,3,8,11}
  (78 module theorems), v3.12.0 release notes completed with live evidence.

## Round 12 subagent results (all committed, merged into main)

| Subagent | Branch | Commit | Result |
|---|---|---|---|
| Build | `build/v23-12` | `a10533a` | Schema-versioned `SearchReport` export (`REPORT_SCHEMA_VERSION=1`, `report_to_dict`/`report_from_dict`, strict fail-closed validation both sides) + 21 regression tests; tests 1066→1087; kernel-only acceptance unchanged |
| Text | `text/v23-12` | `f85780e` + live-evidence fill | v3.13.0 release notes section; pending fields filled after publication; v3.12.0 status block cleaned |
| Theorem | `theorem/v23-12` | `ef2f589` | 8 new zero-axiom Erdos153Gap theorems for Sidon {2,5,6,12} (sumSqGaps=66) and {1,2,14,17} (sumSqGaps=228); 86 module theorems total; candidate {1,3,12,14} rejected pre-verification (not Sidon) |

## Merge into main (coordinator)

- `theorem/v23-12` merged cleanly (corpus 624→632 declarations)
- `build/v23-12` merged with README corpus-line conflict resolved by
  combining counts (632 declarations from theorem side + 1087 tests from
  build side), then regenerated via the standard generators
- `text/v23-12` merged cleanly (release notes only)

## Post-merge verification on main (pre-v3.14.0-candidate)

- `PYTHONPATH=src python -m unittest discover -s tests`: **Ran 1084 tests, OK (skipped=17)**
- `ruff check src scripts tests`: All checks passed
- `self_audit.py`: ok:true, 0 failures, 0 warnings (632 theorems / 1087 tests)
- `check_change.py`: exit 0 (13 replayed + 57 excluded modules)
- `validate_workflows.py`: OK · `check_readme_freshness.py`: OK
- `lake build HCSMath.Erdos153Gap`: exit 0

## Honest status

- Erdős #153 full conjecture: **OPEN**. All Erdos153Gap theorems are finite
  computational facts (zero axioms), not a proof of the conjecture.
- Android/PWA: not started. PyPI/Vercel: not published (contract non-goals).
- No diffusion/Jev training; LoRA smoke test toy-scale, not promoted.

---

# Addendum 2 — v3.14.0 + Round 13 consolidation (2026-12-26)

## Release v3.14.0 (live-verified)

- **Release commit:** `d7ce167` (main HEAD at publish time; includes
  version-bump commit `98b3753` + docs receipt)
- **Tag:** `v3.14.0`, published `2026-12-26T15:12:36Z`, not draft
- **CI run:** `51965037252` — success on `d7ce167…`
- **Auto Release run:** `51966139296` — success on `d7ce167…`
  (earlier push-triggered run skipped cleanly while CI was in flight)
- **Assets:** 8 confirmed via `gh release view`
- **`release_gate.py` (online):** exit 0, OK
- **`verify_release.py v3.14.0`:** exit 0, `failures: []`, `skipped: []`,
  checksums + attestations OK
- **Content:** schema-versioned `SearchReport` export/serialization
  (`REPORT_SCHEMA_VERSION=1`, `report_to_dict`/`report_from_dict`, strict
  fail-closed validation) + 21 tests (1066→1087), 8 new zero-axiom
  Erdos153Gap theorems for Sidon {2,5,6,12} and {1,2,14,17} (86 module
  theorems), v3.13.0 release notes completed with live evidence.

## Round 13 subagent results (all committed, merged into main)

| Subagent | Branch | Commit | Result |
|---|---|---|---|
| Build | `build/v23-13` | `3858382` | `candidate_ladder(text, parser="lean")` pure introspection helper (no kernel check by construction, fail-closed) + shared `_canonical_ladder` refactor + 14 regression tests; tests 1087→1101; kernel-only acceptance unchanged |
| Text | `text/v23-13` | `7e527a7` + live-evidence fill | v3.14.0 release notes section; pending fields filled after publication; self_audit re-verified live (632/1087/3.14.0) |
| Theorem | `theorem/v23-13` | `0d67812` | 8 new zero-axiom Erdos153Gap theorems for Sidon {1,4,10,14} (sumSqGaps=82) and {2,3,10,13} (sumSqGaps=78); 94 module theorems total, all "does not depend on any axioms" |

## Merge into main (coordinator)

- `theorem/v23-13` merged cleanly (corpus 632→640 declarations)
- `build/v23-13` merged with README corpus-line conflict resolved by
  combining counts (640 declarations from theorem side + 1101 tests from
  build side), then regenerated via the standard generators
- `text/v23-13` merged cleanly (release notes only)

## Post-merge verification on main (pre-v3.15.0-candidate)

- `PYTHONPATH=src python -m unittest discover -s tests`: **Ran 1098 tests, OK (skipped=17)**
- `ruff check src scripts tests`: All checks passed
- `self_audit.py`: ok:true, 0 failures, 0 warnings (640 theorems / 1101 tests)
- `check_change.py`: exit 0 (13 replayed + 57 excluded modules)
- `validate_workflows.py`: OK · `check_readme_freshness.py`: OK
- `lake build HCSMath.Erdos153Gap`: exit 0

## Honest status

- Erdős #153 full conjecture: **OPEN**. All Erdos153Gap theorems are finite
  computational facts (zero axioms), not a proof of the conjecture.
- Android/PWA: not started. PyPI/Vercel: not published (contract non-goals).
- No diffusion/Jev training; LoRA smoke test toy-scale, not promoted.

---

# Addendum 3 — v3.15.0 + Round 14 consolidation (2026-12-26)

## Release v3.15.0 (live-verified)

- **Release commit:** `1350ea3` (main HEAD at publish time; includes
  version-bump commit `e08c1f6` + docs receipt)
- **Tag:** `v3.15.0`, published `2026-12-26T15:29:35Z`, not draft
- **CI run:** `51967205063` — success on `1350ea3…`
- **Auto Release run:** `51968092091` — success on `1350ea3…`
- **Assets:** 8 confirmed via `gh release view`
- **`release_gate.py` (online):** exit 0, OK
- **`verify_release.py v3.15.0`:** exit 0, `failures: []`, `skipped: []`,
  checksums + attestations OK
- **Content:** `candidate_ladder` pure introspection helper + shared
  `_canonical_ladder` refactor + 14 tests (1087→1101), 8 new zero-axiom
  Erdos153Gap theorems for Sidon {1,4,10,14} and {2,3,10,13} (94 module
  theorems), v3.14.0 release notes completed with live evidence.

## Round 14 subagent results (all committed, merged into main)

| Subagent | Branch | Commit | Result |
|---|---|---|---|
| Build | `build/v23-14` | `e6ac3e5` | `filter_attempts(attempt_log, outcome/tactic/source, limit, offset)` bounded read-only JSONL query helper with fail-closed validation + 17 regression tests; tests 1101→1118; kernel-only acceptance unchanged |
| Text | `text/v23-14` | `cb3be6f` + live-evidence fill | v3.15.0 release notes section; pending fields filled after publication |
| Theorem | `theorem/v23-14` | `8a65c46` | 8 new zero-axiom Erdos153Gap theorems for Sidon {1,2,4,17} (sumSqGaps=282) and {2,4,9,13} (sumSqGaps=62); 102 module theorems total; candidate {1,5,9,14} rejected pre-verification (not Sidon: 1+9 = 5+5) |

## Merge into main (coordinator)

- `theorem/v23-14` merged cleanly (corpus 640→648 declarations)
- `build/v23-14` merged with README corpus-line conflict resolved by
  combining counts (648 declarations from theorem side + 1118 tests from
  build side), then regenerated via the standard generators
- `text/v23-14` merged cleanly (release notes only)

## Post-merge verification on main (pre-v3.16.0-candidate)

- `PYTHONPATH=src python -m unittest discover -s tests`: **Ran 1115 tests, OK (skipped=17)**
- `ruff check src scripts tests`: All checks passed
- `self_audit.py`: ok:true, 0 failures, 0 warnings (648 theorems / 1118 tests)
- `check_change.py`: exit 0 (13 replayed + 57 excluded modules)
- `validate_workflows.py`: OK · `check_readme_freshness.py`: OK
- `lake build HCSMath.Erdos153Gap`: exit 0

## Honest status

- Erdős #153 full conjecture: **OPEN**. All Erdos153Gap theorems are finite
  computational facts (zero axioms), not a proof of the conjecture.
- Android/PWA: not started. PyPI/Vercel: not published (contract non-goals).
- No diffusion/Jev training; LoRA smoke test toy-scale, not promoted.

---

# Addendum 4 — v3.16.0 + Round 15 consolidation (2026-12-26)

## Release v3.16.0 (live-verified)

- **Release commit:** `0361080` (main HEAD at publish time; includes
  version-bump commit `cb8e198` + docs receipt)
- **Tag:** `v3.16.0`, published `2026-12-26T15:47:19Z`, not draft
- **CI run:** `51969243724` — success on `0361080…`
- **Auto Release run:** `51970250850` — success on `0361080…`
- **Assets:** 8 confirmed via `gh release view`
- **`release_gate.py` (online):** exit 0, OK
- **`verify_release.py v3.16.0`:** exit 0, `failures: []`, `skipped: []`,
  checksums + attestations OK
- **Content:** `filter_attempts` bounded read-only JSONL query helper + 17
  tests (1101→1118), 8 new zero-axiom Erdos153Gap theorems for Sidon
  {1,2,4,17} and {2,4,9,13} (102 module theorems), v3.15.0 release notes
  completed with live evidence.

## Round 15 subagent results (all committed, merged into main)

| Subagent | Branch | Commit | Result |
|---|---|---|---|
| Build | `build/v23-15` | `80be473` | `append_report_log(report, report_log)` append-only JSONL persistence helper (schema v1 via `report_to_dict`, lossless `report_from_dict` round-trip, fail-closed no-write on violations) + 13 regression tests; tests 1118→1131; kernel-only acceptance unchanged |
| Text | `text/v23-15` | `c9e4df3` + live-evidence fill | v3.16.0 release notes section; pending fields filled after publication |
| Theorem | `theorem/v23-15` | `e8a45ac` | 8 new zero-axiom Erdos153Gap theorems for Sidon {1,3,8,14} (sumSqGaps=100) and {2,5,7,14} (sumSqGaps=88); 110 module theorems total, all "does not depend on any axioms"; candidate {1,3,8,15} rejected pre-verification (not Sidon: 1+15 = 8+8) |

## Merge into main (coordinator)

- `theorem/v23-15` merged cleanly (corpus 648→656 declarations)
- `build/v23-15` merged with README corpus-line conflict resolved by
  combining counts (656 declarations from theorem side + 1131 tests from
  build side), then regenerated via the standard generators
- `text/v23-15` merged cleanly (release notes only)

## Post-merge verification on main (pre-v3.17.0-candidate)

- `PYTHONPATH=src python -m unittest discover -s tests`: **Ran 1128 tests, OK (skipped=17)**
- `ruff check src scripts tests`: All checks passed
- `self_audit.py`: ok:true, 0 failures, 0 warnings (656 theorems / 1131 tests)
- `check_change.py`: exit 0 (13 replayed + 57 excluded modules)
- `validate_workflows.py`: OK · `check_readme_freshness.py`: OK
- `lake build HCSMath.Erdos153Gap`: exit 0

## Honest status

- Erdős #153 full conjecture: **OPEN**. All Erdos153Gap theorems are finite
  computational facts (zero axioms), not a proof of the conjecture.
- Android/PWA: not started. PyPI/Vercel: not published (contract non-goals).
- No diffusion/Jev training; LoRA smoke test toy-scale, not promoted.
