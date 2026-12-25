"""Bounded clean-room number-theory workbench (stdlib-only).

Supports exact elementary number-theory computations complementary to the
repository's research domains (Goldbach, Powerful numbers, Collatz, GCD/LCM,
factorization, Euler totient). Computational output only — never a Lean-kernel
proof (every tool wrapper carries ``formally_verified: False``).
"""
from __future__ import annotations

import math

MAX_FACTOR_INT = 10**15
MAX_GOLDBACH_N = 100_000
MAX_COLLATZ_START = 10**12
MAX_COLLATZ_STEPS = 2_000
MAX_DIVISOR_COUNT = 2_048

# Deterministic Miller-Rabin bases for all 64-bit unsigned integers (n < 2^64).
_MR_BASES_64 = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
_SMALL_PRIMES = (
    2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71,
    73, 79, 83, 89, 97,
)


def _require_int(value, name: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError(f"{name} must be an integer")
    return value


def is_prime(n: int) -> bool:
    """Deterministic primality test for ``0 <= n < 2^64``."""
    _require_int(n, "n")
    if n < 0:
        raise ValueError("n must be non-negative")
    if n >= (1 << 64):
        raise ValueError("n exceeds 2^64 - 1 deterministic bound")
    if n < 2:
        return False
    for p in _SMALL_PRIMES:
        if n == p:
            return True
        if n % p == 0:
            return False
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in _MR_BASES_64:
        if a >= n:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def factorize(n: int) -> list[tuple[int, int]]:
    """Return sorted prime factorization ``[(p, e), ...]`` for ``1 <= n <= 10^15``."""
    _require_int(n, "n")
    if n < 1 or n > MAX_FACTOR_INT:
        raise ValueError(f"n must be 1..{MAX_FACTOR_INT}")
    if n == 1:
        return []
    factors: list[tuple[int, int]] = []
    rem = n
    d = 2
    while d * d <= rem:
        if rem % d == 0:
            exp = 0
            while rem % d == 0:
                rem //= d
                exp += 1
            factors.append((d, exp))
        d = 3 if d == 2 else d + 2
    if rem > 1:
        factors.append((rem, 1))
    return factors


def divisors_from_factors(factors: list[tuple[int, int]]) -> list[int]:
    """Enumerate sorted positive divisors from a prime factorization (bounded)."""
    total_count = 1
    for _, exp in factors:
        total_count *= exp + 1
        if total_count > MAX_DIVISOR_COUNT:
            raise ValueError(f"divisor count exceeds {MAX_DIVISOR_COUNT}")
    divs = [1]
    for p, exp in factors:
        current = list(divs)
        pk = 1
        for _ in range(exp):
            pk *= p
            divs.extend(d * pk for d in current)
    divs.sort()
    return divs


def extended_gcd(a: int, b: int) -> tuple[int, int, int]:
    """Return ``(g, x, y)`` such that ``a*x + b*y = g = gcd(|a|, |b|)``."""
    _require_int(a, "a")
    _require_int(b, "b")
    old_r, r = a, b
    old_s, s = 1, 0
    old_t, t = 0, 1
    while r != 0:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_s, s = s, old_s - q * s
        old_t, t = t, old_t - q * t
    if old_r < 0:
        return -old_r, -old_s, -old_t
    return old_r, old_s, old_t


def totient(n: int) -> int:
    """Compute Euler's totient ``phi(n)`` for ``1 <= n <= 10^15``."""
    result = n
    for p, _ in factorize(n):
        result = result // p * (p - 1)
    return result


def is_powerful(n: int) -> dict:
    """Check whether ``n >= 1`` is powerful (every prime factor has exponent >= 2)."""
    factors = factorize(n)
    powerful = all(exp >= 2 for _, exp in factors)
    return {
        "n": n,
        "is_powerful": powerful,
        "factors": [{"prime": p, "exponent": e} for p, e in factors],
    }


def goldbach_pairs(n: int) -> dict:
    """Find all prime pairs ``(p, q)`` with ``p <= q`` and ``p + q = n``."""
    _require_int(n, "n")
    if n < 4 or n % 2 != 0 or n > MAX_GOLDBACH_N:
        raise ValueError(f"n must be an even integer in 4..{MAX_GOLDBACH_N}")
    pairs: list[list[int]] = []
    for p in range(2, n // 2 + 1):
        if is_prime(p) and is_prime(n - p):
            pairs.append([p, n - p])
    return {
        "n": n,
        "pair_count": len(pairs),
        "first_pair": pairs[0] if pairs else None,
        "pairs_preview": pairs[:64],
        "truncated": len(pairs) > 64,
    }


def collatz_orbit(n: int, max_steps: int = 500) -> dict:
    """Compute bounded Collatz trajectory starting from positive integer ``n``."""
    _require_int(n, "n")
    _require_int(max_steps, "max_steps")
    if n < 1 or n > MAX_COLLATZ_START:
        raise ValueError(f"n must be 1..{MAX_COLLATZ_START}")
    if not 1 <= max_steps <= MAX_COLLATZ_STEPS:
        raise ValueError(f"max_steps must be 1..{MAX_COLLATZ_STEPS}")
    cur = n
    max_val = n
    preview = [n]
    steps = 0
    while cur != 1 and steps < max_steps:
        cur = cur // 2 if cur % 2 == 0 else 3 * cur + 1
        if cur > max_val:
            max_val = cur
        steps += 1
        if len(preview) < 64:
            preview.append(cur)
    return {
        "start": n,
        "steps": steps,
        "reached_one": cur == 1,
        "final_value": cur,
        "max_value": max_val,
        "orbit_preview": preview,
        "preview_truncated": steps + 1 > len(preview),
    }


SUPPORTED_OPERATIONS = (
    "is_prime", "factorize", "divisors", "totient",
    "gcd_lcm", "mod_pow", "is_powerful", "goldbach_pairs", "collatz_orbit",
)


def run_number_theory(operation: str, n: int | None = None,
                      a: int | None = None, b: int | None = None,
                      mod: int | None = None, max_steps: int = 500) -> dict:
    """Dispatch one bounded elementary number-theory operation."""
    if operation not in SUPPORTED_OPERATIONS:
        raise ValueError(f"unsupported number_theory operation {operation!r}")
    if operation == "is_prime":
        if n is None:
            raise ValueError("n is required for 'is_prime'")
        return {"operation": operation, "n": n, "is_prime": is_prime(n)}
    if operation == "factorize":
        if n is None:
            raise ValueError("n is required for 'factorize'")
        facs = factorize(n)
        return {
            "operation": operation,
            "n": n,
            "factors": [{"prime": p, "exponent": e} for p, e in facs],
            "omega_distinct": len(facs),
            "big_omega_total": sum(e for _, e in facs),
        }
    if operation == "divisors":
        if n is None:
            raise ValueError("n is required for 'divisors'")
        facs = factorize(n)
        divs = divisors_from_factors(facs)
        return {
            "operation": operation,
            "n": n,
            "count_tau": len(divs),
            "sum_sigma": sum(divs),
            "divisors": divs,
        }
    if operation == "totient":
        if n is None:
            raise ValueError("n is required for 'totient'")
        return {"operation": operation, "n": n, "phi": totient(n)}
    if operation == "is_powerful":
        if n is None:
            raise ValueError("n is required for 'is_powerful'")
        return {"operation": operation, **is_powerful(n)}
    if operation == "goldbach_pairs":
        if n is None:
            raise ValueError("n is required for 'goldbach_pairs'")
        return {"operation": operation, **goldbach_pairs(n)}
    if operation == "collatz_orbit":
        if n is None:
            raise ValueError("n is required for 'collatz_orbit'")
        return {"operation": operation, **collatz_orbit(n, max_steps=max_steps)}
    if operation == "gcd_lcm":
        if a is None or b is None:
            raise ValueError("a and b are required for 'gcd_lcm'")
        g, x, y = extended_gcd(a, b)
        return {
            "operation": operation,
            "a": a,
            "b": b,
            "gcd": g,
            "lcm": 0 if (a == 0 or b == 0) else abs(a * b) // math.gcd(a, b),
            "bezout_x": x,
            "bezout_y": y,
        }
    # mod_pow
    if a is None or b is None or mod is None:
        raise ValueError("a, b (exponent), and mod are required for 'mod_pow'")
    _require_int(a, "a")
    _require_int(b, "b")
    _require_int(mod, "mod")
    if mod <= 0:
        raise ValueError("mod must be positive")
    if b < 0:
        if math.gcd(a, mod) != 1:
            raise ValueError("negative exponent requires gcd(a, mod) == 1")
    return {
        "operation": operation,
        "base": a,
        "exponent": b,
        "mod": mod,
        "result": pow(a, b, mod),
    }
