/-
  HCSMath.GoldbachExtended1400 — Goldbach finite verification 1302..1400.

  FINITE CHECK only — full Goldbach conjecture remains OPEN.
  Source: Christian Goldbach, letter to Euler, 1742.
  `primeCheck` = trial division (agrees with `Nat.Prime` for n ≤ 1400).
  No novelty claimed.
-/

import HCSMath.GoldbachExtended1300

namespace HCSMath

set_option maxRecDepth 1000000

/-- All even numbers 1302..1400 satisfy Goldbach's conjecture. -/
theorem goldbach_even_1302_to_1400 :
    ([1302, 1304, 1306, 1308, 1310, 1312, 1314, 1316, 1318, 1320, 1322, 1324,
      1326, 1328, 1330, 1332, 1334, 1336, 1338, 1340, 1342, 1344, 1346, 1348,
      1350, 1352, 1354, 1356, 1358, 1360, 1362, 1364, 1366, 1368, 1370, 1372,
      1374, 1376, 1378, 1380, 1382, 1384, 1386, 1388, 1390, 1392, 1394, 1396,
      1398, 1400] : List Nat).all
      goldbachCheck = true := by
  decide

/-- 1400 = 19 + 1381 (both prime). -/
theorem goldbach_1400_explicit :
    primeCheck 19 = true ∧ primeCheck 1381 = true ∧ 19 + 1381 = 1400 := by
  decide

/-- Twin prime pairs with starts in 1300..1400: exactly (1301,1303) and
    (1319,1321). Exhaustive: 1301 and 1319 are twin-prime starts, and every
    other number in 1300..1400 is not a twin-prime start. -/
theorem twin_primes_1300_to_1400 :
    ([1301, 1319] : List Nat).all twinPrimeCheck = true ∧
    ([1300, 1302, 1303, 1304, 1305, 1306, 1307, 1308, 1309, 1310, 1311, 1312,
      1313, 1314, 1315, 1316, 1317, 1318, 1320, 1321, 1322, 1323, 1324, 1325,
      1326, 1327, 1328, 1329, 1330, 1331, 1332, 1333, 1334, 1335, 1336, 1337,
      1338, 1339, 1340, 1341, 1342, 1343, 1344, 1345, 1346, 1347, 1348, 1349,
      1350, 1351, 1352, 1353, 1354, 1355, 1356, 1357, 1358, 1359, 1360, 1361,
      1362, 1363, 1364, 1365, 1366, 1367, 1368, 1369, 1370, 1371, 1372, 1373,
      1374, 1375, 1376, 1377, 1378, 1379, 1380, 1381, 1382, 1383, 1384, 1385,
      1386, 1387, 1388, 1389, 1390, 1391, 1392, 1393, 1394, 1395, 1396, 1397,
      1398, 1399, 1400] : List Nat).all (fun p => !twinPrimeCheck p) = true := by
  decide

end HCSMath
