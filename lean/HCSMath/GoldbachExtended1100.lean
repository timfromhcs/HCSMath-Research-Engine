/-
  HCSMath.GoldbachExtended1100 — Goldbach finite verification 1002..1100.

  FINITE CHECK only — full Goldbach conjecture remains OPEN.
  Source: Christian Goldbach, letter to Euler, 1742.
  `primeCheck` = trial division (agrees with `Nat.Prime` for n ≤ 1100).
  No novelty claimed.
-/

import HCSMath.GoldbachExtended1000

namespace HCSMath

set_option maxRecDepth 1000000

/-- All even numbers 1002..1100 satisfy Goldbach's conjecture. -/
theorem goldbach_even_1002_to_1100 :
    ([1002, 1004, 1006, 1008, 1010, 1012, 1014, 1016, 1018, 1020, 1022, 1024,
      1026, 1028, 1030, 1032, 1034, 1036, 1038, 1040, 1042, 1044, 1046, 1048,
      1050, 1052, 1054, 1056, 1058, 1060, 1062, 1064, 1066, 1068, 1070, 1072,
      1074, 1076, 1078, 1080, 1082, 1084, 1086, 1088, 1090, 1092, 1094, 1096,
      1098, 1100] : List Nat).all
      goldbachCheck = true := by
  decide

/-- 1100 = 3 + 1097 (both prime). -/
theorem goldbach_1100_explicit :
    primeCheck 3 = true ∧ primeCheck 1097 = true ∧ 3 + 1097 = 1100 := by
  decide

/-- Twin prime pairs 1000..1100: (1019,1021), (1031,1033), (1049,1051),
    (1061,1063), (1091,1093). -/
theorem twin_primes_1000_to_1100 :
    ([1019, 1031, 1049, 1061, 1091] : List Nat).all twinPrimeCheck = true := by
  decide

end HCSMath
