# V3 Major Release Research — 2026-12-25

## Scope and clean-room boundary

Five research rounds were completed for the requested v3.0.0 major release.
References are Wolfram Mathematica, Maple and MATLAB. Only publicly documented
behavior was used to derive clean-room feature candidates. No proprietary code,
notebook binary format, figures, assets or other copyrighted material was copied.

## Round 1 — Wolfram Mathematica public documentation

Fetched live 2026-12-25:

- https://reference.wolfram.com/language/ref/D.html — `D[f,x]` partial derivative;
  `D[f,{x,n}]` multiple derivative; higher-order, mixed, vector and array forms.
- https://reference.wolfram.com/language/ref/Simplify.html — `Simplify[expr]`
  applies algebraic and other transformations and returns the simplest form found;
  an assumptions variant is documented.
- https://reference.wolfram.com/language/ref/N.html — `N[expr]` numerical value;
  `N[expr,n]` attempts n-digit precision.
- https://reference.wolfram.com/language/ref/Plot.html — `Plot[f,{x,xmin,xmax}]`
  plots a function over a range; multiple functions and symbolic wrappers/regions.
- https://reference.wolfram.com/language/ref/Notebook.html — `Notebook[{cell1,...}]`
  is the low-level notebook construct used by the Wolfram front end.

## Round 2 — Maple public documentation

Fetched live 2026-12-25:

- https://www.maplesoft.com/support/help/maple/view.aspx?path=diff — `diff`/`Diff`:
  differentiation or partial differentiation; inert `Diff`; multiple/indexed variables.
- https://www.maplesoft.com/support/help/maple/view.aspx?path=simplify —
  `simplify(expr)` applies simplification rules to an expression.
- https://www.maplesoft.com/support/help/maple/view.aspx?path=evalf —
  `evalf(expression)` evaluates using floating-point arithmetic.
- https://www.maplesoft.com/support/help/maple/view.aspx?path=plot —
  `plot(f,x)` / `plot(f,x=x0..x1)` creates a two-dimensional plot; parametric forms.
- https://www.maplesoft.com/support/help/maple/view.aspx?path=UserManual%2FChapter03 —
  Worksheet mode of the Standard Worksheet interface is designed for interactive
  use through Maple commands.

## Round 3 — MATLAB public documentation

Direct automated fetching of `mathworks.com` was refused by `robots.txt` with
HTTP 403 on 2026-12-25. The following are therefore **claimed / unverified
search snippets**, not primary-source confirmations:

- https://www.mathworks.com/help/symbolic/diff.html and
  https://www.mathworks.com/help/symbolic/sym.diff.html — symbolic `diff`
  differentiates symbolic expressions/functions.
- https://www.mathworks.com/help/symbolic/sym.simplify.html — `simplify` performs
  algebraic simplification of symbolic expressions/vectors/matrices.
- https://mathworks.com/help/symbolic/vpa.html — `vpa` performs variable-precision
  arithmetic; the snippet states a default of 32 significant digits and warns that
  precision already lost in double inputs cannot be restored.
- https://www.mathworks.com/help/matlab/ref/fplot.html — `fplot` plots expressions
  or functions over intervals; the snippet gives default interval `[-5 5]`.
- https://www.mathworks.com/help/matlab/live-scripts-and-functions.html — Live
  Scripts combine code, output, graphics, formatted text, images and equations in
  an interactive environment; files can be saved as `.m` or `.mlx`.

Primary MathWorks confirmation remains open. No bypass of the fetch restriction
was attempted.

## Round 4 — Primary/academic papers

Fetched live 2026-12-25:

- https://arxiv.org/abs/1904.02990 — Sören Laue, *On the Equivalence of Automatic
  and Symbolic Differentiation*, submitted 2019-04-05, v4 2022-12-05. The abstract
  argues that reverse-mode automatic differentiation and symbolic differentiation
  perform equivalent operations. arXiv-issued DOI: `10.48550/arXiv.1904.02990`.
- https://arxiv.org/abs/2102.09562 — Marijan Beg et al., *Using Jupyter for
  reproducible scientific workflows*, submitted 2021-02-18. Case studies cover
  computational magnetism and mathematics with GAP. Journal reference:
  *Computing in Science & Engineering* 23, 36–46 (2021), related DOI
  `10.1109/MCSE.2021.3052101`.
- https://api.crossref.org/works/10.1109/MCSE.2005.18 — Crossref primary metadata:
  N. Chonacky and D. Winch, *Maple, Mathematica, and Matlab: the 3M's without the
  tape*, *Computing in Science & Engineering* 7(1), 8–16, January 2005,
  DOI `10.1109/MCSE.2005.18`.
- https://proceedings.scipy.org/articles/avte6646 — Rodrigo Silva Ferreira,
  *25 Years of Interactive Scientific Computing: From IPython and Jupyter to Open
  Source IDE-Native Notebooks*, SciPy 2026. The abstract discusses exploratory
  analysis, software engineering, collaboration and reproducible publication, and
  openness/standards such as the Jupyter messaging protocol and `nbformat`.

Papers were used for research only; no paper text, code, figures or proprietary
assets were copied into the repository.

## Round 5 — Synthesis

Common clean-room capabilities across the references are symbolic differentiation,
algebraic simplification, precision-aware numeric evaluation, function plot data,
and interactive cell/notebook workflows. The v3.0.0 plan selects a bounded subset
that fits the existing documented AST and stdlib-only runtime. Full computer-algebra
systems, differential-equation solvers, proprietary notebook formats and GUI
plotting are explicitly deferred.
