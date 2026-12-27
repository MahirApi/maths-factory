import MathsFactory.OeisA392210.Statement

/-!
Support for the statement (claude-opus-5-5): cutting the infinite nested square off after `d`
squarings does not change the coefficient of `x^n` once `d >= n - 1`. So `a n`, which reads the
coefficient from `nest n 0`, is the coefficient of `x^n` in the infinitely nested square, and
every deeper cut-off gives the same number.
-/

namespace MathsFactory.OeisA392210

open PowerSeries

theorem X_dvd_term (m : ℕ) : (X : PowerSeries ℤ) ∣ term m :=
  ⟨_, rfl⟩

/-- Every level of the nested square has zero constant term. -/
theorem X_dvd_nest : ∀ k m : ℕ, (X : PowerSeries ℤ) ∣ nest k m
  | 0, m => X_dvd_term m
  | k + 1, m => dvd_add (X_dvd_term m) (dvd_pow (X_dvd_nest k (m + 1)) two_ne_zero)

/-- One more squaring changes `nest k m` only by a multiple of `x^(k+2)`. -/
theorem X_pow_dvd_nest_succ_sub : ∀ k m : ℕ,
    (X : PowerSeries ℤ) ^ (k + 2) ∣ nest (k + 1) m - nest k m
  | 0, m => by
    rw [show nest (0 + 1) m - nest 0 m = term (m + 1) ^ 2 by simp [nest]]
    exact pow_dvd_pow_of_dvd (X_dvd_term _) 2
  | k + 1, m => by
    rw [show nest (k + 1 + 1) m - nest (k + 1) m
        = (nest (k + 1) (m + 1) - nest k (m + 1)) * (nest (k + 1) (m + 1) + nest k (m + 1)) by
      simp only [nest]; ring]
    rw [pow_succ]
    exact mul_dvd_mul (X_pow_dvd_nest_succ_sub k (m + 1))
      (dvd_add (X_dvd_nest _ _) (X_dvd_nest _ _))

theorem coeff_nest_succ (k m n : ℕ) (h : n < k + 2) :
    coeff n (nest (k + 1) m) = coeff n (nest k m) := by
  have := (X_pow_dvd_iff.mp (X_pow_dvd_nest_succ_sub k m)) n h
  rw [map_sub, sub_eq_zero] at this
  exact this

theorem coeff_nest_add (d m n : ℕ) (h : n < d + 2) :
    ∀ j, coeff n (nest (d + j) m) = coeff n (nest d m)
  | 0 => rfl
  | j + 1 => by
    rw [← coeff_nest_add d m n h j, ← Nat.add_assoc]
    exact coeff_nest_succ _ _ _ (by omega)

/-- For every cut-off depth `d >= n - 1`, the coefficient of `x^n` is `a n`. -/
theorem coeff_nest_eq_a (n d : ℕ) (h : n ≤ d + 1) : coeff n (nest d 0) = a n := by
  have h1 := coeff_nest_add (n - 1) 0 n (by omega) (d - (n - 1))
  have h2 := coeff_nest_add (n - 1) 0 n (by omega) (n - (n - 1))
  rw [show n - 1 + (d - (n - 1)) = d by omega] at h1
  rw [show n - 1 + (n - (n - 1)) = n by omega] at h2
  rw [a, h1, h2]

end MathsFactory.OeisA392210
