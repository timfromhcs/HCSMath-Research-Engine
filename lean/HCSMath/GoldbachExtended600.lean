/-
  HCSMath.GoldbachExtended600 — Goldbach finite verification 502..600.

  FINITE CHECK only — full Goldbach conjecture remains OPEN.
  Source: Christian Goldbach, letter to Euler, 1742.
  `primeCheck` = trial division (agrees with `Nat.Prime` for n ≤ 600).
  No novelty claimed.
-/

import HCSMath.GoldbachExtended500

namespace HCSMath

set_option maxRecDepth 1000000

/-- All even numbers 502..600 satisfy Goldbach's conjecture. -/
theorem goldbach_even_502_to_600 :
    ([502, 504, 506, 508, 510, 512, 514, 516, 518, 520, 522, 524, 526,
      528, 530, 532, 534, 536, 538, 540, 542, 544, 546, 548, 550, 552,
      554, 556, 558, 560, 562, 564, 566, 568, 570, 572, 574, 576, 578,
      580, 582, 584, 586, 588, 590, 592, 594, 596, 598, 600] : List Nat).all
      goldbachCheck = true := by
  decide

/-- 600 = 7 + 593 (both prime). -/
theorem goldbach_600_explicit :
    primeCheck 7 = true ∧ primeCheck 593 = true ∧ 7 + 593 = 600 := by
  decide

/-- Non-exhaustive positive twin-prime witnesses in 500..600: (521,523), (569,571).
    This theorem does not classify the interval; (599,601) is also a twin-prime pair. -/
theorem twin_primes_500_to_600 :
    ([521, 569] : List Nat).all twinPrimeCheck = true := by
  decide

end HCSMath
