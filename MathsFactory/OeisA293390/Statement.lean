import Mathlib

/-!
# OEIS A293390: binary exponents pairwise distinct mod m

Source: https://oeis.org/A293390 (Rémy Sigrist, Oct 2017).

Name: "Least m such that the exponents in expression for n as a sum of distinct powers of 2
are pairwise distinct mod m; a(0) = 0 by convention." (offset 0)

Comment on the page: "Apparently, a(n) = A000120(n) iff n = 0 or n belongs to A100290."

* A000120(n): "1's-counting sequence: number of 1's in binary expansion of n (or the binary
  weight of n)." https://oeis.org/A000120
* A100290: "Numbers divisible by smallest number with same number of 1's in its binary
  expansion. That is, A038573(a(n)) divides a(n)." (offset 1) https://oeis.org/A100290
* A038573(n) = 2^A000120(n) - 1, the smallest number with the same number of 1's as n.
  https://oeis.org/A038573

`Claim` states the "Apparently" comment for every `n ≥ 0`.
-/

namespace MathsFactory.OeisA293390

/-- The exponents in the expression of `n` as a sum of distinct powers of 2, i.e. the
positions of the 1 bits of `n` (every such position is `< n + 1`). -/
def exps (n : ℕ) : List ℕ := (List.range (n + 1)).filter (fun i => n.testBit i)

/-- A000120: the number of 1's in the binary expansion of `n`. -/
def popcount (n : ℕ) : ℕ := (exps n).length

/-- The exponents of `n` are pairwise distinct mod `m` (for a positive modulus `m`). -/
def DistinctMod (n m : ℕ) : Prop := 0 < m ∧ (exps n).Pairwise (fun x y => x % m ≠ y % m)

instance (n m : ℕ) : Decidable (DistinctMod n m) := by
  unfold DistinctMod; infer_instance

/-- Some modulus works: `m = n + 1` exceeds every exponent. -/
theorem exists_distinctMod (n : ℕ) : ∃ m, DistinctMod n m := by
  refine ⟨n + 1, Nat.succ_pos n, ?_⟩
  have hnd : (exps n).Nodup := List.Nodup.filter _ List.nodup_range
  refine hnd.imp_of_mem ?_
  intro x y hx hy hxy
  have hx' : x < n + 1 := List.mem_range.mp (List.mem_filter.mp hx).1
  have hy' : y < n + 1 := List.mem_range.mp (List.mem_filter.mp hy).1
  rwa [Nat.mod_eq_of_lt hx', Nat.mod_eq_of_lt hy']

/-- A293390: the least `m` such that the exponents of `n` are pairwise distinct mod `m`;
`a 0 = 0` by convention. -/
def a (n : ℕ) : ℕ := if n = 0 then 0 else Nat.find (exists_distinctMod n)

/-- A100290 (offset 1): positive `n` divisible by `2 ^ A000120(n) - 1`. -/
def InA100290 (n : ℕ) : Prop := 0 < n ∧ (2 ^ popcount n - 1) ∣ n

instance (n : ℕ) : Decidable (InA100290 n) := by
  unfold InA100290; infer_instance

/-- The claim: `a(n) = A000120(n)` iff `n = 0` or `n` is in A100290. -/
def Claim : Prop := ∀ n : ℕ, a n = popcount n ↔ n = 0 ∨ InA100290 n

/-! ### Checks against the OEIS data -/

-- A000120: 0, 1, 1, 2, 1, 2, 2, 3, 1, 2, 2, 3
example : (List.range 12).map popcount = [0, 1, 1, 2, 1, 2, 2, 3, 1, 2, 2, 3] := by decide
example : exps 11 = [0, 1, 3] := by decide

-- A293390 data: 0, 1, 1, 2, 1, 3, 2, 3, 1, 2, 3, 4, ...
example : a 0 = 0 := rfl
example : a 5 = 3 := by
  rw [a, ite_cond_eq_false _ _ (eq_false (by decide)), Nat.find_eq_iff]; decide
example : a 6 = 2 := by
  rw [a, ite_cond_eq_false _ _ (eq_false (by decide)), Nat.find_eq_iff]; decide
example : a 11 = 4 := by
  rw [a, ite_cond_eq_false _ _ (eq_false (by decide)), Nat.find_eq_iff]; decide
example : a 13 = 4 := by
  rw [a, ite_cond_eq_false _ _ (eq_false (by decide)), Nat.find_eq_iff]; decide

-- A100290 data: 1, 2, 3, 4, 6, 7, 8, 9, 12, 14, 15, ...
example : ((List.range 16).filter (fun n => decide (InA100290 n))) =
    [1, 2, 3, 4, 6, 7, 8, 9, 12, 14, 15] := by
  decide

end MathsFactory.OeisA293390
