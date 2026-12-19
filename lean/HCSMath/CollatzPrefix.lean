import Lean

/- Auxiliary parity-prefix lemma for the halved Collatz map.
   Source for the full conjecture: Terence Tao, 2019, checked 2026-12-19.
   This lemma gives no orbit termination or descent result. -/
namespace HCSMath.Collatz

def halfStep (n : Nat) : Nat :=
  if n % 2 = 0 then n / 2 else (3 * n + 1) / 2

def parityPrefix : Nat → Nat → List Nat
  | 0, _ => []
  | k + 1, n => n % 2 :: parityPrefix k (halfStep n)

theorem halfStep_shift (n m : Nat) :
    halfStep (n + 2 * m) = halfStep n + (if n % 2 = 0 then m else 3 * m) := by
  unfold halfStep
  split <;> split <;> omega

theorem parityPrefix_shift (k n m : Nat) :
    parityPrefix k (n + 2 ^ k * m) = parityPrefix k n := by
  induction k generalizing n m with
  | zero => rfl
  | succ k ih =>
    have h : n + 2 ^ (k + 1) * m = n + 2 * (2 ^ k * m) := by
      rw [Nat.pow_succ]
      ac_rfl
    have hp : (n + 2 * (2 ^ k * m)) % 2 = n % 2 := by omega
    have hs : halfStep (n + 2 * (2 ^ k * m)) =
        halfStep n + 2 ^ k * (if n % 2 = 0 then m else 3 * m) := by
      rw [halfStep_shift]
      split <;> simp_all <;> ac_rfl
    rw [parityPrefix, h, hp, hs, ih, parityPrefix]

theorem parity_next_can_differ : halfStep 1 % 2 ≠ halfStep 3 % 2 := by
  decide

end HCSMath.Collatz

#print axioms HCSMath.Collatz.halfStep_shift
#print axioms HCSMath.Collatz.parityPrefix_shift
#print axioms HCSMath.Collatz.parity_next_can_differ
