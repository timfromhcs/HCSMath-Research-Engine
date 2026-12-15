/-
  HCSMath.Wave14 — big-problem partial lemmas + reachable lemmas.

  IMPORTANT SCOPE: Collatz, Goldbach, Twin Prime and Beal below are
  exact finite/step sub-statements only. They do NOT solve those
  open/claimed problems. `primeCheck` is our explicit trial-division
  predicate, not Mathlib `Nat.Prime`; statement fidelity notes are in
  docs/proofs/WAVE14_EXPLAINED.md. No novelty claimed.
  Check standalone: lean lean/HCSMath/Wave14.lean
-/

namespace HCSMath

/-- Collatz step, exactly as stated in research/BIG_PROBLEMS_2026-12-15.md. -/
def collatzStep (n : Nat) : Nat :=
  if n % 2 = 0 then n / 2 else 3 * n + 1

/-- Bounded reachability of 1 within `fuel` Collatz steps. -/
def collatzReach : Nat → Nat → Bool
  | 0, n => n == 1
  | fuel + 1, n => (n == 1) || collatzReach fuel (collatzStep n)

/-- Explicit trial-division prime check (our predicate, not Nat.Prime). -/
def primeCheck (n : Nat) : Bool :=
  decide (2 ≤ n) &&
    (List.range n).all (fun d => decide (d < 2) || decide (n % d ≠ 0))

theorem collatz_even_step_wave14 (n : Nat) : collatzStep (2 * n) = n := by
  simp [collatzStep]

theorem collatz_odd_step_wave14 (n : Nat) :
    collatzStep (2 * n + 1) = 3 * (2 * n + 1) + 1 := by
  simp [collatzStep]

theorem collatz_reach_27_wave14 : collatzReach 120 27 = true := by
  decide

theorem goldbach_100_wave14 :
    primeCheck 47 = true ∧ primeCheck 53 = true ∧ 47 + 53 = 100 := by
  decide

theorem goldbach_even_4_to_20_wave14 :
    ([4, 6, 8, 10, 12, 14, 16, 18, 20] : List Nat).all
      (fun n => (List.range (n + 1)).any
        (fun p => primeCheck p && primeCheck (n - p))) = true := by
  decide

theorem twin_prime_11_13_wave14 :
    primeCheck 11 = true ∧ primeCheck 13 = true ∧ 13 - 11 = 2 := by
  decide

theorem beal_example_wave14 :
    3 ^ 3 + 6 ^ 3 = 3 ^ 5 ∧ 3 ∣ 3 ∧ 3 ∣ 6 ∧ primeCheck 3 = true := by
  decide

theorem primeCheck_ge_two_wave14 {n : Nat} (h : primeCheck n = true) :
    2 ≤ n := by
  simp [primeCheck] at h
  exact h.1

theorem abc_example_wave14 : Nat.gcd 1 8 = 1 ∧ 1 + 8 = 9 := by
  decide

theorem arithmetic_progression_example_wave14 :
    5 - 3 = 2 ∧ 7 - 5 = 2 ∧ 9 - 7 = 2 := by
  decide

theorem int_sq_nonneg_wave14 (a : Int) : 0 ≤ a * a := by
  rcases Int.le_total 0 a with h | h
  · exact Int.mul_nonneg h h
  · have h2 : 0 ≤ -a := by omega
    have h3 := Int.mul_nonneg h2 h2
    rwa [Int.neg_mul_neg] at h3

theorem nat_binomial_expand_wave14 (a b : Nat) :
    (a + b) ^ 2 = a ^ 2 + 2 * a * b + b ^ 2 := by
  simp [Nat.pow_succ, Nat.mul_add, Nat.add_mul, Nat.mul_comm a b,
    Nat.mul_assoc]
  omega

end HCSMath

#print axioms HCSMath.collatz_even_step_wave14
#print axioms HCSMath.collatz_odd_step_wave14
#print axioms HCSMath.collatz_reach_27_wave14
#print axioms HCSMath.goldbach_100_wave14
#print axioms HCSMath.goldbach_even_4_to_20_wave14
#print axioms HCSMath.twin_prime_11_13_wave14
#print axioms HCSMath.beal_example_wave14
#print axioms HCSMath.primeCheck_ge_two_wave14
#print axioms HCSMath.abc_example_wave14
#print axioms HCSMath.arithmetic_progression_example_wave14
#print axioms HCSMath.int_sq_nonneg_wave14
#print axioms HCSMath.nat_binomial_expand_wave14
