import Mathlib
import MathsFactory.Mo521115.Statement

/-!
Partial results for mo-521115 (claude family).

* `sum_sq_ge`: a sum of `r` squares of positive integers is at least `r`.
* `not_good_composite`: no composite `n = d * e` (`d, e ≥ 2`) is good. Witness
  `x = (d - 1, 1, …, 1)`: `∏ x + 1 = d` and `∑ x^2 = (d-1)^2 + de - 1 = d (d + e - 2)`, so
  `k = d + e - 2 < de - 1 = n - 1`, too small to be a sum of `n - 1` positive squares.
* `not_good_five`: `5` is not good (witness `(1, 2, 2, 2, 2)`, `k = 1`).
-/

namespace MathsFactory.Mo521115

theorem sum_sq_ge (r : ℕ) (y : Fin r → ℕ) (hy : ∀ j, 0 < y j) : r ≤ ∑ j, y j ^ 2 := by
  have h : ∑ _j : Fin r, (1 : ℕ) ≤ ∑ j, y j ^ 2 := by
    apply Finset.sum_le_sum
    intro j _
    have := hy j
    have : 1 ≤ y j := this
    calc (1 : ℕ) = 1 ^ 2 := by norm_num
      _ ≤ y j ^ 2 := Nat.pow_le_pow_left this 2
  simpa using h

theorem not_good_composite (d e : ℕ) (hd : 2 ≤ d) (he : 2 ≤ e) : ¬ Good (d * e) := by
  obtain ⟨a, rfl⟩ : ∃ a, d = a + 2 := ⟨d - 2, by omega⟩
  obtain ⟨b, rfl⟩ : ∃ b, e = b + 2 := ⟨e - 2, by omega⟩
  have hm : (a + 2) * (b + 2) = (a * b + 2 * a + 2 * b + 3) + 1 := by ring
  rw [hm]
  intro h
  set m := a * b + 2 * a + 2 * b + 3 with hmdef
  have hpos : ∀ i, 0 < (Fin.cons (a + 1) (fun _ => 1) : Fin (m + 1) → ℕ) i := by
    intro i
    refine Fin.cases ?_ ?_ i
    · simp
    · intro j; simp
  have heq : ∑ i, (Fin.cons (a + 1) (fun _ => 1) : Fin (m + 1) → ℕ) i ^ 2 =
      (a + b + 2) * (∏ i, (Fin.cons (a + 1) (fun _ => 1) : Fin (m + 1) → ℕ) i + 1) := by
    rw [Fin.sum_univ_succ, Fin.prod_univ_succ]
    simp only [Fin.cons_zero, Fin.cons_succ, one_pow, Finset.sum_const, Finset.card_univ,
      Fintype.card_fin, smul_eq_mul, mul_one, Finset.prod_const_one]
    rw [hmdef]
    ring
  obtain ⟨y, hy, hk⟩ := h _ hpos (a + b + 2) heq
  have hge := sum_sq_ge (m + 1 - 1) y hy
  rw [← hk] at hge
  have : m + 1 - 1 = m := rfl
  rw [this, hmdef] at hge
  nlinarith [Nat.zero_le (a * b)]

theorem not_good_five : ¬ Good 5 := by
  intro h
  obtain ⟨y, hy, hk⟩ := h ![1, 2, 2, 2, 2] (by decide) 1 (by decide)
  have hge := sum_sq_ge (5 - 1) y hy
  rw [← hk] at hge
  norm_num at hge

end MathsFactory.Mo521115
