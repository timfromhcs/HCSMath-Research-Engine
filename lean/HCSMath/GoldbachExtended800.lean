/-
  HCSMath.GoldbachExtended800 — Goldbach finite verification 702..800.

  FINITE CHECK only — full Goldbach conjecture remains OPEN.
  Source: Christian Goldbach, letter to Euler, 1742.
  `primeCheck` = trial division (agrees with `Nat.Prime` for n ≤ 800).
  No novelty claimed.

  Note: Python recomputation found no twin prime pairs in range 700..800;
  this file contains no Lean twin-prime interval theorem.
-/

import HCSMath.GoldbachExtended700

namespace HCSMath

set_option maxRecDepth 1000000

/-- All even numbers 702..800 satisfy Goldbach's conjecture. -/
theorem goldbach_even_702_to_800 :
    ([702, 704, 706, 708, 710, 712, 714, 716, 718, 720, 722, 724, 726,
      728, 730, 732, 734, 736, 738, 740, 742, 744, 746, 748, 750, 752,
      754, 756, 758, 760, 762, 764, 766, 768, 770, 772, 774, 776, 778,
      780, 782, 784, 786, 788, 790, 792, 794, 796, 798, 800] : List Nat).all
      goldbachCheck = true := by
  decide

/-- 800 = 3 + 797 (both prime). -/
theorem goldbach_800_explicit :
    primeCheck 3 = true ∧ primeCheck 797 = true ∧ 3 + 797 = 800 := by
  decide

end HCSMath
