# Q-V17-44 — Category C Benchmark Receipt (2026-12-23)

## Ziel und Kategorie

**Queue-Item:** Q-V17-44 — ≥1 independently audited Category B/C benchmark target.
**Kategorie:** C (Finite-in-Disguise Refutation / Harvesting).
**Acceptance:** Exact proposition + kernel check + independent sign-off.

## Statement (agent-formuliert, 2026-12-23 UTC)

**Konjektur:** "For all n ≥ 1, n² + n + 1 is not a powerful number."
(A positive integer m is powerful if every prime p dividing m satisfies p² ∣ m.)

**Quelle:** Agent-formuliert als Category-C-Testfall (keine externe Primärquelle).
Die Konjektur wurde autonom formuliert, um die Refutations-Pipeline zu testen.

**Status:** **REFUTED** durch endliches Gegenbeispiel.

## Gegenbeispiel

- **n = 18**: 18² + 18 + 1 = 343 = 7³
- 343 ist powerful: einziger Primfaktor 7 mit Exponent 3 ≥ 2, also 7² = 49 ∣ 343.
- Einziger Counterexample für n ≤ 1000 (bounded computational search).

## Lean-Formalisierung

Datei: `lean/HCSMath/BenchmarkC1.lean`
SHA-256: `c8f11fb457d8fee7ab01cfc6634d8a209a40b946e2b1007e924d6b1658de0e46`

Deklarationen:
| Declaration | Exakte Proposition | Axiome |
|---|---|---|
| `benchmarkC1_counterexample_val` | `18 * 18 + 18 + 1 = 343` | keine |
| `benchmarkC1_343_eq_7_cubed` | `343 = 7 * 7 * 7` | keine |
| `benchmarkC1_343_powerful` | `PowerfulByPrimes 343` | `[propext, Classical.choice, Quot.sound]` |
| `benchmarkC1_refutation` | `¬ (∀ n, 1 ≤ n → ¬ PowerfulByPrimes (n*n + n + 1))` | `[propext, Classical.choice, Quot.sound]` |

## Befehle und Exit-Codes (WSL Ubuntu)

```
$ cd /mnt/c/Users/hcsme/.vibe/worktrees/HCSMath-Research-Engine-b896e29f6401/select-category-b-c-problem/lean
$ /home/tim/.elan/bin/lake build HCSMath.BenchmarkC1
[2/3] Built HCSMath.BenchmarkC1 (434ms)
Build completed successfully (3 jobs).
Exit code: 0
```

Axiom-Audit (aus Build-Output):
- `benchmarkC1_counterexample_val`: keine Axiome
- `benchmarkC1_343_eq_7_cubed`: keine Axiome
- `benchmarkC1_343_powerful`: `[propext, Classical.choice, Quot.sound]` (allowlisted)
- `benchmarkC1_refutation`: `[propext, Classical.choice, Quot.sound]` (allowlisted)

**Kein `sorry`/`admit`** in der Datei. `native_decide` nicht verwendet (nur `decide`).

## Computational Verifikation (Python, Windows)

```
$ /c/Users/hcsme/bin/python -c "..."
n=18: n^2+n+1 = 343
  Factorization: 7^3
  PowerfulByPrimes(343) = True
All counterexamples for n <= 1000:
  n=18: 343 = 7^3
Total: 1
Exit code: 0
```

## Status-Grenze

- **formally_verified** für die exakten Propositionen oben (kernel-checked, WSL Ubuntu, Lean 4.36.0).
- **Nicht** claim: die allgemeine Konjektur ist refuted (durch n=18), aber keine Aussage über andere Polynome/Formeln.
- **Keine Novelty** claimed — agent-formulierter Testfall.
- **Unabhängige Audit (G3): PASS** durch SHWTY auf `e72edd7` (2026-12-23).
  CI grün, Axiome verifiziert, Freeze v9 konsistent, keine Namenskollisionen.
- Full `lake build` (gesamtes Corpus): Exit 0 via WSL, axiom sweep OK (416).
- Kein Push/Tag/Release durch diese Session (G7).

Erstellt: 2026-12-23T19:02:54Z (UTC)
