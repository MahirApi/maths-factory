import Mathlib
import MathsFactory.OeisA270392.Statement

/-!
# OEIS A270392: proof

Long division gives `n * dᵢ₊₁ + rᵢ₊₁ = 10 * rᵢ` at every step. Summing over one full
period, where the remainders return to their starting value, gives
`n * (digit sum) = 9 * (sum of the remainders)`. So 9 ∣ n * a(n), and if 9 does not divide n,
then 3 ∣ a(n).
-/

namespace MathsFactory.OeisA270392

open Finset

/-- One long-division step: `n * digit n i + rem n (i+1) = 10 * rem n i`. -/
theorem step (n i : ℕ) : n * digit n i + rem n (i + 1) = 10 * rem n i :=
  Nat.div_add_mod (10 * rem n i) n

/-- Over any stretch `s, ..., s+L-1` with `rem n (s+L) = rem n s`,
`n * (digit sum) = 9 * (remainder sum)`. -/
theorem key (n s L : ℕ) (h : rem n (s + L) = rem n s) :
    n * ∑ i ∈ range L, digit n (s + i) = 9 * ∑ i ∈ range L, rem n (s + i) := by
  have hshift : ∑ i ∈ range L, rem n (s + i + 1) = ∑ i ∈ range L, rem n (s + i) := by
    have e1 := Finset.sum_range_succ (fun i => rem n (s + i)) L
    have e2 := Finset.sum_range_succ' (fun i => rem n (s + i)) L
    simp only [Nat.add_zero, ← Nat.add_assoc] at e1 e2
    rw [h] at e1
    omega
  have hsum : ∑ i ∈ range L, (n * digit n (s + i) + rem n (s + i + 1)) =
      ∑ i ∈ range L, 10 * rem n (s + i) :=
    Finset.sum_congr rfl (fun i _ => step n (s + i))
  rw [Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.mul_sum, hshift] at hsum
  omega

/-- The chosen preperiod and period satisfy `rem n (s + L) = rem n s`. -/
theorem period_spec (n : ℕ) : rem n (preperiod n + period n) = rem n (preperiod n) := by
  by_cases hne : {L : ℕ | 0 < L ∧ rem n (preperiod n + L) = rem n (preperiod n)}.Nonempty
  · exact (Nat.sInf_mem hne).2
  · rw [Set.not_nonempty_iff_eq_empty] at hne
    have : period n = 0 := by
      unfold period
      rw [hne, Nat.sInf_empty]
    rw [this, Nat.add_zero]

theorem proof : Claim := by
  intro n _ h9
  have h9' : 9 ∣ n * a n := ⟨_, key n _ _ (period_spec n)⟩
  by_contra h3
  have hc3 : Nat.Coprime 3 (a n) := (Nat.Prime.coprime_iff_not_dvd Nat.prime_three).2 h3
  have hc : Nat.Coprime 9 (a n) := by
    simpa using Nat.Coprime.pow_left 2 hc3
  exact h9 (hc.dvd_of_dvd_mul_right h9')

end MathsFactory.OeisA270392
