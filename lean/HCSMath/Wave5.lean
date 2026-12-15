/-
  HCSMath.Wave5 — additional core-Lean elementary theorems (Wave 5, part A).

  This file intentionally has NO Mathlib import, so it can be checked
  standalone with a bare Lean toolchain:

      lean lean/HCSMath/Wave5.lean        -- from the repository root

  Every result below is elementary, well-known mathematics (sum
  formulas, divisibility, inequalities, list operations); no novelty
  is claimed for any of them. A theorem here counts as formally
  verified only for the exact proposition stated, and only once the
  Lean kernel has accepted this file. The axiom audit at the end of
  this file must show only the standard Lean axioms (`propext`,
  `Classical.choice`, `Quot.sound`) or no axioms at all.
-/

namespace HCSMath

/-- Sum `0 + 1 + … + n`, defined by recursion on `n`. -/
def sumTo : Nat → Nat
  | 0 => 0
  | n + 1 => sumTo n + (n + 1)

/-- Sum of the first `n` odd numbers `1 + 3 + … + (2n - 1)`. -/
def sumOdd : Nat → Nat
  | 0 => 0
  | n + 1 => sumOdd n + (2 * n + 1)

/-- Factorial, defined by recursion. -/
def fact : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * fact n

/-- Sum of a list of natural numbers. -/
def listSum : List Nat → Nat
  | [] => 0
  | x :: xs => x + listSum xs

/-- Gauss sum formula, stated without division:
    `2 * (0 + 1 + … + n) = n * (n + 1)`. Proved by induction. -/
theorem two_mul_sumTo (n : Nat) : 2 * sumTo n = n * (n + 1) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    have hexp : (n + 1) * (n + 1 + 1) = n * (n + 1) + 2 * (n + 1) := by
      simp [Nat.mul_succ, Nat.succ_mul, Nat.add_assoc, Nat.add_comm,
        Nat.add_left_comm]
    simp only [sumTo]
    omega

/-- Sum of the first `n` odd numbers is `n ^ 2` (stated as `n * n`).
    Proved by induction. -/
theorem sumOdd_eq_mul_self (n : Nat) : sumOdd n = n * n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    have hexp : (n + 1) * (n + 1) = n * n + (2 * n + 1) := by
      simp [Nat.mul_succ, Nat.succ_mul, Nat.add_assoc, Nat.add_comm,
        Nat.add_left_comm]
    simp only [sumOdd]
    omega

/-- Factorial is always positive. Proved by induction. -/
theorem fact_pos (n : Nat) : 0 < fact n := by
  induction n with
  | zero => simp [fact]
  | succ n ih =>
    simp only [fact]
    exact Nat.mul_pos (Nat.succ_pos n) ih

/-- Exponents add over multiplication of powers: `a ^ (m + n) = a ^ m * a ^ n`.
    Proved by induction on `n`. -/
theorem pow_add_nat (a m n : Nat) : a ^ (m + n) = a ^ m * a ^ n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Nat.add_succ, Nat.pow_succ, Nat.pow_succ, ih, Nat.mul_assoc]

/-- A power of a product is the product of the powers:
    `(a * b) ^ n = a ^ n * b ^ n`. Proved by induction on `n`. -/
theorem mul_pow_nat (a b n : Nat) : (a * b) ^ n = a ^ n * b ^ n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [Nat.pow_succ, Nat.pow_succ, Nat.pow_succ, ih]
    simp [Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm]

/-- Divisibility of natural numbers is transitive. -/
theorem dvd_trans_nat {a b c : Nat} (hab : a ∣ b) (hbc : b ∣ c) : a ∣ c := by
  obtain ⟨x, hx⟩ := hab
  obtain ⟨y, hy⟩ := hbc
  exact ⟨x * y, by rw [hy, hx, Nat.mul_assoc]⟩

/-- A common divisor of `b` and `c` divides their sum. -/
theorem dvd_add_nat {a b c : Nat} (hb : a ∣ b) (hc : a ∣ c) : a ∣ b + c := by
  obtain ⟨x, hx⟩ := hb
  obtain ⟨y, hy⟩ := hc
  exact ⟨x + y, by rw [hx, hy, Nat.mul_add]⟩

/-- If `a` divides `b`, then `a` divides any multiple `b * c`. -/
theorem dvd_mul_of_dvd_left_nat {a b : Nat} (h : a ∣ b) (c : Nat) :
    a ∣ b * c := by
  obtain ⟨x, hx⟩ := h
  exact ⟨x * c, by rw [hx, Nat.mul_assoc]⟩

/-- The gcd of `a` and `b` divides `a + b`. -/
theorem gcd_dvd_add_nat (a b : Nat) : Nat.gcd a b ∣ a + b :=
  dvd_add_nat (Nat.gcd_dvd_left a b) (Nat.gcd_dvd_right a b)

/-- Every natural number is even or odd, stated via the remainder
    modulo 2. -/
theorem mod_two_eq_zero_or_one (n : Nat) : n % 2 = 0 ∨ n % 2 = 1 := by
  omega

/-- Multiplication of natural numbers is monotone in both arguments. -/
theorem mul_le_mul_nat {a b c d : Nat} (h₁ : a ≤ b) (h₂ : c ≤ d) :
    a * c ≤ b * d :=
  Nat.mul_le_mul h₁ h₂

/-- Adding a positive number strictly increases a natural number. -/
theorem lt_add_of_pos_nat {a b : Nat} (hb : 0 < b) : a < a + b := by
  omega

/-- Truncated subtraction cancels: if `m ≤ n` then `n - m + m = n`. -/
theorem sub_add_cancel_nat {m n : Nat} (h : m ≤ n) : n - m + m = n := by
  omega

/-- The square of an integer is non-negative. -/
theorem int_mul_self_nonneg (a : Int) : 0 ≤ a * a := by
  rcases Int.le_total 0 a with h | h
  · exact Int.mul_nonneg h h
  · have hneg : 0 ≤ -a := by omega
    have heq : a * a = (-a) * (-a) := (Int.neg_mul_neg a a).symm
    rw [heq]
    exact Int.mul_nonneg hneg hneg

/-- Length of an appended list is the sum of the lengths. -/
theorem length_append_wave5 {α : Type} (l₁ l₂ : List α) :
    (l₁ ++ l₂).length = l₁.length + l₂.length :=
  List.length_append

/-- Reversing a list does not change its length. -/
theorem length_reverse_wave5 {α : Type} (l : List α) :
    l.reverse.length = l.length :=
  List.length_reverse

/-- Reversing an appended list swaps and reverses the parts. -/
theorem reverse_append_wave5 {α : Type} (l₁ l₂ : List α) :
    (l₁ ++ l₂).reverse = l₂.reverse ++ l₁.reverse :=
  List.reverse_append

/-- Mapping a function over a list does not change its length. -/
theorem length_map_wave5 {α β : Type} (f : α → β) (l : List α) :
    (l.map f).length = l.length :=
  List.length_map f

/-- The sum of an appended list is the sum of the sums.
    Proved by induction on the first list. -/
theorem listSum_append (l₁ l₂ : List Nat) :
    listSum (l₁ ++ l₂) = listSum l₁ + listSum l₂ := by
  induction l₁ with
  | nil => simp [listSum]
  | cons x xs ih => simp [listSum, ih, Nat.add_assoc]

/-- Reversing a list does not change its sum.
    Proved by induction, using `listSum_append`. -/
theorem listSum_reverse (l : List Nat) : listSum l.reverse = listSum l := by
  induction l with
  | nil => rfl
  | cons x xs ih =>
    simp [List.reverse_cons, listSum_append, listSum, ih, Nat.add_comm]

end HCSMath

-- Axiom audit: every theorem above must depend only on the standard
-- Lean axioms (`propext`, `Classical.choice`, `Quot.sound`) or on no
-- axioms at all.
#print axioms HCSMath.two_mul_sumTo
#print axioms HCSMath.sumOdd_eq_mul_self
#print axioms HCSMath.fact_pos
#print axioms HCSMath.pow_add_nat
#print axioms HCSMath.mul_pow_nat
#print axioms HCSMath.dvd_trans_nat
#print axioms HCSMath.dvd_add_nat
#print axioms HCSMath.dvd_mul_of_dvd_left_nat
#print axioms HCSMath.gcd_dvd_add_nat
#print axioms HCSMath.mod_two_eq_zero_or_one
#print axioms HCSMath.mul_le_mul_nat
#print axioms HCSMath.lt_add_of_pos_nat
#print axioms HCSMath.sub_add_cancel_nat
#print axioms HCSMath.int_mul_self_nonneg
#print axioms HCSMath.length_append_wave5
#print axioms HCSMath.length_reverse_wave5
#print axioms HCSMath.reverse_append_wave5
#print axioms HCSMath.length_map_wave5
#print axioms HCSMath.listSum_append
#print axioms HCSMath.listSum_reverse
