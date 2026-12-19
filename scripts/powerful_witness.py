#!/usr/bin/env python3
"""Find and check simple prime divisors of consecutive products.

A witness is a prime p dividing the product exactly once. Absence of a
witness is inconclusive. This is a finite arithmetic check, not a Lean proof.
"""
from __future__ import annotations

import argparse
from math import isqrt


def is_prime(p: int) -> bool:
    return p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))


def verify_witness(n: int, k: int, p: int) -> bool:
    """Check p || n(n+1)...(n+k-1) using residues modulo p²."""
    if n < 1 or k < 1 or not is_prime(p):
        return False
    residue = 1
    for term in range(n, n + k):
        residue = residue * term % (p * p)
    return residue % p == 0 and residue != 0


def find_witness(n: int, k: int) -> int | None:
    """Search all possible prime divisors of the terms in the interval."""
    if n < 1 or k < 1:
        raise ValueError("n and k must be positive")
    for p in range(2, n + k):
        if verify_witness(n, k, p):
            return p
    return None


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--length", type=int, default=48)
    parser.add_argument("--min-length", type=int, default=None)
    parser.add_argument("--starts", type=int, default=180)
    args = parser.parse_args()
    first = args.min_length if args.min_length is not None else args.length
    if first < 1 or args.length < first or args.starts < 1:
        parser.error("lengths and starts must be positive, with min-length <= length")
    missing = []
    for k in range(first, args.length + 1):
        for n in range(1, args.starts + 1):
            p = find_witness(n, k)
            if p is None or not verify_witness(n, k, p):
                missing.append((n, k))
    print(f"lengths={first}..{args.length} starts={args.starts} missing={missing}")
    return int(bool(missing))


if __name__ == "__main__":
    raise SystemExit(main())
