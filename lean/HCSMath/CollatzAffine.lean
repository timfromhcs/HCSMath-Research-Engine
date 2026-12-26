import HCSMath.CollatzPrefix

/- P06: Collatz parity/affine package.

   Extends `HCSMath.Collatz.halfStep` / `parityPrefix` with the exact
   affine structure of a fixed-length parity prefix: shifting the
   start value by a multiple of `2 ^ k` shifts the `k`-th iterate by
   `3 ^ (odd count in the parity prefix) * m`.

   Scope honesty: this gives no orbit termination or descent result.
   The Collatz conjecture remains open; no prize or novelty claim.
   Statement-fidelity record: research/P06_collatz_affine_record.md -/
namespace HCSMath.Collatz

/-- Iterate the halved Collatz map `k` times, recursing on the first
    step to match `parityPrefix`. -/
def iter : Nat → Nat → Nat
  | 0, n => n
  | k + 1, n => iter k (halfStep n)

/-- Number of odd entries (`1`s) in a parity prefix. -/
def oddCount : List Nat → Nat
  | [] => 0
  | x :: xs => (if x = 1 then 1 else 0) + oddCount xs

theorem halfStep_of_even {n : Nat} (h : n % 2 = 0) :
    halfStep n = n / 2 := by
  unfold halfStep
  rw [if_pos h]

theorem halfStep_of_odd {n : Nat} (h : n % 2 = 1) :
    halfStep n = (3 * n + 1) / 2 := by
  unfold halfStep
  rw [if_neg (by omega)]

theorem halfStep_pos {n : Nat} (h : 0 < n) : 0 < halfStep n := by
  unfold halfStep
  split <;> omega

theorem iter_pos {k n : Nat} (h : 0 < n) : 0 < iter k n := by
  induction k generalizing n with
  | zero => exact h
  | succ k ih => exact ih (halfStep_pos h)

theorem parityPrefix_length (k n : Nat) :
    (parityPrefix k n).length = k := by
  induction k generalizing n with
  | zero => rfl
  | succ k ih => simp [parityPrefix, ih]

/-- One-step affine shift: shifting by `2 ^ (k + 1) * m` shifts the
    half-step by `2 ^ k * m` (even start) or `2 ^ k * (3 * m)`
    (odd start). -/
theorem halfStep_shift_pow (k n m : Nat) :
    halfStep (n + 2 ^ (k + 1) * m) =
      halfStep n + 2 ^ k * (if n % 2 = 0 then m else 3 * m) := by
  have h : n + 2 ^ (k + 1) * m = n + 2 * (2 ^ k * m) := by
    rw [Nat.pow_succ]
    ac_rfl
  rw [h, halfStep_shift]
  split
  · ac_rfl
  · ac_rfl

/-- Affine shift law for a fixed-length parity prefix: the `k`-th
    iterate of `n + 2 ^ k * m` is the `k`-th iterate of `n` plus
    `3 ^ (odd count in the parity prefix of n) * m`. -/
theorem iter_affine_shift (k n m : Nat) :
    iter k (n + 2 ^ k * m) =
      iter k n + 3 ^ (oddCount (parityPrefix k n)) * m := by
  induction k generalizing n m with
  | zero => simp [iter, parityPrefix, oddCount]
  | succ k ih =>
    have hstep := halfStep_shift_pow k n m
    show iter k (halfStep (n + 2 ^ (k + 1) * m)) = _
    rw [hstep, ih]
    show iter k (halfStep n) +
          3 ^ (oddCount (parityPrefix k (halfStep n))) *
            (if n % 2 = 0 then m else 3 * m) =
        iter k (halfStep n) +
          3 ^ (oddCount (parityPrefix (k + 1) n)) * m
    by_cases he : n % 2 = 0
    · rw [if_pos he]
      have hp : parityPrefix (k + 1) n =
          0 :: parityPrefix k (halfStep n) := by
        rw [parityPrefix, he]
      rw [hp]
      simp [oddCount]
    · have ho : n % 2 = 1 := by omega
      rw [if_neg he]
      have hp : parityPrefix (k + 1) n =
          1 :: parityPrefix k (halfStep n) := by
        rw [parityPrefix, ho]
      rw [hp]
      simp only [oddCount, ↓reduceIte]
      rw [Nat.pow_add]
      simp
      ac_rfl

/-- Sanity example: 27 → 41 → 62 → 31 → 47 → 71. -/
theorem iter_27_example : iter 5 27 = 71 := by
  decide

end HCSMath.Collatz

#print axioms HCSMath.Collatz.halfStep_of_even
#print axioms HCSMath.Collatz.halfStep_of_odd
#print axioms HCSMath.Collatz.halfStep_pos
#print axioms HCSMath.Collatz.iter_pos
#print axioms HCSMath.Collatz.parityPrefix_length
#print axioms HCSMath.Collatz.halfStep_shift_pow
#print axioms HCSMath.Collatz.iter_affine_shift
#print axioms HCSMath.Collatz.iter_27_example
