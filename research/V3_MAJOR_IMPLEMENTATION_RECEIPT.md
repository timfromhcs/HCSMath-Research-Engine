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

## Remaining release steps

Commit/push the slice and the required `research/contracts/v3.0.0.md` contract,
verify exact-SHA CI and Packaging, run the offline/online release gate and
packaging verification, then publish GitHub `v3.0.0` with all required attested
assets. Initial Auto Release `51788377450` failed only because the contract was
missing; `slice_gate.py research/contracts/v3.0.0.md` now exits 0. PyPI, Vercel
and other external channels remain separately human-gated.
