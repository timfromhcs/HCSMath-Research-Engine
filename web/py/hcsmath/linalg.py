"""Exact rational linear algebra engine (stdlib ``fractions.Fraction`` only).

Provides bounded, deterministic matrix operations over **Q** for the
clean-room research workbench. Computational output only — never a Lean-kernel
proof (every tool wrapper carries ``formally_verified: False``).
"""
from __future__ import annotations

import math
from fractions import Fraction

MAX_MATRIX_DIM = 16
MAX_MATRIX_ENTRIES = MAX_MATRIX_DIM * MAX_MATRIX_DIM


def _parse_entry(value, row: int, col: int) -> Fraction:
    if isinstance(value, bool):
        raise ValueError(f"matrix entry [{row}][{col}] must not be boolean")
    if isinstance(value, int):
        return Fraction(value)
    if isinstance(value, float):
        if not math.isfinite(value):
            raise ValueError(f"matrix entry [{row}][{col}] must be finite")
        return Fraction(str(value))
    if isinstance(value, str):
        text = value.strip()
        if not text:
            raise ValueError(f"matrix entry [{row}][{col}] must not be empty")
        try:
            frac = Fraction(text)
        except (ValueError, ZeroDivisionError) as exc:
            raise ValueError(f"invalid rational entry [{row}][{col}]: {value!r}") from exc
        return frac
    raise ValueError(f"invalid matrix entry type at [{row}][{col}]: {type(value).__name__}")


def _fmt_frac(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def _fmt_matrix(matrix: list[list[Fraction]]) -> list[list[str]]:
    return [[_fmt_frac(v) for v in row] for row in matrix]


def parse_matrix(raw, name: str = "matrix") -> list[list[Fraction]]:
    """Parse and validate a rectangular matrix of exact rationals."""
    if not isinstance(raw, list) or not raw:
        raise ValueError(f"{name} must be a non-empty list of rows")
    if len(raw) > MAX_MATRIX_DIM:
        raise ValueError(f"{name} row count exceeds {MAX_MATRIX_DIM}")
    cols: int | None = None
    out: list[list[Fraction]] = []
    for r, row in enumerate(raw):
        if not isinstance(row, list) or not row:
            raise ValueError(f"{name} row {r} must be a non-empty list")
        if len(row) > MAX_MATRIX_DIM:
            raise ValueError(f"{name} column count exceeds {MAX_MATRIX_DIM}")
        if cols is None:
            cols = len(row)
        elif len(row) != cols:
            raise ValueError(f"{name} rows must all have the same length")
        out.append([_parse_entry(val, r, c) for c, val in enumerate(row)])
    return out


def parse_vector(raw, name: str = "vector") -> list[Fraction]:
    """Parse and validate a non-empty vector of exact rationals."""
    if not isinstance(raw, list) or not raw:
        raise ValueError(f"{name} must be a non-empty list")
    if len(raw) > MAX_MATRIX_DIM:
        raise ValueError(f"{name} length exceeds {MAX_MATRIX_DIM}")
    return [_parse_entry(val, i, 0) for i, val in enumerate(raw)]


def transpose(matrix: list[list[Fraction]]) -> list[list[Fraction]]:
    rows = len(matrix)
    cols = len(matrix[0])
    return [[matrix[r][c] for r in range(rows)] for c in range(cols)]


def trace(matrix: list[list[Fraction]]) -> Fraction:
    rows = len(matrix)
    cols = len(matrix[0])
    if rows != cols:
        raise ValueError("trace requires a square matrix")
    return sum((matrix[i][i] for i in range(rows)), Fraction(0))


def is_symmetric(matrix: list[list[Fraction]]) -> bool:
    rows = len(matrix)
    cols = len(matrix[0])
    if rows != cols:
        return False
    return all(matrix[r][c] == matrix[c][r] for r in range(rows) for c in range(r + 1, cols))


def rref(matrix: list[list[Fraction]]) -> tuple[list[list[Fraction]], list[int]]:
    """Compute exact Reduced Row Echelon Form and pivot column indices."""
    rows = len(matrix)
    cols = len(matrix[0])
    work = [list(row) for row in matrix]
    pivots: list[int] = []
    pivot_row = 0
    for col in range(cols):
        if pivot_row >= rows:
            break
        found = None
        for r in range(pivot_row, rows):
            if work[r][col] != 0:
                found = r
                break
        if found is None:
            continue
        if found != pivot_row:
            work[pivot_row], work[found] = work[found], work[pivot_row]
        pivot_val = work[pivot_row][col]
        work[pivot_row] = [v / pivot_val for v in work[pivot_row]]
        for r in range(rows):
            if r != pivot_row and work[r][col] != 0:
                factor = work[r][col]
                work[r] = [work[r][c] - factor * work[pivot_row][c] for c in range(cols)]
        pivots.append(col)
        pivot_row += 1
    return work, pivots


def determinant(matrix: list[list[Fraction]]) -> Fraction:
    """Compute exact determinant over Q via Gaussian elimination."""
    n = len(matrix)
    if n != len(matrix[0]):
        raise ValueError("determinant requires a square matrix")
    work = [list(row) for row in matrix]
    det = Fraction(1)
    for col in range(n):
        found = None
        for r in range(col, n):
            if work[r][col] != 0:
                found = r
                break
        if found is None:
            return Fraction(0)
        if found != col:
            work[col], work[found] = work[found], work[col]
            det = -det
        pivot = work[col][col]
        det *= pivot
        for r in range(col + 1, n):
            if work[r][col] != 0:
                factor = work[r][col] / pivot
                for c in range(col, n):
                    work[r][c] -= factor * work[col][c]
    return det


def inverse(matrix: list[list[Fraction]]) -> list[list[Fraction]]:
    """Compute exact inverse over Q via Gauss-Jordan elimination."""
    n = len(matrix)
    if n != len(matrix[0]):
        raise ValueError("inverse requires a square matrix")
    aug = [
        list(matrix[r]) + [Fraction(1 if r == c else 0) for c in range(n)]
        for r in range(n)
    ]
    reduced, pivots = rref(aug)
    if pivots[:n] != list(range(n)):
        raise ValueError("matrix is singular and has no inverse")
    return [row[n:] for row in reduced]


def add_matrices(a: list[list[Fraction]], b: list[list[Fraction]]) -> list[list[Fraction]]:
    if len(a) != len(b) or len(a[0]) != len(b[0]):
        raise ValueError("matrix addition requires identical dimensions")
    return [[a[r][c] + b[r][c] for c in range(len(a[0]))] for r in range(len(a))]


def sub_matrices(a: list[list[Fraction]], b: list[list[Fraction]]) -> list[list[Fraction]]:
    if len(a) != len(b) or len(a[0]) != len(b[0]):
        raise ValueError("matrix subtraction requires identical dimensions")
    return [[a[r][c] - b[r][c] for c in range(len(a[0]))] for r in range(len(a))]


def mul_matrices(a: list[list[Fraction]], b: list[list[Fraction]]) -> list[list[Fraction]]:
    if len(a[0]) != len(b):
        raise ValueError("matrix multiplication requires cols(A) == rows(B)")
    rows = len(a)
    inner = len(a[0])
    cols = len(b[0])
    return [
        [sum((a[r][k] * b[k][c] for k in range(inner)), Fraction(0)) for c in range(cols)]
        for r in range(rows)
    ]


def solve_linear_system(a: list[list[Fraction]], b: list[Fraction]) -> dict:
    """Solve ``A * x = b`` exactly over Q using augmented RREF."""
    rows = len(a)
    cols = len(a[0])
    if len(b) != rows:
        raise ValueError("vector length must match matrix row count")
    aug = [list(a[r]) + [b[r]] for r in range(rows)]
    reduced, pivots = rref(aug)
    if cols in pivots:
        return {
            "status": "inconsistent",
            "solution": None,
            "rank": len(pivots) - 1,
            "rref_augmented": _fmt_matrix(reduced),
        }
    if len(pivots) < cols:
        return {
            "status": "underdetermined",
            "solution": None,
            "rank": len(pivots),
            "free_variables": [c for c in range(cols) if c not in pivots],
            "rref_augmented": _fmt_matrix(reduced),
        }
    solution = [reduced[r][cols] for r in range(cols)]
    return {
        "status": "unique",
        "solution": [_fmt_frac(v) for v in solution],
        "rank": len(pivots),
        "rref_augmented": _fmt_matrix(reduced),
    }


SUPPORTED_OPERATIONS = (
    "analyze", "determinant", "rref", "inverse", "transpose",
    "add", "sub", "mul", "solve",
)


def run_matrix_operation(operation: str, matrix_a_raw, matrix_b_raw=None,
                         vector_raw=None) -> dict:
    """Dispatch one exact rational matrix operation."""
    if operation not in SUPPORTED_OPERATIONS:
        raise ValueError(f"unsupported matrix operation {operation!r}")
    a = parse_matrix(matrix_a_raw, "matrix_a")
    rows, cols = len(a), len(a[0])
    square = rows == cols
    base = {"operation": operation, "shape": [rows, cols]}

    if operation == "analyze":
        reduced, pivots = rref(a)
        det = determinant(a) if square else None
        return {
            **base,
            "square": square,
            "symmetric": is_symmetric(a),
            "rank": len(pivots),
            "pivot_columns": pivots,
            "trace": _fmt_frac(trace(a)) if square else None,
            "determinant": _fmt_frac(det) if det is not None else None,
            "invertible": (det != 0) if det is not None else False,
            "rref": _fmt_matrix(reduced),
        }
    if operation == "determinant":
        return {**base, "determinant": _fmt_frac(determinant(a))}
    if operation == "rref":
        reduced, pivots = rref(a)
        return {**base, "rank": len(pivots), "pivot_columns": pivots,
                "rref": _fmt_matrix(reduced)}
    if operation == "inverse":
        return {**base, "result": _fmt_matrix(inverse(a))}
    if operation == "transpose":
        t = transpose(a)
        return {**base, "result_shape": [len(t), len(t[0])],
                "result": _fmt_matrix(t)}
    if operation in ("add", "sub", "mul"):
        if matrix_b_raw is None:
            raise ValueError(f"matrix_b is required for {operation!r}")
        b = parse_matrix(matrix_b_raw, "matrix_b")
        fn = {"add": add_matrices, "sub": sub_matrices, "mul": mul_matrices}[operation]
        res = fn(a, b)
        return {**base, "result_shape": [len(res), len(res[0])],
                "result": _fmt_matrix(res)}
    # solve
    if vector_raw is None:
        raise ValueError("vector is required for 'solve'")
    b_vec = parse_vector(vector_raw, "vector")
    return {**base, **solve_linear_system(a, b_vec)}
