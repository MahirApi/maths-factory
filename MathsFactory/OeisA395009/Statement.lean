import Mathlib

/-!
# OEIS A395009

Source: https://oeis.org/A395009 (offset 1, author Rémy Sigrist, Apr 2026).

Name of the entry: "a(n) is the greatest k < n such that {phi*k} < {phi*n}, where {} denotes
the fractional part and phi = A001622."

FORMULA line of the entry: "Empirically: a(n) = 0 iff n belongs to A001519."

Data (n = 1..13): 0, 0, 2, 2, 0, 5, 5, 7, 7, 5, 10, 10, 0.

A001519 (https://oeis.org/A001519) is 1, 1, 2, 5, 13, 34, ..., A001519(m) = Fibonacci(2m-1) for
m >= 0 (with Fibonacci(-1) = 1), so as a set it is { Nat.fib (2*m+1) : m >= 0 } = {1, 2, 5, 13, ...}.

Formalization: `fracPhi k = Int.fract (goldenRatio * k)` is `{phi*k}`. `a n` is
`Nat.findGreatest (fun k => fracPhi k < fracPhi n) (n - 1)`, the greatest `k <= n - 1` (that is,
`k < n` for `n >= 1`) with `{phi*k} < {phi*n}`; `Nat.findGreatest` returns `0` when no `k` in
`1..n-1` qualifies, which agrees with the entry since `k = 0` always qualifies for `n >= 1`
(`{phi*0} = 0 < {phi*n}` because phi is irrational). `Claim` is the FORMULA line for all `n >= 1`.
-/

namespace MathsFactory.OeisA395009

open Real

/-- The fractional part `{phi * k}`. -/
noncomputable def fracPhi (k : ℕ) : ℝ := Int.fract (goldenRatio * (k : ℝ))

/-- `a n` = the greatest `k < n` with `{phi k} < {phi n}` (`0` if no positive `k` qualifies). -/
noncomputable def a (n : ℕ) : ℕ := by
  classical
  exact Nat.findGreatest (fun k => fracPhi k < fracPhi n) (n - 1)

/-- Membership in A001519 = 1, 1, 2, 5, 13, 34, ... = Fibonacci(2m-1). -/
def InA001519 (n : ℕ) : Prop := ∃ m : ℕ, n = Nat.fib (2 * m + 1)

/-- The empirical formula of A395009: for `n >= 1`, `a(n) = 0` iff `n` is in A001519. -/
def Claim : Prop := ∀ n : ℕ, 1 ≤ n → (a n = 0 ↔ InA001519 n)

/-! Sanity checks of the A001519 indexing: Nat.fib (2m+1) for m = 0..4 is 1, 2, 5, 13, 34. -/
example : Nat.fib (2 * 0 + 1) = 1 := by decide
example : Nat.fib (2 * 1 + 1) = 2 := by decide
example : Nat.fib (2 * 2 + 1) = 5 := by decide
example : Nat.fib (2 * 3 + 1) = 13 := by decide
example : Nat.fib (2 * 4 + 1) = 34 := by decide

end MathsFactory.OeisA395009
