#!/usr/bin/env python3
"""Generate SVG graphics from real HCSMath data (stdlib only).

Outputs docs/graphics/*.svg. Scores in the problem map are editorial
planning estimates, explicitly not an oracle and not a result.
"""
from __future__ import annotations

import html
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "graphics"

# (wave label, cumulative formally verified exact propositions)
CORPUS = [("Basic", 17), ("W5", 37), ("W6", 49), ("W7", 63),
          ("W8", 75), ("W9", 87), ("W10", 99), ("W11", 111),
          ("W12", 123), ("W13", 135), ("W14", 147), ("W15", 159)]
# Basic 13 core + 4 Mathlib = 17 at foundation counting used in docs.

# (name, difficulty 1-10 editorial, formalizability 1-10 editorial)
PROBLEMS = [("Riemann", 10, 4), ("Navier-Stokes", 10, 3),
            ("Yang-Mills", 10, 2), ("P vs NP", 10, 5),
            ("Hodge", 10, 2), ("BSD", 10, 3), ("Beal", 9, 7),
            ("Erdos small", 6, 8), ("Collatz", 9, 8),
            ("Goldbach", 9, 8), ("Twin Prime", 9, 7), ("abc", 10, 5)]


def is_prime(n: int) -> bool:
    return n >= 2 and all(n % d for d in range(2, math.isqrt(n) + 1))


def collatz_steps(n: int) -> int:
    steps = 0
    while n != 1:
        n = n // 2 if n % 2 == 0 else 3 * n + 1
        steps += 1
    return steps


def goldbach_partitions(n: int) -> int:
    return sum(1 for p in range(2, n // 2 + 1)
               if is_prime(p) and is_prime(n - p))


def _svg(width: int, height: int, title: str, body: str) -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" '
            f'height="{height}" viewBox="0 0 {width} {height}">'
            f'<rect width="100%" height="100%" fill="#0b1020"/>'
            f'<text x="24" y="34" fill="#fff" font-size="20" '
            f'font-family="sans-serif">{html.escape(title)}</text>'
            f'{body}</svg>\n')


def corpus_growth_svg() -> str:
    w, h, base, top = 760, 420, 360, 60
    max_v = max(v for _, v in CORPUS)
    pts = []
    body = [f'<line x1="60" y1="{base}" x2="720" y2="{base}" stroke="#889"/>']
    for i, (label, v) in enumerate(CORPUS):
        x = 70 + i * (640 / max(1, len(CORPUS) - 1))
        y = base - (v / max_v) * (base - top)
        pts.append(f"{x},{y:.1f}")
        body.append(f'<circle cx="{x}" cy="{y:.1f}" r="5" fill="#6cf"/>'
                    f'<text x="{x-14}" y="{base+22}" fill="#cde" '
                    f'font-size="12" font-family="sans-serif">{label}</text>'
                    f'<text x="{x-10}" y="{y-12:.1f}" fill="#fff" '
                    f'font-size="12" font-family="sans-serif">{v}</text>')
    body.append(f'<polyline points="{" ".join(pts)}" fill="none" '
                f'stroke="#6cf" stroke-width="3"/>')
    return _svg(w, h, "Formally verified corpus growth (exact propositions)",
                "".join(body))


def problem_map_svg() -> str:
    body = ['<line x1="70" y1="360" x2="700" y2="360" stroke="#889"/>',
            '<line x1="70" y1="360" x2="70" y2="60" stroke="#889"/>',
            '<text x="300" y="395" fill="#cde" font-family="sans-serif">'
            'formalizability (editorial estimate, not an oracle)</text>',
            '<text x="10" y="210" fill="#cde" font-family="sans-serif" '
            'transform="rotate(-90 20 210)">difficulty</text>']
    for name, diff, form in PROBLEMS:
        x, y = 70 + form * 60, 360 - diff * 28
        body.append(f'<circle cx="{x}" cy="{y}" r="7" fill="#fc6"/>'
                    f'<text x="{x+10}" y="{y+4}" fill="#fff" '
                    f'font-size="12" font-family="sans-serif">'
                    f'{html.escape(name)}</text>')
    return _svg(760, 420, "Big problems map 2026-12-15", "".join(body))


def dependency_svg() -> str:
    nodes = [("Source statement", 80, 200), ("Fidelity hash", 230, 200),
             ("Lean proposition", 380, 200), ("Kernel check", 530, 120),
             ("Axiom audit", 530, 280), ("Counterexample search", 380, 340),
             ("Neutral Gegenprofil", 230, 340),
             ("Formally verified (exact only)", 620, 200)]
    body = []
    for i in range(len(nodes) - 1):
        _, x1, y1 = nodes[i]
        _, x2, y2 = nodes[i + 1]
        body.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" '
                    f'stroke="#6cf" stroke-width="2"/>')
    for name, x, y in nodes:
        body.append(f'<circle cx="{x}" cy="{y}" r="9" fill="#6cf"/>'
                    f'<text x="{x-40}" y="{y-16}" fill="#fff" '
                    f'font-size="11" font-family="sans-serif">'
                    f'{html.escape(name)}</text>')
    return _svg(760, 420, "Proof dependency / trust graph (no oracle)",
                "".join(body))


def experiment_svg() -> str:
    collatz = [(n, collatz_steps(n)) for n in range(1, 65)]
    gold = [(n, goldbach_partitions(n)) for n in range(4, 102, 2)]
    body = ['<text x="24" y="62" fill="#cde" font-family="sans-serif">'
            'Collatz stopping times n=1..64 (real computed data)</text>']
    max_c = max(v for _, v in collatz)
    for n, v in collatz:
        x, bh = 40 + n * 10, v / max_c * 120
        body.append(f'<rect x="{x}" y="{200-bh:.1f}" width="7" '
                    f'height="{bh:.1f}" fill="#6cf"/>')
    body.append('<text x="24" y="238" fill="#cde" '
                'font-family="sans-serif">Goldbach partitions, even '
                'n=4..100 (real computed data)</text>')
    max_g = max(v for _, v in gold)
    for i, (_even, v) in enumerate(gold):
        x, bh = 40 + i * 13, v / max_g * 110
        body.append(f'<rect x="{x}" y="{380-bh:.1f}" width="9" '
                    f'height="{bh:.1f}" fill="#fc6"/>')
    return _svg(760, 420, "Experiments: Collatz + Goldbach (not proofs)",
                "".join(body))


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    files = {"corpus-growth.svg": corpus_growth_svg(),
             "problem-map.svg": problem_map_svg(),
             "proof-dependency.svg": dependency_svg(),
             "experiments.svg": experiment_svg()}
    for name, text in files.items():
        (OUT / name).write_text(text, encoding="utf-8")
        print(f"wrote docs/graphics/{name} {len(text)} bytes")


if __name__ == "__main__":
    main()
