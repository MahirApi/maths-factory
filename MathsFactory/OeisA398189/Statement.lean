import Mathlib

/-!
OEIS A398189, https://oeis.org/A398189 (Peter Luschny, Jul 2026):
"Table read by rows: T(n, k) = v2(A398187(n, k)) where v2(m) is the 2-adic valuation of m."
Offset 0. Data: 0, 1, 0, 1, 0, 0, 1, 0, 2, 0, 3, 1, 1, 0, 0, 1, 0, 2, 0, 1, 0, 4, 3, 3, 1, 1, 0,
0, ...

A398187, https://oeis.org/A398187: "Triangle read by rows: T(n, k) = Sum_{j=0..n-k}
((n - k)! / j!) * n^j." Offset 0. Data: 1, 2, 1, 10, 3, 1, 78, 17, 4, 1, 824, 142, 26, 5, 1, ...

Comment in A398189 (Peter Luschny, Jul 2026), the claim formalized here:
"We conjecture that:
  T(n, k) =
    = v2((n - k)!), if n is even;
    = 1, if n is odd and k = 0;
    = 0, if n is odd and k is odd;
    = v2(k + 2), if n is odd, k is even, and not k == 14 mod 16.
All other cases arise when n is odd, k is even, and k == 14 mod 16. No simple formula is known."

Formalization choices:
* `a398187 n k` is the defining sum of A398187, read literally: `j` runs over `0, ..., n - k`
  (`Finset.range (n - k + 1)`), and `(n - k)! / j!` is natural-number division, which is exact
  here because `j ≤ n - k`. Lean's `0 ^ 0 = 1` gives `a398187 0 0 = 1`, matching the data.
* `v2` is Mathlib's `padicValNat 2` (the exponent of the largest power of 2 dividing the
  number; every value of A398187 is positive, so the convention `padicValNat 2 0 = 0` never
  matters), and `T n k = padicValNat 2 (a398187 n k)` is A398189.
* The table has rows `n ≥ 0` and entries `0 ≤ k ≤ n`, so `Claim` quantifies over `k ≤ n`.
* `Claim` states the four cases of the comment as four implications. The case
  "n odd, k even, k ≡ 14 (mod 16)" is the one the comment leaves open, so it is not claimed.
  ("n odd and k = 0" is also covered by the fourth case, with the same value `v2(2) = 1`.)
-/

namespace MathsFactory.OeisA398189

/-- A398187: `T(n, k) = Sum_{j=0..n-k} ((n - k)! / j!) * n^j`, for `0 ≤ k ≤ n`. -/
def a398187 (n k : ℕ) : ℕ :=
  ∑ j ∈ Finset.range (n - k + 1), (n - k).factorial / j.factorial * n ^ j

/-- A398189: `T(n, k) = v2(A398187(n, k))`. -/
def T (n k : ℕ) : ℕ := padicValNat 2 (a398187 n k)

/-- Luschny's conjecture in A398189 (the four stated cases). -/
def Claim : Prop :=
  ∀ n k : ℕ, k ≤ n →
    (Even n → T n k = padicValNat 2 (n - k).factorial) ∧
    (Odd n → k = 0 → T n k = 1) ∧
    (Odd n → Odd k → T n k = 0) ∧
    (Odd n → Even k → ¬ k % 16 = 14 → T n k = padicValNat 2 (k + 2))

/- Rows 0 to 5 of A398187 match the OEIS data. -/
example : (List.range 6).map (fun n => (List.range (n + 1)).map (a398187 n)) =
    [[1], [2, 1], [10, 3, 1], [78, 17, 4, 1], [824, 142, 26, 5, 1],
     [10970, 1569, 236, 37, 6, 1]] := by
  decide +kernel

/- Rows 0 to 6 of A398189 (the first 28 terms) match the OEIS data. -/
example : (List.range 7).map (fun n => (List.range (n + 1)).map (T n)) =
    [[0], [1, 0], [1, 0, 0], [1, 0, 2, 0], [3, 1, 1, 0, 0], [1, 0, 2, 0, 1, 0],
     [4, 3, 3, 1, 1, 0, 0]] := by
  decide +kernel

end MathsFactory.OeisA398189
