# V3.0.0 Major Release Plan — 2026-12-25

## Status

Research complete; implementation not started at plan time. Target: **v3.0.0**,
GitHub release only after all gates are green. PyPI, Vercel and other external
publishing channels remain separately human-gated.

## Research basis

See [V3_MAJOR_RESEARCH.md](V3_MAJOR_RESEARCH.md) for the five dated research
rounds and source URLs. Mathematica and Maple documentation were fetched directly;
MathWorks snippets remain **claimed / unverified** because automated primary fetch
was blocked. Academic sources were checked through arXiv, Crossref and SciPy
Proceedings primary pages.

## Clean-room boundary

- Derive behavior only from public documentation and papers.
- Do not copy proprietary source code, `.nb`/`.mlx` formats, figures, assets or
  other copyrighted material.
- Implement original stdlib-only Python for the documented expression subset.
- Symbolic and numeric results are computational output, **not** Lean-kernel
  verification and **not** proofs. Every new tool response carries
  `formally_verified: False` and a `NOT a proof` note.

## Selected v3.0.0 features

1. **Public expression parsing and infix formatting** for the existing documented
   AST subset: variables, integer literals, `+`, `-`, `*`, `^`, parentheses and
   bounded sums. Unsupported syntax fails closed with `ValueError`.
2. **`symbolic_diff`** — symbolic differentiation and conservative simplification
   over that subset. Power differentiation is limited to constant integer
   exponents; unsupported forms are rejected rather than guessed.
3. **`numeric_eval`** — decimal evaluation with explicit assignments and precision
   from 1 to 100 digits. Results are returned as decimal strings to avoid binary
   floating-point precision loss.
4. **`plot_samples`** — bounded sampling of a function over a finite interval,
   returning JSON x/y decimal-string points for 2D plot data. No GUI plotting and
   no proprietary plot format.
5. **Transport parity** — the three read-only tools are registered once and
   exposed through the existing CLI/HTTP/MCP registry and the browser read-only
   dispatcher. Browser results retain the existing trust boundary and honesty
   fields.

## Explicitly deferred

- Full CAS coverage, arbitrary functions, integration, `DSolve`, equation solving.
- Proprietary Wolfram/Maple/MATLAB notebook or project formats.
- GUI plotting, Z3/LLM/kernel behavior changes, external publication.

## Implementation shape

- `src/hcsmath/translator.py`: public `parse_expression()` and infix formatter.
- `src/hcsmath/cas.py`: differentiation, simplification, decimal evaluation and
  bounded sampling over the documented AST subset.
- `src/hcsmath/registry.py`: three read-only tool definitions and handlers.
- `web/readonly_tools.py`, `web/demo.js`, `web/index.html`, `web/smoke.mjs`,
  `web/check_dom.mjs`: browser read-only parity and honesty guards.
- `web/py/hcsmath/`: regenerated with `scripts/build_web_demo.py`.
- Tests for parser/formatter, differentiation, simplification, decimal precision,
  sampling bounds, invalid input and all three transports.

## Acceptance examples

- `symbolic_diff("x^3 + 2*x", "x")` returns a simplified derivative equivalent to
  `3 * x ^ 2 + 2` and `formally_verified: False`.
- `numeric_eval("x^2 + 1", ["x=2"], precision=28)` returns decimal `5`.
- `plot_samples("x^2", "x", 0, 1, samples=3)` returns x/y points for `0`, `0.5`,
  `1` with y values `0`, `0.25`, `1`.
- Unsupported functions or non-constant power exponents fail cleanly.
- Sample count outside `2..1000` or precision outside `1..100` is rejected.

## Release gates

- Bump `VERSION` and `pyproject.toml` to `3.0.0`; regenerate README graphics,
  `web/data.json`, `web/observatory.html` and other generated artifacts with
  repository tooling.
- Full pytest and unittest suites green; Ruff, `self_audit`, freshness,
  README-freshness, change/fidelity checks and web DOM/smoke checks green.
- Exact-release-commit CI and Packaging green; `scripts/release_gate.py` exit 0;
  `self_audit` 0/0; slice contract present.
- Publish only the GitHub `v3.0.0` release with wheel, sdist, `HCSMath.exe`,
  `HCSMath-Setup.exe`, checksum manifests, SBOMs and attestations; verify with
  `scripts/verify_release.py`.
- No PyPI, Vercel, arXiv, Zenodo, prize submission or other external publication
  without separate explicit human approval.
