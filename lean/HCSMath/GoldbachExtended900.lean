/-
  HCSMath.GoldbachExtended900 — Goldbach finite verification 802..900.

  FINITE CHECK only — full Goldbach conjecture remains OPEN.
  Source: Christian Goldbach, letter to Euler, 1742.
  `primeCheck` = trial division (agrees with `Nat.Prime` for n ≤ 900).
  No novelty claimed.
-/

import HCSMath.GoldbachExtended800

namespace HCSMath

set_option maxRecDepth 1000000

/-- All even numbers 802..900 satisfy Goldbach's conjecture. -/
theorem goldbach_even_802_to_900 :
    ([802, 804, 806, 808, 810, 812, 814, 816, 818, 820, 822, 824, 826,
      828, 830, 832, 834, 836, 838, 840, 842, 844, 846, 848, 850, 852,
      854, 856, 858, 860, 862, 864, 866, 868, 870, 872, 874, 876, 878,
      880, 882, 884, 886, 888, 890, 892, 894, 896, 898, 900] : List Nat).all
      goldbachCheck = true := by
  decide

/-- 900 = 13 + 887 (both prime). -/
theorem goldbach_900_explicit :
    primeCheck 13 = true ∧ primeCheck 887 = true ∧ 13 + 887 = 900 := by
  decide

/-- Twin prime pairs 800..900: (809,811), (821,823), (827,829), (857,859), (881,883). -/
theorem twin_primes_800_to_900 :
    ([809, 821, 827, 857, 881] : List Nat).all twinPrimeCheck = true := by
  decide

end HCSMath
