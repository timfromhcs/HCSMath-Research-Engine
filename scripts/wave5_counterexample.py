#!/usr/bin/env python3
"""Wave 5 bounded counterexample / adversarial experiments (deterministic).

Three bounded checks; NONE of them is a proof of the general statement:
  1. Collatz: every start 1..N reaches 1 (step cap per start).
  2. Goldbach (strong): every even e, 4<=e<=M, is p+q with p<=q prime.
  3. Euler polynomial: forall n, Prime (n^2+n+41), searched with the
     repo's own src/hcsmath/counterexample.py over n=0..B (expected to
     FIND a counterexample at n=40: 40^2+40+41 = 1681 = 41^2).

Deterministic: no randomness, seed = None. Reproduce:
  python3 scripts/wave5_counterexample.py [--write-manifest]
Prints the result JSON to stdout. With --write-manifest also writes
publication/wave5-experiment-manifest.json with SHA-256 of this script,
the Wave 5 literature file, and the canonical result JSON.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "src"))
from hcsmath.ast_nodes import BinOp, ForAll, NatLit, Prime, Var  # noqa: E402
from hcsmath.counterexample import search_counterexample  # noqa: E402

PARAMS = {"collatz_N": 100_000, "collatz_step_cap": 10_000,
          "goldbach_M": 10_000, "euler_bound": 100, "seed": None,
          "deterministic": True}


def collatz(n_max: int, cap: int) -> dict:
    max_steps = max_peak = arg_steps = arg_peak = 0
    for start in range(1, n_max + 1):
        x, steps, peak = start, 0, start
        while x != 1 and steps < cap:
            x = x // 2 if x % 2 == 0 else 3 * x + 1
            steps += 1
            peak = max(peak, x)
        if x != 1:
            return {"status": "counterexample_or_cap_exceeded",
                    "start": start, "steps": steps}
        if steps > max_steps:
            max_steps, arg_steps = steps, start
        if peak > max_peak:
            max_peak, arg_peak = peak, start
    return {"status": "none_within_bound", "checked_starts": n_max,
            "max_steps_to_1": max_steps, "argmax_steps": arg_steps,
            "max_peak": max_peak, "argmax_peak": arg_peak}


def goldbach(m: int) -> dict:
    sieve = bytearray(b"\x01") * (m + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(m ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = b"\x00" * len(sieve[i * i::i])
    primes = [i for i in range(2, m + 1) if sieve[i]]
    checked, min_reps, arg_min = 0, None, None
    for e in range(4, m + 1, 2):
        reps = sum(1 for p in primes if p <= e // 2 and sieve[e - p])
        checked += 1
        if reps == 0:
            return {"status": "counterexample_found", "even": e}
        if min_reps is None or reps < min_reps:
            min_reps, arg_min = reps, e
    return {"status": "none_within_bound", "checked_evens": checked,
            "min_representations_p_le_q": min_reps, "argmin_even": arg_min}


def euler(bound: int) -> dict:
    n = Var("n")
    stmt = ForAll("n", Prime(BinOp("+", BinOp("+", BinOp("^", n, NatLit(2)), n),
                                   NatLit(41))))
    r = search_counterexample(stmt, bound=bound)
    out = {"status": r.status, "bound": r.bound, "checked": r.checked,
           "counterexample": r.counterexample}
    if r.counterexample:
        v = r.counterexample["n"]
        out["value_at_counterexample"] = v * v + v + 41
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--write-manifest", action="store_true")
    args = ap.parse_args()
    results = {
        "experiment": "wave5_counterexample",
        "date": "2026-12-15",
        "parameters": PARAMS,
        "note": "Bounded search only; none_within_bound is NOT a proof "
                "of Collatz or Goldbach. Euler counterexample refutes "
                "only the stated forall-prime claim.",
        "collatz": collatz(PARAMS["collatz_N"], PARAMS["collatz_step_cap"]),
        "goldbach": goldbach(PARAMS["goldbach_M"]),
        "euler_polynomial_n2_n_41": euler(PARAMS["euler_bound"]),
    }
    canonical = json.dumps(results, sort_keys=True, separators=(",", ":"))
    print(json.dumps(results, indent=2, sort_keys=True))
    if args.write_manifest:
        def sha(p: Path) -> str:
            return hashlib.sha256(p.read_bytes()).hexdigest()
        manifest = {
            "experiment": "wave5_counterexample",
            "date": "2026-12-15",
            "parameters": PARAMS,
            "results": results,
            "sha256": {
                "scripts/wave5_counterexample.py": sha(Path(__file__)),
                "research/WAVE5_LITERATURE_2026-12-15.md":
                    sha(REPO / "research/WAVE5_LITERATURE_2026-12-15.md"),
                "canonical_results_json":
                    hashlib.sha256(canonical.encode()).hexdigest(),
            },
            "reproduce": "python3 scripts/wave5_counterexample.py "
                         "--write-manifest",
            "status": "bounded_experiment_not_a_proof",
        }
        out = REPO / "publication/wave5-experiment-manifest.json"
        out.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n")
        print(f"manifest written: {out}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
