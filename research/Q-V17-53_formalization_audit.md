# Q-V17-53 — Independent Formalization-Fidelity and Mathematical Audit

**UNSIGNED DRAFT** — This report cannot be PGP-signed by the auditor. The signed-audit
acceptance criterion is **pending** (see §10).

| Field | Value |
|---|---|
| Audit ID | Q-V17-53 |
| Date | 2026-12-24 |
| Auditor role | Independent formalization-fidelity and mathematical auditor |
| Independence | Independent of P24/P25 authors; no receipts trusted without reproduction |
| Base commit | `96b20481fa2455ed43e2c00b765802048f8d7da2` |
| Worktree | `C:/Users/hcsme/.vibe/worktrees/HCSMath-Research-Engine-b896e29f6401/q-v17-53-audit` |
| Branch | `vibe/audit-qv1753-96b2048` |

---

## 1. Scope

Audit of the exact finite propositions in:

- `lean/HCSMath/GoldbachExtended1400.lean` (P24)
- `lean/HCSMath/GoldbachExtended1500.lean` (P25)

Plus their root imports and related entries in:

- `STATUS.md`, `VERIFIED_RESULTS.md`, `RESEARCH_LOG.md`
- `research/SOLVED_PROBLEMS.md`, `research/P25_receipt.md`
- `research/CORPUS_FREEZE_v35_2026-12-24.txt`

## 2. Methods and exact commands

### 2.1 File inspection

```
read lean/HCSMath/GoldbachExtended1400.lean
read lean/HCSMath/GoldbachExtended1500.lean
read lean/HCSMath/Wave14.lean          (defines primeCheck)
read lean/HCSMath/GoldbachFinite.lean  (defines goldbachCheck, twinPrimeCheck)
read lean/HCSMath.lean                 (root imports)
grep -n "^import" lean/HCSMath/GoldbachExtended*.lean
```

### 2.2 Python independent recomputation

Script: `verify_audit.py` (trial division, independent of Lean).

Key results:
- All 749 even numbers 4..1500 satisfy Goldbach (each is a sum of two primes).
- All 15 explicit decompositions claimed in docs verified correct:
  100=47+53, 200=3+197, 300=7+293, 400=3+397, 500=13+487, 600=7+593,
  700=17+683, 800=3+797, 900=13+887, 1000=3+997, 1100=3+1097,
  1200=7+1193, 1300=3+1297, 1400=19+1381, 1500=7+1493.
- 50 twin prime pairs with start ≤ 1500 found.
- P24 interval [1300,1400]: exactly (1301,1303), (1319,1321) — **MATCH**.
- P25 interval [1400,1500]: exactly (1427,1429), (1451,1453), (1481,1483), (1487,1489) — **MATCH**.

### 2.3 List extraction and comparison

Script: `extract_and_compare.py` — extracted every list literal from the Lean
theorems and compared against Python-computed expected values.

Results:
- `goldbach_even_1302_to_1400`: Lean list = expected (50 numbers, 1302..1400 step 2). **MATCH**.
- `twin_primes_1300_to_1400`: positive list [1301, 1319] = expected. Negative list (99 numbers) = expected. **MATCH**.
- `goldbach_even_1402_to_1500`: Lean list = expected (50 numbers, 1402..1500 step 2). **MATCH**.
- `twin_primes_1400_to_1500`: positive list [1427, 1451, 1481, 1487] = expected. Negative list (97 numbers) = expected. **MATCH**.

### 2.4 Coverage contiguity

Goldbach ranges across all 15 GoldbachExtended files:
(4,100), (102,200), (202,300), (302,400), (402,500), (502,600), (602,700),
(702,800), (802,900), (902,1000), (1002,1100), (1102,1200), (1202,1300),
(1302,1400), (1402,1500).

Result: **CONTIGUOUS** — all 749 even numbers 4..1500 covered exactly once. No gaps, no duplicates.

Twin prime ranges have gaps at [700,800] and [900,1000] (see §7, Discrepancy 2).

### 2.5 Forbidden-token grep

```
grep -rn "sorry" lean/ --include="*.lean"      → RC=1 (no matches)
grep -rn "admit" lean/ --include="*.lean"      → RC=1 (no matches)
grep -rn "native_decide" lean/ --include="*.lean" → RC=1 (no matches)
```

All clean.

### 2.6 WSL Lean 4.36.0 kernel/axiom check

Temporary export to `/tmp/qv1753-audit/` in WSL Ubuntu (does not touch
`/home/tim/hcsmath-current` or `E:/HCSMATHNEW/hcsmath-spike437`).
The Goldbach dependency chain (Wave14 → GoldbachFinite → … → GoldbachExtended1500)
has **no Mathlib imports** — pure core Lean.

Commands (in WSL):
```
LEAN_BIN=~/.elan/bin/lean
$LEAN_BIN --version   # Lean 4.36.0, x86_64-unknown-linux-gnu
# Compile each file in dependency order:
$LEAN_BIN -o HCSMath/<name>.olean -R /tmp/qv1753-audit HCSMath/<name>.lean
# Kernel check:
$LEAN_BIN -R /tmp/qv1753-audit HCSMath/GoldbachExtended1400.lean   # exit 0
$LEAN_BIN -R /tmp/qv1753-audit HCSMath/GoldbachExtended1500.lean   # exit 0
# Axiom audit:
$LEAN_BIN -R /tmp/qv1753-audit AxiomAudit.lean   # exit 0
```

Results:
- All 16 files in the dependency chain compiled successfully (exit 0 each).
- Kernel check: `GoldbachExtended1400.lean` exit 0, `GoldbachExtended1500.lean` exit 0.
- Axiom audit — all 6 theorems depend on **zero axioms**:
  - `HCSMath.goldbach_even_1302_to_1400` — no axioms
  - `HCSMath.goldbach_1400_explicit` — no axioms
  - `HCSMath.twin_primes_1300_to_1400` — no axioms
  - `HCSMath.goldbach_even_1402_to_1500` — no axioms
  - `HCSMath.goldbach_1500_explicit` — no axioms
  - `HCSMath.twin_primes_1400_to_1500` — no axioms

### 2.7 File hashes

```
sha256sum lean/HCSMath/GoldbachExtended1400.lean
  → 51328cb6e96f66b352a81f2f575037432bdad569b43c6abcba85d12f789cf9df
sha256sum lean/HCSMath/GoldbachExtended1500.lean
  → c04813d433a2575dc8a4cac41bf49e8668ef4af193d9eba75edf8c1b85ded316
```

The GoldbachExtended1500.lean hash **matches** the P25 receipt claim.

## 3. Mathematical findings

### 3.1 Definitions are correct

- `primeCheck` (Wave14): trial division — `n ≥ 2` and no `d ∈ [2, n-1]` divides `n`.
  Correct primality predicate for all `n`. (Checking up to `n-1` is more than
  necessary but sound.)
- `goldbachCheck` (GoldbachFinite): `∃ p ∈ [0,n], primeCheck p ∧ primeCheck (n-p)`.
  Correctly implements "n is sum of two primes" (handles p=q case, e.g. 4=2+2).
- `twinPrimeCheck` (GoldbachFinite): `primeCheck p ∧ primeCheck (p+2)`.
  Correct twin-prime predicate.

### 3.2 P24 propositions (GoldbachExtended1400.lean)

| Theorem | Statement | Python recomputation | Kernel check | Axioms |
|---|---|---|---|---|
| `goldbach_even_1302_to_1400` | All 50 even numbers 1302..1400 satisfy goldbachCheck | PASS | exit 0 | none |
| `goldbach_1400_explicit` | 1400 = 19 + 1381, both prime | PASS | exit 0 | none |
| `twin_primes_1300_to_1400` | Exhaustive: exactly (1301,1303), (1319,1321) in [1300,1400] | PASS | exit 0 | none |

### 3.3 P25 propositions (GoldbachExtended1500.lean)

| Theorem | Statement | Python recomputation | Kernel check | Axioms |
|---|---|---|---|---|
| `goldbach_even_1402_to_1500` | All 50 even numbers 1402..1500 satisfy goldbachCheck | PASS | exit 0 | none |
| `goldbach_1500_explicit` | 1500 = 7 + 1493, both prime | PASS | exit 0 | none |
| `twin_primes_1400_to_1500` | Exhaustive: exactly (1427,1429), (1451,1453), (1481,1483), (1487,1489) in [1400,1500] | PASS | exit 0 | none |

### 3.4 Full Goldbach coverage 4..1500

All 749 even numbers from 4 to 1500 are covered by the 15 GoldbachExtended files
with **contiguous, non-overlapping** ranges. Independent Python recomputation
confirms every one satisfies Goldbach. The full Goldbach conjecture remains **OPEN**.

## 4. Documentation consistency

| Document | P24 entry | P25 entry | Consistency |
|---|---|---|---|
| STATUS.md | ✅ 1302..1400, 1400=19+1381, twin (1301,1303)+(1319,1321) | ✅ 1402..1500, 1500=7+1493, twin (1427,1429),(1451,1453),(1481,1483),(1487,1489) | Consistent |
| VERIFIED_RESULTS.md | ✅ Same claims | ✅ Same claims | Consistent |
| RESEARCH_LOG.md | ✅ Same claims | ✅ Same claims | Consistent |
| SOLVED_PROBLEMS.md | ✅ Lists all files through 1500 | ✅ Lists all files through 1500 | Consistent |
| P25_receipt.md | N/A | ✅ Claims match; SHA-256 verified | Consistent |
| CORPUS_FREEZE_v35 | ✅ 3 declarations for 1400 file | ✅ 3 declarations for 1500 file | Consistent |

## 5. Import chain

```
GoldbachExtended1500 → GoldbachExtended1400 → GoldbachExtended1300 → … → GoldbachExtended
  → GoldbachFinite → Wave14 (no imports, core Lean only)
```

Root `lean/HCSMath.lean` imports both `GoldbachExtended1400` and `GoldbachExtended1500`.
No Mathlib dependencies in the Goldbach chain.

## 6. Forbidden tokens

No `sorry`, `admit`, or `native_decide` found in any project Lean file (all greps RC=1).

## 7. Discrepancies found

### Discrepancy 1 (minor — outside P24/P25 scope, in P13 documentation)

`lean/HCSMath/GoldbachExtended600.lean` docstring claims:
> "Twin prime pairs 500..600: (521,523), (569,571)."

Python recomputation finds **three** twin prime pairs with start in [500,600]:
(521,523), (569,571), **(599,601)**. The pair (599,601) is missing from the
docstring and from STATUS.md/VERIFIED_RESULTS.md P13 entries.

However: the Lean theorem `twin_primes_500_to_600` only asserts
`[521, 569].all twinPrimeCheck = true` — it does **not** claim exhaustiveness
(no negative list). The Lean proposition as stated is **TRUE**. The issue is
only in the docstring and documentation prose, which imply completeness.

**Impact**: Documentation overclaim, not a Lean proof error. Does not affect
P24/P25 correctness.

### Discrepancy 2 (documentation claim without Lean proof)

STATUS.md and VERIFIED_RESULTS.md claim:
- P17: "No twin primes in 700..800"
- P20: "No twin primes in 900..1000"

Python confirms both are mathematically correct (no twin primes in those ranges).
However, `GoldbachExtended800.lean` and `GoldbachExtended1000.lean` each contain
only 2 theorems (Goldbach only) — **no twin prime theorem exists** for these
intervals. The "no twin primes" claims are **not formally verified in Lean**.

**Impact**: Documentation claims without kernel-checked proofs. The claims happen
to be true (verified by Python) but do not meet the repo's `formally_verified`
standard for these specific intervals.

### Discrepancy 3 (twin prime coverage gaps)

Twin prime exhaustive interval checks exist for: [1,100], [100,200], [200,300],
[300,400], [400,500], [600,700], [800,900], [1000,1100], [1100,1200],
[1200,1300], [1300,1400], [1400,1500].

Gaps: [700,800] and [900,1000] have no twin prime theorems.
Additionally, [500,600] has a **non-exhaustive** theorem (positive list only).

**Impact**: Twin prime coverage through 1500 is not fully exhaustive in Lean,
though Python confirms no twin primes exist in the gaps.

## 8. Honesty and scope

- Full Goldbach conjecture: **OPEN** (not claimed as solved).
- Full twin prime conjecture: **OPEN** (not claimed as solved).
- All P24/P25 claims are finite interval checks only, correctly labeled as such
  in the Lean file headers, STATUS.md, VERIFIED_RESULTS.md, and SOLVED_PROBLEMS.md.
- No novelty claimed.
- `primeCheck` is the explicit trial-division predicate, not Mathlib `Nat.Prime`.
  For n ≤ 1500 the two agree (trial division is exact).

## 9. Audit conclusion

The exact finite propositions in `GoldbachExtended1400.lean` and
`GoldbachExtended1500.lean` are:

1. **Mathematically correct** — independently recomputed with Python.
2. **Kernel-checked** — accepted by Lean 4.36.0 kernel (WSL Ubuntu), exit 0.
3. **Axiom-free** — all 6 theorems depend on zero axioms.
4. **Free of forbidden tokens** — no `sorry`/`admit`/`native_decide`.
5. **Correctly stated** — all list literals match expected values exactly.
6. **Honestly scoped** — finite checks only, full conjectures remain OPEN.

The P24 and P25 finite propositions meet the repo's `formally_verified` standard
for the exact propositions stated.

## 10. PGP signature — PENDING

This report is an **unsigned draft**. The auditor cannot provide a PGP signature.
The signed-audit acceptance criterion for Q-V17-53 is therefore **pending**,
not met.

---

*Audit performed in isolated worktree at commit 96b20481fa2455ed43e2c00b765802048f8d7da2.
No edits made to Lean, src, web, scripts, tests, generated files, or publication artifacts.
No commits, pushes, tags, releases, or deployments performed.*
