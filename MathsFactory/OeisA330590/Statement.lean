import Mathlib

/-!
OEIS A330590 (offset 2, Peter Kagey, Dec 2019): https://oeis.org/A330590

Name: "Triangle read by rows: T(n,k) is the number of positive integers m dividing x^n - x^k
for all integers x, 0 < k < n."
Formula: "Conjecture: T(n,1) = 2^A067513(n-1)."
Example rows n = 2..8: 2; 4, 2; 2, 6, 2; 8, 2, 8, 2; 2, 12, 2, 8, 2; 8, 2, 16, 2, 8, 2;
2, 18, 2, 20, 2, 8, 2. ("For n = 4 and k = 2, ... T(4,2) = 6 positive integers: 1, 2, 3, 4, 6,
and 12.")

A067513 (offset 1): https://oeis.org/A067513
Name: "Number of divisors d of n such that d+1 is prime."
Data: 1, 2, 1, 3, 1, 3, 1, 3, 1, 3, 1, 5, 1, 2, 1, 4, 1, 4, 1, 4, 1, 3, 1, 5, 1, 2, 1, 4, 1, 5, ...

Formalization choices:
* `T n k` counts the natural numbers `m` with `0 < m` ("positive integers m") such that
  `(m : ℤ) ∣ x ^ n - x ^ k` for every integer `x`, as the `Set.ncard` of that set. `Set.ncard`
  is `0` on an infinite set, but for `0 < k < n` the set is finite: every such `m` divides
  `2 ^ n - 2 ^ k ≠ 0`. So `T n k` is the true count on the whole triangle.
* `A067513 m` is the number of `d ∈ Nat.divisors m` with `d + 1` prime, literally as in the name.
* The conjecture is about the column `k = 1`, whose rows are `n ≥ 2` (the triangle has offset 2
  and `0 < k < n`). Then `n - 1 ≥ 1` matches A067513's offset 1, so the natural subtraction never
  truncates.
-/

namespace MathsFactory.OeisA330590

/-- `T(n,k)`: the number of positive integers `m` dividing `x ^ n - x ^ k` for all integers `x`. -/
noncomputable def T (n k : ℕ) : ℕ :=
  Set.ncard {m : ℕ | 0 < m ∧ ∀ x : ℤ, (m : ℤ) ∣ x ^ n - x ^ k}

/-- A067513: the number of divisors `d` of `m` such that `d + 1` is prime. -/
def A067513 (m : ℕ) : ℕ :=
  ((Nat.divisors m).filter (fun d => (d + 1).Prime)).card

/-- The first terms of A067513 agree with the OEIS data. -/
example : (List.range 30).map (fun i => A067513 (i + 1)) =
    [1, 2, 1, 3, 1, 3, 1, 3, 1, 3, 1, 5, 1, 2, 1, 4, 1, 4, 1, 4, 1, 3, 1, 5, 1, 2, 1, 4, 1, 5] := by
  decide

/-- The OEIS example: `12` divides `x ^ 4 - x ^ 2` for every integer `x`, so `12` is counted in
`T(4,2)`. -/
example : 0 < 12 ∧ ∀ x : ℤ, ((12 : ℕ) : ℤ) ∣ x ^ 4 - x ^ 2 := by
  refine ⟨by norm_num, fun x => ?_⟩
  rw [← ZMod.intCast_zmod_eq_zero_iff_dvd]
  push_cast
  generalize (x : ZMod 12) = y
  revert y
  decide

/-- The conjecture: `T(n,1) = 2^A067513(n-1)` for every row `n ≥ 2`. -/
def Claim : Prop :=
  ∀ n : ℕ, 2 ≤ n → T n 1 = 2 ^ A067513 (n - 1)

end MathsFactory.OeisA330590
