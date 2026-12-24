# P25 Receipt — Goldbach finite verification 1402..1500 + twin primes 1400..1500 (2026-12-24)

## Summary

P25 extends the finite Goldbach/twin-prime verification pattern to even numbers
1402..1500 and twin-prime starts 1400..1500. A new Lean file
`lean/HCSMath/GoldbachExtended1500.lean` was created in the same style as the
earlier `GoldbachExtended*.lean` files, with three exhaustive `decide`-proved
theorems. The root module `lean/HCSMath.lean` was updated with the new import.
All three theorems are kernel-checked (Lean 4.36.0, WSL Ubuntu) and depend on
zero axioms.

**Result: `formally_verified`** — the exact finite propositions stated in
`lean/HCSMath/GoldbachExtended1500.lean` are accepted by the Lean kernel with
no `sorry`/`admit`/`native_decide` and no axioms. No claims beyond those exact
finite propositions are made. The full Goldbach conjecture and the twin prime
conjecture remain OPEN.

## Base commit

`7f26e3136796affab161828f5116d8f19ca39f69` (P24 + parallel GUI/CLI and Vercel
web UX integration), on new branch `vibe/p25-goldbach-1500` in a dedicated
worktree at
`C:/Users/hcsme/.vibe/worktrees/HCSMath-Research-Engine-b896e29f6401/p25-goldbach-1500`.

## Coordinator integration

The sub-session worked from `7f26e31`. The coordinator applied the same three
files on top of `e88200067e9a8c9651bfd471f2654e4799946d70` (README freshness
gate + parity matrix), then regenerated freeze v35 and the derived artifacts.
The final integrated commit is recorded by Git and CI; no release is implied.

## Steps Completed

### Step 1: Read existing pattern files
- Read `lean/HCSMath/GoldbachExtended1400.lean` (P24, range 1302..1400)
- Read `lean/HCSMath/GoldbachExtended1300.lean`, `GoldbachExtended.lean`,
  `GoldbachFinite.lean`, `Wave14.lean` (definitions of `primeCheck`,
  `goldbachCheck`, `twinPrimeCheck`)
- Read `lean/HCSMath.lean` (root import list)

### Step 2: Independent Python arithmetic verification
Script `verify_p25.py` (trial division) confirmed:
- All 50 even numbers 1402..1500 satisfy Goldbach (each has a prime pair
  summing to it). Example: 1500 = 7 + 1493 (both prime).
- Twin-prime starts in 1400..1500: exactly **1427, 1451, 1481, 1487**
  (pairs (1427,1429), (1451,1453), (1481,1483), (1487,1489)).
- The other 97 numbers in 1400..1500 are not twin-prime starts.

### Step 3: Created `lean/HCSMath/GoldbachExtended1500.lean`
Three theorems, all proved by `decide`:
1. `goldbach_even_1402_to_1500` — all 50 even numbers 1402..1500 satisfy
   `goldbachCheck = true`.
2. `goldbach_1500_explicit` — `primeCheck 7 = true ∧ primeCheck 1493 = true
   ∧ 7 + 1493 = 1500`.
3. `twin_primes_1400_to_1500` — exhaustive: `[1427, 1451, 1481, 1487]` all
   satisfy `twinPrimeCheck`, and the other 97 numbers in 1400..1500 all satisfy
   `!twinPrimeCheck`.

### Step 4: Added import to `lean/HCSMath.lean`
Appended `import HCSMath.GoldbachExtended1500` after
`import HCSMath.GoldbachExtended1400`.

### Step 5: Kernel check via WSL Ubuntu (Lean 4.36.0)
- Separate WSL working directory `/home/tim/p25-goldbach-1500/` (does not
  touch the active audit at `/home/tim/hcsmath-qv1724-wsl`).
- Compiled the dependency chain (`Wave14` → `GoldbachFinite` →
  `GoldbachExtended` → … → `GoldbachExtended1400`) producing oleans with
  `lean -o`, then type-checked the new file:
  - Command: `cd /home/tim/p25-goldbach-1500/lean && LEAN_PATH=.olean ~/.elan/bin/lean HCSMath/GoldbachExtended1500.lean`
  - Result: **exit 0**, 28s. No errors.
- Axiom audit (`#print axioms` on each theorem):
  - `HCSMath.goldbach_even_1402_to_1500` does not depend on any axioms
  - `HCSMath.goldbach_1500_explicit` does not depend on any axioms
  - `HCSMath.twin_primes_1400_to_1500` does not depend on any axioms

### Step 6: Forbidden-token checks (project Lean files only)
- `grep -r "sorry" lean/ --include="*.lean"` → no matches (RC 1)
- `grep -r "admit" lean/ --include="*.lean"` → no matches (RC 1)
- `grep -r "native_decide" lean/ --include="*.lean"` → no matches (RC 1)

## Status

| Item | Status |
|---|---|
| Pattern files read | ✅ Done |
| Python arithmetic verification | ✅ Done (all 50 even numbers pass; 4 twin-prime starts) |
| `lean/HCSMath/GoldbachExtended1500.lean` created | ✅ Done (3 theorems, `decide`) |
| Root import added to `lean/HCSMath.lean` | ✅ Done |
| Kernel check via WSL (Lean 4.36.0) | ✅ exit 0 (28s) |
| Axiom audit (3 theorems) | ✅ 0 axioms each |
| Forbidden-token grep (sorry/admit/native_decide) | ✅ clean |
| Receipt | ✅ This file |

## Scope and honesty notes

- **FINITE CHECK only.** These are exhaustive verifications for the specific
  finite ranges stated. The full Goldbach conjecture (every even integer > 2
  is a sum of two primes) and the twin prime conjecture (infinitely many twin
  primes) remain **OPEN**. No novelty is claimed.
- `primeCheck` is the explicit trial-division predicate from `Wave14`, not
  Mathlib `Nat.Prime`. For n ≤ 1500 the two agree (trial division is exact).
- Source statement: Christian Goldbach, letter to Leonhard Euler, 1742.
- Per AGENTS.md hard rules: no `sorry`/`admit`, no `native_decide`, no claims
  beyond the exact finite propositions proved.

## Files changed (integrated by coordinator)

- **New:** `lean/HCSMath/GoldbachExtended1500.lean`
  SHA-256: `c04813d433a2575dc8a4cac41bf49e8668ef4af193d9eba75edf8c1b85ded316`
- **Modified:** `lean/HCSMath.lean` (one import line appended)
- **New:** `research/P25_receipt.md` (this file)

The original sub-session did not commit, push, tag, or release. The coordinator
integrated these files on top of `e88200067e9a8c9651bfd471f2654e4799946d70`,
regenerated freeze v35 and derived artifacts, and ran the final WSL kernel/axiom
check plus the full Python suite (`657 passed, 4 skipped, 181 subtests`).
Final commit and CI are tracked separately; no release is implied. No other
repository was edited; `E:/HCSMATHNEW/hcsmath-spike437` was not accessed.
