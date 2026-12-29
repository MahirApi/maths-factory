import Mathlib

/-!
# OEIS A391734: right edge of A240673 versus A245458

Source: https://oeis.org/A391734 (Antti Karttunen, Dec 31 2025). Offset 1.

* A391734: "Right edge of triangle A240673: a(n) = A002110(n-1) * A079276(n)."
  Data: 1, 4, 6, 120, 210, 6930, 450450, 9189180, 193993800, ...
  Formula on the page: "Apparently, for n >= 3, a(n) = A245458(n) - 2."
* A002110 (https://oeis.org/A002110): "Primorial numbers (first definition): product of first n
  primes. Sometimes written prime(n)#." Offset 0, A002110(0) = 1.
* A079276 (https://oeis.org/A079276): "Multiplicative inverse in the finite field F(prime(n)) of
  the product of the first n-1 primes modulo prime(n)." Offset 1. The PARI program on the page
  (Karttunen) is `A079276(n) = lift(prod(i=1,n-1,Mod(1/prime(i), prime(n))))`, i.e. the inverse
  lifted to the range `0 .. prime(n) - 1`; here `((A002110 (n-1) : ZMod (prime n))⁻¹).val`.
* A245458 (https://oeis.org/A245458, Vladimir Shevelev):
  "a(n) = ((prime(n)-2)!+2) mod prime(n)# (cf. A002110)." Offset 1.
  Data: 1, 3, 8, 122, 212, 6932, 450452, ...

Here `prime n = Nat.nth Nat.Prime (n - 1)`, so `prime 1 = 2` (offset 1, as on OEIS).
The claim: for every `n ≥ 3`, `A391734 n = A245458 n - 2`.
-/

namespace MathsFactory.OeisA391734

/-- prime(n), offset 1: `prime 1 = 2`, `prime 2 = 3`, ... -/
noncomputable def prime (n : ℕ) : ℕ := Nat.nth Nat.Prime (n - 1)

/-- A002110(m): the product of the first `m` primes (`A002110 0 = 1`). -/
noncomputable def A002110 (m : ℕ) : ℕ := ∏ i ∈ Finset.range m, Nat.nth Nat.Prime i

/-- A079276(n): the inverse of the product of the first `n - 1` primes modulo prime(n),
lifted to `0 .. prime(n) - 1`. -/
noncomputable def A079276 (n : ℕ) : ℕ := ((A002110 (n - 1) : ZMod (prime n))⁻¹).val

/-- A245458(n) = ((prime(n) - 2)! + 2) mod prime(n)#. -/
noncomputable def A245458 (n : ℕ) : ℕ := (Nat.factorial (prime n - 2) + 2) % A002110 n

/-- A391734(n) = A002110(n-1) * A079276(n). -/
noncomputable def A391734 (n : ℕ) : ℕ := A002110 (n - 1) * A079276 n

/-- Karttunen's formula on A391734: for `n ≥ 3`, `a(n) = A245458(n) - 2`. -/
def Claim : Prop := ∀ n : ℕ, 3 ≤ n → A391734 n = A245458 n - 2

/-! Sanity checks against the OEIS data, for the first terms (Mathlib knows the first five
primes as simp lemmas `Nat.nth_prime_zero_eq_two`, ..., `Nat.nth_prime_four_eq_eleven`). -/

-- A002110: 1, 2, 6, 30, 210, 2310
example : A002110 0 = 1 ∧ A002110 1 = 2 ∧ A002110 2 = 6 ∧ A002110 3 = 30 ∧
    A002110 4 = 210 ∧ A002110 5 = 2310 := by
  simp [A002110, Finset.prod_range_succ]

-- A245458: 1, 3, 8, 122, 212
example : A245458 1 = 1 ∧ A245458 2 = 3 ∧ A245458 3 = 8 ∧ A245458 4 = 122 ∧
    A245458 5 = 212 := by
  simp [A245458, A002110, prime, Finset.prod_range_succ, Nat.factorial]

/-- A helper for the data checks only: the lifted inverse is the `b < prime n` with
`A002110 (n-1) * b ≡ 1 (mod prime n)`. (The kernel cannot evaluate the `ZMod` inverse
directly.) -/
theorem A079276_eq_of {n b : ℕ} (h : A002110 (n - 1) * b % prime n = 1) (hb : b < prime n) :
    A079276 n = b := by
  unfold A079276
  have h1 : ((A002110 (n - 1) * b : ℕ) : ZMod (prime n)) = 1 := by
    rw [← ZMod.natCast_mod, h, Nat.cast_one]
  rw [Nat.cast_mul] at h1
  rw [ZMod.inv_eq_of_mul_eq_one _ _ _ h1]
  exact ZMod.val_cast_of_lt hb

-- A079276: 1, 2, 1, 4, 1
example : A079276 1 = 1 ∧ A079276 2 = 2 ∧ A079276 3 = 1 ∧ A079276 4 = 4 ∧
    A079276 5 = 1 := by
  refine ⟨A079276_eq_of ?_ ?_, A079276_eq_of ?_ ?_, A079276_eq_of ?_ ?_,
    A079276_eq_of ?_ ?_, A079276_eq_of ?_ ?_⟩ <;>
  norm_num [A002110, prime, Finset.prod_range_succ]

-- A391734: 1, 4, 6, 120, 210
example : A391734 1 = 1 ∧ A391734 2 = 4 ∧ A391734 3 = 6 ∧ A391734 4 = 120 ∧
    A391734 5 = 210 := by
  have e1 : A079276 1 = 1 := A079276_eq_of (by norm_num [A002110, prime]) (by norm_num [prime])
  have e2 : A079276 2 = 2 := A079276_eq_of (by norm_num [A002110, prime, Finset.prod_range_succ])
    (by norm_num [prime])
  have e3 : A079276 3 = 1 := A079276_eq_of (by norm_num [A002110, prime, Finset.prod_range_succ])
    (by norm_num [prime])
  have e4 : A079276 4 = 4 := A079276_eq_of (by norm_num [A002110, prime, Finset.prod_range_succ])
    (by norm_num [prime])
  have e5 : A079276 5 = 1 := A079276_eq_of (by norm_num [A002110, prime, Finset.prod_range_succ])
    (by norm_num [prime])
  simp only [A391734, e1, e2, e3, e4, e5]
  norm_num [A002110, Finset.prod_range_succ]

end MathsFactory.OeisA391734
