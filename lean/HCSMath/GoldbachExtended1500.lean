/-
  HCSMath.GoldbachExtended1500 — Goldbach finite verification 1402..1500.

  FINITE CHECK only — full Goldbach conjecture remains OPEN.
  Source: Christian Goldbach, letter to Euler, 1742.
  `primeCheck` = trial division (agrees with `Nat.Prime` for n ≤ 1500).
  No novelty claimed.
-/

import HCSMath.GoldbachExtended1400

namespace HCSMath

set_option maxRecDepth 1000000

/-- All even numbers 1402..1500 satisfy Goldbach's conjecture. -/
theorem goldbach_even_1402_to_1500 :
    ([1402, 1404, 1406, 1408, 1410, 1412, 1414, 1416, 1418, 1420,
      1422, 1424, 1426, 1428, 1430, 1432, 1434, 1436, 1438, 1440,
      1442, 1444, 1446, 1448, 1450, 1452, 1454, 1456, 1458, 1460,
      1462, 1464, 1466, 1468, 1470, 1472, 1474, 1476, 1478, 1480,
      1482, 1484, 1486, 1488, 1490, 1492, 1494, 1496, 1498, 1500] : List Nat).all
      goldbachCheck = true := by
  decide

/-- 1500 = 7 + 1493 (both prime). -/
theorem goldbach_1500_explicit :
    primeCheck 7 = true ∧ primeCheck 1493 = true ∧ 7 + 1493 = 1500 := by
  decide

/-- Twin prime pairs with starts in 1400..1500: exactly (1427,1429),
    (1451,1453), (1481,1483), (1487,1489). Exhaustive: 1427, 1451, 1481, 1487
    are twin-prime starts, and every other number in 1400..1500 is not a
    twin-prime start. -/
theorem twin_primes_1400_to_1500 :
    ([1427, 1451, 1481, 1487] : List Nat).all twinPrimeCheck = true ∧
    ([1400, 1401, 1402, 1403, 1404, 1405, 1406, 1407, 1408, 1409, 1410, 1411,
      1412, 1413, 1414, 1415, 1416, 1417, 1418, 1419, 1420, 1421, 1422, 1423,
      1424, 1425, 1426, 1428, 1429, 1430, 1431, 1432, 1433, 1434, 1435, 1436,
      1437, 1438, 1439, 1440, 1441, 1442, 1443, 1444, 1445, 1446, 1447, 1448,
      1449, 1450, 1452, 1453, 1454, 1455, 1456, 1457, 1458, 1459, 1460, 1461,
      1462, 1463, 1464, 1465, 1466, 1467, 1468, 1469, 1470, 1471, 1472, 1473,
      1474, 1475, 1476, 1477, 1478, 1479, 1480, 1482, 1483, 1484, 1485, 1486,
      1488, 1489, 1490, 1491, 1492, 1493, 1494, 1495, 1496, 1497, 1498, 1499,
      1500] : List Nat).all (fun p => !twinPrimeCheck p) = true := by
  decide

end HCSMath
