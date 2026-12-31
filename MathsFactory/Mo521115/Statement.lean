import Mathlib

/-!
MathOverflow 521115 (asked 2026-12-30),
https://mathoverflow.net/questions/521115/a-generalization-of-imo-1988-problem-6-are-2-3-7-and-37-the-only-solutions

Question, as quoted in `problems/mo-521115/problem.md` (LaTeX written in plain text):
"Determine all integers n >= 2 for which the following property holds: For any positive
integers x_1, x_2, ..., x_n, if
  k = (sum_{i=1}^{n} x_i^2) / (prod_{i=1}^{n} x_i + 1) in Z,
then there exist positive integers y_1, y_2, ..., y_{n-1} such that
  k = sum_{j=1}^{n-1} y_j^2.
... Conjecture: We conjecture that the property holds if and only if n in {2,3,7,37}."

Encoding:
* The tuple `x_1, …, x_n` is `x : Fin n → ℕ` with every entry `> 0`; likewise
  `y : Fin (n - 1) → ℕ` with every entry `> 0`. Here `n - 1` is exact since `n ≥ 2`.
* "`k ∈ ℤ`" is read as: `k` is a natural number with `∑ x_i^2 = k * (∏ x_i + 1)`. The quotient
  is positive whenever it exists, so taking `k : ℕ` instead of `k : ℤ` loses nothing, and the
  equation pins `k` down uniquely because `∏ x_i + 1 > 0`.
* `Good n` is the property of the question; `Claim` is the conjectured answer
  `Good n ↔ n ∈ {2, 3, 7, 37}` for every `n ≥ 2`.
-/

namespace MathsFactory.Mo521115

/-- The property of the question for a given `n`: whenever `∏ x_i + 1` divides `∑ x_i^2`
(positive integers `x_i`), the quotient `k` is a sum of `n - 1` squares of positive integers. -/
def Good (n : ℕ) : Prop :=
  ∀ x : Fin n → ℕ, (∀ i, 0 < x i) →
    ∀ k : ℕ, ∑ i, x i ^ 2 = k * (∏ i, x i + 1) →
      ∃ y : Fin (n - 1) → ℕ, (∀ j, 0 < y j) ∧ k = ∑ j, y j ^ 2

/-! ### Sanity checks -/

-- n = 2, x = (1, 1): (1 + 1) / (1 + 1) = 1 = 1^2 (IMO 1988 Q6 case).
example : ∑ i : Fin 2, (![1, 1] : Fin 2 → ℕ) i ^ 2 = 1 * (∏ i : Fin 2, (![1, 1] : Fin 2 → ℕ) i + 1) := by
  decide

-- n = 2, x = (2, 8): (4 + 64) / (16 + 1) = 4 = 2^2.
example : ∑ i : Fin 2, (![2, 8] : Fin 2 → ℕ) i ^ 2 = 4 * (∏ i : Fin 2, (![2, 8] : Fin 2 → ℕ) i + 1) := by
  decide

-- n = 4, x = (1, 1, 1, 1): 4 / 2 = 2, which is not a sum of 3 positive squares (4 fails).
example : ∑ i : Fin 4, (![1, 1, 1, 1] : Fin 4 → ℕ) i ^ 2 =
    2 * (∏ i : Fin 4, (![1, 1, 1, 1] : Fin 4 → ℕ) i + 1) := by
  decide

-- n = 5, x = (1, 2, 2, 2, 2): 17 / 17 = 1, not a sum of 4 positive squares (5 fails).
example : ∑ i : Fin 5, (![1, 2, 2, 2, 2] : Fin 5 → ℕ) i ^ 2 =
    1 * (∏ i : Fin 5, (![1, 2, 2, 2, 2] : Fin 5 → ℕ) i + 1) := by
  decide

/-- The conjectured answer: for `n ≥ 2`, the property holds exactly for `n ∈ {2, 3, 7, 37}`. -/
def Claim : Prop :=
  ∀ n : ℕ, 2 ≤ n → (Good n ↔ (n = 2 ∨ n = 3 ∨ n = 7 ∨ n = 37))

end MathsFactory.Mo521115
