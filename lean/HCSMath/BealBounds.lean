/-
  HCSMath.BealBounds — Structural divisibility/parity lemmas & bounded
  verification for the Beal Conjecture (Tier 0 track-only target).

  Statement fidelity record (per AGENTS.md rule 8 & AGENT_PLAN_V7):
  - Source: AMS Beal Conjecture Prize (https://bealbankusa.com, checked 2026-12-16)
  - Verbatim conjecture: "If A^x + B^y = C^z, where A, B, C, x, y, z are
    positive integers with x, y, z > 2, then A, B, and C have a common
    prime factor."
  - Status of full conjecture: claimed / unverified (2026 claims not
    refereed/awarded by AMS as of 2026-12-16).
  - Scope of this file: common-divisor propagation, parity constraints,
    and bounded verification (1 ≤ A,B,C ≤ 10, 3 ≤ x,y,z ≤ 5) ONLY.
    Beal Conjecture is NOT solved here.
  - Check standalone: lean lean/HCSMath/BealBounds.lean
-/

namespace HCSMath

theorem dvd_pow_pos {d a x : Nat} (hd : d ∣ a) (hx : 0 < x) : d ∣ a ^ x := by
  cases x with
  | zero => omega
  | succ k =>
    rw [Nat.pow_succ]
    exact Nat.dvd_mul_left_of_dvd hd (a ^ k)

theorem beal_common_factor_dvd_sum {d a b x y : Nat}
    (ha : d ∣ a) (hb : d ∣ b) (hx : 0 < x) (hy : 0 < y) :
    d ∣ a ^ x + b ^ y :=
  Nat.dvd_add (dvd_pow_pos ha hx) (dvd_pow_pos hb hy)

theorem odd_pow_odd {a x : Nat} (ha : a % 2 = 1) : (a ^ x) % 2 = 1 := by
  induction x with
  | zero => simp
  | succ k ih =>
    rw [Nat.pow_succ, Nat.mul_mod, ih, ha]

theorem beal_odd_plus_odd_even {a b x y : Nat}
    (ha : a % 2 = 1) (hb : b % 2 = 1) :
    (a ^ x + b ^ y) % 2 = 0 := by
  have hx : (a ^ x) % 2 = 1 := odd_pow_odd ha
  have hy : (b ^ y) % 2 = 1 := odd_pow_odd hb
  omega

theorem beal_example_3_6_3 : 3 ^ 3 + 6 ^ 3 = 3 ^ 5 := by decide

theorem beal_example_2_2_2 : 2 ^ 3 + 2 ^ 3 = 2 ^ 4 := by decide

theorem beal_no_coprime_le_10 :
    (List.range 10).all (fun i =>
      let a := i + 1
      (List.range 10).all (fun j =>
        let b := j + 1
        (List.range 10).all (fun k =>
          let c := k + 1
          (List.range 3).all (fun ix =>
            let x := ix + 3
            (List.range 3).all (fun iy =>
              let y := iy + 3
              (List.range 3).all (fun iz =>
                let z := iz + 3
                !(a ^ x + b ^ y == c ^ z && Nat.gcd a b == 1))))))) = true := by
  decide

end HCSMath
