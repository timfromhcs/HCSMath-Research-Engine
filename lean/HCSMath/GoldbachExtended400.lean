/-
  HCSMath.GoldbachExtended400 — Goldbach finite verification 302..400.

  IMPORTANT SCOPE: This file extends the finite verification of the
  Goldbach conjecture from even numbers 4..300 (see GoldbachFinite.lean,
  GoldbachExtended.lean, GoldbachExtended300.lean) to even numbers
  302..400. This is a FINITE CHECK, not a proof of the full Goldbach
  conjecture (OPEN).

  Statement fidelity (per AGENTS.md rule 8):
  - Goldbach's strong conjecture: every even integer greater than 2
    can be expressed as the sum of two prime numbers.
  - Source: Christian Goldbach, letter to Leonhard Euler, 1742.
  - This file verifies the conjecture for even numbers 302, 304, ..., 400.
  - `primeCheck` is an explicit trial-division predicate (from Wave14).
    For numbers ≤ 400, trial division and `Nat.Prime` agree.
  - No novelty claimed. Finite verification of a known open conjecture.
-/

import HCSMath.GoldbachExtended300

namespace HCSMath

set_option maxRecDepth 1000000

/-- All even numbers from 302 to 400 satisfy Goldbach's conjecture.
    Finite check: 50 even numbers, each verified by `decide`.
    Uses `goldbachCheck` from GoldbachFinite. -/
theorem goldbach_even_302_to_400 :
    ([302, 304, 306, 308, 310, 312, 314, 316, 318, 320, 322, 324, 326,
      328, 330, 332, 334, 336, 338, 340, 342, 344, 346, 348, 350, 352,
      354, 356, 358, 360, 362, 364, 366, 368, 370, 372, 374, 376, 378,
      380, 382, 384, 386, 388, 390, 392, 394, 396, 398, 400] : List Nat).all
      goldbachCheck = true := by
  decide

/-- Specific example: 400 = 23 + 377? No — 400 = 3 + 397 (both prime). -/
theorem goldbach_400_explicit :
    primeCheck 3 = true ∧ primeCheck 397 = true ∧ 3 + 397 = 400 := by
  decide

/-- Twin prime pairs in range 300..400: (311,313), (347,349).
    Uses `twinPrimeCheck` from GoldbachFinite. -/
theorem twin_primes_300_to_400 :
    ([311, 347] : List Nat).all twinPrimeCheck = true := by
  decide

end HCSMath
