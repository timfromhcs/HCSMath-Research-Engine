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

import re
from decimal import Decimal, DecimalException, localcontext

from .ast_nodes import BinOp, IntLit, NatLit, Sum, Var, check_ast_limits

MAX_PRECISION = 100
MAX_SAMPLES = 1000
MAX_SUM_RANGE = 10_000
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
