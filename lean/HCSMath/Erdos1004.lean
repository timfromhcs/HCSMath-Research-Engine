/-
  HCSMath.Erdos1004 — Euler totient & distinct-run sub-lemmas for
  Erdős Problem #1004.

  Statement fidelity record (per AGENTS.md rule 8 & AGENT_PLAN_V7):
  - Source: https://erdosproblems.com/1004 (checked 2026-12-16)
  - Verbatim conjecture: "For any c > 0, if x is sufficiently large,
    is there some n ≤ x such that φ(n+1), ..., φ(n+K) are all distinct,
    where K = ⌊(log x)^c⌋?"
  - Status of full conjecture: OPEN (2026-12-16).
  - Scope of this file: standalone Euler totient `phi1004`, general
    bounds (`phi1004 n ≤ n`, `0 < n → 0 < phi1004 n`), and kernel-checked
    distinct-totient run witnesses up to K=8 (n=36 for K=8) ONLY.
    Erdős #1004 is NOT solved here.
  - Check standalone: lean lean/HCSMath/Erdos1004.lean
-/

namespace HCSMath

/-- Euler's totient function on `Nat` (0 for n = 0). -/
def phi1004 (n : Nat) : Nat :=
  ((List.range n).filter (fun k => Nat.gcd k n == 1)).length

/-- True iff all elements of a `Nat` list are pairwise distinct. -/
def allDistinct1004 : List Nat → Bool
  | [] => true
  | x :: xs => !(xs.contains x) && allDistinct1004 xs

/-- True iff φ(n+1), ..., φ(n+k) are all pairwise distinct. -/
def distinctPhiRun (n k : Nat) : Bool :=
  allDistinct1004 ((List.range k).map (fun i => phi1004 (n + i + 1)))

theorem phi1004_zero : phi1004 0 = 0 := rfl

theorem phi1004_one : phi1004 1 = 1 := by decide

theorem phi1004_two : phi1004 2 = 1 := by decide

theorem phi1004_three : phi1004 3 = 2 := by decide

theorem phi1004_four : phi1004 4 = 2 := by decide

theorem phi1004_five : phi1004 5 = 4 := by decide

theorem phi1004_le (n : Nat) : phi1004 n ≤ n := by
  unfold phi1004
  calc ((List.range n).filter (fun k => Nat.gcd k n == 1)).length
      ≤ (List.range n).length := List.length_filter_le _ _
    _ = n := List.length_range

theorem phi1004_pos (n : Nat) (hn : 0 < n) : 0 < phi1004 n := by
  cases n with
  | zero => omega
  | succ m =>
    cases m with
    | zero => decide
    | succ k =>
      have hmem : 1 ∈ (List.range (k + 2)).filter (fun j => Nat.gcd j (k + 2) == 1) := by
        rw [List.mem_filter]
        refine ⟨List.mem_range.mpr (by omega), ?_⟩
        simp [Nat.gcd_one_left]
      exact List.length_pos_of_mem hmem

theorem erdos1004_run_k3_n4 : distinctPhiRun 4 3 = true := by decide

theorem erdos1004_run_k5_n10 : distinctPhiRun 10 5 = true := by decide

theorem erdos1004_run_k6_n16 : distinctPhiRun 16 6 = true := by decide

theorem erdos1004_run_k7_n16 : distinctPhiRun 16 7 = true := by decide

/-- K=8 witness: φ(37)..φ(44) = 36,18,24,16,40,12,42,20 (pairwise distinct). -/
theorem erdos1004_run_k8_n36 : distinctPhiRun 36 8 = true := by decide

end HCSMath
