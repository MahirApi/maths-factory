import MathsFactory.OeisA394343.Statement

namespace MathsFactory.OeisA394343

/-- The product is odd exactly when the gcd is even, so the division in
the OEIS definition is exact for every pair of positive legs. -/
theorem numerator_even {x y : ℕ} (hx : 0 < x) (hy : 0 < y) :
    2 ∣ x * y + Nat.gcd (x - 1) (y - 1) + 1 := by
  have hg : 2 ∣ Nat.gcd (x - 1) (y - 1) ↔ 2 ∣ x - 1 ∧ 2 ∣ y - 1 :=
    Nat.dvd_gcd_iff
  have hp := Nat.mul_mod x y 2
  have ex : x % 2 = 0 ∨ x % 2 = 1 := by omega
  have ey : y % 2 = 0 ∨ y % 2 = 1 := by omega
  rcases ex with h | h <;> rcases ey with h' | h' <;> rw [h, h'] at hp <;> omega

/-- The draft's unrestricted doubled equation gives the same membership
test as the original quotient with the leg bounds of the OEIS program. -/
theorem isTerm_iff_bounded (k : ℕ) :
    IsTerm k ↔ 2 ≤ k ∧ ¬ ∃ a b : ℕ, 3 ≤ b ∧ b ≤ a ∧ a < k ∧
      k = (a * b + Nat.gcd (a - 1) (b - 1) + 1) / 2 := by
  unfold IsTerm
  apply and_congr_right'
  apply not_congr
  constructor
  · rintro ⟨x, y, hx, hy, h⟩
    rcases le_total y x with hle | hle
    · have := Nat.mul_le_mul_left x hy
      exact ⟨x, y, hy, hle, by omega, by omega⟩
    · rw [Nat.mul_comm x y, Nat.gcd_comm] at h
      have := Nat.mul_le_mul_left y hx
      exact ⟨y, x, hx, hle, by omega, by omega⟩
  · rintro ⟨a, b, hb, hba, _, h⟩
    have := numerator_even (x := a) (y := b) (by omega) (by omega)
    exact ⟨a, b, hb.trans hba, hb, by omega⟩

end MathsFactory.OeisA394343
