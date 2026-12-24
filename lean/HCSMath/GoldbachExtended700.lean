/-
  HCSMath.GoldbachExtended700 — Goldbach finite verification 602..700.

  FINITE CHECK only — full Goldbach conjecture remains OPEN.
  Source: Christian Goldbach, letter to Euler, 1742.
  `primeCheck` = trial division (agrees with `Nat.Prime` for n ≤ 700).
  No novelty claimed.
-/

import HCSMath.GoldbachExtended600

namespace HCSMath

set_option maxRecDepth 1000000

/-- All even numbers 602..700 satisfy Goldbach's conjecture. -/
theorem goldbach_even_602_to_700 :
    ([602, 604, 606, 608, 610, 612, 614, 616, 618, 620, 622, 624, 626,
      628, 630, 632, 634, 636, 638, 640, 642, 644, 646, 648, 650, 652,
      654, 656, 658, 660, 662, 664, 666, 668, 670, 672, 674, 676, 678,
      680, 682, 684, 686, 688, 690, 692, 694, 696, 698, 700] : List Nat).all
      goldbachCheck = true := by
  decide

/-- 700 = 17 + 683 (both prime). -/
theorem goldbach_700_explicit :
    primeCheck 17 = true ∧ primeCheck 683 = true ∧ 17 + 683 = 700 := by
  decide

/-- Twin prime pairs 600..700: (617,619), (641,643), (659,661). -/
theorem twin_primes_600_to_700 :
    ([617, 641, 659] : List Nat).all twinPrimeCheck = true := by
  decide

end HCSMath
