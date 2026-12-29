import Mathlib

/-!
# OEIS A358016: the terms > 1 comprise A277777

Source: https://oeis.org/A358016 (offset 3).

* A358016, name: "a(n) is the largest k <= n-2 such that k^2 == 1 (mod n)."
* A358016, comment (unsigned): "It appears that the terms > 1 comprise the sequence A277777."
* A277777 (https://oeis.org/A277777, offset 1), name: "Largest nontrivial square root of unity
  modulo the n-th positive integer that does not have a primitive root (A033949)."
* A033949 (https://oeis.org/A033949, offset 1): "Positive integers that do not have a primitive
  root." Having a primitive root modulo `n` means that the multiplicative group `(ZMod n)ˣ` is
  cyclic (A033948), so A033949 lists the `n > 0` with `¬ IsCyclic (ZMod n)ˣ`: 8, 12, 15, 16, ...

The claim: list a(3), a(4), a(5), ... and keep the terms > 1, in order of `n`. This gives
exactly A277777, term by term. We state it as follows. Let `BigIndex n` mean `3 ≤ n ∧ 1 < a n`.
Then the set of such `n` is infinite, and for every `m ≥ 1`, `a` at the `m`-th such `n` equals
`A277777 m`.

A "nontrivial square root of unity modulo N" is a residue `x` in `0..N-1` with `x^2 ≡ 1 (mod N)`
and `x ≢ ±1 (mod N)`, i.e. `x ≠ 1` and `x ≠ N - 1`.
-/

namespace MathsFactory.OeisA358016

/-- A358016(n) (offset 3): the largest `k ≤ n - 2` with `k^2 ≡ 1 (mod n)`. -/
def a (n : ℕ) : ℕ := Nat.findGreatest (fun k => k ^ 2 % n = 1) (n - 2)

/-- `n` belongs to A033949: a positive integer without a primitive root, i.e. the
multiplicative group modulo `n` is not cyclic. -/
def NoPrimitiveRoot (n : ℕ) : Prop := 0 < n ∧ ¬ IsCyclic (ZMod n)ˣ

/-- A033949(m), offset 1: the `m`-th positive integer without a primitive root. -/
noncomputable def A033949 (m : ℕ) : ℕ := Nat.nth NoPrimitiveRoot (m - 1)

/-- The largest nontrivial square root of unity modulo `N`: the largest residue `x ≤ N - 1`
with `x^2 ≡ 1 (mod N)`, `x ≠ 1` and `x ≠ N - 1`. -/
def largestNontrivialSqrtOne (N : ℕ) : ℕ :=
  Nat.findGreatest (fun x => x ^ 2 % N = 1 ∧ x ≠ 1 ∧ x ≠ N - 1) (N - 1)

/-- A277777(m), offset 1. -/
noncomputable def A277777 (m : ℕ) : ℕ := largestNontrivialSqrtOne (A033949 m)

/-- The indices `n ≥ 3` (A358016 has offset 3) at which A358016 has a term `> 1`. -/
def BigIndex (n : ℕ) : Prop := 3 ≤ n ∧ 1 < a n

/-- The terms > 1 of A358016, taken in order, form the sequence A277777. -/
def Claim : Prop :=
  {n : ℕ | BigIndex n}.Infinite ∧ ∀ m : ℕ, 1 ≤ m → a (Nat.nth BigIndex (m - 1)) = A277777 m

/-! Sanity checks against the OEIS data. -/

-- A358016 data: a(3..20) = 1, 1, 1, 1, 1, 5, 1, 1, 1, 7, 1, 1, 11, 9, 1, 1, 1, 11.
example : a 3 = 1 := by decide
example : a 7 = 1 := by decide
example : a 8 = 5 := by decide
example : a 9 = 1 := by decide
example : a 12 = 7 := by decide
example : a 15 = 11 := by decide
example : a 16 = 9 := by decide
example : a 20 = 11 := by decide
-- A277777 data: 5, 7, 11, 9, 11, 13, 19 (moduli 8, 12, 15, 16, 20, 21, 24).
example : largestNontrivialSqrtOne 8 = 5 := by decide
example : largestNontrivialSqrtOne 12 = 7 := by decide
example : largestNontrivialSqrtOne 15 = 11 := by decide
example : largestNontrivialSqrtOne 16 = 9 := by decide
example : largestNontrivialSqrtOne 24 = 19 := by decide
-- 8 has no primitive root.
example : NoPrimitiveRoot 8 := ⟨by norm_num, ZMod.not_isCyclic_units_eight⟩

end MathsFactory.OeisA358016
