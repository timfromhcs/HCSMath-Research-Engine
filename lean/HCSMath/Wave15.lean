/-
  HCSMath.Wave15 — big-problem partial lemmas, deeper finite checks,
  adversarial traps. Exact finite/step sub-statements ONLY: Collatz,
  Goldbach, Twin Prime, Beal and abc are NOT solved here.
  `primeCheck15`/`collatzStep15` repeat the Wave14 definitions with
  suffixed names so this file checks standalone and imports cleanly
  alongside Wave14. No novelty claimed. No oracle: every finite
  check below is kernel computation (`decide`) of the exact stated
  proposition, and bounded absence of a counterexample is not a proof
  of the general statement.
  Check standalone: lean lean/HCSMath/Wave15.lean
-/

namespace HCSMath

/-- Collatz step (same definition as Wave14 `collatzStep`). -/
def collatzStep15 (n : Nat) : Nat :=
  if n % 2 = 0 then n / 2 else 3 * n + 1

/-- Bounded reachability of 1 within `fuel` Collatz steps. -/
def collatzReach15 : Nat → Nat → Bool
  | 0, n => n == 1
  | fuel + 1, n => (n == 1) || collatzReach15 fuel (collatzStep15 n)

/-- Explicit trial-division prime check (our predicate, not Nat.Prime). -/
def primeCheck15 (n : Nat) : Bool :=
  decide (2 ≤ n) &&
    (List.range n).all (fun d => decide (d < 2) || decide (n % d ≠ 0))

theorem collatz_reach_1_to_50_wave15 :
    (List.range 50).all (fun n => collatzReach15 200 (n + 1)) = true := by
  decide

theorem collatz_reach_97_wave15 : collatzReach15 200 97 = true := by
  decide

theorem goldbach_even_4_to_50_wave15 :
    ((List.range 24).map (fun i => 2 * i + 4)).all
      (fun n => (List.range (n + 1)).any
        (fun p => primeCheck15 p && primeCheck15 (n - p))) = true := by
  decide

set_option maxRecDepth 8192 in
theorem goldbach_1000_wave15 :
    primeCheck15 47 = true ∧ primeCheck15 953 = true ∧ 47 + 953 = 1000 := by
  decide

theorem twin_prime_pairs_wave15 :
    ([(11, 13), (17, 19), (29, 31), (41, 43)] : List (Nat × Nat)).all
      (fun q => primeCheck15 q.1 && primeCheck15 q.2 &&
        decide (q.2 - q.1 = 2)) = true := by
  decide

/-- Adversarial trap: 91 = 7·13 and 221 = 13·17 look prime at a
    glance; the explicit predicate must reject both. -/
theorem primeCheck15_rejects_91_221_wave15 :
    primeCheck15 91 = false ∧ primeCheck15 221 = false ∧
      7 * 13 = 91 ∧ 13 * 17 = 221 := by
  decide

/-- Soundness direction of the predicate: no divisor in [2, n). -/
theorem primeCheck15_no_divisor_wave15 {n d : Nat}
    (h : primeCheck15 n = true) (hd2 : 2 ≤ d) (hdn : d < n) :
    n % d ≠ 0 := by
  simp only [primeCheck15, Bool.and_eq_true, decide_eq_true_eq,
    List.all_eq_true] at h
  have hd := h.2 d (List.mem_range.mpr hdn)
  simp only [Bool.or_eq_true, decide_eq_true_eq] at hd
  rcases hd with hd | hd
  · omega
  · exact hd

/-- Bounded Beal counterexample search, bases 1..5, exponents 3..4:
    every solution in this finite box has gcd(A, gcd(B, C)) ≠ 1.
    Absence in this box is explicitly NOT a proof of Beal. -/
theorem beal_bounded_box_wave15 :
    (List.range 5).all (fun a =>
    (List.range 5).all (fun b =>
    (List.range 5).all (fun c =>
    (List.range 2).all (fun xi =>
    (List.range 2).all (fun yi =>
    (List.range 2).all (fun zi =>
      let A := a + 1; let B := b + 1; let C := c + 1
      let x := xi + 3; let y := yi + 3; let z := zi + 3
      decide (A ^ x + B ^ y ≠ C ^ z) ||
        decide (Nat.gcd A (Nat.gcd B C) ≠ 1))))))) = true := by
  decide

/-- abc-flavoured concrete arithmetic only: 1 + 8 = 9, coprime,
    and 9 > 2·3 (the product of distinct primes dividing 1·8·9).
    No radical/quality definition is claimed or proved here. -/
theorem abc_example_1_8_9_wave15 :
    1 + 8 = 9 ∧ Nat.gcd 1 8 = 1 ∧ 9 > 2 * 3 := by
  decide

/-- Arithmetic-progression spacing, general form (Erdős AP context,
    sub-lemma only; Erdős #3 is not addressed). -/
theorem ap_spacing_wave15 (a d : Nat) :
    (a + d) - a = d ∧ (a + 2 * d) - (a + d) = d := by
  constructor <;> omega

/-- Prime-gap example: 113 and 127 pass primeCheck15 and every
    integer strictly between them fails it. One gap only. -/
theorem prime_gap_113_127_wave15 :
    primeCheck15 113 = true ∧ primeCheck15 127 = true ∧
      ((List.range 13).map (fun i => i + 114)).all
        (fun n => !primeCheck15 n) = true := by
  decide

theorem int_sub_sq_expand_wave15 (a b : Int) :
    (a - b) * (a - b) = a * a - 2 * a * b + b * b := by
  grind

end HCSMath

#print axioms HCSMath.collatz_reach_1_to_50_wave15
#print axioms HCSMath.collatz_reach_97_wave15
#print axioms HCSMath.goldbach_even_4_to_50_wave15
#print axioms HCSMath.goldbach_1000_wave15
#print axioms HCSMath.twin_prime_pairs_wave15
#print axioms HCSMath.primeCheck15_rejects_91_221_wave15
#print axioms HCSMath.primeCheck15_no_divisor_wave15
#print axioms HCSMath.beal_bounded_box_wave15
#print axioms HCSMath.abc_example_1_8_9_wave15
#print axioms HCSMath.ap_spacing_wave15
#print axioms HCSMath.prime_gap_113_127_wave15
#print axioms HCSMath.int_sub_sq_expand_wave15
