import Mathlib

/-!
OEIS A338198, https://oeis.org/A338198 (offset 0, Werner Schulte, Oct 2020)

Name: "Triangle read by rows, T(n,k) = ((k+1)*2^(n-k)-(k-2)*(-1)^(n-k))/3 for 0 <= k <= n."

Formula section: "Conjecture: Let M(n,k) be the matrix inverse of T(n,k), seen as a matrix.
Then M(i,j) = 0 if j < 0 or j > i, M(n,n) = 1 for n >= 0, M(n,n-1) = 1-n for n > 0, and
M(n,k) = (-1)^(n-k) * (k^2-2) * (n-2)! / k! for 0 <= k <= n-2."

Data (rows n = 0, 1, 2, ...): 1, 0, 1, 2, 1, 1, 2, 3, 2, 1, 6, 5, 4, 3, 1, 10, 11, 8, 5, 4, 1, ...

Formalization choices:
* `T n k` is the triangle as a lower-triangular matrix: the printed formula for `k ≤ n` and `0`
  above the diagonal ("seen as a matrix"). It is computed in `ℚ`, so the division by 3 is exact
  division, as in the source; the entries happen to be integers.
* `M n k` is the conjectured inverse, case by case as printed: `1` on the diagonal, `1 - n` just
  below it (`k + 1 = n`, so `n > 0`), the factorial formula for `0 ≤ k ≤ n - 2` (written
  `k + 2 ≤ n` to avoid natural-number subtraction), and `0` above the diagonal. The case
  `j < 0` does not arise for natural-number indices. In the factorial case `n ≥ 2`, so
  `(n - 2)!` and `n - k` are the honest values.
* "M is the matrix inverse of T": both are infinite lower-triangular matrices, and for such
  matrices `M` is the inverse of `T` exactly when, for every `N`, the top-left `N × N` block of
  `M` is the inverse of the top-left `N × N` block of `T`. `Claim` says this with Mathlib's
  matrix inverse over `ℚ`.
-/

namespace MathsFactory.OeisA338198

/-- A338198 as a lower-triangular matrix: `T(n,k) = ((k+1)*2^(n-k)-(k-2)*(-1)^(n-k))/3` for
`0 ≤ k ≤ n`, and `0` for `k > n`. -/
def T (n k : ℕ) : ℚ :=
  if k ≤ n then (((k : ℚ) + 1) * 2 ^ (n - k) - ((k : ℚ) - 2) * (-1) ^ (n - k)) / 3 else 0

/-- The conjectured inverse: `M(n,n) = 1`, `M(n,n-1) = 1-n`,
`M(n,k) = (-1)^(n-k) * (k^2-2) * (n-2)! / k!` for `0 ≤ k ≤ n-2`, and `0` for `k > n`. -/
def M (n k : ℕ) : ℚ :=
  if k = n then 1
  else if k + 1 = n then 1 - (n : ℚ)
  else if k + 2 ≤ n then
    (-1) ^ (n - k) * ((k : ℚ) ^ 2 - 2) * ((n - 2).factorial : ℚ) / (k.factorial : ℚ)
  else 0

/-- The conjecture: for every `N`, the inverse of the `N × N` truncation of `T` is the `N × N`
truncation of `M`. -/
def Claim : Prop :=
  ∀ N : ℕ, (Matrix.of fun i j : Fin N => T i j)⁻¹ = Matrix.of fun i j : Fin N => M i j

-- Sanity checks of `T` against the data (rows 0, 1, 2, 4 and 9 of the example table).
example : T 0 0 = 1 := by norm_num [T]
example : T 1 0 = 0 := by norm_num [T]
example : T 2 0 = 2 := by norm_num [T]
example : T 2 1 = 1 := by norm_num [T]
example : T 4 0 = 6 := by norm_num [T]
example : T 4 1 = 5 := by norm_num [T]
example : T 4 3 = 3 := by norm_num [T]
example : T 9 0 = 170 := by norm_num [T]
example : T 9 4 = 54 := by norm_num [T]
example : T 2 3 = 0 := by norm_num [T]

-- Sanity checks of `M`: row 4 of the inverse is -4, 2, 2, -3, 1 (each case of the definition).
example : M 4 0 = -4 := by norm_num [M, Nat.factorial]
example : M 4 1 = 2 := by norm_num [M, Nat.factorial]
example : M 4 2 = 2 := by norm_num [M, Nat.factorial]
example : M 4 3 = -3 := by norm_num [M]
example : M 4 4 = 1 := by norm_num [M]
example : M 3 4 = 0 := by norm_num [M]

end MathsFactory.OeisA338198
