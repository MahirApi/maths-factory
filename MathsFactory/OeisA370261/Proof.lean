import Mathlib
import MathsFactory.OeisA370261.Statement

/-!
Proof of Peter Bala's conjecture in OEIS A370261: `a(n) = sqrt((T(2n, 2n+1) - 1)/((n+1)(2n)^3))`
is an integer for every `n ≥ 1`.

Write `U` for the Chebyshev polynomials of the second kind (`U(-1) = 0`, `U 0 = 1`).
1. `2 T(n)^2 = T(2n) + T(0) = T(2n) + 1` (`T_mul_T`).
2. Pell identity: `T(n)^2 - (x^2 - 1) U(n-1)^2 = 1`, from `T(n) = U(n) - x U(n-1)` and
   `U(n)^2 + U(n-1)^2 - 2x U(n) U(n-1) = 1` (Mathlib's `S_sq_add_S_sq`, with `U(k)(x) = S(k)(2x)`).
   So `T(2n)(x) - 1 = 2 (x^2 - 1) U(n-1)(x)^2`.
3. At `x = 2n + 1`, `x^2 - 1 = 4n(n+1)`. Since `U(n-1)` has integer coefficients,
   `x - 1 = 2n` divides `U(n-1)(x) - U(n-1)(1) = U(n-1)(x) - n`, so `U(n-1)(2n+1) = n w` for an
   integer `w`, and `T(2n)(2n+1) - 1 = 8n(n+1) n^2 w^2 = (n+1)(2n)^3 w^2`.
4. Hence `A370259(2n)/(n+1) = w^2` and `a(n) = sqrt(w^2) = |w|`.
-/

namespace MathsFactory.OeisA370261

open Polynomial Polynomial.Chebyshev

/-- `T(2N)(x) - 1 = 2 (x^2 - 1) U(N-1)(x)^2` over `ℤ`. -/
theorem T_two_mul_eval_sub_one (N x : ℤ) :
    (T ℤ (2 * N)).eval x - 1 = 2 * (x ^ 2 - 1) * ((U ℤ (N - 1)).eval x) ^ 2 := by
  have h1 := congrArg (eval x) (T_mul_T ℤ N N)
  have h2 := congrArg (eval (2 * x)) (S_sq_add_S_sq ℤ (N - 1))
  have h3 := congrArg (eval x) (T_eq_U_sub_X_mul_U ℤ N)
  have hu : ∀ k : ℤ, (U ℤ k).eval x = (S ℤ k).eval (2 * x) := by
    intro k
    rw [← S_comp_two_mul_X, eval_comp]
    simp
  simp only [eval_mul, eval_add, eval_sub, eval_pow, eval_ofNat, eval_X, eval_one,
    sub_self, T_zero, sub_add_cancel] at h1 h2 h3
  rw [hu, hu] at h3
  rw [show 2 * N = N + N by ring, hu]
  linear_combination (-1 : ℤ) * h1 + 2 * h2 +
    2 * ((T ℤ N).eval x + (S ℤ N).eval (2 * x) - x * (S ℤ (N - 1)).eval (2 * x)) * h3

/-- `T(2n)(2n+1) - 1 = (n+1)(2n)^3 w^2` for some integer `w` (namely `U(n-1)(2n+1)/n`). -/
theorem exists_T_eval_sub_one_eq (n : ℕ) : ∃ w : ℤ,
    (T ℤ (2 * (n : ℤ))).eval (2 * (n : ℤ) + 1) - 1 = ((n : ℤ) + 1) * (2 * (n : ℤ)) ^ 3 * w ^ 2 := by
  have hdvd : (n : ℤ) ∣ (U ℤ ((n : ℤ) - 1)).eval (2 * (n : ℤ) + 1) := by
    have h := Polynomial.sub_dvd_eval_sub (2 * (n : ℤ) + 1) 1 (U ℤ ((n : ℤ) - 1))
    rw [U_eval_one, show (2 * (n : ℤ) + 1 - 1) = (n : ℤ) * 2 by ring] at h
    simp only [Int.cast_id, sub_add_cancel] at h
    have h' := dvd_add (dvd_trans (dvd_mul_right (n : ℤ) 2) h) (dvd_refl (n : ℤ))
    simpa using h'
  obtain ⟨w, hw⟩ := hdvd
  refine ⟨w, ?_⟩
  rw [T_two_mul_eval_sub_one, hw]
  ring

theorem proof : Claim := by
  intro n hn
  obtain ⟨w, hw⟩ := exists_T_eval_sub_one_eq n
  refine ⟨|w|, ?_⟩
  have hn' : (n : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (by omega)
  have hT : (T ℝ (2 * (n : ℤ))).eval (2 * (n : ℝ) + 1) =
      (((T ℤ (2 * (n : ℤ))).eval (2 * (n : ℤ) + 1) : ℤ) : ℝ) := by
    have := algebraMap_eval_T (R := ℤ) (R' := ℝ) (2 * (n : ℤ) + 1) (2 * (n : ℤ))
    simpa using this.symm
  have hw' : (((T ℤ (2 * (n : ℤ))).eval (2 * (n : ℤ) + 1) : ℤ) : ℝ) =
      ((n : ℝ) + 1) * (2 * (n : ℝ)) ^ 3 * (w : ℝ) ^ 2 + 1 := by
    rw [show (T ℤ (2 * (n : ℤ))).eval (2 * (n : ℤ) + 1) =
      ((n : ℤ) + 1) * (2 * (n : ℤ)) ^ 3 * w ^ 2 + 1 by linarith]
    push_cast; ring
  have key : a370259 (2 * n) / ((n : ℝ) + 1) = (w : ℝ) ^ 2 := by
    unfold a370259
    push_cast
    rw [hT, hw']
    field_simp
    ring
  unfold a
  rw [key, Real.sqrt_sq_eq_abs]
  push_cast
  rfl

end MathsFactory.OeisA370261
