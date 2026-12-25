"""Bounded clean-room computer-algebra helpers for the documented AST subset.

These helpers interpret expressions over **real** decimal arithmetic. They are
separate from Lean ``Nat`` statement semantics, including truncated subtraction.
They are computational output only: no result is a proof or kernel-checked.

Supported: variables, integer literals, ``+ - * ^`` and bounded sums for numeric
evaluation. Symbolic differentiation supports ``+ - * ^`` with a constant integer
exponent and rejects bounded sums or non-constant exponents. Simplification is
conservative and never invents unsupported syntax.
"""
from __future__ import annotations

import html
import math
import re
from decimal import Decimal, DecimalException, localcontext
from fractions import Fraction

from .ast_nodes import BinOp, IntLit, NatLit, Sum, Var, check_ast_limits

MAX_PRECISION = 100
MAX_SAMPLES = 1000
MAX_SUM_RANGE = 10_000
MAX_POLY_DEGREE = 64
MAX_TAYLOR_ORDER = 12
MAX_SOLVE_ITER = 500
_MAX_FACTOR_INT = 10_000_000
_MAX_DIVISORS = 256
_MAX_CONST_POWER = 1024
_MAX_CONST_BITS = 4096
_ASSIGNMENT_RE = re.compile(r"^([A-Za-z_][A-Za-z0-9_]*)\s*=\s*(.+)$")
_VARIABLE_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")


def _validate_variable(name: str) -> None:
    if not isinstance(name, str) or not _VARIABLE_RE.fullmatch(name):
        raise ValueError(f"invalid variable name: {name!r}")


def _int_literal(expr):
    if isinstance(expr, (NatLit, IntLit)):
        return expr.value
    return None


def _int_expr(value: int):
    return NatLit(value) if value >= 0 else IntLit(value)


def _is_int(expr, value: int) -> bool:
    return _int_literal(expr) == value


def _fold_constants(op: str, left, right):
    a, b = _int_literal(left), _int_literal(right)
    if a is None or b is None:
        return None
    try:
        if op == "+":
            value = a + b
        elif op == "-":
            value = a - b
        elif op == "*":
            value = a * b
        elif op == "^":
            if b < 0 or b > _MAX_CONST_POWER or (a == 0 and b == 0):
                return None
            value = a ** b
        else:
            return None
    except (ArithmeticError, ValueError, OverflowError):
        return None
    if abs(value).bit_length() > _MAX_CONST_BITS:
        return None
    return _int_expr(value)


def _simplify(expr):
    if isinstance(expr, (Var, NatLit, IntLit)):
        return expr
    if isinstance(expr, Sum):
        return Sum(expr.var, _simplify(expr.lower), _simplify(expr.upper),
                   _simplify(expr.body))
    if not isinstance(expr, BinOp):
        raise TypeError(f"unsupported expression node: {expr!r}")
    left, right = _simplify(expr.left), _simplify(expr.right)
    folded = _fold_constants(expr.op, left, right)
    if folded is not None:
        return folded
    if expr.op == "+":
        if _is_int(left, 0):
            return right
        if _is_int(right, 0):
            return left
        if left == right:
            return BinOp("*", NatLit(2), left)
    elif expr.op == "-":
        if _is_int(right, 0):
            return left
        if left == right:
            return NatLit(0)
    elif expr.op == "*":
        if _is_int(left, 0) or _is_int(right, 0):
            return NatLit(0)
        if _is_int(left, 1):
            return right
        if _is_int(right, 1):
            return left
        if left == right:
            return BinOp("^", left, NatLit(2))
    elif expr.op == "^":
        if _is_int(left, 1):
            return NatLit(1)
        if _is_int(right, 0) and not _is_int(left, 0):
            return NatLit(1)
        if _is_int(right, 1):
            return left
    return BinOp(expr.op, left, right)


def simplify(expr):
    """Return a conservatively simplified expression over the documented AST."""
    check_ast_limits(expr)
    return _simplify(expr)


def _differentiate(expr, var: str):
    if isinstance(expr, Var):
        return NatLit(1 if expr.name == var else 0)
    if isinstance(expr, (NatLit, IntLit)):
        return NatLit(0)
    if isinstance(expr, Sum):
        raise ValueError("symbolic differentiation of bounded sums is not supported")
    if not isinstance(expr, BinOp):
        raise TypeError(f"unsupported expression node: {expr!r}")
    left, right = expr.left, expr.right
    if expr.op == "+":
        return BinOp("+", _differentiate(left, var), _differentiate(right, var))
    if expr.op == "-":
        return BinOp("-", _differentiate(left, var), _differentiate(right, var))
    if expr.op == "*":
        return BinOp("+",
                     BinOp("*", _differentiate(left, var), right),
                     BinOp("*", left, _differentiate(right, var)))
    if expr.op == "^":
        exponent = _int_literal(right)
        if exponent is None:
            raise ValueError("non-constant power exponent is not supported")
        if exponent == 0:
            return NatLit(0)
        power = BinOp("^", left, _int_expr(exponent - 1))
        return BinOp("*", BinOp("*", _int_expr(exponent), power),
                     _differentiate(left, var))
    raise ValueError(f"unsupported operator {expr.op!r}")


def differentiate(expr, variable: str):
    """Differentiate over the documented subset and simplify the result."""
    _validate_variable(variable)
    check_ast_limits(expr)
    return simplify(_differentiate(expr, variable))


def _decimal_value(value, what: str) -> Decimal:
    if isinstance(value, bool):
        raise ValueError(f"{what} must not be boolean")
    try:
        result = value if isinstance(value, Decimal) else Decimal(str(value))
    except (DecimalException, ValueError) as exc:
        raise ValueError(f"invalid {what}: {value!r}") from exc
    if not result.is_finite():
        raise ValueError(f"{what} must be finite")
    return result


def parse_assignments(items) -> dict[str, Decimal]:
    """Parse ``name=value`` assignment strings into decimal values."""
    if not isinstance(items, list):
        raise ValueError("assignments must be a list of strings")
    result: dict[str, Decimal] = {}
    for item in items:
        if not isinstance(item, str):
            raise ValueError("assignments must be a list of strings")
        match = _ASSIGNMENT_RE.match(item)
        if match is None:
            raise ValueError(f"invalid assignment {item!r}; expected name=value")
        name, raw = match.groups()
        if name in result:
            raise ValueError(f"duplicate assignment for {name!r}")
        result[name] = _decimal_value(raw.strip(), f"assignment for {name}")
    return result


def _eval_decimal(expr, env: dict[str, Decimal]):
    if isinstance(expr, Var):
        if expr.name not in env:
            raise ValueError(f"missing assignment for variable {expr.name!r}")
        return env[expr.name]
    if isinstance(expr, (NatLit, IntLit)):
        return Decimal(expr.value)
    if isinstance(expr, Sum):
        lower = _eval_decimal(expr.lower, env)
        upper = _eval_decimal(expr.upper, env)
        if lower.copy_abs() > MAX_SUM_RANGE or upper.copy_abs() > MAX_SUM_RANGE:
            raise ValueError(f"sum bounds exceed {MAX_SUM_RANGE}")
        if lower != lower.to_integral_value() or upper != upper.to_integral_value():
            raise ValueError("sum bounds must evaluate to integers")
        lo, hi = int(lower), int(upper)
        if hi >= lo and hi - lo + 1 > MAX_SUM_RANGE:
            raise ValueError(f"sum range exceeds {MAX_SUM_RANGE}")
        total = Decimal(0)
        for value in range(lo, hi + 1):
            local = dict(env)
            local[expr.var] = Decimal(value)
            total += _eval_decimal(expr.body, local)
        return total
    if not isinstance(expr, BinOp):
        raise TypeError(f"unsupported expression node: {expr!r}")
    left = _eval_decimal(expr.left, env)
    right = _eval_decimal(expr.right, env)
    if expr.op == "+":
        return left + right
    if expr.op == "-":
        return left - right
    if expr.op == "*":
        return left * right
    if expr.op == "^":
        if right != right.to_integral_value() or abs(right) > MAX_SUM_RANGE:
            raise ValueError("numeric power exponent must be a bounded integer")
        return left ** int(right)
    raise ValueError(f"unsupported operator {expr.op!r}")


def evaluate_numeric(expr, env: dict | None = None, precision: int = 28) -> Decimal:
    """Evaluate an expression with decimal arithmetic at ``precision`` digits."""
    if isinstance(precision, bool) or not isinstance(precision, int) \
            or not 1 <= precision <= MAX_PRECISION:
        raise ValueError(f"precision must be 1..{MAX_PRECISION}")
    check_ast_limits(expr)
    values = {} if env is None else dict(env)
    values = {name: _decimal_value(value, f"assignment for {name}")
              for name, value in values.items()}
    try:
        with localcontext() as context:
            context.prec = precision
            result = _eval_decimal(expr, values)
        if not result.is_finite():
            raise ValueError("numeric evaluation produced a non-finite result")
        return result
    except DecimalException as exc:
        raise ValueError(f"numeric evaluation failed: {exc}") from exc


def sample_function(expr, variable: str, start, stop, samples: int = 32,
                    precision: int = 28) -> list[dict[str, Decimal]]:
    """Sample a function over a finite interval, returning decimal x/y points."""
    _validate_variable(variable)
    if isinstance(samples, bool) or not isinstance(samples, int) \
            or not 2 <= samples <= MAX_SAMPLES:
        raise ValueError(f"samples must be 2..{MAX_SAMPLES}")
    if isinstance(precision, bool) or not isinstance(precision, int) \
            or not 1 <= precision <= MAX_PRECISION:
        raise ValueError(f"precision must be 1..{MAX_PRECISION}")
    first = _decimal_value(start, "start")
    last = _decimal_value(stop, "stop")
    if first > last:
        raise ValueError("start must be less than or equal to stop")
    check_ast_limits(expr)
    points = []
    try:
        with localcontext() as context:
            context.prec = precision
            for index in range(samples):
                x = first + (last - first) * Decimal(index) / Decimal(samples - 1)
                y = _eval_decimal(expr, {variable: x})
                if not y.is_finite():
                    raise ValueError("numeric sampling produced a non-finite result")
                points.append({"x": x, "y": y})
    except DecimalException as exc:
        raise ValueError(f"numeric sampling failed: {exc}") from exc
    return points


# ---------------------------------------------------------------------------
# Exact univariate polynomial algebra over Q (std. lib Fraction)
# ---------------------------------------------------------------------------

def _poly_clean(poly: dict[int, Fraction]) -> dict[int, Fraction]:
    return {deg: coeff for deg, coeff in poly.items() if coeff != 0}


def _poly_add(a: dict[int, Fraction], b: dict[int, Fraction]) -> dict[int, Fraction]:
    out = dict(a)
    for deg, coeff in b.items():
        out[deg] = out.get(deg, Fraction(0)) + coeff
    return _poly_clean(out)


def _poly_sub(a: dict[int, Fraction], b: dict[int, Fraction]) -> dict[int, Fraction]:
    out = dict(a)
    for deg, coeff in b.items():
        out[deg] = out.get(deg, Fraction(0)) - coeff
    return _poly_clean(out)


def _poly_mul(a: dict[int, Fraction], b: dict[int, Fraction]) -> dict[int, Fraction]:
    if not a or not b:
        return {}
    max_deg = max(a) + max(b)
    if max_deg > MAX_POLY_DEGREE:
        raise ValueError(f"polynomial degree exceeds {MAX_POLY_DEGREE}")
    out: dict[int, Fraction] = {}
    for da, ca in a.items():
        for db, cb in b.items():
            d = da + db
            out[d] = out.get(d, Fraction(0)) + ca * cb
    return _poly_clean(out)


def _poly_pow(base: dict[int, Fraction], exp: int) -> dict[int, Fraction]:
    if exp < 0:
        raise ValueError("negative exponent is not supported for polynomials")
    if exp == 0:
        return {0: Fraction(1)}
    if not base:
        return {}
    if max(base) * exp > MAX_POLY_DEGREE:
        raise ValueError(f"polynomial degree exceeds {MAX_POLY_DEGREE}")
    result: dict[int, Fraction] = {0: Fraction(1)}
    factor = dict(base)
    power = exp
    while power > 0:
        if power & 1:
            result = _poly_mul(result, factor)
        power >>= 1
        if power:
            factor = _poly_mul(factor, factor)
    return _poly_clean(result)


def _poly_eval_fraction(poly: dict[int, Fraction], x: Fraction) -> Fraction:
    if not poly:
        return Fraction(0)
    total = Fraction(0)
    for deg in range(max(poly), -1, -1):
        total = total * x + poly.get(deg, Fraction(0))
    return total


def _to_polynomial(expr, variable: str,
                   bindings: dict[str, int] | None = None) -> dict[int, Fraction]:
    if isinstance(expr, (NatLit, IntLit)):
        return {} if expr.value == 0 else {0: Fraction(expr.value)}
    if isinstance(expr, Var):
        if bindings and expr.name in bindings:
            val = bindings[expr.name]
            return {} if val == 0 else {0: Fraction(val)}
        if expr.name == variable:
            return {1: Fraction(1)}
        raise ValueError(
            f"unexpected free variable {expr.name!r}; expected polynomial in {variable!r}"
        )
    if isinstance(expr, Sum):
        if expr.var == variable:
            raise ValueError("bounded sum variable must not shadow polynomial variable")
        env = {k: Decimal(v) for k, v in (bindings or {}).items()}
        lo_dec = _eval_decimal(expr.lower, env)
        hi_dec = _eval_decimal(expr.upper, env)
        if lo_dec.copy_abs() > MAX_SUM_RANGE or hi_dec.copy_abs() > MAX_SUM_RANGE:
            raise ValueError(f"sum bounds exceed {MAX_SUM_RANGE}")
        if lo_dec != lo_dec.to_integral_value() or hi_dec != hi_dec.to_integral_value():
            raise ValueError("sum bounds must evaluate to integers")
        lo, hi = int(lo_dec), int(hi_dec)
        if hi >= lo and hi - lo + 1 > MAX_SUM_RANGE:
            raise ValueError(f"sum range exceeds {MAX_SUM_RANGE}")
        total: dict[int, Fraction] = {}
        for value in range(lo, hi + 1):
            local = dict(bindings or {})
            local[expr.var] = value
            total = _poly_add(total, _to_polynomial(expr.body, variable, local))
        return total
    if not isinstance(expr, BinOp):
        raise TypeError(f"unsupported expression node: {expr!r}")
    left = _to_polynomial(expr.left, variable, bindings)
    right = _to_polynomial(expr.right, variable, bindings)
    if expr.op == "+":
        return _poly_add(left, right)
    if expr.op == "-":
        return _poly_sub(left, right)
    if expr.op == "*":
        return _poly_mul(left, right)
    if expr.op == "^":
        if not right:
            return _poly_pow(left, 0)
        if len(right) != 1 or 0 not in right:
            raise ValueError("non-constant power exponent is not supported for polynomials")
        exp_frac = right[0]
        if exp_frac.denominator != 1:
            raise ValueError("fractional power exponent is not supported for polynomials")
        return _poly_pow(left, exp_frac.numerator)
    raise ValueError(f"unsupported operator {expr.op!r}")


def to_polynomial(expr, variable: str) -> dict[int, Fraction]:
    """Convert an AST expression into a sparse univariate polynomial over Q."""
    _validate_variable(variable)
    check_ast_limits(expr)
    return _to_polynomial(expr, variable)


def format_fraction(value: Fraction) -> str:
    """Format a rational coefficient cleanly as ``p`` or ``p/q``."""
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def format_polynomial(poly: dict[int, Fraction], variable: str) -> str:
    """Format a sparse univariate polynomial in descending degree order."""
    _validate_variable(variable)
    cleaned = _poly_clean(poly)
    if not cleaned:
        return "0"
    parts: list[str] = []
    for deg in sorted(cleaned, reverse=True):
        coeff = cleaned[deg]
        negative = coeff < 0
        mag = -coeff if negative else coeff
        if deg == 0:
            term = format_fraction(mag)
        elif deg == 1:
            term = variable if mag == 1 else f"{format_fraction(mag)}*{variable}"
        else:
            var_part = f"{variable}^{deg}"
            term = var_part if mag == 1 else f"{format_fraction(mag)}*{var_part}"
        if not parts:
            parts.append(f"-{term}" if negative else term)
        else:
            parts.append(f"- {term}" if negative else f"+ {term}")
    return " ".join(parts)


def simplify_canonical(expr, variable: str | None = None) -> dict:
    """Simplify conservatively, plus exact polynomial expansion when possible.

    If ``variable`` is omitted and the expression has at most one free variable,
    that variable is inferred automatically.
    """
    check_ast_limits(expr)
    conservative = _simplify(expr)
    target = variable
    if target is None:
        free = _free_variables(conservative)
        if len(free) == 1:
            target = next(iter(free))
    if target is not None:
        _validate_variable(target)
        try:
            poly = _to_polynomial(conservative, target)
            return {
                "simplified_expr": conservative,
                "canonical_polynomial": format_polynomial(poly, target),
                "polynomial": {d: format_fraction(c) for d, c in sorted(poly.items(), reverse=True)},
                "variable": target,
                "is_polynomial": True,
                "degree": max(poly) if poly else None,
            }
        except ValueError:
            pass
    return {
        "simplified_expr": conservative,
        "canonical_polynomial": None,
        "polynomial": None,
        "variable": target,
        "is_polynomial": False,
        "degree": None,
    }


def _free_variables(expr, bound: frozenset[str] = frozenset()) -> set[str]:
    if isinstance(expr, Var):
        return set() if expr.name in bound else {expr.name}
    if isinstance(expr, (NatLit, IntLit)):
        return set()
    if isinstance(expr, Sum):
        return (_free_variables(expr.lower, bound)
                | _free_variables(expr.upper, bound)
                | _free_variables(expr.body, bound | {expr.var}))
    if isinstance(expr, BinOp):
        return _free_variables(expr.left, bound) | _free_variables(expr.right, bound)
    raise TypeError(f"unsupported expression node: {expr!r}")


def _positive_divisors(n: int) -> list[int] | None:
    value = abs(n)
    if value == 0 or value > _MAX_FACTOR_INT:
        return None
    divs: set[int] = set()
    limit = math.isqrt(value)
    for d in range(1, limit + 1):
        if value % d == 0:
            divs.add(d)
            divs.add(value // d)
            if len(divs) > _MAX_DIVISORS:
                return None
    return sorted(divs)


def _rational_roots(poly: dict[int, Fraction]) -> tuple[list[Fraction], bool]:
    """Find rational roots of a polynomial via Rational Root Theorem (bounded)."""
    cleaned = _poly_clean(poly)
    if not cleaned:
        return [], False
    roots: set[Fraction] = set()
    min_deg = min(cleaned)
    if min_deg > 0:
        roots.add(Fraction(0))
        cleaned = {d - min_deg: c for d, c in cleaned.items()}
    degree = max(cleaned)
    if degree == 0:
        return sorted(roots), True
    # Clear denominators to obtain integer coefficients
    lcm_den = 1
    for c in cleaned.values():
        lcm_den = math.lcm(lcm_den, c.denominator)
    int_poly = {d: int(c * lcm_den) for d, c in cleaned.items()}
    a0 = int_poly.get(0, 0)
    an = int_poly[degree]
    p_divs = _positive_divisors(a0)
    q_divs = _positive_divisors(an)
    if p_divs is None or q_divs is None:
        return sorted(roots), False
    for p in p_divs:
        for q in q_divs:
            for sign in (1, -1):
                candidate = Fraction(sign * p, q)
                if candidate not in roots and _poly_eval_fraction(cleaned, candidate) == 0:
                    roots.add(candidate)
    return sorted(roots), True


def polynomial_info(expr, variable: str, precision: int = 28) -> dict:
    """Analyze a univariate polynomial: degree, terms, exact rational/quadratic roots."""
    if isinstance(precision, bool) or not isinstance(precision, int) \
            or not 1 <= precision <= MAX_PRECISION:
        raise ValueError(f"precision must be 1..{MAX_PRECISION}")
    poly = to_polynomial(expr, variable)
    if not poly:
        return {
            "variable": variable,
            "is_zero": True,
            "degree": None,
            "leading_coefficient": "0",
            "constant_term": "0",
            "canonical": "0",
            "terms": [],
            "rational_roots": [],
            "rational_search_complete": True,
            "quadratic_discriminant": None,
            "quadratic_roots_decimal": None,
        }
    degree = max(poly)
    leading = poly[degree]
    constant = poly.get(0, Fraction(0))
    terms = [
        {"degree": d, "coefficient": format_fraction(poly[d])}
        for d in sorted(poly, reverse=True)
    ]
    rat_roots, complete = _rational_roots(poly)
    quad_disc = None
    quad_roots: list[str] | None = None
    if degree == 2:
        a = poly[2]
        b = poly.get(1, Fraction(0))
        c = poly.get(0, Fraction(0))
        disc = b * b - 4 * a * c
        quad_disc = format_fraction(disc)
        if disc >= 0:
            with localcontext() as ctx:
                ctx.prec = precision
                ad = Decimal(a.numerator) / Decimal(a.denominator)
                bd = Decimal(b.numerator) / Decimal(b.denominator)
                dd = Decimal(disc.numerator) / Decimal(disc.denominator)
                sqrt_d = dd.sqrt()
                r1 = (-bd - sqrt_d) / (Decimal(2) * ad)
                r2 = (-bd + sqrt_d) / (Decimal(2) * ad)
                quad_roots = [str(r1)] if disc == 0 else sorted([str(r1), str(r2)], key=Decimal)
        else:
            quad_roots = []
    return {
        "variable": variable,
        "is_zero": False,
        "degree": degree,
        "leading_coefficient": format_fraction(leading),
        "constant_term": format_fraction(constant),
        "canonical": format_polynomial(poly, variable),
        "terms": terms,
        "rational_roots": [format_fraction(r) for r in rat_roots],
        "rational_search_complete": complete,
        "quadratic_discriminant": quad_disc,
        "quadratic_roots_decimal": quad_roots,
    }


def integrate_polynomial(expr, variable: str, lower=None, upper=None,
                         precision: int = 28) -> dict:
    """Exact symbolic indefinite (and optional definite) integration for polynomials."""
    if isinstance(precision, bool) or not isinstance(precision, int) \
            or not 1 <= precision <= MAX_PRECISION:
        raise ValueError(f"precision must be 1..{MAX_PRECISION}")
    if (lower is None) != (upper is None):
        raise ValueError("both lower and upper bounds must be provided for definite integration")
    poly = to_polynomial(expr, variable)
    if poly and max(poly) + 1 > MAX_POLY_DEGREE:
        raise ValueError(f"antiderivative degree exceeds {MAX_POLY_DEGREE}")
    antideriv: dict[int, Fraction] = {
        deg + 1: coeff / Fraction(deg + 1)
        for deg, coeff in poly.items()
    }
    antideriv = _poly_clean(antideriv)
    formatted = format_polynomial(antideriv, variable)
    result = {
        "variable": variable,
        "integrand": format_polynomial(poly, variable),
        "antiderivative": formatted,
        "indefinite": f"{formatted} + C" if formatted != "0" else "C",
        "terms": [
            {"degree": d, "coefficient": format_fraction(antideriv[d])}
            for d in sorted(antideriv, reverse=True)
        ],
        "lower": None,
        "upper": None,
        "definite_exact": None,
        "definite_decimal": None,
    }
    if lower is not None and upper is not None:
        lo_dec = _decimal_value(lower, "lower")
        hi_dec = _decimal_value(upper, "upper")
        lo_frac = Fraction(lo_dec)
        hi_frac = Fraction(hi_dec)
        val_frac = _poly_eval_fraction(antideriv, hi_frac) - _poly_eval_fraction(antideriv, lo_frac)
        with localcontext() as ctx:
            ctx.prec = precision
            val_dec = Decimal(val_frac.numerator) / Decimal(val_frac.denominator)
        result["lower"] = str(lo_dec)
        result["upper"] = str(hi_dec)
        result["definite_exact"] = format_fraction(val_frac)
        result["definite_decimal"] = str(val_dec)
    return result


def taylor_series(expr, variable: str, center=0, order: int = 5,
                  precision: int = 28) -> dict:
    """Compute exact Taylor/Maclaurin series expansion up to ``order``."""
    _validate_variable(variable)
    if isinstance(order, bool) or not isinstance(order, int) \
            or not 0 <= order <= MAX_TAYLOR_ORDER:
        raise ValueError(f"order must be 0..{MAX_TAYLOR_ORDER}")
    if isinstance(precision, bool) or not isinstance(precision, int) \
            or not 1 <= precision <= MAX_PRECISION:
        raise ValueError(f"precision must be 1..{MAX_PRECISION}")
    center_dec = _decimal_value(center, "center")
    center_frac = Fraction(center_dec)
    check_ast_limits(expr)
    current = simplify(expr)
    terms: list[dict[str, str | int]] = []
    poly_terms: list[str] = []
    fact = 1
    with localcontext() as ctx:
        ctx.prec = precision
        for k in range(order + 1):
            if k > 0:
                fact *= k
                current = differentiate(current, variable)
            deriv_val = evaluate_numeric(current, {variable: center_dec}, precision=precision)
            # If the expression is a polynomial, compute exact Fraction coefficient
            exact_coeff: str | None = None
            try:
                p = _to_polynomial(current, variable)
                fval = _poly_eval_fraction(p, center_frac) / Fraction(fact)
                exact_coeff = format_fraction(fval)
                coeff_str = exact_coeff
            except ValueError:
                coeff_dec = deriv_val / Decimal(fact)
                coeff_str = str(coeff_dec)
            terms.append({
                "order": k,
                "derivative_at_center": str(deriv_val),
                "coefficient": coeff_str,
                "exact_rational": exact_coeff is not None,
            })
            if coeff_str != "0":
                shifted = variable if center_dec == 0 else f"({variable} - {center_dec})"
                if k == 0:
                    poly_terms.append(coeff_str)
                elif k == 1:
                    poly_terms.append(shifted if coeff_str == "1" else f"{coeff_str}*{shifted}")
                else:
                    poly_terms.append(
                        f"{shifted}^{k}" if coeff_str == "1" else f"{coeff_str}*{shifted}^{k}"
                    )
    return {
        "variable": variable,
        "center": str(center_dec),
        "order": order,
        "precision": precision,
        "series": " + ".join(poly_terms) if poly_terms else "0",
        "terms": terms,
    }


def solve_root_numeric(expr, variable: str, start, stop,
                       tolerance="1e-12", max_iter: int = 100,
                       precision: int = 28) -> dict:
    """Safeguarded Newton-Raphson + bisection root finder on ``[start, stop]``."""
    _validate_variable(variable)
    if isinstance(max_iter, bool) or not isinstance(max_iter, int) \
            or not 1 <= max_iter <= MAX_SOLVE_ITER:
        raise ValueError(f"max_iter must be 1..{MAX_SOLVE_ITER}")
    if isinstance(precision, bool) or not isinstance(precision, int) \
            or not 1 <= precision <= MAX_PRECISION:
        raise ValueError(f"precision must be 1..{MAX_PRECISION}")
    lo = _decimal_value(start, "start")
    hi = _decimal_value(stop, "stop")
    tol = _decimal_value(tolerance, "tolerance")
    if lo >= hi:
        raise ValueError("start must be strictly less than stop")
    if tol <= 0:
        raise ValueError("tolerance must be strictly positive")
    check_ast_limits(expr)
    try:
        deriv = differentiate(expr, variable)
    except ValueError:
        deriv = None

    with localcontext() as ctx:
        ctx.prec = max(precision, 28)

        def f(x: Decimal) -> Decimal:
            val = _eval_decimal(expr, {variable: x})
            if not val.is_finite():
                raise ValueError("function evaluation produced non-finite value")
            return val

        flo = f(lo)
        if flo.copy_abs() <= tol:
            return {
                "found": True, "root": str(lo), "residual": str(flo.copy_abs()),
                "method": "endpoint", "iterations": 0,
                "bracket": [str(lo), str(hi)],
            }
        fhi = f(hi)
        if fhi.copy_abs() <= tol:
            return {
                "found": True, "root": str(hi), "residual": str(fhi.copy_abs()),
                "method": "endpoint", "iterations": 0,
                "bracket": [str(lo), str(hi)],
            }

        # If no sign change across [lo, hi], scan 64 subintervals to find one.
        a, b, fa, fb = lo, hi, flo, fhi
        if (fa > 0) == (fb > 0):
            steps = 64
            step = (hi - lo) / Decimal(steps)
            prev_x, prev_f = lo, flo
            bracket_found = False
            for i in range(1, steps + 1):
                cur_x = lo + step * Decimal(i)
                cur_f = f(cur_x)
                if cur_f.copy_abs() <= tol:
                    return {
                        "found": True, "root": str(cur_x), "residual": str(cur_f.copy_abs()),
                        "method": "scan_hit", "iterations": i,
                        "bracket": [str(prev_x), str(cur_x)],
                    }
                if (prev_f > 0) != (cur_f > 0):
                    a, b, fa, fb = prev_x, cur_x, prev_f, cur_f
                    bracket_found = True
                    break
                prev_x, prev_f = cur_x, cur_f
            if not bracket_found:
                return {
                    "found": False, "root": None, "residual": None,
                    "method": "no_sign_change", "iterations": steps,
                    "bracket": [str(lo), str(hi)],
                }

        # Safeguarded Newton-Raphson inside bracket [a, b]
        x = (a + b) / Decimal(2)
        method = "bisection"
        for iteration in range(1, max_iter + 1):
            fx = f(x)
            if fx.copy_abs() <= tol or (b - a).copy_abs() <= tol:
                return {
                    "found": True, "root": str(x), "residual": str(fx.copy_abs()),
                    "method": method, "iterations": iteration,
                    "bracket": [str(a), str(b)],
                }
            if (fa > 0) != (fx > 0):
                b, fb = x, fx
            else:
                a, fa = x, fx
            next_x = None
            if deriv is not None:
                dfx = _eval_decimal(deriv, {variable: x})
                if dfx.is_finite() and dfx != 0:
                    candidate = x - fx / dfx
                    if a < candidate < b:
                        next_x = candidate
                        method = "newton_safeguarded"
            if next_x is None:
                next_x = (a + b) / Decimal(2)
                method = "bisection"
            x = next_x

        fx = f(x)
        return {
            "found": fx.copy_abs() <= tol,
            "root": str(x),
            "residual": str(fx.copy_abs()),
            "method": method,
            "iterations": max_iter,
            "bracket": [str(a), str(b)],
        }


def check_expression_equivalence(expr_a, expr_b, variable: str | None = None,
                                 samples: int = 25, precision: int = 28) -> dict:
    """Computational equivalence check (algebraic polynomial diff + numeric probes).

    NEVER sets ``formally_verified: True`` — Python algebra is not the Lean kernel.
    """
    if isinstance(samples, bool) or not isinstance(samples, int) \
            or not 1 <= samples <= MAX_SAMPLES:
        raise ValueError(f"samples must be 1..{MAX_SAMPLES}")
    if isinstance(precision, bool) or not isinstance(precision, int) \
            or not 1 <= precision <= MAX_PRECISION:
        raise ValueError(f"precision must be 1..{MAX_PRECISION}")
    check_ast_limits(expr_a)
    check_ast_limits(expr_b)
    sa = _simplify(expr_a)
    sb = _simplify(expr_b)
    if sa == sb:
        return {
            "equivalent": True,
            "method": "ast_simplified_identical",
            "variable": variable,
            "samples_checked": 0,
            "witness": None,
        }
    free = _free_variables(sa) | _free_variables(sb)
    target = variable
    if target is None and len(free) == 1:
        target = next(iter(free))
    if target is not None:
        _validate_variable(target)
        try:
            pa = _to_polynomial(sa, target)
            pb = _to_polynomial(sb, target)
            diff_poly = _poly_sub(pa, pb)
            if not diff_poly:
                return {
                    "equivalent": True,
                    "method": "polynomial_canonical_diff_zero",
                    "variable": target,
                    "samples_checked": 0,
                    "witness": None,
                }
            # Non-zero polynomial difference -> find a crisp rational witness
            for probe in (0, 1, -1, 2, -2, 3, -3, 5, Fraction(1, 2), Fraction(3, 2)):
                pf = Fraction(probe)
                dv = _poly_eval_fraction(diff_poly, pf)
                if dv != 0:
                    va = _poly_eval_fraction(pa, pf)
                    vb = _poly_eval_fraction(pb, pf)
                    return {
                        "equivalent": False,
                        "method": "polynomial_canonical_diff_nonzero",
                        "variable": target,
                        "samples_checked": 1,
                        "witness": {
                            target: format_fraction(pf),
                            "a": format_fraction(va),
                            "b": format_fraction(vb),
                            "diff": format_fraction(dv),
                        },
                    }
        except ValueError:
            pass
    if len(free) > 1 and target is not None:
        raise ValueError("numeric equivalence probing currently supports at most one free variable")
    if len(free) == 0:
        va = evaluate_numeric(sa, {}, precision=precision)
        vb = evaluate_numeric(sb, {}, precision=precision)
        tol = Decimal(10) ** (-max(1, precision - 6))
        diff = va - vb
        return {
            "equivalent": diff.copy_abs() <= tol,
            "method": "numeric_constant",
            "variable": None,
            "samples_checked": 1,
            "witness": None if diff.copy_abs() <= tol else {
                "a": str(va), "b": str(vb), "diff": str(diff),
            },
        }
    assert target is not None
    tol = Decimal(10) ** (-max(1, precision - 6))
    with localcontext() as ctx:
        ctx.prec = precision
        for i in range(samples):
            x = Decimal("-3.5") + Decimal(i) * Decimal("7.75") / Decimal(max(1, samples - 1))
            va = _eval_decimal(sa, {target: x})
            vb = _eval_decimal(sb, {target: x})
            diff = va - vb
            if diff.copy_abs() > tol:
                return {
                    "equivalent": False,
                    "method": "numeric_probe_counterexample",
                    "variable": target,
                    "samples_checked": i + 1,
                    "witness": {
                        target: str(x), "a": str(va), "b": str(vb), "diff": str(diff),
                    },
                }
    return {
        "equivalent": True,
        "method": "numeric_probe_agree",
        "variable": target,
        "samples_checked": samples,
        "witness": None,
    }


def render_plot_svg(points: list[dict], title: str = "", x_label: str = "x",
                    y_label: str = "y", width: int = 640, height: int = 280,
                    roots: list[Decimal] | None = None) -> str:
    """Render an accessible, offline, XML-escaped SVG 2D plot from sample points."""
    if not points:
        raise ValueError("points must not be empty")
    width = max(240, min(1600, int(width)))
    height = max(160, min(1000, int(height)))
    pad_l, pad_r, pad_t, pad_b = 58, 20, 32, 38
    plot_w = width - pad_l - pad_r
    plot_h = height - pad_t - pad_b

    xs: list[float] = []
    ys: list[float] = []
    for pt in points:
        xf = float(pt["x"])
        yf = float(pt["y"])
        if not (math.isfinite(xf) and math.isfinite(yf)):
            raise ValueError("plot coordinates must be finite numbers")
        xs.append(xf)
        ys.append(yf)

    x_min, x_max = min(xs), max(xs)
    y_min, y_max = min(ys), max(ys)
    if x_min == x_max:
        x_min -= 1.0
        x_max += 1.0
    if y_min == y_max:
        y_min -= 1.0
        y_max += 1.0
    else:
        margin = (y_max - y_min) * 0.08
        y_min -= margin
        y_max += margin

    def sx(x: float) -> float:
        return pad_l + (x - x_min) / (x_max - x_min) * plot_w

    def sy(y: float) -> float:
        return pad_t + plot_h - (y - y_min) / (y_max - y_min) * plot_h

    safe_title = html.escape(title or f"Plot of {y_label} vs {x_label}")
    safe_xl = html.escape(x_label)
    safe_yl = html.escape(y_label)
    desc = html.escape(
        f"{len(points)} sample points from {x_label}={x_min:.4g} to {x_max:.4g}, "
        f"{y_label} in [{y_min:.4g}, {y_max:.4g}]. Computational preview only."
    )
    polyline = " ".join(f"{sx(x):.2f},{sy(y):.2f}" for x, y in zip(xs, ys, strict=True))
    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'width="{width}" height="{height}" role="img" aria-label="{safe_title}">',
        f"<title>{safe_title}</title>",
        f"<desc>{desc}</desc>",
        f'<rect x="0" y="0" width="{width}" height="{height}" fill="var(--card, #fff)" '
        'rx="8" stroke="var(--line, #d8d8d0)"/>',
        f'<text x="{width // 2}" y="20" text-anchor="middle" font-size="13" '
        f'font-weight="600" fill="var(--fg, #1b1b18)">{safe_title}</text>',
    ]
    # Grid & ticks
    for frac in (0.0, 0.25, 0.5, 0.75, 1.0):
        gy = pad_t + frac * plot_h
        yv = y_max - frac * (y_max - y_min)
        lines.append(
            f'<line x1="{pad_l}" y1="{gy:.2f}" x2="{width - pad_r}" y2="{gy:.2f}" '
            'stroke="var(--line, #d8d8d0)" stroke-dasharray="2,3"/>'
        )
        lines.append(
            f'<text x="{pad_l - 6}" y="{gy + 4:.2f}" text-anchor="end" font-size="10" '
            f'fill="var(--fg, #1b1b18)">{yv:.3g}</text>'
        )
    # Zero axes if visible
    if y_min <= 0 <= y_max:
        zy = sy(0.0)
        lines.append(
            f'<line x1="{pad_l}" y1="{zy:.2f}" x2="{width - pad_r}" y2="{zy:.2f}" '
            'stroke="var(--fg, #1b1b18)" stroke-width="1" opacity="0.6"/>'
        )
    if x_min <= 0 <= x_max:
        zx = sx(0.0)
        lines.append(
            f'<line x1="{zx:.2f}" y1="{pad_t}" x2="{zx:.2f}" y2="{pad_t + plot_h}" '
            'stroke="var(--fg, #1b1b18)" stroke-width="1" opacity="0.6"/>'
        )
    lines.append(
        f'<polyline fill="none" stroke="var(--info, #2456a6)" stroke-width="2" '
        f'points="{polyline}"/>'
    )
    if roots:
        for r in roots:
            rf = float(r)
            if math.isfinite(rf) and x_min <= rf <= x_max and y_min <= 0 <= y_max:
                lines.append(
                    f'<circle cx="{sx(rf):.2f}" cy="{sy(0.0):.2f}" r="4" '
                    'fill="var(--bad, #a11)" stroke="#fff" stroke-width="1"/>'
                )
    lines.append(
        f'<text x="{pad_l + plot_w / 2:.2f}" y="{height - 10}" text-anchor="middle" '
        f'font-size="11" fill="var(--fg, #1b1b18)">{safe_xl}</text>'
    )
    lines.append(
        f'<text x="14" y="{pad_t + plot_h / 2:.2f}" text-anchor="middle" font-size="11" '
        f'fill="var(--fg, #1b1b18)" transform="rotate(-90 14 {pad_t + plot_h / 2:.2f})">'
        f"{safe_yl}</text>"
    )
    lines.append("</svg>")
    return "\n".join(lines)
