import Mathlib

/-!
OEIS A401248, https://oeis.org/A401248 (offset 1):
"Minimum number of terms in a 2-dense sublist of divisors of n."

Formula section, "From _Omar E. Pol_, Oct 28 2026: (Start)
Conjecture 1: a(n) = A384222(n,1).
Conjecture 2: a(n) = A384222(n, A237271(n)). (End)"

Mathematica program in A401248 (Paolo Xausa):
`A401248[n_] := Min[Map[Length, Split[Divisors[n], #2 <= 2*# &]]]`.

A384222, https://oeis.org/A384222: "Irregular triangle read by rows: T(n,k) is the length of
the k-th 2-dense sublist of divisors of n, with n >= 1, k >= 1." Its comments define the
sublists: "Let 1 = d_1 < d_2 < ... < d_t = n be the ordered divisors of n (cf. A027750).
We partition this sequence into contiguous sublists S_1, S_2, ..., S_m such that a block of
consecutive divisors {d_i, d_{i+1}, ..., d_j} forms a sublist if and only if:
1. d_{r+1} <= 2*d_r, for all i <= r < j (the 2-dense condition).
2. It is maximal, meaning d_i > 2*d_{i-1} (if i > 1) and d_{j+1} > 2*d_j (if j < t).
Row n lists the lengths of these sublists |S_1|, |S_2|, ..., |S_m|."

Formalization choices:
* `orderedDivisors n` is the list `d_1 < ... < d_t` (the numbers `1, ..., n` that divide `n`).
* Lean's `List.splitBy r l` is Mathematica's `Split[l, r]`: it cuts `l` between adjacent
  `a, b` exactly when `r a b` is false, so `denseSublists n` is `[S_1, ..., S_m]`.
* `A384222 n k` is the length of `S_k` (`k >= 1`), and `A401248 n` the least such length.
* Conjecture 2 uses the LAST sublist `S_m`, i.e. column `m = numSublists n`, in place of the
  column number A237271(n). Row n of A384222 has m terms, and A384222 says this m equals
  A237271(n) only if a separate conjecture in A384149 holds; column A237271(n) is meant as the
  right border of the triangle (the A401248 comment: "coincides with the column 1 and also
  with the right border of A384222").
-/

namespace MathsFactory.OeisA401248

/-- The divisors of `n` in increasing order, `1 = d_1 < d_2 < ... < d_t = n`
(row `n` of A027750, Mathematica `Divisors[n]`). -/
def orderedDivisors (n : ℕ) : List ℕ :=
  (List.range' 1 n).filter (fun d => decide (d ∣ n))

/-- The 2-dense sublists `[S_1, ..., S_m]` of divisors of `n`:
Mathematica `Split[Divisors[n], #2 <= 2*# &]`. -/
def denseSublists (n : ℕ) : List (List ℕ) :=
  (orderedDivisors n).splitBy (fun a b => decide (b ≤ 2 * a))

/-- The number `m` of 2-dense sublists of divisors of `n` (the length of row `n` of A384222). -/
def numSublists (n : ℕ) : ℕ :=
  (denseSublists n).length

/-- A384222(n, k): the length of the `k`-th 2-dense sublist of divisors of `n`, `k >= 1`. -/
def A384222 (n k : ℕ) : ℕ :=
  ((denseSublists n).getD (k - 1) []).length

/-- A401248(n): the minimum number of terms in a 2-dense sublist of divisors of `n`. -/
def A401248 (n : ℕ) : ℕ :=
  (((denseSublists n).map List.length).min?).getD 0

/- Checks against the OEIS data. -/
example : orderedDivisors 70 = [1, 2, 5, 7, 10, 14, 35, 70] := by decide
-- A401248 example: "For n = 70 ... they are [1, 2], [5, 7, 10, 14], [35, 70]."
example : denseSublists 70 = [[1, 2], [5, 7, 10, 14], [35, 70]] := by decide
example : denseSublists 44 = [[1, 2, 4], [11, 22, 44]] := by decide
example : denseSublists 12 = [[1, 2, 3, 4, 6, 12]] := by decide
example : denseSublists 1 = [[1]] := by decide
-- Row 70 of A384222 is 2, 4, 2, and A401248(70) = 2.
example : (A384222 70 1, A384222 70 2, A384222 70 3, numSublists 70, A401248 70) =
    (2, 4, 2, 3, 2) := by decide
-- The first 40 terms of A401248.
example : (List.range' 1 40).map A401248 =
    [1, 2, 1, 3, 1, 4, 1, 4, 1, 2, 1, 6, 1, 2, 1, 5, 1, 6, 1, 6, 1, 2, 1, 8, 1, 2, 1, 6, 1, 8,
      1, 6, 1, 2, 1, 9, 1, 2, 1, 8] := by decide

/-- Conjectures 1 and 2 of A401248: for every `n >= 1`, the minimum length of a 2-dense
sublist of divisors of `n` is the length of the first sublist and of the last sublist. -/
def Claim : Prop :=
  ∀ n : ℕ, 1 ≤ n → A401248 n = A384222 n 1 ∧ A401248 n = A384222 n (numSublists n)

end MathsFactory.OeisA401248
