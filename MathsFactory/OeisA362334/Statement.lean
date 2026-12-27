import Mathlib

/-!
OEIS A362334, https://oeis.org/A362334 (offset 1, Alexandre Herrera, Apr 2023)

Name: "a(n) = A000010(n) + A000010(n+2), where A000010 is the Euler phi-function."

Comment: "Conjecture: a(2*n) <= a(2*n-1) and a(2*n) < a(2*n+1)."

Data (a(1), a(2), ...): 3, 3, 6, 4, 10, 6, 12, 8, 16, 8, 22, 10, 20, 14, 24, 14, 34, ...

Formalization choices:
* `a n = φ n + φ (n + 2)` with Mathlib's `Nat.totient`. The sequence starts at `n = 1`; the
  value at `n = 0` is never used.
* `Claim` is the conjecture for every `n ≥ 1` (the offset), so `2 * n - 1 ≥ 1` and the
  natural-number subtraction never truncates.
-/

namespace MathsFactory.OeisA362334

/-- A362334(n) = φ(n) + φ(n+2). -/
def a (n : ℕ) : ℕ := Nat.totient n + Nat.totient (n + 2)

/-- The conjecture as printed: `a(2n) ≤ a(2n-1)` and `a(2n) < a(2n+1)` for all `n ≥ 1`. -/
def Claim : Prop := ∀ n : ℕ, 1 ≤ n → a (2 * n) ≤ a (2 * n - 1) ∧ a (2 * n) < a (2 * n + 1)

-- Sanity checks against the data.
example : a 1 = 3 := by decide
example : a 2 = 3 := by decide
example : a 5 = 10 := by decide
example : a 11 = 22 := by decide
example : a 17 = 34 := by decide

end MathsFactory.OeisA362334
