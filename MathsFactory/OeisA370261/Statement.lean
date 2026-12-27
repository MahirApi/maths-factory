import Mathlib

/-!
OEIS A370261, https://oeis.org/A370261 (offset 1, entry by Peter Bala, Mar 11 2024):
"a(n) = sqrt(A370259(2*n)/(n+1)) for n >= 1."
Comment: "The sequence is conjectured to be integral."
Formula: "a(n) = sqrt( (T(2*n, 2*n+1) - 1)/((n+1)*(2*n)^3) ), where T(n, x) is the n-th
Chebyshev polynomial of the first kind."

OEIS A370259, https://oeis.org/A370259 (offset 1):
"a(n) = (T(n,n+1) - 1)/n^3 for n >= 1, where T(n,x) is the n-th Chebyshev polynomial of the
first kind."

Formalization choices:
* `T ℝ k` is Mathlib's Chebyshev polynomial of the first kind (`T 0 = 1`, `T 1 = X`,
  `T (k+2) = 2 X T (k+1) - T k`), indexed by `ℤ`; a natural index is cast to `ℤ`.
* Both sequences are defined as real numbers, literally as in the source: A370259 with real
  division by `n^3`, and A370261 with the real square root `Real.sqrt`. Unfolding A370259(2n)
  gives the entry's second formula, `(T(2n, 2n+1) - 1)/(2n)^3/(n+1)`.
* "integral": the claim says that for every `n ≥ 1` the real number `a(n)` equals an integer.
* The examples check A370259(1..4) = 1, 2, 9, 75 and A370261(1..3) = 1, 5, 65 against the
  entries' data.
-/

namespace MathsFactory.OeisA370261

open Polynomial Polynomial.Chebyshev

/-- A370259: `a(n) = (T(n, n+1) - 1)/n^3`, as a real number. -/
noncomputable def a370259 (n : ℕ) : ℝ :=
  ((T ℝ n).eval ((n : ℝ) + 1) - 1) / (n : ℝ) ^ 3

/-- A370261: `a(n) = sqrt(A370259(2n)/(n+1))` for `n ≥ 1`, with the real square root. -/
noncomputable def a (n : ℕ) : ℝ :=
  Real.sqrt (a370259 (2 * n) / ((n : ℝ) + 1))

/- A370259(1), ..., A370259(4) = 1, 2, 9, 75. -/
example : a370259 1 = 1 := by
  unfold a370259; norm_num

example : a370259 2 = 2 := by
  unfold a370259; norm_num [T_two]

example : a370259 3 = 9 := by
  have hT : (T ℝ 3).eval 4 = 244 := by
    rw [show (3 : ℤ) = 1 + 2 by norm_num, T_add_two]
    simp [T_two]; norm_num
  unfold a370259; norm_num [hT]

example : a370259 4 = 75 := by
  have hT : (T ℝ 4).eval 5 = 4801 := by
    rw [show (4 : ℤ) = 2 * 2 by norm_num, T_mul, eval_comp]
    simp [T_two]; norm_num
  unfold a370259; norm_num [hT]

/- A370261(1), A370261(2), A370261(3) = 1, 5, 65. -/
example : a 1 = 1 := by
  have h : a370259 (2 * 1) / (((1 : ℕ) : ℝ) + 1) = 1 ^ 2 := by
    unfold a370259; norm_num [T_two]
  unfold a; rw [h, Real.sqrt_sq (by norm_num)]

example : a 2 = 5 := by
  have hT : (T ℝ 4).eval 5 = 4801 := by
    rw [show (4 : ℤ) = 2 * 2 by norm_num, T_mul, eval_comp]
    simp [T_two]; norm_num
  have h : a370259 (2 * 2) / (((2 : ℕ) : ℝ) + 1) = 5 ^ 2 := by
    unfold a370259; norm_num [hT]
  unfold a; rw [h, Real.sqrt_sq (by norm_num)]

example : a 3 = 65 := by
  have hT : (T ℝ 6).eval 7 = 3650401 := by
    rw [show (6 : ℤ) = 2 * 3 by norm_num, T_mul, eval_comp,
      show (3 : ℤ) = 1 + 2 by norm_num, T_add_two]
    simp [T_two]; norm_num
  have h : a370259 (2 * 3) / (((3 : ℕ) : ℝ) + 1) = 65 ^ 2 := by
    unfold a370259; norm_num [hT]
  unfold a; rw [h, Real.sqrt_sq (by norm_num)]

/-- Peter Bala's conjecture in A370261: the sequence is integral, that is, `a(n)` is an
integer for every `n ≥ 1`. -/
def Claim : Prop :=
  ∀ n : ℕ, 1 ≤ n → ∃ m : ℤ, a n = m

end MathsFactory.OeisA370261
