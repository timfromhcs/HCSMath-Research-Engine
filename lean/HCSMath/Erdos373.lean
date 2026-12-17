/-
  HCSMath.Erdos373 — Factorial product identities, divisibility
  lemmas & finite checks for Erdős Problem #373.

  Statement fidelity record (per AGENTS.md rule 8 & AGENT_PLAN_V7):
  - Source: https://erdosproblems.com/373 (checked 2026-12-16)
  - Verbatim conjecture: "Show that the equation
    n! = a_1! a_2! ... a_k! with n > a_1 ≥ a_2 ≥ ... ≥ a_k ≥ 2
    has only finitely many nontrivial solutions (i.e. excluding
    (m!)! = m! (m!-1)!)."
  - Status of full conjecture: OPEN (2026-12-16).
  - Scope of this file: exact factorial divisibility/monotonicity
    lemmas, the infinite trivial family, known non-trivial examples
    (n=9, 10, 16), and non-existence of 2-factor solutions for
    2 ≤ n ≤ 5 ONLY. n=6 is an explicit exception: 6! = 5!·3!
    (`erdos373_six_factor_two`). Erdős #373 is NOT solved here.
  - Check standalone: lean lean/HCSMath/Erdos373.lean
-/

namespace HCSMath

/-- Standard factorial on `Nat` (local name to keep file standalone). -/
def fact373 : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * fact373 n

theorem fact373_pos (n : Nat) : 0 < fact373 n := by
  induction n with
  | zero => decide
  | succ k ih =>
    simp only [fact373]
    exact Nat.mul_pos (Nat.succ_pos k) ih

theorem fact373_dvd_succ (n : Nat) : fact373 n ∣ fact373 (n + 1) :=
  ⟨n + 1, by simp [fact373, Nat.mul_comm]⟩

theorem fact373_dvd_of_le {m n : Nat} (h : m ≤ n) : fact373 m ∣ fact373 n := by
  induction n with
  | zero =>
    have hm : m = 0 := by omega
    subst hm
    exact Nat.dvd_refl _
  | succ k ih =>
    by_cases hmk : m ≤ k
    · exact Nat.dvd_trans (ih hmk) (fact373_dvd_succ k)
    · have hm : m = k + 1 := by omega
      subst hm
      exact Nat.dvd_refl _

theorem dvd_fact373_of_le {p n : Nat} (hp : 0 < p) (hpn : p ≤ n) :
    p ∣ fact373 n := by
  induction n with
  | zero => omega
  | succ k ih =>
    by_cases hpk : p ≤ k
    · exact Nat.dvd_trans (ih hpk) (fact373_dvd_succ k)
    · have heq : p = k + 1 := by omega
      subst heq
      exact ⟨fact373 k, by simp [fact373]⟩

theorem fact373_strict_mono {m n : Nat} (hm : 1 ≤ m) (hmn : m < n) :
    fact373 m < fact373 n := by
  induction n with
  | zero => omega
  | succ k ih =>
    have hpos : 0 < fact373 k := fact373_pos k
    have hstep : fact373 k < fact373 (k + 1) := by
      by_cases hk : k = 0
      · subst hk; omega
      · simp only [fact373]
        have hk1 : 1 < k + 1 := by omega
        calc fact373 k = 1 * fact373 k := (Nat.one_mul _).symm
          _ < (k + 1) * fact373 k := Nat.mul_lt_mul_of_pos_right hk1 hpos
    by_cases hmk : m < k
    · exact Nat.lt_trans (ih hmk) hstep
    · have heq : m = k := by omega
      subst heq
      exact hstep

theorem erdos373_trivial_family (k : Nat) (_hk : 1 ≤ k) :
    fact373 (fact373 k) = fact373 k * fact373 (fact373 k - 1) := by
  have hpos : 0 < fact373 k := fact373_pos k
  cases h : fact373 k with
  | zero => omega
  | succ m =>
    simp only [fact373, Nat.add_sub_cancel]

theorem erdos373_example_10 :
    fact373 10 = fact373 7 * fact373 6 := by
  decide

theorem erdos373_example_10_three_factor :
    fact373 10 = fact373 7 * fact373 5 * fact373 3 := by
  decide

theorem erdos373_example_9 :
    fact373 9 = fact373 7 * fact373 3 * fact373 3 * fact373 2 := by
  decide

theorem erdos373_example_16 :
    fact373 16 = fact373 14 * fact373 5 * fact373 2 := by
  decide

theorem erdos373_no_two_factor_le_5 :
    (List.range 4).all (fun i =>
      let n := i + 2
      (List.range n).all (fun a =>
        (List.range (a + 1)).all (fun b =>
          !(2 ≤ b && a < n && fact373 n == fact373 a * fact373 b)))) = true := by
  decide

/-- Explicit exception to the ≤6 extension: 6! = 5!·3! is a genuine
    2-factor solution (nontrivial, not of the (m!)! = m!(m!-1)! form). -/
theorem erdos373_six_factor_two :
    fact373 6 = fact373 5 * fact373 3 := by
  decide

end HCSMath
