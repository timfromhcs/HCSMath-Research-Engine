/-
  HCSMath.GoldbachExtended — Goldbach conjecture finite verification 102..200.

  IMPORTANT SCOPE: This file extends the finite verification of the
  Goldbach conjecture from even numbers 4..100 (see GoldbachFinite.lean)
  to even numbers 102..200. This is a FINITE CHECK, not a proof of the
  full Goldbach conjecture (which remains OPEN).

  Statement fidelity (per AGENTS.md rule 8):
  - Goldbach's strong conjecture: every even integer greater than 2
    can be expressed as the sum of two prime numbers.
  - Source: Christian Goldbach, letter to Leonhard Euler, 1742.
  - This file verifies the conjecture for even numbers 102, 104, ..., 200.
  - `primeCheck` is an explicit trial-division predicate (from Wave14),
    not Mathlib `Nat.Prime`. For numbers ≤ 200, trial division and
    `Nat.Prime` agree.
  - No novelty claimed. Finite verification of a known open conjecture.
-/

import HCSMath.GoldbachFinite

namespace HCSMath

set_option maxRecDepth 1000000

/-- All even numbers from 102 to 200 satisfy Goldbach's conjecture.
    Finite check: 50 even numbers, each verified by `decide`.
    Uses `goldbachCheck` from GoldbachFinite. -/
theorem goldbach_even_102_to_200 :
    ([102, 104, 106, 108, 110, 112, 114, 116, 118, 120, 122, 124, 126,
      128, 130, 132, 134, 136, 138, 140, 142, 144, 146, 148, 150, 152,
      154, 156, 158, 160, 162, 164, 166, 168, 170, 172, 174, 176, 178,
      180, 182, 184, 186, 188, 190, 192, 194, 196, 198, 200] : List Nat).all
      goldbachCheck = true := by
  decide

/-- Specific example: 200 = 3 + 197 (both prime). -/
theorem goldbach_200_explicit :
    primeCheck 3 = true ∧ primeCheck 197 = true ∧ 3 + 197 = 200 := by
  decide

/-- Twin prime pairs in range 100..200: (101,103), (107,109), (137,139),
    (149,151), (179,181), (191,193), (197,199).
    Uses `twinPrimeCheck` from GoldbachFinite. -/
theorem twin_primes_100_to_200 :
    ([101, 107, 137, 149, 179, 191, 197] : List Nat).all twinPrimeCheck = true := by
  decide

end HCSMath
