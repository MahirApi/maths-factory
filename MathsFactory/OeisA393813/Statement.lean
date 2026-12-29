import Mathlib

/-!
# OEIS A393813

Source: https://oeis.org/A393813 (offset 1, author Rémy Sigrist, Apr 10 2026).

Definition (paraphrasing the entry's name): a(n) is the k with 0 <= k < n and
{phi*k} < {phi*n} that maximizes {phi*k}, where {.} is the fractional part and
phi = (1 + sqrt 5)/2 is the golden ratio (A001622).

FORMULA line of the entry: "Empirically: a(n) = 0 iff n belongs to A001519,
a(n) = 1 + a(n-1) otherwise."

A001519 (https://oeis.org/A001519) is 1, 1, 2, 5, 13, 34, ..., a(m) = Fibonacci(2m-1) for m >= 0
(with Fibonacci(-1) = 1), so as a set it is { Nat.fib (2*m+1) : m >= 0 } = {1, 2, 5, 13, ...}.

Formalization: `IsA n k` says that k is a(n), i.e. k is a maximizer of `fracPhi` over
`{k < n | fracPhi k < fracPhi n}`. `Claim` says that for every n >= 1 a value a(n) exists,
that every such value is 0 exactly when n is in A001519, and that for n >= 2 outside A001519
every a(n) equals (every a(n-1)) + 1.
-/

namespace MathsFactory.OeisA393813

open Real

/-- The fractional part `{phi * k}`. -/
noncomputable def fracPhi (k : ℕ) : ℝ := Int.fract (goldenRatio * (k : ℝ))

/-- `IsA n k`: `k` is `a(n)`, the `k` in `[0, n)` with `{phi k} < {phi n}` maximizing `{phi k}`. -/
def IsA (n k : ℕ) : Prop :=
  k < n ∧ fracPhi k < fracPhi n ∧
    ∀ j : ℕ, j < n → fracPhi j < fracPhi n → fracPhi j ≤ fracPhi k

/-- Membership in A001519 = 1, 1, 2, 5, 13, 34, ... = Fibonacci(2m-1). -/
def InA001519 (n : ℕ) : Prop := ∃ m : ℕ, n = Nat.fib (2 * m + 1)

/-- The empirical formula of A393813. -/
def Claim : Prop :=
  (∀ n : ℕ, 1 ≤ n → ∃ k, IsA n k) ∧
  (∀ n : ℕ, 1 ≤ n → ∀ k, IsA n k → (k = 0 ↔ InA001519 n)) ∧
  (∀ n : ℕ, 2 ≤ n → ¬ InA001519 n → ∀ k k', IsA n k → IsA (n - 1) k' → k = k' + 1)

/-! Sanity checks of the A001519 indexing: Nat.fib (2m+1) for m = 0..4 is 1, 2, 5, 13, 34. -/
example : Nat.fib (2 * 0 + 1) = 1 := by decide
example : Nat.fib (2 * 1 + 1) = 2 := by decide
example : Nat.fib (2 * 2 + 1) = 5 := by decide
example : Nat.fib (2 * 3 + 1) = 13 := by decide
example : Nat.fib (2 * 4 + 1) = 34 := by decide

end MathsFactory.OeisA393813
