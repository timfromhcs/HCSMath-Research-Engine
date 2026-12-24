/-
  HCSMath.GoldbachExtended1300 — Goldbach finite verification 1202..1300.

  FINITE CHECK only — full Goldbach conjecture remains OPEN.
  Source: Christian Goldbach, letter to Euler, 1742.
  `primeCheck` = trial division (agrees with `Nat.Prime` for n ≤ 1300).
  No novelty claimed.
-/

import HCSMath.GoldbachExtended1200

namespace HCSMath

set_option maxRecDepth 1000000

/-- All even numbers 1202..1300 satisfy Goldbach's conjecture. -/
theorem goldbach_even_1202_to_1300 :
    ([1202, 1204, 1206, 1208, 1210, 1212, 1214, 1216, 1218, 1220, 1222, 1224,
      1226, 1228, 1230, 1232, 1234, 1236, 1238, 1240, 1242, 1244, 1246, 1248,
      1250, 1252, 1254, 1256, 1258, 1260, 1262, 1264, 1266, 1268, 1270, 1272,
      1274, 1276, 1278, 1280, 1282, 1284, 1286, 1288, 1290, 1292, 1294, 1296,
      1298, 1300] : List Nat).all
      goldbachCheck = true := by
  decide

/-- 1300 = 3 + 1297 (both prime). -/
theorem goldbach_1300_explicit :
    primeCheck 3 = true ∧ primeCheck 1297 = true ∧ 3 + 1297 = 1300 := by
  decide

/-- Twin prime pairs 1200..1300: (1229,1231), (1277,1279), (1289,1291). -/
theorem twin_primes_1200_to_1300 :
    ([1229, 1277, 1289] : List Nat).all twinPrimeCheck = true := by
  decide

end HCSMath
