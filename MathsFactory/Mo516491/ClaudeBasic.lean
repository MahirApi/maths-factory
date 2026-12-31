import Mathlib
import MathsFactory.Mo516491.Statement

/-!
# mo-516491: basic facts about `T` (claude helper)

`T j m` is attained (the defining set is nonempty) and `T j m ≤ 4` for `m ≥ 1`.
-/

namespace MathsFactory.Mo516491

/-- The set defining `T j m` is nonempty when `m ≥ 1`: `k = 2` works for odd `j`,
`k = 4` for even `j`. -/
theorem T_set_nonempty (j m : ℕ) (hm : 1 ≤ m) :
    ∃ k, k ≤ 4 ∧ 1 ≤ k ∧
      1 < Nat.gcd (j + (2 * m - 1) * Nat.choose k 2) ((2 * m - 1) * k) := by
  have hM : (2 * m - 1) % 2 = 1 := by omega
  have hMpos : 0 < 2 * m - 1 := by omega
  rcases Nat.even_or_odd j with hj | hj
  · refine ⟨4, by norm_num, by norm_num, ?_⟩
    have h1 : 2 ∣ j + (2 * m - 1) * Nat.choose 4 2 := by
      have : Nat.choose 4 2 = 6 := by decide
      rw [this]
      obtain ⟨r, hr⟩ := hj
      exact ⟨r + 3 * (2 * m - 1), by rw [hr]; ring⟩
    have h2 : 2 ∣ (2 * m - 1) * 4 := ⟨2 * (2 * m - 1), by ring⟩
    have hpos : 0 < Nat.gcd (j + (2 * m - 1) * Nat.choose 4 2) ((2 * m - 1) * 4) :=
      Nat.gcd_pos_of_pos_right _ (by omega)
    have := Nat.le_of_dvd hpos (Nat.dvd_gcd h1 h2)
    omega
  · refine ⟨2, by norm_num, by norm_num, ?_⟩
    have h1 : 2 ∣ j + (2 * m - 1) * Nat.choose 2 2 := by
      rw [Nat.choose_self, mul_one]
      obtain ⟨r, hr⟩ := hj
      omega
    have h2 : 2 ∣ (2 * m - 1) * 2 := ⟨2 * m - 1, by ring⟩
    have hpos : 0 < Nat.gcd (j + (2 * m - 1) * Nat.choose 2 2) ((2 * m - 1) * 2) :=
      Nat.gcd_pos_of_pos_right _ (by omega)
    have := Nat.le_of_dvd hpos (Nat.dvd_gcd h1 h2)
    omega

/-- `T j m` satisfies its defining property and is at most `4` (for `m ≥ 1`). -/
theorem T_spec (j m : ℕ) (hm : 1 ≤ m) :
    T j m ≤ 4 ∧ 1 ≤ T j m ∧
      1 < Nat.gcd (j + (2 * m - 1) * Nat.choose (T j m) 2) ((2 * m - 1) * T j m) := by
  obtain ⟨k, hk4, hk⟩ := T_set_nonempty j m hm
  have hne : ({k : ℕ | 1 ≤ k ∧
      1 < Nat.gcd (j + (2 * m - 1) * Nat.choose k 2) ((2 * m - 1) * k)}).Nonempty := ⟨k, hk⟩
  have hmem := Nat.sInf_mem hne
  have hle : T j m ≤ k := Nat.sInf_le hk
  exact ⟨le_trans hle hk4, hmem⟩

end MathsFactory.Mo516491
