import Mathlib

/-!
# OEIS A319478: carry-free squaring base vs. digit-sum base

Source: https://oeis.org/A319478 (Rémy Sigrist, Nov 2018), offset 0.

Name: "a(n) is the least base b > 1 such that the product n * n can be computed without carry
by long multiplication."

Data: 2, 2, 2, 3, 2, 4, 5, 5, 2, 3, 3, 5, 3, 6, 7, 7, 2, 4, 9, 9, ...

Comment on the page: "Apparently, a(n) is also the least base b > 1 where the square of the
digital sum of n equals the digital sum of the square of n."

The page's PARI program fixes the meaning of "without carry":

```
a(n) = for (b=2, oo, my (d=if(n==0, [0], digits(n,b))); if (vecmax(d)^2<b, my (s=0, ok=1);
  forstep (i=#d, 1, -1, s \= b; my (t=d[i]*n);
    if (sumdigits(s+t,b)==sumdigits(s,b)+sumdigits(t,b), s += t, ok = 0; break));
  if (ok, return (b))))
```

We transcribe it literally:
* `pariDigits b n` is PARI's `digits(n, b)` (most significant digit first), or `[0]` for `n = 0`.
* `vecmax(d)^2 < b` is written `∀ x ∈ d, x ^ 2 < b` (the same thing: `d` is nonempty,
  `vecmax(d)` is an element of `d` and bounds every element, and squaring is monotone on ℕ).
* `forstep (i=#d, 1, -1, ...)` visits `d[#d], ..., d[1]`, i.e. the list `d.reverse`
  (least significant digit first). The loop state is `some s`; `none` records `ok = 0; break`.
* `sumdigits(x, b)` is `(Nat.digits b x).sum`.

`Claim` states the "Apparently" comment for every `n ≥ 0`.
-/

namespace MathsFactory.OeisA319478

/-- PARI `digits(n, b)`: base-`b` digits of `n`, most significant first; `[0]` when `n = 0`
(as in the program). -/
def pariDigits (b n : ℕ) : List ℕ := if n = 0 then [0] else (Nat.digits b n).reverse

/-- PARI `sumdigits(x, b)`: the base-`b` digit sum of `x`. -/
def sumDigits (b x : ℕ) : ℕ := (Nat.digits b x).sum

/-- One pass of the PARI loop body with digit `di`: `s \= b; t = di * n;` then either
`s += t` (no carry) or `ok = 0; break` (state `none`, which stays `none`). -/
def loopStep (b n : ℕ) : Option ℕ → ℕ → Option ℕ
  | none, _ => none
  | some s, di =>
    if sumDigits b (s / b + di * n) = sumDigits b (s / b) + sumDigits b (di * n) then
      some (s / b + di * n)
    else none

/-- The PARI test for base `b`: `vecmax(d)^2 < b` and the loop ends with `ok = 1`. -/
def CarryFree (b n : ℕ) : Prop :=
  (∀ x ∈ pariDigits b n, x ^ 2 < b) ∧
    ((pariDigits b n).reverse.foldl (loopStep b n) (some 0)).isSome = true

instance (b n : ℕ) : Decidable (CarryFree b n) := by
  unfold CarryFree; infer_instance

/-- The digit-sum condition of the comment: `s_b(n)^2 = s_b(n^2)`. -/
def DigitSumSquare (b n : ℕ) : Prop := sumDigits b n ^ 2 = sumDigits b (n ^ 2)

instance (b n : ℕ) : Decidable (DigitSumSquare b n) := by
  unfold DigitSumSquare; infer_instance

theorem sumDigits_of_lt {b x : ℕ} (hx : x < b) : sumDigits b x = x := by
  rcases Nat.eq_zero_or_pos x with rfl | hpos
  · simp [sumDigits]
  · simp [sumDigits, Nat.digits_of_lt b x hpos.ne' hx]

/-- Base `n ^ 2 + 2` passes the PARI test, so `a` is well defined. -/
theorem exists_carryFree (n : ℕ) : ∃ b, 1 < b ∧ CarryFree b n := by
  refine ⟨n ^ 2 + 2, by omega, ?_, ?_⟩
  · intro x hx
    rcases Nat.eq_zero_or_pos n with rfl | hpos
    · simp [pariDigits] at hx; subst hx; omega
    · have hlt : n < n ^ 2 + 2 := by nlinarith
      simp only [pariDigits, hpos.ne', ↓reduceIte, Nat.digits_of_lt _ n hpos.ne' hlt,
        List.reverse_singleton, List.mem_singleton] at hx
      subst hx; omega
  · rcases Nat.eq_zero_or_pos n with rfl | hpos
    · simp [pariDigits, loopStep, sumDigits]
    · have hlt : n < n ^ 2 + 2 := by nlinarith
      simp [pariDigits, hpos.ne', Nat.digits_of_lt _ n hpos.ne' hlt, loopStep,
        sumDigits]

/-- Base `n ^ 2 + 2` satisfies the digit-sum condition. -/
theorem exists_digitSumSquare (n : ℕ) : ∃ b, 1 < b ∧ DigitSumSquare b n := by
  refine ⟨n ^ 2 + 2, by omega, ?_⟩
  have h1 : n < n ^ 2 + 2 := by nlinarith
  have h2 : n ^ 2 < n ^ 2 + 2 := by omega
  simp [DigitSumSquare, sumDigits_of_lt h1, sumDigits_of_lt h2]

/-- A319478: the least base `b > 1` in which `n * n` is computed without carry (PARI test). -/
noncomputable def a (n : ℕ) : ℕ := Nat.find (exists_carryFree n)

/-- The least base `b > 1` with `s_b(n)^2 = s_b(n^2)`. -/
noncomputable def digitSumBase (n : ℕ) : ℕ := Nat.find (exists_digitSumSquare n)

/-- The claim: for every `n ≥ 0`, A319478(n) is the least base `b > 1` with
`s_b(n)^2 = s_b(n^2)`. -/
def Claim : Prop := ∀ n : ℕ, a n = digitSumBase n

/-! ### Checks against the OEIS data -/

example : pariDigits 10 123 = [1, 2, 3] := by decide
example : sumDigits 10 123 = 6 := by decide

-- Data: a(0..15) = 2, 2, 2, 3, 2, 4, 5, 5, 2, 3, 3, 5, 3, 6, 7, 7
example : a 0 = 2 := by rw [a, Nat.find_eq_iff]; decide
example : a 3 = 3 := by rw [a, Nat.find_eq_iff]; decide
example : a 5 = 4 := by rw [a, Nat.find_eq_iff]; decide
example : a 6 = 5 := by rw [a, Nat.find_eq_iff]; decide
example : a 11 = 5 := by rw [a, Nat.find_eq_iff]; decide
example : a 13 = 6 := by rw [a, Nat.find_eq_iff]; decide
example : a 14 = 7 := by rw [a, Nat.find_eq_iff]; decide
example : a 22 = 10 := by rw [a, Nat.find_eq_iff]; decide

end MathsFactory.OeisA319478
