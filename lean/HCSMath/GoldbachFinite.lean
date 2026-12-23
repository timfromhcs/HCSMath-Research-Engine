/-
  HCSMath.GoldbachFinite — Goldbach conjecture finite verification.

  IMPORTANT SCOPE: This file verifies the Goldbach conjecture for all
  even numbers from 4 to 100. This is a FINITE CHECK, not a proof of
  the full Goldbach conjecture (which states: every even integer > 2
  is the sum of two primes). The full conjecture remains OPEN.

  Statement fidelity (per AGENTS.md rule 8):
  - Goldbach's strong conjecture: every even integer greater than 2
    can be expressed as the sum of two prime numbers.
  - Source: Christian Goldbach, letter to Leonhard Euler, 1742.
  - This file verifies the conjecture for even numbers 4, 6, 8, ..., 100.
  - `primeCheck` is an explicit trial-division predicate (from Wave14),
    not Mathlib `Nat.Prime`. Statement fidelity note: for numbers ≤ 100,
    trial division and `Nat.Prime` agree.
  - No novelty claimed. Finite verification of a known open conjecture.
-/

import HCSMath.Wave14

namespace HCSMath

/-- Goldbach verification for a single even number n:
    there exist primes p, q such that p + q = n. -/
def goldbachCheck (n : Nat) : Bool :=
  (List.range (n + 1)).any
    (fun p => primeCheck p && primeCheck (n - p))

/-- All even numbers from 4 to 100 satisfy Goldbach's conjecture.
    Finite check: 49 even numbers, each verified by `decide`. -/
theorem goldbach_even_4_to_100 :
    ([4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34, 36, 38,
      40, 42, 44, 46, 48, 50, 52, 54, 56, 58, 60, 62, 64, 66, 68, 70, 72,
      74, 76, 78, 80, 82, 84, 86, 88, 90, 92, 94, 96, 98, 100] : List Nat).all
      goldbachCheck = true := by
  decide

/-- Specific example: 100 = 47 + 53 (both prime). -/
theorem goldbach_100_explicit :
    primeCheck 47 = true ∧ primeCheck 53 = true ∧ 47 + 53 = 100 := by
  decide

/-- Twin prime pairs up to 100: (3,5), (5,7), (11,13), (17,19), (29,31),
    (41,43), (59,61), (71,73). -/
def twinPrimeCheck (p : Nat) : Bool :=
  primeCheck p && primeCheck (p + 2)

/-- All twin prime pairs (p, p+2) with p ≤ 97 are correctly identified. -/
theorem twin_primes_up_to_100 :
    ([3, 5, 11, 17, 29, 41, 59, 71] : List Nat).all twinPrimeCheck = true ∧
    ([4, 6, 7, 8, 9, 10, 12, 13, 14, 15, 16, 18, 19, 20, 21, 22, 23, 24,
      25, 26, 27, 28, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 42, 43,
      44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 60, 61,
      62, 63, 64, 65, 66, 67, 68, 69, 70, 72, 73, 74, 75, 76, 77, 78, 79,
      80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96,
      97] : List Nat).all (fun p => !twinPrimeCheck p) = true := by
  decide

/-- Collatz orbit of 27 reaches 1 within 120 steps (extends Wave14). -/
theorem collatz_reach_27_extends :
    collatzReach 120 27 = true := by
  decide

end HCSMath
