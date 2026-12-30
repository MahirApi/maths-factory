import Mathlib

/-!
# OEIS A371787: Bala's binomial-sum formula

Source: https://oeis.org/A371787 (offset 0; data 1, 5, 44, 441, 4675, 51129, ...).

Definition in the entry's NAME line:
"a(n) = Sum_{k=0..floor(n/2)} (-1)^k * binomial(5*n-k,n-2*k)."

Peter Bala's FORMULA comment (Jun 04 2024):
"It appears that a(n) = Sum_{k = 0..n} binomial(3*n+2*k-1, k)."

Conventions. In the definition, `k ≤ n/2` makes both `5*n - k` and `n - 2*k` honest
(no natural-number truncation). On the right side, `3*n + 2*k - 1` is truncated only for
`n = 0, k = 0`, where it gives `choose 0 0 = 1`, the same as the usual `binomial(-1, 0) = 1`.
-/

namespace MathsFactory.OeisA371787

/-- A371787: `a n = ∑_{k=0}^{⌊n/2⌋} (-1)^k * C(5n-k, n-2k)`. -/
def a (n : ℕ) : ℤ :=
  ∑ k ∈ Finset.range (n / 2 + 1), (-1 : ℤ) ^ k * ((5 * n - k).choose (n - 2 * k) : ℤ)

/-- Bala's conjecture: `a n = ∑_{k=0}^{n} C(3n+2k-1, k)` for every `n ≥ 0`. -/
def Claim : Prop :=
  ∀ n : ℕ, a n = ∑ k ∈ Finset.range (n + 1), ((3 * n + 2 * k - 1).choose k : ℤ)

-- The first terms match the OEIS data 1, 5, 44, 441.
example : a 0 = 1 := by decide
example : a 1 = 5 := by decide
example : a 2 = 44 := by decide
example : a 3 = 441 := by decide

-- The right side for n = 2: 1 + 7 + 36 = 44.
example : ∑ k ∈ Finset.range (2 + 1), ((3 * 2 + 2 * k - 1).choose k : ℤ) = 44 := by decide

end MathsFactory.OeisA371787
