# V3.0.0 Major Release Implementation Receipt — 2026-12-25

## Deliverables

- Five research rounds: `research/V3_MAJOR_RESEARCH.md`.
- Implementation/release plan: `research/V3_MAJOR_PLAN.md`.
- Clean-room CAS module: `src/hcsmath/cas.py`.
- Public expression API: `parse_expression()` and `expression_to_string()` in
  `src/hcsmath/translator.py`.
- Read-only tools: `symbolic_diff`, `numeric_eval`, `plot_samples` in
  `src/hcsmath/registry.py`, with browser parity in `web/readonly_tools.py`,
  `web/demo.js`, `web/index.html`, `web/smoke.mjs` and `web/check_dom.mjs`.
- Tests: `tests/test_cas.py` (14) and `tests/test_cas_tools.py` (6), plus intentional
  updates to API/MCP tool-list expectations and the tool-definition hash.
- VERSION and `pyproject.toml`: `3.0.0`.

## Honesty and boundaries

- CAS tools use real decimal semantics over the documented expression subset;
  they are separate from Lean `Nat` statement semantics.
- Every new tool response has `formally_verified: False` and a `NOT a proof` note.
- No proprietary source code, notebook binary formats, figures or assets were
  copied. MathWorks snippets remain claimed/unverified because primary fetch was
  blocked; Mathematica/Maple/academic sources were fetched directly.
- Full CAS, differential-equation solvers, proprietary notebook formats, GUI
  plotting and external publishing are deferred.

## Verification results

- `python -m pytest tests/test_cas.py tests/test_cas_tools.py -q` → **20 passed**.
- Full `python -m pytest -q` → **781 passed, 4 skipped, 212 subtests passed**.
- Full `python -m unittest discover -s tests` → **785 tests OK (skipped=4)**.
- `python -m ruff check src scripts tests` → **All checks passed!**
- `python scripts/self_audit.py` → **ok: true**, 0 failures/warnings;
  counts `theorems=523`, `tests=785`, `version=3.0.0`.
- `python scripts/check_freshness.py` → **freshness: OK**.
- `python scripts/check_readme_freshness.py` → **readme-freshness: OK**.
- `python scripts/check_change.py` → **5 fidelity bridges, 0 failures**.
- `node web/check_dom.mjs` → **WEB DOM CHECK OK**.
- `node web/smoke.mjs` → **WEB SMOKE OK**, including all three CAS tools.

## Post-release evidence

- Release commit: `9174f0495827318f37c57a2d75d3944ac5a78170`.
- CI `51788489745`, Packaging `51788489770`, Auto Release `51789002744` all
  succeeded after the required contract was added.
- GitHub `v3.0.0` published at `2026-12-25T13:02:44Z` with all 8 expected assets.
- `verify_release.py v3.0.0 --source-digest 9174f049...` returned `failures: []`;
  both checksum manifests and all six binary/distribution attestations passed.
- `release_gate.py --require-contract --allow-existing-tag` returned
  `release gate: OK` in a clean clone of the exact release commit.
- Initial Auto Release `51788377450` had failed only because the contract was
  missing; `slice_gate.py research/contracts/v3.0.0.md` exits 0.
- PyPI, Vercel and other external channels remain separately human-gated.

## v3.0.1 patch follow-up

SHWTY audit `8067000966` led to two bounded fixes: oversized sum bounds are
rejected with `copy_abs()` comparisons before integer conversion, and negative
integer literals now round-trip through `parse_expression` and
`expression_to_string`. The patch contract is `research/contracts/v3.0.1.md`;
VERSION is `3.0.1`.

Release evidence: commit `9d7c72411410bafb0eef81fddcf18df0216815fe`; CI
`51790590120`, Packaging `51790590132` and Auto Release `51791123537` succeeded.
GitHub `v3.0.1` was published at `2026-12-25T13:19:42Z` with all 8 expected
assets. `verify_release.py v3.0.1 --source-digest 9d7c7241...` returned
`failures: []`, and `release_gate.py --require-contract --allow-existing-tag`
returned `release gate: OK` in a clean clone of the exact release commit. PyPI,
Vercel and other external channels remain separately human-gated.
