/-
  HCSMath.Erdos406 — Base-3 digit representation & finite/structural
  sub-lemmas for Erdős Problem #406.

  Statement fidelity record (per AGENTS.md rule 8 & AGENT_PLAN_V7):
  - Source: https://erdosproblems.com/406 (checked 2026-12-16)
  - Verbatim conjecture: "Are there only finitely many powers of 2
    whose base 3 representation contains only the digits 0 and 1?"
    (Known examples: 2^0 = 1, 2^2 = 4 = 11_3, 2^8 = 256 = 100111_3.)
  - Status of full conjecture: OPEN (2026-12-16).
  - Scope of this file: exact finite classification for n ≤ 288
    (0, 2, 8 only) and structural base-3 shift lemmas ONLY.
    Erdős #406 is NOT solved here.
  - Check standalone: lean lean/HCSMath/Erdos406.lean
-/

namespace HCSMath

/-- Fuel-bounded base-3 digit-2 check (structurally recursive for kernel reduction). -/
def hasDigit2Fuel : Nat → Nat → Bool
  | 0, _ => false
  | _ + 1, 0 => false
  | fuel + 1, n => (n % 3 == 2) || hasDigit2Fuel fuel (n / 3)

/-- True iff the base-3 expansion of `n` contains the digit `2`. -/
def hasDigit2 (n : Nat) : Bool :=
  hasDigit2Fuel n n

theorem hasDigit2Fuel_zero_left (n : Nat) : hasDigit2Fuel 0 n = false := rfl

theorem hasDigit2Fuel_zero_right (fuel : Nat) : hasDigit2Fuel fuel 0 = false := by
  cases fuel <;> rfl

theorem hasDigit2Fuel_succ_ge :
    ∀ fuel n, n ≤ fuel → hasDigit2Fuel (fuel + 1) n = hasDigit2Fuel fuel n := by
  intro fuel
  induction fuel with
  | zero =>
    intro n hn
    have : n = 0 := by omega
    subst this; rfl
  | succ fuel ih =>
    intro n hn
    cases n with
    | zero => rfl
    | succ k =>
      simp only [hasDigit2Fuel]
      have hdiv : (k + 1) / 3 ≤ fuel := by omega
      rw [ih ((k + 1) / 3) hdiv]

theorem hasDigit2Fuel_ge :
    ∀ m n, n ≤ m → hasDigit2Fuel m n = hasDigit2Fuel n n := by
  intro m n hm
  induction m with
  | zero =>
    have : n = 0 := by omega
    subst this; rfl
  | succ m ih =>
    by_cases hle : n ≤ m
    · rw [hasDigit2Fuel_succ_ge m n hle, ih hle]
    · have : m + 1 = n := by omega
      rw [this]

theorem hasDigit2_zero : hasDigit2 0 = false := rfl

theorem hasDigit2_one : hasDigit2 1 = false := by
  decide

theorem hasDigit2_two : hasDigit2 2 = true := by
  decide

theorem hasDigit2_mod3_eq_two :
    ∀ n, 0 < n → n % 3 = 2 → hasDigit2 n = true := by
  intro n hpos hmod
  cases n with
  | zero => omega
  | succ k =>
    simp [hasDigit2, hasDigit2Fuel, hmod]

theorem hasDigit2_mul_three_add_two :
    ∀ n, hasDigit2 (3 * n + 2) = true := by
  intro n
  apply hasDigit2_mod3_eq_two <;> omega

theorem hasDigit2_mul_three :
    ∀ n, hasDigit2 (3 * n) = hasDigit2 n := by
  intro n
  cases n with
  | zero => rfl
  | succ k =>
    have hmod : (3 * (k + 1) - 1 + 1) % 3 = 0 := by omega
    have hdiv : (3 * (k + 1) - 1 + 1) / 3 = k + 1 := by omega
    have hge : k + 1 ≤ 3 * (k + 1) - 1 := by omega
    simp only [hasDigit2]
    have hsucc : 3 * (k + 1) = (3 * (k + 1) - 1) + 1 := by omega
    rw [hsucc, hasDigit2Fuel, hmod, hdiv]
    · change (false || hasDigit2Fuel (3 * (k + 1) - 1) (k + 1)) = hasDigit2Fuel (k + 1) (k + 1)
      rw [Bool.false_or]
      exact hasDigit2Fuel_ge (3 * (k + 1) - 1) (k + 1) hge
    · omega

theorem hasDigit2_mul_three_add_one :
    ∀ n, hasDigit2 (3 * n + 1) = hasDigit2 n := by
  intro n
  cases n with
  | zero => rfl
  | succ k =>
    have hmod : (3 * (k + 1) + 1) % 3 = 1 := by omega
    have hdiv : (3 * (k + 1) + 1) / 3 = k + 1 := by omega
    have hge : k + 1 ≤ 3 * (k + 1) := by omega
    simp only [hasDigit2]
    rw [hasDigit2Fuel, hmod, hdiv]
    · change (false || hasDigit2Fuel (3 * (k + 1)) (k + 1)) = hasDigit2Fuel (k + 1) (k + 1)
      rw [Bool.false_or]
      exact hasDigit2Fuel_ge (3 * (k + 1)) (k + 1) hge
    · omega

theorem pow2_0_no_digit2 : hasDigit2 (2 ^ 0) = false := by
  decide

theorem pow2_2_no_digit2 : hasDigit2 (2 ^ 2) = false := by
  decide

theorem pow2_8_no_digit2 : hasDigit2 (2 ^ 8) = false := by
  decide

theorem erdos406_le_16 :
    ∀ n, n ≤ 16 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  match n with
  | 0 => decide
  | 1 => decide
  | 2 => decide
  | 3 => decide
  | 4 => decide
  | 5 => decide
  | 6 => decide
  | 7 => decide
  | 8 => decide
  | 9 => decide
  | 10 => decide
  | 11 => decide
  | 12 => decide
  | 13 => decide
  | 14 => decide
  | 15 => decide
  | 16 => decide
  | _ + 17 => omega

theorem pow2_17_has_digit2 : hasDigit2 (2 ^ 17) = true := by
  decide

theorem pow2_18_has_digit2 : hasDigit2 (2 ^ 18) = true := by
  decide

theorem pow2_19_has_digit2 : hasDigit2 (2 ^ 19) = true := by
  decide

theorem pow2_20_has_digit2 : hasDigit2 (2 ^ 20) = true := by
  decide

theorem erdos406_le_20 :
    ∀ n, n ≤ 20 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  match n with
  | 0 => decide
  | 1 => decide
  | 2 => decide
  | 3 => decide
  | 4 => decide
  | 5 => decide
  | 6 => decide
  | 7 => decide
  | 8 => decide
  | 9 => decide
  | 10 => decide
  | 11 => decide
  | 12 => decide
  | 13 => decide
  | 14 => decide
  | 15 => decide
  | 16 => decide
  | 17 => decide
  | 18 => decide
  | 19 => decide
  | 20 => decide
  | _ + 21 => omega

theorem pow2_21_has_digit2 : hasDigit2 (2 ^ 21) = true := by
  decide

theorem pow2_22_has_digit2 : hasDigit2 (2 ^ 22) = true := by
  decide

theorem pow2_23_has_digit2 : hasDigit2 (2 ^ 23) = true := by
  decide

theorem pow2_24_has_digit2 : hasDigit2 (2 ^ 24) = true := by
  decide

theorem pow2_25_has_digit2 : hasDigit2 (2 ^ 25) = true := by
  decide

theorem pow2_26_has_digit2 : hasDigit2 (2 ^ 26) = true := by
  decide

theorem pow2_27_has_digit2 : hasDigit2 (2 ^ 27) = true := by
  decide

theorem pow2_28_has_digit2 : hasDigit2 (2 ^ 28) = true := by
  decide

theorem pow2_29_has_digit2 : hasDigit2 (2 ^ 29) = true := by
  decide

theorem pow2_30_has_digit2 : hasDigit2 (2 ^ 30) = true := by
  decide

theorem pow2_31_has_digit2 : hasDigit2 (2 ^ 31) = true := by
  decide

theorem pow2_32_has_digit2 : hasDigit2 (2 ^ 32) = true := by
  decide

theorem erdos406_le_32 :
    ∀ n, n ≤ 32 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  match n with
  | 0 => decide
  | 1 => decide
  | 2 => decide
  | 3 => decide
  | 4 => decide
  | 5 => decide
  | 6 => decide
  | 7 => decide
  | 8 => decide
  | 9 => decide
  | 10 => decide
  | 11 => decide
  | 12 => decide
  | 13 => decide
  | 14 => decide
  | 15 => decide
  | 16 => decide
  | 17 => decide
  | 18 => decide
  | 19 => decide
  | 20 => decide
  | 21 => decide
  | 22 => decide
  | 23 => decide
  | 24 => decide
  | 25 => decide
  | 26 => decide
  | 27 => decide
  | 28 => decide
  | 29 => decide
  | 30 => decide
  | 31 => decide
  | 32 => decide
  | _ + 33 => omega

theorem erdos406_le_40 :
    ∀ n, n ≤ 40 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  match n with
  | 0 => decide
  | 1 => decide
  | 2 => decide
  | 3 => decide
  | 4 => decide
  | 5 => decide
  | 6 => decide
  | 7 => decide
  | 8 => decide
  | 9 => decide
  | 10 => decide
  | 11 => decide
  | 12 => decide
  | 13 => decide
  | 14 => decide
  | 15 => decide
  | 16 => decide
  | 17 => decide
  | 18 => decide
  | 19 => decide
  | 20 => decide
  | 21 => decide
  | 22 => decide
  | 23 => decide
  | 24 => decide
  | 25 => decide
  | 26 => decide
  | 27 => decide
  | 28 => decide
  | 29 => decide
  | 30 => decide
  | 31 => decide
  | 32 => decide
  | 33 => decide
  | 34 => decide
  | 35 => decide
  | 36 => decide
  | 37 => decide
  | 38 => decide
  | 39 => decide
  | 40 => decide
  | _ + 41 => omega

theorem erdos406_le_48 :
    ∀ n, n ≤ 48 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  match n with
  | 0 => decide
  | 1 => decide
  | 2 => decide
  | 3 => decide
  | 4 => decide
  | 5 => decide
  | 6 => decide
  | 7 => decide
  | 8 => decide
  | 9 => decide
  | 10 => decide
  | 11 => decide
  | 12 => decide
  | 13 => decide
  | 14 => decide
  | 15 => decide
  | 16 => decide
  | 17 => decide
  | 18 => decide
  | 19 => decide
  | 20 => decide
  | 21 => decide
  | 22 => decide
  | 23 => decide
  | 24 => decide
  | 25 => decide
  | 26 => decide
  | 27 => decide
  | 28 => decide
  | 29 => decide
  | 30 => decide
  | 31 => decide
  | 32 => decide
  | 33 => decide
  | 34 => decide
  | 35 => decide
  | 36 => decide
  | 37 => decide
  | 38 => decide
  | 39 => decide
  | 40 => decide
  | 41 => decide
  | 42 => decide
  | 43 => decide
  | 44 => decide
  | 45 => decide
  | 46 => decide
  | 47 => decide
  | 48 => decide
  | _ + 49 => omega

theorem erdos406_le_56 :
    ∀ n, n ≤ 56 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  match n with
  | 0 => decide
  | 1 => decide
  | 2 => decide
  | 3 => decide
  | 4 => decide
  | 5 => decide
  | 6 => decide
  | 7 => decide
  | 8 => decide
  | 9 => decide
  | 10 => decide
  | 11 => decide
  | 12 => decide
  | 13 => decide
  | 14 => decide
  | 15 => decide
  | 16 => decide
  | 17 => decide
  | 18 => decide
  | 19 => decide
  | 20 => decide
  | 21 => decide
  | 22 => decide
  | 23 => decide
  | 24 => decide
  | 25 => decide
  | 26 => decide
  | 27 => decide
  | 28 => decide
  | 29 => decide
  | 30 => decide
  | 31 => decide
  | 32 => decide
  | 33 => decide
  | 34 => decide
  | 35 => decide
  | 36 => decide
  | 37 => decide
  | 38 => decide
  | 39 => decide
  | 40 => decide
  | 41 => decide
  | 42 => decide
  | 43 => decide
  | 44 => decide
  | 45 => decide
  | 46 => decide
  | 47 => decide
  | 48 => decide
  | 49 => decide
  | 50 => decide
  | 51 => decide
  | 52 => decide
  | 53 => decide
  | 54 => decide
  | 55 => decide
  | 56 => decide
  | _ + 57 => omega

theorem erdos406_le_72 :
    ∀ n, n ≤ 72 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  match n with
  | 0 => decide
  | 1 => decide
  | 2 => decide
  | 3 => decide
  | 4 => decide
  | 5 => decide
  | 6 => decide
  | 7 => decide
  | 8 => decide
  | 9 => decide
  | 10 => decide
  | 11 => decide
  | 12 => decide
  | 13 => decide
  | 14 => decide
  | 15 => decide
  | 16 => decide
  | 17 => decide
  | 18 => decide
  | 19 => decide
  | 20 => decide
  | 21 => decide
  | 22 => decide
  | 23 => decide
  | 24 => decide
  | 25 => decide
  | 26 => decide
  | 27 => decide
  | 28 => decide
  | 29 => decide
  | 30 => decide
  | 31 => decide
  | 32 => decide
  | 33 => decide
  | 34 => decide
  | 35 => decide
  | 36 => decide
  | 37 => decide
  | 38 => decide
  | 39 => decide
  | 40 => decide
  | 41 => decide
  | 42 => decide
  | 43 => decide
  | 44 => decide
  | 45 => decide
  | 46 => decide
  | 47 => decide
  | 48 => decide
  | 49 => decide
  | 50 => decide
  | 51 => decide
  | 52 => decide
  | 53 => decide
  | 54 => decide
  | 55 => decide
  | 56 => decide
  | 57 => decide
  | 58 => decide
  | 59 => decide
  | 60 => decide
  | 61 => decide
  | 62 => decide
  | 63 => decide
  | 64 => decide
  | 65 => decide
  | 66 => decide
  | 67 => decide
  | 68 => decide
  | 69 => decide
  | 70 => decide
  | 71 => decide
  | 72 => decide
  | _ + 73 => omega

theorem erdos406_le_88 :
    ∀ n, n ≤ 88 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  match n with
  | 0 => decide
  | 1 => decide
  | 2 => decide
  | 3 => decide
  | 4 => decide
  | 5 => decide
  | 6 => decide
  | 7 => decide
  | 8 => decide
  | 9 => decide
  | 10 => decide
  | 11 => decide
  | 12 => decide
  | 13 => decide
  | 14 => decide
  | 15 => decide
  | 16 => decide
  | 17 => decide
  | 18 => decide
  | 19 => decide
  | 20 => decide
  | 21 => decide
  | 22 => decide
  | 23 => decide
  | 24 => decide
  | 25 => decide
  | 26 => decide
  | 27 => decide
  | 28 => decide
  | 29 => decide
  | 30 => decide
  | 31 => decide
  | 32 => decide
  | 33 => decide
  | 34 => decide
  | 35 => decide
  | 36 => decide
  | 37 => decide
  | 38 => decide
  | 39 => decide
  | 40 => decide
  | 41 => decide
  | 42 => decide
  | 43 => decide
  | 44 => decide
  | 45 => decide
  | 46 => decide
  | 47 => decide
  | 48 => decide
  | 49 => decide
  | 50 => decide
  | 51 => decide
  | 52 => decide
  | 53 => decide
  | 54 => decide
  | 55 => decide
  | 56 => decide
  | 57 => decide
  | 58 => decide
  | 59 => decide
  | 60 => decide
  | 61 => decide
  | 62 => decide
  | 63 => decide
  | 64 => decide
  | 65 => decide
  | 66 => decide
  | 67 => decide
  | 68 => decide
  | 69 => decide
  | 70 => decide
  | 71 => decide
  | 72 => decide
  | 73 => decide
  | 74 => decide
  | 75 => decide
  | 76 => decide
  | 77 => decide
  | 78 => decide
  | 79 => decide
  | 80 => decide
  | 81 => decide
  | 82 => decide
  | 83 => decide
  | 84 => decide
  | 85 => decide
  | 86 => decide
  | 87 => decide
  | 88 => decide
  | _ + 89 => omega

/-- n ≤ 104 finite check: classification of powers of two without
    digit 2 (decidable; not the full conjecture). -/
theorem erdos406_le_104 :
    ∀ n, n ≤ 104 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  match n with
  | 0 => decide
  | 1 => decide
  | 2 => decide
  | 3 => decide
  | 4 => decide
  | 5 => decide
  | 6 => decide
  | 7 => decide
  | 8 => decide
  | 9 => decide
  | 10 => decide
  | 11 => decide
  | 12 => decide
  | 13 => decide
  | 14 => decide
  | 15 => decide
  | 16 => decide
  | 17 => decide
  | 18 => decide
  | 19 => decide
  | 20 => decide
  | 21 => decide
  | 22 => decide
  | 23 => decide
  | 24 => decide
  | 25 => decide
  | 26 => decide
  | 27 => decide
  | 28 => decide
  | 29 => decide
  | 30 => decide
  | 31 => decide
  | 32 => decide
  | 33 => decide
  | 34 => decide
  | 35 => decide
  | 36 => decide
  | 37 => decide
  | 38 => decide
  | 39 => decide
  | 40 => decide
  | 41 => decide
  | 42 => decide
  | 43 => decide
  | 44 => decide
  | 45 => decide
  | 46 => decide
  | 47 => decide
  | 48 => decide
  | 49 => decide
  | 50 => decide
  | 51 => decide
  | 52 => decide
  | 53 => decide
  | 54 => decide
  | 55 => decide
  | 56 => decide
  | 57 => decide
  | 58 => decide
  | 59 => decide
  | 60 => decide
  | 61 => decide
  | 62 => decide
  | 63 => decide
  | 64 => decide
  | 65 => decide
  | 66 => decide
  | 67 => decide
  | 68 => decide
  | 69 => decide
  | 70 => decide
  | 71 => decide
  | 72 => decide
  | 73 => decide
  | 74 => decide
  | 75 => decide
  | 76 => decide
  | 77 => decide
  | 78 => decide
  | 79 => decide
  | 80 => decide
  | 81 => decide
  | 82 => decide
  | 83 => decide
  | 84 => decide
  | 85 => decide
  | 86 => decide
  | 87 => decide
  | 88 => decide
  | 89 => decide
  | 90 => decide
  | 91 => decide
  | 92 => decide
  | 93 => decide
  | 94 => decide
  | 95 => decide
  | 96 => decide
  | 97 => decide
  | 98 => decide
  | 99 => decide
  | 100 => decide
  | 101 => decide
  | 102 => decide
  | 103 => decide
  | 104 => decide
  | _ + 105 => omega

/-- n ≤ 120 finite check: classification of powers of two without
    digit 2 (decidable; not the full conjecture). -/
theorem erdos406_le_120 :
    ∀ n, n ≤ 120 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  match n with
  | 0 => decide
  | 1 => decide
  | 2 => decide
  | 3 => decide
  | 4 => decide
  | 5 => decide
  | 6 => decide
  | 7 => decide
  | 8 => decide
  | 9 => decide
  | 10 => decide
  | 11 => decide
  | 12 => decide
  | 13 => decide
  | 14 => decide
  | 15 => decide
  | 16 => decide
  | 17 => decide
  | 18 => decide
  | 19 => decide
  | 20 => decide
  | 21 => decide
  | 22 => decide
  | 23 => decide
  | 24 => decide
  | 25 => decide
  | 26 => decide
  | 27 => decide
  | 28 => decide
  | 29 => decide
  | 30 => decide
  | 31 => decide
  | 32 => decide
  | 33 => decide
  | 34 => decide
  | 35 => decide
  | 36 => decide
  | 37 => decide
  | 38 => decide
  | 39 => decide
  | 40 => decide
  | 41 => decide
  | 42 => decide
  | 43 => decide
  | 44 => decide
  | 45 => decide
  | 46 => decide
  | 47 => decide
  | 48 => decide
  | 49 => decide
  | 50 => decide
  | 51 => decide
  | 52 => decide
  | 53 => decide
  | 54 => decide
  | 55 => decide
  | 56 => decide
  | 57 => decide
  | 58 => decide
  | 59 => decide
  | 60 => decide
  | 61 => decide
  | 62 => decide
  | 63 => decide
  | 64 => decide
  | 65 => decide
  | 66 => decide
  | 67 => decide
  | 68 => decide
  | 69 => decide
  | 70 => decide
  | 71 => decide
  | 72 => decide
  | 73 => decide
  | 74 => decide
  | 75 => decide
  | 76 => decide
  | 77 => decide
  | 78 => decide
  | 79 => decide
  | 80 => decide
  | 81 => decide
  | 82 => decide
  | 83 => decide
  | 84 => decide
  | 85 => decide
  | 86 => decide
  | 87 => decide
  | 88 => decide
  | 89 => decide
  | 90 => decide
  | 91 => decide
  | 92 => decide
  | 93 => decide
  | 94 => decide
  | 95 => decide
  | 96 => decide
  | 97 => decide
  | 98 => decide
  | 99 => decide
  | 100 => decide
  | 101 => decide
  | 102 => decide
  | 103 => decide
  | 104 => decide
  | 105 => decide
  | 106 => decide
  | 107 => decide
  | 108 => decide
  | 109 => decide
  | 110 => decide
  | 111 => decide
  | 112 => decide
  | 113 => decide
  | 114 => decide
  | 115 => decide
  | 116 => decide
  | 117 => decide
  | 118 => decide
  | 119 => decide
  | 120 => decide
  | _ + 121 => omega

/-- n ≤ 144 finite check: classification of powers of two without
    digit 2 (decidable; not the full conjecture). -/
theorem erdos406_le_144 :
    ∀ n, n ≤ 144 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  match n with
  | 0 => decide
  | 1 => decide
  | 2 => decide
  | 3 => decide
  | 4 => decide
  | 5 => decide
  | 6 => decide
  | 7 => decide
  | 8 => decide
  | 9 => decide
  | 10 => decide
  | 11 => decide
  | 12 => decide
  | 13 => decide
  | 14 => decide
  | 15 => decide
  | 16 => decide
  | 17 => decide
  | 18 => decide
  | 19 => decide
  | 20 => decide
  | 21 => decide
  | 22 => decide
  | 23 => decide
  | 24 => decide
  | 25 => decide
  | 26 => decide
  | 27 => decide
  | 28 => decide
  | 29 => decide
  | 30 => decide
  | 31 => decide
  | 32 => decide
  | 33 => decide
  | 34 => decide
  | 35 => decide
  | 36 => decide
  | 37 => decide
  | 38 => decide
  | 39 => decide
  | 40 => decide
  | 41 => decide
  | 42 => decide
  | 43 => decide
  | 44 => decide
  | 45 => decide
  | 46 => decide
  | 47 => decide
  | 48 => decide
  | 49 => decide
  | 50 => decide
  | 51 => decide
  | 52 => decide
  | 53 => decide
  | 54 => decide
  | 55 => decide
  | 56 => decide
  | 57 => decide
  | 58 => decide
  | 59 => decide
  | 60 => decide
  | 61 => decide
  | 62 => decide
  | 63 => decide
  | 64 => decide
  | 65 => decide
  | 66 => decide
  | 67 => decide
  | 68 => decide
  | 69 => decide
  | 70 => decide
  | 71 => decide
  | 72 => decide
  | 73 => decide
  | 74 => decide
  | 75 => decide
  | 76 => decide
  | 77 => decide
  | 78 => decide
  | 79 => decide
  | 80 => decide
  | 81 => decide
  | 82 => decide
  | 83 => decide
  | 84 => decide
  | 85 => decide
  | 86 => decide
  | 87 => decide
  | 88 => decide
  | 89 => decide
  | 90 => decide
  | 91 => decide
  | 92 => decide
  | 93 => decide
  | 94 => decide
  | 95 => decide
  | 96 => decide
  | 97 => decide
  | 98 => decide
  | 99 => decide
  | 100 => decide
  | 101 => decide
  | 102 => decide
  | 103 => decide
  | 104 => decide
  | 105 => decide
  | 106 => decide
  | 107 => decide
  | 108 => decide
  | 109 => decide
  | 110 => decide
  | 111 => decide
  | 112 => decide
  | 113 => decide
  | 114 => decide
  | 115 => decide
  | 116 => decide
  | 117 => decide
  | 118 => decide
  | 119 => decide
  | 120 => decide
  | 121 => decide
  | 122 => decide
  | 123 => decide
  | 124 => decide
  | 125 => decide
  | 126 => decide
  | 127 => decide
  | 128 => decide
  | 129 => decide
  | 130 => decide
  | 131 => decide
  | 132 => decide
  | 133 => decide
  | 134 => decide
  | 135 => decide
  | 136 => decide
  | 137 => decide
  | 138 => decide
  | 139 => decide
  | 140 => decide
  | 141 => decide
  | 142 => decide
  | 143 => decide
  | 144 => decide
  | _ + 145 => omega

/-- n ≤ 168 finite check: classification of powers of two without
    digit 2 (decidable; not the full conjecture). -/
theorem erdos406_le_168 :
    ∀ n, n ≤ 168 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  match n with
  | 0 => decide
  | 1 => decide
  | 2 => decide
  | 3 => decide
  | 4 => decide
  | 5 => decide
  | 6 => decide
  | 7 => decide
  | 8 => decide
  | 9 => decide
  | 10 => decide
  | 11 => decide
  | 12 => decide
  | 13 => decide
  | 14 => decide
  | 15 => decide
  | 16 => decide
  | 17 => decide
  | 18 => decide
  | 19 => decide
  | 20 => decide
  | 21 => decide
  | 22 => decide
  | 23 => decide
  | 24 => decide
  | 25 => decide
  | 26 => decide
  | 27 => decide
  | 28 => decide
  | 29 => decide
  | 30 => decide
  | 31 => decide
  | 32 => decide
  | 33 => decide
  | 34 => decide
  | 35 => decide
  | 36 => decide
  | 37 => decide
  | 38 => decide
  | 39 => decide
  | 40 => decide
  | 41 => decide
  | 42 => decide
  | 43 => decide
  | 44 => decide
  | 45 => decide
  | 46 => decide
  | 47 => decide
  | 48 => decide
  | 49 => decide
  | 50 => decide
  | 51 => decide
  | 52 => decide
  | 53 => decide
  | 54 => decide
  | 55 => decide
  | 56 => decide
  | 57 => decide
  | 58 => decide
  | 59 => decide
  | 60 => decide
  | 61 => decide
  | 62 => decide
  | 63 => decide
  | 64 => decide
  | 65 => decide
  | 66 => decide
  | 67 => decide
  | 68 => decide
  | 69 => decide
  | 70 => decide
  | 71 => decide
  | 72 => decide
  | 73 => decide
  | 74 => decide
  | 75 => decide
  | 76 => decide
  | 77 => decide
  | 78 => decide
  | 79 => decide
  | 80 => decide
  | 81 => decide
  | 82 => decide
  | 83 => decide
  | 84 => decide
  | 85 => decide
  | 86 => decide
  | 87 => decide
  | 88 => decide
  | 89 => decide
  | 90 => decide
  | 91 => decide
  | 92 => decide
  | 93 => decide
  | 94 => decide
  | 95 => decide
  | 96 => decide
  | 97 => decide
  | 98 => decide
  | 99 => decide
  | 100 => decide
  | 101 => decide
  | 102 => decide
  | 103 => decide
  | 104 => decide
  | 105 => decide
  | 106 => decide
  | 107 => decide
  | 108 => decide
  | 109 => decide
  | 110 => decide
  | 111 => decide
  | 112 => decide
  | 113 => decide
  | 114 => decide
  | 115 => decide
  | 116 => decide
  | 117 => decide
  | 118 => decide
  | 119 => decide
  | 120 => decide
  | 121 => decide
  | 122 => decide
  | 123 => decide
  | 124 => decide
  | 125 => decide
  | 126 => decide
  | 127 => decide
  | 128 => decide
  | 129 => decide
  | 130 => decide
  | 131 => decide
  | 132 => decide
  | 133 => decide
  | 134 => decide
  | 135 => decide
  | 136 => decide
  | 137 => decide
  | 138 => decide
  | 139 => decide
  | 140 => decide
  | 141 => decide
  | 142 => decide
  | 143 => decide
  | 144 => decide
  | 145 => decide
  | 146 => decide
  | 147 => decide
  | 148 => decide
  | 149 => decide
  | 150 => decide
  | 151 => decide
  | 152 => decide
  | 153 => decide
  | 154 => decide
  | 155 => decide
  | 156 => decide
  | 157 => decide
  | 158 => decide
  | 159 => decide
  | 160 => decide
  | 161 => decide
  | 162 => decide
  | 163 => decide
  | 164 => decide
  | 165 => decide
  | 166 => decide
  | 167 => decide
  | 168 => decide
  | _ + 169 => omega

/-- n ≤ 192 finite check: classification of powers of two without
    digit 2 (decidable; not the full conjecture). -/
theorem erdos406_le_192 :
    ∀ n, n ≤ 192 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  match n with
  | 0 => decide
  | 1 => decide
  | 2 => decide
  | 3 => decide
  | 4 => decide
  | 5 => decide
  | 6 => decide
  | 7 => decide
  | 8 => decide
  | 9 => decide
  | 10 => decide
  | 11 => decide
  | 12 => decide
  | 13 => decide
  | 14 => decide
  | 15 => decide
  | 16 => decide
  | 17 => decide
  | 18 => decide
  | 19 => decide
  | 20 => decide
  | 21 => decide
  | 22 => decide
  | 23 => decide
  | 24 => decide
  | 25 => decide
  | 26 => decide
  | 27 => decide
  | 28 => decide
  | 29 => decide
  | 30 => decide
  | 31 => decide
  | 32 => decide
  | 33 => decide
  | 34 => decide
  | 35 => decide
  | 36 => decide
  | 37 => decide
  | 38 => decide
  | 39 => decide
  | 40 => decide
  | 41 => decide
  | 42 => decide
  | 43 => decide
  | 44 => decide
  | 45 => decide
  | 46 => decide
  | 47 => decide
  | 48 => decide
  | 49 => decide
  | 50 => decide
  | 51 => decide
  | 52 => decide
  | 53 => decide
  | 54 => decide
  | 55 => decide
  | 56 => decide
  | 57 => decide
  | 58 => decide
  | 59 => decide
  | 60 => decide
  | 61 => decide
  | 62 => decide
  | 63 => decide
  | 64 => decide
  | 65 => decide
  | 66 => decide
  | 67 => decide
  | 68 => decide
  | 69 => decide
  | 70 => decide
  | 71 => decide
  | 72 => decide
  | 73 => decide
  | 74 => decide
  | 75 => decide
  | 76 => decide
  | 77 => decide
  | 78 => decide
  | 79 => decide
  | 80 => decide
  | 81 => decide
  | 82 => decide
  | 83 => decide
  | 84 => decide
  | 85 => decide
  | 86 => decide
  | 87 => decide
  | 88 => decide
  | 89 => decide
  | 90 => decide
  | 91 => decide
  | 92 => decide
  | 93 => decide
  | 94 => decide
  | 95 => decide
  | 96 => decide
  | 97 => decide
  | 98 => decide
  | 99 => decide
  | 100 => decide
  | 101 => decide
  | 102 => decide
  | 103 => decide
  | 104 => decide
  | 105 => decide
  | 106 => decide
  | 107 => decide
  | 108 => decide
  | 109 => decide
  | 110 => decide
  | 111 => decide
  | 112 => decide
  | 113 => decide
  | 114 => decide
  | 115 => decide
  | 116 => decide
  | 117 => decide
  | 118 => decide
  | 119 => decide
  | 120 => decide
  | 121 => decide
  | 122 => decide
  | 123 => decide
  | 124 => decide
  | 125 => decide
  | 126 => decide
  | 127 => decide
  | 128 => decide
  | 129 => decide
  | 130 => decide
  | 131 => decide
  | 132 => decide
  | 133 => decide
  | 134 => decide
  | 135 => decide
  | 136 => decide
  | 137 => decide
  | 138 => decide
  | 139 => decide
  | 140 => decide
  | 141 => decide
  | 142 => decide
  | 143 => decide
  | 144 => decide
  | 145 => decide
  | 146 => decide
  | 147 => decide
  | 148 => decide
  | 149 => decide
  | 150 => decide
  | 151 => decide
  | 152 => decide
  | 153 => decide
  | 154 => decide
  | 155 => decide
  | 156 => decide
  | 157 => decide
  | 158 => decide
  | 159 => decide
  | 160 => decide
  | 161 => decide
  | 162 => decide
  | 163 => decide
  | 164 => decide
  | 165 => decide
  | 166 => decide
  | 167 => decide
  | 168 => decide
  | 169 => decide
  | 170 => decide
  | 171 => decide
  | 172 => decide
  | 173 => decide
  | 174 => decide
  | 175 => decide
  | 176 => decide
  | 177 => decide
  | 178 => decide
  | 179 => decide
  | 180 => decide
  | 181 => decide
  | 182 => decide
  | 183 => decide
  | 184 => decide
  | 185 => decide
  | 186 => decide
  | 187 => decide
  | 188 => decide
  | 189 => decide
  | 190 => decide
  | 191 => decide
  | 192 => decide
  | _ + 193 => omega

/-- n ≤ 216 finite check: classification of powers of two without
    digit 2 (decidable; not the full conjecture). -/
theorem erdos406_le_216 :
    ∀ n, n ≤ 216 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  match n with
  | 0 => decide
  | 1 => decide
  | 2 => decide
  | 3 => decide
  | 4 => decide
  | 5 => decide
  | 6 => decide
  | 7 => decide
  | 8 => decide
  | 9 => decide
  | 10 => decide
  | 11 => decide
  | 12 => decide
  | 13 => decide
  | 14 => decide
  | 15 => decide
  | 16 => decide
  | 17 => decide
  | 18 => decide
  | 19 => decide
  | 20 => decide
  | 21 => decide
  | 22 => decide
  | 23 => decide
  | 24 => decide
  | 25 => decide
  | 26 => decide
  | 27 => decide
  | 28 => decide
  | 29 => decide
  | 30 => decide
  | 31 => decide
  | 32 => decide
  | 33 => decide
  | 34 => decide
  | 35 => decide
  | 36 => decide
  | 37 => decide
  | 38 => decide
  | 39 => decide
  | 40 => decide
  | 41 => decide
  | 42 => decide
  | 43 => decide
  | 44 => decide
  | 45 => decide
  | 46 => decide
  | 47 => decide
  | 48 => decide
  | 49 => decide
  | 50 => decide
  | 51 => decide
  | 52 => decide
  | 53 => decide
  | 54 => decide
  | 55 => decide
  | 56 => decide
  | 57 => decide
  | 58 => decide
  | 59 => decide
  | 60 => decide
  | 61 => decide
  | 62 => decide
  | 63 => decide
  | 64 => decide
  | 65 => decide
  | 66 => decide
  | 67 => decide
  | 68 => decide
  | 69 => decide
  | 70 => decide
  | 71 => decide
  | 72 => decide
  | 73 => decide
  | 74 => decide
  | 75 => decide
  | 76 => decide
  | 77 => decide
  | 78 => decide
  | 79 => decide
  | 80 => decide
  | 81 => decide
  | 82 => decide
  | 83 => decide
  | 84 => decide
  | 85 => decide
  | 86 => decide
  | 87 => decide
  | 88 => decide
  | 89 => decide
  | 90 => decide
  | 91 => decide
  | 92 => decide
  | 93 => decide
  | 94 => decide
  | 95 => decide
  | 96 => decide
  | 97 => decide
  | 98 => decide
  | 99 => decide
  | 100 => decide
  | 101 => decide
  | 102 => decide
  | 103 => decide
  | 104 => decide
  | 105 => decide
  | 106 => decide
  | 107 => decide
  | 108 => decide
  | 109 => decide
  | 110 => decide
  | 111 => decide
  | 112 => decide
  | 113 => decide
  | 114 => decide
  | 115 => decide
  | 116 => decide
  | 117 => decide
  | 118 => decide
  | 119 => decide
  | 120 => decide
  | 121 => decide
  | 122 => decide
  | 123 => decide
  | 124 => decide
  | 125 => decide
  | 126 => decide
  | 127 => decide
  | 128 => decide
  | 129 => decide
  | 130 => decide
  | 131 => decide
  | 132 => decide
  | 133 => decide
  | 134 => decide
  | 135 => decide
  | 136 => decide
  | 137 => decide
  | 138 => decide
  | 139 => decide
  | 140 => decide
  | 141 => decide
  | 142 => decide
  | 143 => decide
  | 144 => decide
  | 145 => decide
  | 146 => decide
  | 147 => decide
  | 148 => decide
  | 149 => decide
  | 150 => decide
  | 151 => decide
  | 152 => decide
  | 153 => decide
  | 154 => decide
  | 155 => decide
  | 156 => decide
  | 157 => decide
  | 158 => decide
  | 159 => decide
  | 160 => decide
  | 161 => decide
  | 162 => decide
  | 163 => decide
  | 164 => decide
  | 165 => decide
  | 166 => decide
  | 167 => decide
  | 168 => decide
  | 169 => decide
  | 170 => decide
  | 171 => decide
  | 172 => decide
  | 173 => decide
  | 174 => decide
  | 175 => decide
  | 176 => decide
  | 177 => decide
  | 178 => decide
  | 179 => decide
  | 180 => decide
  | 181 => decide
  | 182 => decide
  | 183 => decide
  | 184 => decide
  | 185 => decide
  | 186 => decide
  | 187 => decide
  | 188 => decide
  | 189 => decide
  | 190 => decide
  | 191 => decide
  | 192 => decide
  | 193 => decide
  | 194 => decide
  | 195 => decide
  | 196 => decide
  | 197 => decide
  | 198 => decide
  | 199 => decide
  | 200 => decide
  | 201 => decide
  | 202 => decide
  | 203 => decide
  | 204 => decide
  | 205 => decide
  | 206 => decide
  | 207 => decide
  | 208 => decide
  | 209 => decide
  | 210 => decide
  | 211 => decide
  | 212 => decide
  | 213 => decide
  | 214 => decide
  | 215 => decide
  | 216 => decide
  | _ + 217 => omega

/-- n ≤ 240 finite check: classification of powers of two without
    digit 2 (decidable; not the full conjecture). -/
theorem erdos406_le_240 :
    ∀ n, n ≤ 240 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  match n with
  | 0 => decide
  | 1 => decide
  | 2 => decide
  | 3 => decide
  | 4 => decide
  | 5 => decide
  | 6 => decide
  | 7 => decide
  | 8 => decide
  | 9 => decide
  | 10 => decide
  | 11 => decide
  | 12 => decide
  | 13 => decide
  | 14 => decide
  | 15 => decide
  | 16 => decide
  | 17 => decide
  | 18 => decide
  | 19 => decide
  | 20 => decide
  | 21 => decide
  | 22 => decide
  | 23 => decide
  | 24 => decide
  | 25 => decide
  | 26 => decide
  | 27 => decide
  | 28 => decide
  | 29 => decide
  | 30 => decide
  | 31 => decide
  | 32 => decide
  | 33 => decide
  | 34 => decide
  | 35 => decide
  | 36 => decide
  | 37 => decide
  | 38 => decide
  | 39 => decide
  | 40 => decide
  | 41 => decide
  | 42 => decide
  | 43 => decide
  | 44 => decide
  | 45 => decide
  | 46 => decide
  | 47 => decide
  | 48 => decide
  | 49 => decide
  | 50 => decide
  | 51 => decide
  | 52 => decide
  | 53 => decide
  | 54 => decide
  | 55 => decide
  | 56 => decide
  | 57 => decide
  | 58 => decide
  | 59 => decide
  | 60 => decide
  | 61 => decide
  | 62 => decide
  | 63 => decide
  | 64 => decide
  | 65 => decide
  | 66 => decide
  | 67 => decide
  | 68 => decide
  | 69 => decide
  | 70 => decide
  | 71 => decide
  | 72 => decide
  | 73 => decide
  | 74 => decide
  | 75 => decide
  | 76 => decide
  | 77 => decide
  | 78 => decide
  | 79 => decide
  | 80 => decide
  | 81 => decide
  | 82 => decide
  | 83 => decide
  | 84 => decide
  | 85 => decide
  | 86 => decide
  | 87 => decide
  | 88 => decide
  | 89 => decide
  | 90 => decide
  | 91 => decide
  | 92 => decide
  | 93 => decide
  | 94 => decide
  | 95 => decide
  | 96 => decide
  | 97 => decide
  | 98 => decide
  | 99 => decide
  | 100 => decide
  | 101 => decide
  | 102 => decide
  | 103 => decide
  | 104 => decide
  | 105 => decide
  | 106 => decide
  | 107 => decide
  | 108 => decide
  | 109 => decide
  | 110 => decide
  | 111 => decide
  | 112 => decide
  | 113 => decide
  | 114 => decide
  | 115 => decide
  | 116 => decide
  | 117 => decide
  | 118 => decide
  | 119 => decide
  | 120 => decide
  | 121 => decide
  | 122 => decide
  | 123 => decide
  | 124 => decide
  | 125 => decide
  | 126 => decide
  | 127 => decide
  | 128 => decide
  | 129 => decide
  | 130 => decide
  | 131 => decide
  | 132 => decide
  | 133 => decide
  | 134 => decide
  | 135 => decide
  | 136 => decide
  | 137 => decide
  | 138 => decide
  | 139 => decide
  | 140 => decide
  | 141 => decide
  | 142 => decide
  | 143 => decide
  | 144 => decide
  | 145 => decide
  | 146 => decide
  | 147 => decide
  | 148 => decide
  | 149 => decide
  | 150 => decide
  | 151 => decide
  | 152 => decide
  | 153 => decide
  | 154 => decide
  | 155 => decide
  | 156 => decide
  | 157 => decide
  | 158 => decide
  | 159 => decide
  | 160 => decide
  | 161 => decide
  | 162 => decide
  | 163 => decide
  | 164 => decide
  | 165 => decide
  | 166 => decide
  | 167 => decide
  | 168 => decide
  | 169 => decide
  | 170 => decide
  | 171 => decide
  | 172 => decide
  | 173 => decide
  | 174 => decide
  | 175 => decide
  | 176 => decide
  | 177 => decide
  | 178 => decide
  | 179 => decide
  | 180 => decide
  | 181 => decide
  | 182 => decide
  | 183 => decide
  | 184 => decide
  | 185 => decide
  | 186 => decide
  | 187 => decide
  | 188 => decide
  | 189 => decide
  | 190 => decide
  | 191 => decide
  | 192 => decide
  | 193 => decide
  | 194 => decide
  | 195 => decide
  | 196 => decide
  | 197 => decide
  | 198 => decide
  | 199 => decide
  | 200 => decide
  | 201 => decide
  | 202 => decide
  | 203 => decide
  | 204 => decide
  | 205 => decide
  | 206 => decide
  | 207 => decide
  | 208 => decide
  | 209 => decide
  | 210 => decide
  | 211 => decide
  | 212 => decide
  | 213 => decide
  | 214 => decide
  | 215 => decide
  | 216 => decide
  | 217 => decide
  | 218 => decide
  | 219 => decide
  | 220 => decide
  | 221 => decide
  | 222 => decide
  | 223 => decide
  | 224 => decide
  | 225 => decide
  | 226 => decide
  | 227 => decide
  | 228 => decide
  | 229 => decide
  | 230 => decide
  | 231 => decide
  | 232 => decide
  | 233 => decide
  | 234 => decide
  | 235 => decide
  | 236 => decide
  | 237 => decide
  | 238 => decide
  | 239 => decide
  | 240 => decide
  | _ + 241 => omega

/-- n ≤ 264 finite check: classification of powers of two without
    digit 2 (decidable; not the full conjecture). -/
theorem erdos406_le_264 :
    ∀ n, n ≤ 264 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  match n with
  | 0 => decide
  | 1 => decide
  | 2 => decide
  | 3 => decide
  | 4 => decide
  | 5 => decide
  | 6 => decide
  | 7 => decide
  | 8 => decide
  | 9 => decide
  | 10 => decide
  | 11 => decide
  | 12 => decide
  | 13 => decide
  | 14 => decide
  | 15 => decide
  | 16 => decide
  | 17 => decide
  | 18 => decide
  | 19 => decide
  | 20 => decide
  | 21 => decide
  | 22 => decide
  | 23 => decide
  | 24 => decide
  | 25 => decide
  | 26 => decide
  | 27 => decide
  | 28 => decide
  | 29 => decide
  | 30 => decide
  | 31 => decide
  | 32 => decide
  | 33 => decide
  | 34 => decide
  | 35 => decide
  | 36 => decide
  | 37 => decide
  | 38 => decide
  | 39 => decide
  | 40 => decide
  | 41 => decide
  | 42 => decide
  | 43 => decide
  | 44 => decide
  | 45 => decide
  | 46 => decide
  | 47 => decide
  | 48 => decide
  | 49 => decide
  | 50 => decide
  | 51 => decide
  | 52 => decide
  | 53 => decide
  | 54 => decide
  | 55 => decide
  | 56 => decide
  | 57 => decide
  | 58 => decide
  | 59 => decide
  | 60 => decide
  | 61 => decide
  | 62 => decide
  | 63 => decide
  | 64 => decide
  | 65 => decide
  | 66 => decide
  | 67 => decide
  | 68 => decide
  | 69 => decide
  | 70 => decide
  | 71 => decide
  | 72 => decide
  | 73 => decide
  | 74 => decide
  | 75 => decide
  | 76 => decide
  | 77 => decide
  | 78 => decide
  | 79 => decide
  | 80 => decide
  | 81 => decide
  | 82 => decide
  | 83 => decide
  | 84 => decide
  | 85 => decide
  | 86 => decide
  | 87 => decide
  | 88 => decide
  | 89 => decide
  | 90 => decide
  | 91 => decide
  | 92 => decide
  | 93 => decide
  | 94 => decide
  | 95 => decide
  | 96 => decide
  | 97 => decide
  | 98 => decide
  | 99 => decide
  | 100 => decide
  | 101 => decide
  | 102 => decide
  | 103 => decide
  | 104 => decide
  | 105 => decide
  | 106 => decide
  | 107 => decide
  | 108 => decide
  | 109 => decide
  | 110 => decide
  | 111 => decide
  | 112 => decide
  | 113 => decide
  | 114 => decide
  | 115 => decide
  | 116 => decide
  | 117 => decide
  | 118 => decide
  | 119 => decide
  | 120 => decide
  | 121 => decide
  | 122 => decide
  | 123 => decide
  | 124 => decide
  | 125 => decide
  | 126 => decide
  | 127 => decide
  | 128 => decide
  | 129 => decide
  | 130 => decide
  | 131 => decide
  | 132 => decide
  | 133 => decide
  | 134 => decide
  | 135 => decide
  | 136 => decide
  | 137 => decide
  | 138 => decide
  | 139 => decide
  | 140 => decide
  | 141 => decide
  | 142 => decide
  | 143 => decide
  | 144 => decide
  | 145 => decide
  | 146 => decide
  | 147 => decide
  | 148 => decide
  | 149 => decide
  | 150 => decide
  | 151 => decide
  | 152 => decide
  | 153 => decide
  | 154 => decide
  | 155 => decide
  | 156 => decide
  | 157 => decide
  | 158 => decide
  | 159 => decide
  | 160 => decide
  | 161 => decide
  | 162 => decide
  | 163 => decide
  | 164 => decide
  | 165 => decide
  | 166 => decide
  | 167 => decide
  | 168 => decide
  | 169 => decide
  | 170 => decide
  | 171 => decide
  | 172 => decide
  | 173 => decide
  | 174 => decide
  | 175 => decide
  | 176 => decide
  | 177 => decide
  | 178 => decide
  | 179 => decide
  | 180 => decide
  | 181 => decide
  | 182 => decide
  | 183 => decide
  | 184 => decide
  | 185 => decide
  | 186 => decide
  | 187 => decide
  | 188 => decide
  | 189 => decide
  | 190 => decide
  | 191 => decide
  | 192 => decide
  | 193 => decide
  | 194 => decide
  | 195 => decide
  | 196 => decide
  | 197 => decide
  | 198 => decide
  | 199 => decide
  | 200 => decide
  | 201 => decide
  | 202 => decide
  | 203 => decide
  | 204 => decide
  | 205 => decide
  | 206 => decide
  | 207 => decide
  | 208 => decide
  | 209 => decide
  | 210 => decide
  | 211 => decide
  | 212 => decide
  | 213 => decide
  | 214 => decide
  | 215 => decide
  | 216 => decide
  | 217 => decide
  | 218 => decide
  | 219 => decide
  | 220 => decide
  | 221 => decide
  | 222 => decide
  | 223 => decide
  | 224 => decide
  | 225 => decide
  | 226 => decide
  | 227 => decide
  | 228 => decide
  | 229 => decide
  | 230 => decide
  | 231 => decide
  | 232 => decide
  | 233 => decide
  | 234 => decide
  | 235 => decide
  | 236 => decide
  | 237 => decide
  | 238 => decide
  | 239 => decide
  | 240 => decide
  | 241 => decide
  | 242 => decide
  | 243 => decide
  | 244 => decide
  | 245 => decide
  | 246 => decide
  | 247 => decide
  | 248 => decide
  | 249 => decide
  | 250 => decide
  | 251 => decide
  | 252 => decide
  | 253 => decide
  | 254 => decide
  | 255 => decide
  | 256 => decide
  | 257 => decide
  | 258 => decide
  | 259 => decide
  | 260 => decide
  | 261 => decide
  | 262 => decide
  | 263 => decide
  | 264 => decide
  | _ + 265 => omega

/-- n ≤ 288 finite check: classification of powers of two without
    digit 2 (decidable; not the full conjecture). -/
theorem erdos406_le_288 :
    ∀ n, n ≤ 288 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  match n with
  | 0 => decide
  | 1 => decide
  | 2 => decide
  | 3 => decide
  | 4 => decide
  | 5 => decide
  | 6 => decide
  | 7 => decide
  | 8 => decide
  | 9 => decide
  | 10 => decide
  | 11 => decide
  | 12 => decide
  | 13 => decide
  | 14 => decide
  | 15 => decide
  | 16 => decide
  | 17 => decide
  | 18 => decide
  | 19 => decide
  | 20 => decide
  | 21 => decide
  | 22 => decide
  | 23 => decide
  | 24 => decide
  | 25 => decide
  | 26 => decide
  | 27 => decide
  | 28 => decide
  | 29 => decide
  | 30 => decide
  | 31 => decide
  | 32 => decide
  | 33 => decide
  | 34 => decide
  | 35 => decide
  | 36 => decide
  | 37 => decide
  | 38 => decide
  | 39 => decide
  | 40 => decide
  | 41 => decide
  | 42 => decide
  | 43 => decide
  | 44 => decide
  | 45 => decide
  | 46 => decide
  | 47 => decide
  | 48 => decide
  | 49 => decide
  | 50 => decide
  | 51 => decide
  | 52 => decide
  | 53 => decide
  | 54 => decide
  | 55 => decide
  | 56 => decide
  | 57 => decide
  | 58 => decide
  | 59 => decide
  | 60 => decide
  | 61 => decide
  | 62 => decide
  | 63 => decide
  | 64 => decide
  | 65 => decide
  | 66 => decide
  | 67 => decide
  | 68 => decide
  | 69 => decide
  | 70 => decide
  | 71 => decide
  | 72 => decide
  | 73 => decide
  | 74 => decide
  | 75 => decide
  | 76 => decide
  | 77 => decide
  | 78 => decide
  | 79 => decide
  | 80 => decide
  | 81 => decide
  | 82 => decide
  | 83 => decide
  | 84 => decide
  | 85 => decide
  | 86 => decide
  | 87 => decide
  | 88 => decide
  | 89 => decide
  | 90 => decide
  | 91 => decide
  | 92 => decide
  | 93 => decide
  | 94 => decide
  | 95 => decide
  | 96 => decide
  | 97 => decide
  | 98 => decide
  | 99 => decide
  | 100 => decide
  | 101 => decide
  | 102 => decide
  | 103 => decide
  | 104 => decide
  | 105 => decide
  | 106 => decide
  | 107 => decide
  | 108 => decide
  | 109 => decide
  | 110 => decide
  | 111 => decide
  | 112 => decide
  | 113 => decide
  | 114 => decide
  | 115 => decide
  | 116 => decide
  | 117 => decide
  | 118 => decide
  | 119 => decide
  | 120 => decide
  | 121 => decide
  | 122 => decide
  | 123 => decide
  | 124 => decide
  | 125 => decide
  | 126 => decide
  | 127 => decide
  | 128 => decide
  | 129 => decide
  | 130 => decide
  | 131 => decide
  | 132 => decide
  | 133 => decide
  | 134 => decide
  | 135 => decide
  | 136 => decide
  | 137 => decide
  | 138 => decide
  | 139 => decide
  | 140 => decide
  | 141 => decide
  | 142 => decide
  | 143 => decide
  | 144 => decide
  | 145 => decide
  | 146 => decide
  | 147 => decide
  | 148 => decide
  | 149 => decide
  | 150 => decide
  | 151 => decide
  | 152 => decide
  | 153 => decide
  | 154 => decide
  | 155 => decide
  | 156 => decide
  | 157 => decide
  | 158 => decide
  | 159 => decide
  | 160 => decide
  | 161 => decide
  | 162 => decide
  | 163 => decide
  | 164 => decide
  | 165 => decide
  | 166 => decide
  | 167 => decide
  | 168 => decide
  | 169 => decide
  | 170 => decide
  | 171 => decide
  | 172 => decide
  | 173 => decide
  | 174 => decide
  | 175 => decide
  | 176 => decide
  | 177 => decide
  | 178 => decide
  | 179 => decide
  | 180 => decide
  | 181 => decide
  | 182 => decide
  | 183 => decide
  | 184 => decide
  | 185 => decide
  | 186 => decide
  | 187 => decide
  | 188 => decide
  | 189 => decide
  | 190 => decide
  | 191 => decide
  | 192 => decide
  | 193 => decide
  | 194 => decide
  | 195 => decide
  | 196 => decide
  | 197 => decide
  | 198 => decide
  | 199 => decide
  | 200 => decide
  | 201 => decide
  | 202 => decide
  | 203 => decide
  | 204 => decide
  | 205 => decide
  | 206 => decide
  | 207 => decide
  | 208 => decide
  | 209 => decide
  | 210 => decide
  | 211 => decide
  | 212 => decide
  | 213 => decide
  | 214 => decide
  | 215 => decide
  | 216 => decide
  | 217 => decide
  | 218 => decide
  | 219 => decide
  | 220 => decide
  | 221 => decide
  | 222 => decide
  | 223 => decide
  | 224 => decide
  | 225 => decide
  | 226 => decide
  | 227 => decide
  | 228 => decide
  | 229 => decide
  | 230 => decide
  | 231 => decide
  | 232 => decide
  | 233 => decide
  | 234 => decide
  | 235 => decide
  | 236 => decide
  | 237 => decide
  | 238 => decide
  | 239 => decide
  | 240 => decide
  | 241 => decide
  | 242 => decide
  | 243 => decide
  | 244 => decide
  | 245 => decide
  | 246 => decide
  | 247 => decide
  | 248 => decide
  | 249 => decide
  | 250 => decide
  | 251 => decide
  | 252 => decide
  | 253 => decide
  | 254 => decide
  | 255 => decide
  | 256 => decide
  | 257 => decide
  | 258 => decide
  | 259 => decide
  | 260 => decide
  | 261 => decide
  | 262 => decide
  | 263 => decide
  | 264 => decide
  | 265 => decide
  | 266 => decide
  | 267 => decide
  | 268 => decide
  | 269 => decide
  | 270 => decide
  | 271 => decide
  | 272 => decide
  | 273 => decide
  | 274 => decide
  | 275 => decide
  | 276 => decide
  | 277 => decide
  | 278 => decide
  | 279 => decide
  | 280 => decide
  | 281 => decide
  | 282 => decide
  | 283 => decide
  | 284 => decide
  | 285 => decide
  | 286 => decide
  | 287 => decide
  | 288 => decide
  | _ + 289 => omega

end HCSMath
