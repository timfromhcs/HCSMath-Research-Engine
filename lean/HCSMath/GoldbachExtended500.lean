/-
  HCSMath.GoldbachExtended500 — Goldbach finite verification 402..500.

  IMPORTANT SCOPE: Extends finite verification of the Goldbach conjecture
  from 4..400 to 402..500. FINITE CHECK only — full conjecture remains OPEN.

  Source: Christian Goldbach, letter to Leonhard Euler, 1742.
  `primeCheck` = explicit trial division (agrees with `Nat.Prime` for n ≤ 500).
  No novelty claimed.
-/

import HCSMath.GoldbachExtended400

namespace HCSMath

set_option maxRecDepth 1000000

/-- All even numbers from 402 to 500 satisfy Goldbach's conjecture. -/
theorem goldbach_even_402_to_500 :
    ([402, 404, 406, 408, 410, 412, 414, 416, 418, 420, 422, 424, 426,
      428, 430, 432, 434, 436, 438, 440, 442, 444, 446, 448, 450, 452,
      454, 456, 458, 460, 462, 464, 466, 468, 470, 472, 474, 476, 478,
      480, 482, 484, 486, 488, 490, 492, 494, 496, 498, 500] : List Nat).all
      goldbachCheck = true := by
  decide

/-- Specific example: 500 = 13 + 487 (both prime). -/
theorem goldbach_500_explicit :
    primeCheck 13 = true ∧ primeCheck 487 = true ∧ 13 + 487 = 500 := by
  decide

/-- Twin prime pairs in range 400..500: (419,421), (431,433), (461,463).
    Uses `twinPrimeCheck` from GoldbachFinite. -/
theorem twin_primes_400_to_500 :
    ([419, 431, 461] : List Nat).all twinPrimeCheck = true := by
  decide

end HCSMath
