"""Bidirectional translation for a documented, deliberately small subset.

Supported (anything else raises ``ValueError`` -- never guessed):
- Expressions: variables, non-negative integer literals, ``+ - * ^``
  (``^`` right-associative, binds tightest; then ``*``; then ``+ -``),
  parentheses. Subtraction is Lean ``Nat`` truncated subtraction.
- Expressions also include bounded sums (inclusive bounds, body extends
  as far right as possible -- parenthesise a sum embedded in a larger
  expression): Lean ``∑ i ∈ Finset.Icc (lo) (hi), body``, symbolic
  ``sum i = lo to hi, body`` / ``∑_{i=lo}^{hi} body``, LaTeX
  ``\\sum_{i=lo}^{hi} body``, NL "the sum of body for i from lo to hi".
  Other sum domains (e.g. ``Finset.range``) raise ``ValueError``.
  ``sum`` is a reserved word in expressions.
- Statements: ``=``, ``<=``/``≤``, ``<``, ``>=``/``≥``, ``>`` (canonicalised by
  swapping sides to ``≤``/``<``), ``|``/``∣`` (divides),
  ``Prime(e)`` / ``Nat.Prime e``, ``forall``/``∀ x : Nat, S``,
  ``exists``/``∃ x : Nat, S``, ``->``/``→``, ``and``/``∧``, ``or``/``∨``,
  ``not``/``¬``, parentheses. Precedence: not > and > or > implies
  (implies right-associative).
- Natural-language templates: "for all natural n, S",
  "there exists a natural n such that S", "a divides b", "a is prime",
  "a equals b" / "a is equal to b", "a is less than or equal to b",
  "a is less than b", "a is greater than or equal to b",
  "a is greater than b", "S implies S", "not S", plus symbolic expressions.
  Ambiguous unparenthesised "and"/"or" in NL is NOT accepted.
- LaTeX subset: ``\\forall \\exists \\in \\mathbb{N} \\le \\leq \\lt \\mid
  \\cdot \\times \\implies \\Rightarrow \\land \\lor \\lnot \\neg
  \\operatorname{Prime}`` and ``^``.
- Lean 4 output: ``∀ n : Nat, ...`` with ``Nat.Prime`` for primality.
  Note: ``Nat.Prime`` requires Mathlib; generated text is a statement
  string only, not a checked proof.
"""
from __future__ import annotations

import re

from .ast_nodes import (
    And,
    BinOp,
    Divides,
    Eq,
    Exists,
    Expr,
    ForAll,
    Implies,
    IntLit,
    Le,
    Lt,
    NatLit,
    Not,
    Or,
    Powerful,
    Prime,
    Stmt,
    Sum,
    Var,
    check_ast_limits,
)


class DepthRecursionError(ValueError, RecursionError):
    """Bracket-free chain depth overflow (Q-V20-12 residual F-H37).

    It is a ``ValueError`` (clean parse error for API/MCP/CLI boundaries)
    and a ``RecursionError`` (the tagged resource-limit contract used by
    ``scripts/hunt.py`` F-H16, exit 3 ``recursion_limit``).
    """


_TOKEN_RE = re.compile(r"""
    \s*(?:(?P<num>\d+)|(?P<name>[A-Za-z_][A-Za-z0-9_.]*)|
    (?P<sym>∀|∃|∑|∈|≤|≥|∣|→|∧|∨|¬|≠|<=|>=|->|[=+*^<>|(),:\-{}]))""", re.VERBOSE)

def _tokenize(text: str) -> list[str]:
    toks, pos = [], 0
    while pos < len(text):
        if text[pos].isspace():
            pos += 1; continue
        m = _TOKEN_RE.match(text, pos)
        if not m or m.end() == pos:
            raise ValueError(f"unsupported character at {pos}: {text[pos:pos+10]!r}")
        toks.append(m.group(m.lastgroup)); pos = m.end()
    return toks

class _Parser:
    def __init__(self, toks): self.toks, self.i = toks, 0
    def peek(self): return self.toks[self.i] if self.i < len(self.toks) else None
    def next(self):
        t = self.peek()
        if t is None: raise ValueError("unexpected end of input")
        self.i += 1; return t
    def expect(self, t):
        got = self.next()
        if got != t: raise ValueError(f"expected {t!r}, got {got!r}")

    def stmt(self):  # implies, right-assoc
        left = self.or_stmt()
        if self.peek() in ("->", "→", "implies"):
            self.next(); return Implies(left, self.stmt())
        return left
    def or_stmt(self):
        left = self.and_stmt()
        while self.peek() in ("or", "∨"):
            self.next(); left = Or(left, self.and_stmt())
        return left
    def and_stmt(self):
        left = self.unary_stmt()
        while self.peek() in ("and", "∧"):
            self.next(); left = And(left, self.unary_stmt())
        return left
    def unary_stmt(self):
        t = self.peek()
        if t in ("not", "¬"):
            self.next(); return Not(self.unary_stmt())
        if t in ("forall", "∀", "exists", "∃"):
            self.next()
            cls = ForAll if t in ("forall", "∀") else Exists
            domain = "Nat"
            vars_: list[str] = []  # multi-binder: ∀ n i j : Nat, P
            while True:
                var = self.next()
                if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", var):
                    raise ValueError(f"invalid bound variable {var!r}")
                vars_.append(var)
                if self.peek() == ":":
                    self.next(); domain = self.next()
                    if domain != "Nat":
                        raise ValueError(f"unsupported domain {domain!r} (only Nat)")
                    break
                if self.peek() == ",":
                    break
                # otherwise another binder name follows (multi-binder)
            self.expect(",")
            body = self.stmt()
            for v in reversed(vars_):
                body = cls(v, body, domain)
            return body
        return self.atom_stmt()
    def atom_stmt(self):
        if self.peek() == "(":
            # Ambiguous: parenthesised statement or expression-led relation.
            save = self.i
            try:
                self.next(); s = self.stmt(); self.expect(")")
                if self.peek() in ("=", "<=", "≤", "<", ">=", "≥", ">", "|", "∣"):
                    raise ValueError("relation after parenthesised statement")
                return s
            except ValueError:
                self.i = save
        _preds = {"Prime": Prime, "Nat.Prime": Prime,
                  "Powerful": Powerful, "Nat.Powerful": Powerful}
        if self.peek() in _preds:
            cls = _preds[self.next()]
            if self.peek() == "(":
                self.next(); e = self.expr(); self.expect(")")
            else:
                e = self.expr_atom()
            return cls(e)
        left = self.expr()
        op = self.next()
        if op == "≠":  # a ≠ b  <=>  ¬ (a = b)
            return Not(Eq(left, self.expr()))
        if op in (">=", "≥", ">"):  # canonicalise: a >= b  <=>  b <= a
            return (Le if op in (">=", "≥") else Lt)(self.expr(), left)
        cls = {"=": Eq, "<=": Le, "≤": Le, "<": Lt, "|": Divides, "∣": Divides}.get(op)
        if cls is None:
            if isinstance(left, Var):
                raise ValueError(
                    f"unsupported predicate/function application involving "
                    f"{left.name!r}: defined predicates need a registry "
                    f"entry with a decidable evaluator (see PLAN V5 F-H3)")
            raise ValueError(f"expected relation (=, <=, <, >=, >, |), got {op!r}")
        return cls(left, self.expr())
    def expr(self):
        left = self.term()
        while self.peek() in ("+", "-"):
            op = self.next(); left = BinOp(op, left, self.term())
        return left
    def term(self):
        left = self.factor()
        while self.peek() == "*":
            self.next(); left = BinOp("*", left, self.factor())
        return left
    def factor(self):
        base = self.expr_atom()
        if self.peek() == "^":
            self.next(); return BinOp("^", base, self.factor())
        return base
    def _sum_body(self):
        """Parse a bounded sum after ``∑``/``sum`` (see module docstring)."""
        def bound_var(tok):
            if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", tok or ""):
                raise ValueError(f"invalid sum variable {tok!r}")
            return tok
        if self.peek() == "_":  # ∑_{i=lo}^{hi} body
            self.next(); self.expect("{")
            var = bound_var(self.next()); self.expect("=")
            lower = self.expr(); self.expect("}")
            self.expect("^"); self.expect("{")
            upper = self.expr(); self.expect("}")
            return Sum(var, lower, upper, self.expr())
        var = bound_var(self.next())
        if self.peek() in ("∈", "in"):  # ∑ i ∈ Finset.Icc (lo) (hi), body
            self.next()
            domain = self.next()
            if domain != "Finset.Icc":
                raise ValueError(
                    f"unsupported sum domain {domain!r} (only Finset.Icc)")
            lower, upper = self.expr_atom(), self.expr_atom()
            self.expect(",")
            return Sum(var, lower, upper, self.expr())
        self.expect("=")  # sum i = lo to hi, body
        lower = self.expr()
        self.expect("to")
        upper = self.expr()
        self.expect(",")
        return Sum(var, lower, upper, self.expr())

    def expr_atom(self):
        t = self.next()
        if t in ("∑", "sum"):
            return self._sum_body()

        if t == "-":
            atom = self.expr_atom()
            if isinstance(atom, (NatLit, IntLit)):
                return IntLit(-atom.value)
            raise ValueError("unsupported unary minus on non-literal expression")
        if t.isdigit(): return NatLit(int(t))
        if t == "(":
            e = self.expr(); self.expect(")"); return e
        if re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", t): return Var(t)
        raise ValueError(f"unsupported expression atom {t!r}")

def parse_expression(text: str) -> Expr:
    """Parse one expression from the documented subset, consuming all input."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("empty expression")
    _text_depth(text)
    parser = _Parser(_tokenize(text))
    expr = parser.expr()
    if parser.peek() is not None:
        raise ValueError(f"unexpected trailing expression input: {parser.peek()!r}")
    return expr


def _text_depth(text: str, limit: int = 400) -> None:
    """Cheap pre-scan of bracket nesting before recursive descent.

    Auditor F-H26: the old cap ran AFTER parsing, so deeply nested input
    overflowed the evaluator/parser first (uncaught RecursionError at the
    API entry points). Now fail closed with a clean ValueError up front.
    """
    depth = 0
    for ch in text:
        if ch in "([{":
            depth += 1
            if depth > limit:
                raise ValueError(f"statement nesting too deep (>{limit})")
        elif ch in ")]}":
            depth -= 1
            if depth < 0:
                raise ValueError("unbalanced brackets in statement")

def _parse_symbolic(text: str) -> Stmt:
    if not text or not text.strip():
        raise ValueError("empty statement")
    _text_depth(text)  # F-H26: before any recursion
    p = _Parser(_tokenize(text))
    try:
        s = p.stmt()
    except RecursionError:
        # Q-V20-12 residual (F-H37): bracket-free chains (not/implies/^/
        # quantifier binders) recurse past the bracket pre-scan and past
        # the post-parse AST depth cap; surface the same clean message
        # while staying a RecursionError (hunt.py F-H16 exit 3 contract).
        raise DepthRecursionError("statement nesting too deep (>400)") from None
    if p.peek() is not None:
        raise ValueError(f"trailing unsupported input: {p.peek()!r}")
    # Auditor F-H23 (hunt23 o1) depth cap + F-H29 node-count cap,
    # clean ValueError — downstream traversals (detectors, printer,
    # hash) are recursive/breadth-scaling and would overflow or do
    # unbounded work on deep/wide chains.
    try:
        check_ast_limits(s)
    except ValueError as e:
        raise ValueError(str(e).replace("AST", "statement", 1)) from e
    return s

def parse_lean(text: str) -> Stmt:
    """Parse the documented Lean-4 statement subset (see module docstring)."""
    return _parse_symbolic(text.strip().rstrip("."))

_NL_AND_OR = re.compile(r"\b(and|or)\b", re.I)

def _connectives_fully_parenthesised(s: str) -> bool:
    """True iff every NL 'and'/'or' sits between ')' and '(' (F-H652).

    Generation writes connectives as ``(A) and (B)``, which is unambiguous.
    Any other occurrence ("n is prime and m is prime") keeps the historical
    rejection, because English precedence would have to be guessed.
    """
    for m in _NL_AND_OR.finditer(s):
        before = s[:m.start()].rstrip()
        after = s[m.end():].lstrip()
        if not (before.endswith(")") and after.startswith("(")):
            return False
    return True

def parse_natural_language(text: str) -> Stmt:
    """Parse documented NL templates; unsupported phrasing raises ValueError."""
    s = " " + text.strip().rstrip(".").strip() + " "
    # Fixed relation phrases containing "or" are unambiguous; fold them
    # to symbols before the connective guard below.
    s = re.sub(r"(?i)\bis greater than or equal to\b", ">=", s)
    s = re.sub(r"(?i)\bis less than or equal to\b", "<=", s)
    # Reject ambiguous NL connectives rather than guessing precedence.
    # F-H652: fully parenthesised connectives are unambiguous and are the
    # exact shape generated by to_natural_language, so they round-trip.
    if _NL_AND_OR.search(s) and not _connectives_fully_parenthesised(s):
        raise ValueError("NL 'and'/'or' unsupported (ambiguous); use symbolic form")
    s = re.sub(r"(?i)\bfor all natural(?: numbers)?\s+([A-Za-z_]\w*)\s*,",
               r"forall \1 : Nat,", s)
    s = re.sub(r"(?i)\bfor every natural(?: number)?\s+([A-Za-z_]\w*)\s*,",
               r"forall \1 : Nat,", s)
    s = re.sub(r"(?i)\bthere exists (?:a )?natural(?: number)?\s+([A-Za-z_]\w*)\s+such that\b",
               r"exists \1 : Nat,", s)
    s = re.sub(
        r"(?i)\bthe sum of (.+?) for ([A-Za-z_]\w*) from (.+?) to (.+?)"
        r"(?=\s*(?:=|<=|<|\||\)|,|\bequals\b|\bis\b|\bdivides\b"
        r"|\bimplies\b|$))",
        lambda m: (f"sum {m.group(2)} = {m.group(3).strip()} to "
                   f"{m.group(4).strip()}, ({m.group(1).strip()})"), s)
    s = re.sub(r"(?i)\bis greater than or equal to\b", ">=", s)
    s = re.sub(r"(?i)\bis greater than\b", ">", s)
    s = re.sub(r"(?i)\bis less than or equal to\b", "<=", s)
    s = re.sub(r"(?i)\bis less than\b", "<", s)
    s = re.sub(r"(?i)\bis equal to\b", "=", s)
    s = re.sub(r"(?i)\bequals\b", "=", s)
    s = re.sub(r"(?i)\bdivides\b", "|", s)
    # "EXPR is prime" / "EXPR is powerful" -> Predicate(EXPR); only simple
    # exprs (no relation inside). A quantifier prefix ("forall n : Nat, n is
    # prime") is preserved. F-H652: 'is powerful' used to be generated but
    # not parsed, breaking the round-trip.
    stripped = s.strip()
    for word, pred in (("prime", "Prime"), ("powerful", "Powerful")):
        m = re.search(rf"(?i)(.+?)\s+is {word}\s*$", stripped)
        if m:
            head, expr = "", m.group(1).strip()
            if "," in expr:  # quantifier prefix before last comma
                head, expr = expr.rsplit(",", 1)
                head, expr = head.strip() + ", ", expr.strip()
            if expr and not re.search(r"[=<>|]|forall|exists", expr):
                s = f"{head}{pred}({expr})"
                break
            raise ValueError(
                f"'is {word}' only supported as trailing predicate of a simple expression")
        if re.search(rf"(?i)\bis {word}\b", s):
            raise ValueError(
                f"'is {word}' only supported as trailing predicate of a simple expression")
    if re.search(r"(?i)\b(the|a|an|natural|number|such|that|is)\b", s):
        raise ValueError(f"unsupported natural-language phrasing: {text!r}")
    return _parse_symbolic(s)

# F-H654: whole-token LaTeX handling. Every command is validated before any
# substitution, so a longer command (\infty, \middle, \forallx) can never be
# partially rewritten into a shorter one; \in is folded to the binder colon only
# in quantifier position (membership keeps its own meaning elsewhere); stray "$"
# is rejected instead of being stripped anywhere.
_LATEX_COMMANDS = frozenset({
    "forall", "exists", "in", "le", "leq", "ge", "geq", "lt", "gt", "mid",
    "cdot", "times", "implies", "Rightarrow", "rightarrow", "land", "wedge",
    "lor", "vee", "lnot", "neg", "mathbb", "operatorname", "sum", "N",
})

_LATEX = [
    (r"\\operatorname\{Prime\}", "Prime"),
    (r"\\operatorname\{Powerful\}", "Powerful"),
    (r"\\mathbb\{N\}", "Nat"),
    (r"\\geq(?![A-Za-z])", ">="),
    (r"\\leq(?![A-Za-z])", "<="),
    (r"\\ge(?![A-Za-z])", ">="),
    (r"\\le(?![A-Za-z])", "<="),
    (r"\\gt(?![A-Za-z])", ">"),
    (r"\\lt(?![A-Za-z])", "<"),
    (r"\\forall(?![A-Za-z])", "forall"),
    (r"\\exists(?![A-Za-z])", "exists"),
    (r"\\mid(?![A-Za-z])", "|"),
    (r"\\cdot(?![A-Za-z])|\\times(?![A-Za-z])", "*"),
    (r"\\implies(?![A-Za-z])|\\Rightarrow(?![A-Za-z])|\\rightarrow(?![A-Za-z])", "->"),
    (r"\\land(?![A-Za-z])|\\wedge(?![A-Za-z])", "and"),
    (r"\\lor(?![A-Za-z])|\\vee(?![A-Za-z])", "or"),
    (r"\\lnot(?![A-Za-z])|\\neg(?![A-Za-z])", "not"),
    (r"\\,", " "),
]

def parse_latex(text: str) -> Stmt:
    s = text.strip()
    # Reject stray math delimiters instead of silently stripping them.
    if "$" in s:
        if s.startswith("$") and s.endswith("$") and s.count("$") == 2:
            s = s[1:-1].strip()
        else:
            raise ValueError(f"unsupported '$' placement in LaTeX: {text!r}")
    # Validate every command before rewriting anything (F-H654).
    for m in re.finditer(r"\\([A-Za-z]+)", s):
        if m.group(1) not in _LATEX_COMMANDS:
            raise ValueError(f"unsupported LaTeX command \\{m.group(1)} in {text!r}")
    s = re.sub(r"\\sum_\{\s*([A-Za-z_]\w*)\s*=\s*([^{}]+?)\s*\}"
               r"\^\{\s*([^{}]+?)\s*\}",
               lambda m: (f"∑ {m.group(1)} ∈ Finset.Icc ({m.group(2)}) "
                          f"({m.group(3)}),"), s)
    # Q-V20-12 residual (F-H36): generation now braces LaTeX exponents
    # (x^{10}); fold braced superscripts innermost-first into parenthesised
    # exponents so the round-trip parses. Nested exponents converge by
    # iterating until no innermost brace group remains.
    while True:
        rewritten = re.sub(r"\^\{([^{}]*)\}", r"^(\1)", s)
        if rewritten == s:
            break
        s = rewritten
    # \in is a binder annotation only in quantifier position.
    s = re.sub(r"(\b(?:forall|exists)\s+[A-Za-z_]\w*)\s*\\in(?![A-Za-z])\s*",
               r"\1 : ", s)
    for pat, rep in _LATEX:
        s = re.sub(pat, rep, s)
    if "\\" in s or "{" in s or "}" in s:
        raise ValueError(f"unsupported LaTeX in: {text!r}")
    # "\forall n : Nat" without comma -> add comma after domain.
    s = re.sub(r"\b(forall|exists)\s+([A-Za-z_]\w*)\s*:\s*Nat(?!\s*,)", r"\1 \2 : Nat,", s)
    s = re.sub(r"\b(forall|exists)\s+([A-Za-z_]\w*)(?!\s*[:,\w])", r"\1 \2 : Nat,", s)
    return _parse_symbolic(s)

# ---- generation -----------------------------------------------------------
_PREC = {"+": 1, "-": 1, "*": 2, "^": 3}

# F-H653: generation must not interpolate unchecked identifiers. A name that the
# parser would tokenise differently (spaces, dots, unicode, reserved words) makes
# the emitted statement reparse as something else while the AST hash still
# describes the original. Fail closed at generation time.
_IDENT_RE = re.compile(r"[A-Za-z_][A-Za-z0-9_]*\Z")
_RESERVED_IDENTS = frozenset({
    "forall", "exists", "not", "and", "or", "implies", "Nat", "Prime",
    "Powerful", "sum", "fun", "let", "in", "if", "then", "else", "by",
    "have", "show", "from", "match", "with", "do", "at", "Finset",
})


def _check_ident(name: str, what: str) -> str:
    if not _IDENT_RE.match(name) or name in _RESERVED_IDENTS:
        raise ValueError(f"invalid {what} for generation: {name!r}")
    return name


def _expr_str(e, style: str, parent_prec: int = 0) -> str:
    if isinstance(e, Var): return _check_ident(e.name, "variable name")
    if isinstance(e, (NatLit, IntLit)): return str(e.value)
    if isinstance(e, Sum):
        _check_ident(e.var, "sum variable")
        lo, hi, body = (_expr_str(e.lower, style), _expr_str(e.upper, style),
                        _expr_str(e.body, style))
        s = {"lean": f"∑ {e.var} ∈ Finset.Icc ({lo}) ({hi}), {body}",
             "latex": rf"\sum_{{{e.var}={lo}}}^{{{hi}}} {body}",
             "nl": f"the sum of {body} for {e.var} from {lo} to {hi}"}[style]
        # Body extends right; parenthesise when embedded in a BinOp.
        return f"({s})" if parent_prec else s
    if isinstance(e, BinOp):
        prec = _PREC[e.op]
        op = {"*": {"lean": "*", "latex": r"\cdot", "nl": "*"}[style]}.get(e.op, e.op)
        # Left operand of ^ needs parens at equal prec; the parser is
        # left-associative for + - *, so ANY equal-precedence right
        # operand needs parens for AST-stable round-trip (auditor
        # A14-6: a+(b-c) must not reparse as (a+b)-c).
        l = _expr_str(e.left, style, prec + (1 if e.op == "^" else 0))
        r = _expr_str(e.right, style, prec + (1 if e.op in ("+", "-", "*") else 0))
        if e.op != "^":
            s = f"{l} {op} {r}"
        elif style == "latex":
            # Q-V20-12 residual (F-H36): LaTeX superscripts must be braced;
            # `x^10` would render as x-superscript-1 followed by 0.
            s = f"{l}^{{{r}}}"
        else:
            s = f"{l} ^ {r}"
        return f"({s})" if prec < parent_prec else s
    raise TypeError(f"not an expression: {e!r}")

def expression_to_string(expr: Expr, style: str = "lean") -> str:
    """Format an expression in the documented infix/LaTeX/natural styles."""
    if style not in {"lean", "latex", "nl"}:
        raise ValueError(f"unsupported expression style {style!r}")
    return _expr_str(expr, style)


def _stmt_str(s, style: str) -> str:
    rel = {Eq: "=", Le: {"lean": "≤", "latex": r"\le", "nl": "is less than or equal to"}[style],
           Lt: "<", Divides: {"lean": "∣", "latex": r"\mid", "nl": "divides"}[style]}
    if type(s) in (Eq, Le, Lt, Divides):
        return f"{_expr_str(s.left, style)} {rel[type(s)]} {_expr_str(s.right, style)}"
    if isinstance(s, Prime):
        e = _expr_str(s.expr, style)
        return {"lean": f"Nat.Prime ({e})", "latex": rf"\operatorname{{Prime}}({e})",
                "nl": f"{e} is prime"}[style]
    if isinstance(s, Powerful):
        e = _expr_str(s.expr, style)
        return {"lean": f"Nat.Powerful ({e})", "latex": rf"\operatorname{{Powerful}}({e})",
                "nl": f"{e} is powerful"}[style]
    if isinstance(s, (ForAll, Exists)):
        _check_ident(s.var, "bound variable")
        if s.domain != "Nat":
            raise ValueError(f"unsupported domain for generation: {s.domain!r} (only Nat)")
        body = _stmt_str(s.body, style)
        if style == "lean":
            return f"{'∀' if isinstance(s, ForAll) else '∃'} {s.var} : {s.domain}, {body}"
        if style == "latex":
            q = r"\forall" if isinstance(s, ForAll) else r"\exists"
            return rf"{q} {s.var} \in \mathbb{{N}}, {body}"
        if isinstance(s, ForAll): return f"for all natural {s.var}, {body}"
        return f"there exists a natural {s.var} such that {body}"
    if isinstance(s, Implies):
        op = {"lean": "→", "latex": r"\implies", "nl": "implies"}[style]
        return f"({_stmt_str(s.left, style)}) {op} ({_stmt_str(s.right, style)})"
    if isinstance(s, (And, Or)):
        op = {"lean": "∧" if isinstance(s, And) else "∨",
              "latex": r"\land" if isinstance(s, And) else r"\lor",
              "nl": "and" if isinstance(s, And) else "or"}[style]
        return f"({_stmt_str(s.left, style)}) {op} ({_stmt_str(s.right, style)})"
    if isinstance(s, Not):
        op = {"lean": "¬", "latex": r"\lnot", "nl": "not"}[style]
        return f"{op} ({_stmt_str(s.body, style)})"
    raise TypeError(f"not a statement: {s!r}")

def to_lean(stmt: Stmt) -> str:
    """AST -> Lean 4 statement string (statement only, not a proof)."""
    return _stmt_str(stmt, "lean")

def to_latex(stmt: Stmt) -> str:
    return _stmt_str(stmt, "latex")

def to_natural_language(stmt: Stmt) -> str:
    return _stmt_str(stmt, "nl")
