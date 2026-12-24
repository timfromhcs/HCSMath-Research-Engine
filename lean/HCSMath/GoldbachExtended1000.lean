/-
  HCSMath.GoldbachExtended1000 — Goldbach finite verification 902..1000.

  FINITE CHECK only — full Goldbach conjecture remains OPEN.
  Source: Christian Goldbach, letter to Euler, 1742.
  `primeCheck` = trial division (agrees with `Nat.Prime` for n ≤ 1000).
  No novelty claimed.

  Note: Python recomputation found no twin prime pairs in range 900..1000;
  this file contains no Lean twin-prime interval theorem.
-/

import HCSMath.GoldbachExtended900

namespace HCSMath

set_option maxRecDepth 1000000

/-- All even numbers 902..1000 satisfy Goldbach's conjecture. -/
theorem goldbach_even_902_to_1000 :
    ([902, 904, 906, 908, 910, 912, 914, 916, 918, 920, 922, 924, 926,
      928, 930, 932, 934, 936, 938, 940, 942, 944, 946, 948, 950, 952,
      954, 956, 958, 960, 962, 964, 966, 968, 970, 972, 974, 976, 978,
      980, 982, 984, 986, 988, 990, 992, 994, 996, 998, 1000] : List Nat).all
      goldbachCheck = true := by
  decide

/-- 1000 = 3 + 997 (both prime). -/
theorem goldbach_1000_explicit :
    primeCheck 3 = true ∧ primeCheck 997 = true ∧ 3 + 997 = 1000 := by
  decide

end HCSMath
