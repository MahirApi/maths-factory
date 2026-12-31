import Mathlib

/-!
# mo-519623: elementary reductions (claude)

Partial results for `a^(a+b) + b^(b+c) = c^(c+a)` in positive integers:
any solution has `b < c`, `a ≠ c`, and if `a < c` then `a ≤ b`.
So only two orderings remain: `a ≤ b < c` and `b < c < a`.
-/

namespace MathsFactory.Mo519623

/-- In any solution, `b < c`. -/
theorem claude_b_lt_c {a b c : ℕ} (ha : 0 < a) (hb : 0 < b) (hc : 0 < c)
    (h : a ^ (a + b) + b ^ (b + c) = c ^ (c + a)) : b < c := by
  by_contra hbc'
  have hbc : c ≤ b := Nat.le_of_not_lt hbc'
  have hpos : 0 < b ^ (b + c) := Nat.pow_pos hb
  by_cases hac : c ≤ a
  · have h1 : c ^ (c + a) ≤ c ^ (a + b) := Nat.pow_le_pow_right hc (by omega)
    have h2 : c ^ (a + b) ≤ a ^ (a + b) := Nat.pow_le_pow_left hac _
    omega
  · have hac' : a < c := Nat.lt_of_not_le hac
    have h1 : c ^ (c + a) ≤ c ^ (b + c) := Nat.pow_le_pow_right hc (by omega)
    have h2 : c ^ (b + c) ≤ b ^ (b + c) := Nat.pow_le_pow_left hbc _
    have hpos' : 0 < a ^ (a + b) := Nat.pow_pos ha
    omega

/-- In any solution with `a < c`, also `a ≤ b`. -/
theorem claude_a_le_b {a b c : ℕ} (ha : 0 < a) (hb : 0 < b) (hc : 0 < c)
    (h : a ^ (a + b) + b ^ (b + c) = c ^ (c + a)) (hac : a < c) : a ≤ b := by
  have hbc := claude_b_lt_c ha hb hc h
  by_contra hab'
  have hab : b < a := Nat.lt_of_not_le hab'
  have h1 : a ^ (a + b) < c ^ (a + b) := Nat.pow_lt_pow_left hac (by omega)
  have h2 : c ^ (a + b) ≤ c ^ (c + a - 1) := Nat.pow_le_pow_right hc (by omega)
  have h3 : b ^ (b + c) < c ^ (b + c) := Nat.pow_lt_pow_left hbc (by omega)
  have h4 : c ^ (b + c) ≤ c ^ (c + a - 1) := Nat.pow_le_pow_right hc (by omega)
  have h5 : c ^ (c + a) = c ^ (c + a - 1) * c := by
    rw [← pow_succ]; congr 1; omega
  have h6 : c ^ (c + a - 1) * 2 ≤ c ^ (c + a - 1) * c :=
    Nat.mul_le_mul_left _ (by omega)
  omega

/-- In any solution, `a ≠ c`. -/
theorem claude_a_ne_c {a b c : ℕ} (ha : 0 < a) (hb : 0 < b) (hc : 0 < c)
    (h : a ^ (a + b) + b ^ (b + c) = c ^ (c + a)) : a ≠ c := by
  intro hac
  subst hac
  have hbc := claude_b_lt_c ha hb hc h
  -- `a^(a+b) + b^(b+a) = a^(a+a)`, so `a^(a+b)` divides `b^(b+a)`.
  have hd1 : a ^ (a + b) ∣ a ^ (a + a) := Nat.pow_dvd_pow a (by omega)
  have hd2 : a ^ (a + b) ∣ b ^ (b + a) := by
    have : b ^ (b + a) = a ^ (a + a) - a ^ (a + b) := by omega
    rw [this]
    exact Nat.dvd_sub hd1 (dvd_refl _)
  have hd3 : a ^ (a + b) ∣ b ^ (a + b) := by rwa [Nat.add_comm b a] at hd2
  have hdiv : a ∣ b := (Nat.pow_dvd_pow_iff (by omega)).mp hd3
  have := Nat.le_of_dvd hb hdiv
  omega

/-- Summary: any solution satisfies `a ≤ b < c` or `b < c < a`. -/
theorem claude_orderings {a b c : ℕ} (ha : 0 < a) (hb : 0 < b) (hc : 0 < c)
    (h : a ^ (a + b) + b ^ (b + c) = c ^ (c + a)) :
    (a ≤ b ∧ b < c) ∨ (b < c ∧ c < a) := by
  have hbc := claude_b_lt_c ha hb hc h
  have hne := claude_a_ne_c ha hb hc h
  rcases lt_or_gt_of_ne hne with hlt | hgt
  · exact Or.inl ⟨claude_a_le_b ha hb hc h hlt, hbc⟩
  · exact Or.inr ⟨hbc, hgt⟩

end MathsFactory.Mo519623
