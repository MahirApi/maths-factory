import MathsFactory.Erdos677.OpenaiGap

/-! A finite bound on the endpoints for each fixed length and separation. -/

namespace MathsFactory.Erdos677

open Finset

/-- If L is a multiple of r consecutive terms, then (r-1)! L is a
multiple of their product. Subtract the two overlapping shorter blocks. -/
private theorem prod_block_dvd {L : ℕ} (r m : ℕ)
    (h : ∀ j ≤ r, m + 1 + j ∣ L) :
    (m + 1).ascFactorial (r + 1) ∣ r.factorial * L := by
  induction r generalizing m with
  | zero => simpa [Nat.ascFactorial_succ] using h 0 (by omega)
  | succ r ih =>
    have left := ih m (fun j hj => h j (by omega))
    have right := ih (m + 1) (by
      intro j hj
      rw [show m + 1 + 1 + j = m + 1 + (j + 1) by omega]
      exact h _ (by omega))
    have l : (m + 1).ascFactorial (r + 2) ∣
        (m + 1 + (r + 1)) * (r.factorial * L) := by
      rw [Nat.ascFactorial_succ]
      exact Nat.mul_dvd_mul_left _ left
    have u : (m + 1).ascFactorial (r + 2) ∣
        (m + 1) * (r.factorial * L) := by
      rw [Nat.ascFactorial_succ, ← Nat.succ_ascFactorial]
      exact Nat.mul_dvd_mul_left _ right
    have diff := Nat.dvd_sub l u
    rw [← Nat.sub_mul, Nat.add_sub_cancel_left] at diff
    rw [Nat.factorial_succ, Nat.mul_assoc]
    exact diff

/-- Group the first r+1 pairs. The union of their difference intervals
has length k+r, and the binomial divisor grows with the starting point. -/
theorem gap_choose_dvd {m n k r : ℕ} (h : n + k ≤ m)
    (he : lcmInterval m k = lcmInterval n k) (hr : r < k) :
    (r + 1) * (m + (r + 1)).choose (r + 1) ∣
      lcmInterval (m - n - k) (k + r) := by
  have hp := prod_block_dvd (L := lcmInterval (m - n - k) (k + r)) r m (by
    intro j hj
    apply ((gap_iff h).mp he j (by omega)).2.trans
    apply Finset.lcm_dvd
    intro z hz
    rw [mem_Ioc] at hz
    exact Finset.dvd_lcm (f := id) (mem_Ioc.mpr (by omega)))
  rw [Nat.ascFactorial_eq_factorial_mul_choose, Nat.factorial_succ,
      Nat.mul_comm (r + 1) r.factorial, Nat.mul_assoc] at hp
  exact Nat.dvd_of_mul_dvd_mul_left (Nat.factorial_pos r) hp

/-- Taking all k pairs leaves a bound involving only the separation and length. -/
theorem full_gap_dvd {m n k : ℕ} (hk : 0 < k) (h : n + k ≤ m)
    (he : lcmInterval m k = lcmInterval n k) :
    k * (m + k).choose k ∣ lcmInterval (m - n - k) (2 * k - 1) := by
  have hd := gap_choose_dvd (r := k - 1) h he (by omega)
  rw [show k - 1 + 1 = k by omega, show k + (k - 1) = 2 * k - 1 by omega] at hd
  exact hd

/-- The cutoff used in gaps.py for the tail beyond the bounded scan. -/
theorem gap_cutoff {m n k B : ℕ} (hk : 0 < k) (h : n + k ≤ m)
    (he : lcmInterval m k = lcmInterval n k) (hb : B < m + k) :
    k * (B + 1).choose k ≤ lcmInterval (m - n - k) (2 * k - 1) := by
  have hpos : 0 < lcmInterval (m - n - k) (2 * k - 1) := by
    apply Nat.pos_of_ne_zero
    apply Finset.lcm_ne_zero_iff.mpr
    intro x hx
    rw [mem_Ioc] at hx
    change x ≠ 0
    omega
  exact (Nat.mul_le_mul_left _ (Nat.choose_le_choose k hb)).trans
    (Nat.le_of_dvd hpos (full_gap_dvd hk h he))

end MathsFactory.Erdos677
