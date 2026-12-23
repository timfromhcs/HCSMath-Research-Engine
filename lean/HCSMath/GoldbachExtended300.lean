/-
  HCSMath.GoldbachExtended300 — Goldbach finite verification 202..300.

  IMPORTANT SCOPE: This file extends the finite verification of the
  Goldbach conjecture from even numbers 4..200 (see GoldbachFinite.lean
  and GoldbachExtended.lean) to even numbers 202..300. This is a
  FINITE CHECK, not a proof of the full Goldbach conjecture (OPEN).

  Statement fidelity (per AGENTS.md rule 8):
  - Goldbach's strong conjecture: every even integer greater than 2
    can be expressed as the sum of two prime numbers.
  - Source: Christian Goldbach, letter to Leonhard Euler, 1742.
  - This file verifies the conjecture for even numbers 202, 204, ..., 300.
  - `primeCheck` is an explicit trial-division predicate (from Wave14).
    For numbers ≤ 300, trial division and `Nat.Prime` agree.
  - No novelty claimed. Finite verification of a known open conjecture.
-/

import HCSMath.GoldbachExtended

namespace HCSMath

set_option maxRecDepth 1000000

/-- All even numbers from 202 to 300 satisfy Goldbach's conjecture.
    Finite check: 50 even numbers, each verified by `decide`.
    Uses `goldbachCheck` from GoldbachFinite. -/
theorem goldbach_even_202_to_300 :
    ([202, 204, 206, 208, 210, 212, 214, 216, 218, 220, 222, 224, 226,
      228, 230, 232, 234, 236, 238, 240, 242, 244, 246, 248, 250, 252,
      254, 256, 258, 260, 262, 264, 266, 268, 270, 272, 274, 276, 278,
      280, 282, 284, 286, 288, 290, 292, 294, 296, 298, 300] : List Nat).all
      goldbachCheck = true := by
  decide

/-- Specific example: 300 = 7 + 293 (both prime). -/
theorem goldbach_300_explicit :
    primeCheck 7 = true ∧ primeCheck 293 = true ∧ 7 + 293 = 300 := by
  decide

/-- Twin prime pairs in range 200..300: (211,213)? No, 213=3×71.
    Actual pairs: (227,229), (239,241), (269,271), (281,283).
    Uses `twinPrimeCheck` from GoldbachFinite. -/
theorem twin_primes_200_to_300 :
    ([227, 239, 269, 281] : List Nat).all twinPrimeCheck = true := by
  decide

end HCSMath
