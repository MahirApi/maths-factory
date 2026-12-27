import Mathlib

/-!
OEIS A367175, https://oeis.org/A367175 (offset 1,3; entry by Peter Luschny, Nov 08 2023):
"a(n) = Sum_{d|n} (-1)^[d is prime] * d, where [] denotes the Iverson bracket."
Data: 1, -1, -2, 3, -4, 2, -6, 11, 7, 4, -10, 18, -12, 6, 8, 27, -16, 29, -18, 28, ...
Formula section: "sigma(n) - a(n) = 2 * A008472(n)."
Formula section: "Conjecture: {k: a(k) divides sigma(k)} = {1, 2, 3, 6, 14, 15, 35}."

Formalization choices:
* `a n` is the sum over the divisors `d` of `n` of `(-1)^[d is prime] * d`, with values in `ℤ`
  (the sequence has negative terms). The Iverson bracket `[d is prime]` is
  `if d.Prime then 1 else 0`.
* `sigma(k)` is the sum of the divisors of `k` (A000203), `ArithmeticFunction.sigma 1 k`, cast
  to `ℤ`. "Divides" is divisibility in `ℤ` (so `a(2) = -1` and `a(3) = -2` divide `3` and `4`).
* `k` ranges over the positive integers, the sequence's domain (offset 1). Lean's
  `Nat.divisors 0 = ∅` would give `a 0 = 0 ∣ 0 = sigma 0`, which is not a term of the sequence,
  so `k = 0` is excluded explicitly.
* The claim is the set equality from the entry, read as a set of positive integers.
-/

namespace MathsFactory.OeisA367175

/-- A367175 (offset 1): `a(n) = Sum_{d|n} (-1)^[d is prime] * d`. -/
def a (n : ℕ) : ℤ :=
  ∑ d ∈ n.divisors, (-1 : ℤ) ^ (if d.Prime then 1 else 0) * (d : ℤ)

/-- The conjecture in A367175: `{k : a(k) divides sigma(k)} = {1, 2, 3, 6, 14, 15, 35}`. -/
def Claim : Prop :=
  {k : ℕ | 0 < k ∧ a k ∣ (ArithmeticFunction.sigma 1 k : ℤ)} =
    ({1, 2, 3, 6, 14, 15, 35} : Set ℕ)

/- The first 62 terms (the entry's data section), evaluated in the kernel. -/
example : (List.range' 1 62).map a = [1, -1, -2, 3, -4, 2, -6, 11, 7, 4, -10, 18, -12, 6, 8,
    27, -16, 29, -18, 28, 12, 10, -22, 50, 21, 12, 34, 38, -28, 52, -30, 59, 20, 16, 24, 81,
    -36, 18, 24, 76, -40, 72, -42, 58, 62, 22, -46, 114, 43, 79, 32, 68, -52, 110, 40, 102,
    36, 28, -58, 148, -60, 30] := by
  decide +kernel

/- sigma (A000203): 1, 3, 4, 7, 6, 12, 8, 15, 13, 18, ... -/
example : (List.range' 1 10).map (fun k => ArithmeticFunction.sigma 1 k) =
    [1, 3, 4, 7, 6, 12, 8, 15, 13, 18] := by
  decide +kernel

/- The seven listed k do satisfy `a(k) ∣ sigma(k)`: e.g. a(35) = 24 and sigma(35) = 48. -/
example : a 35 = 24 ∧ ArithmeticFunction.sigma 1 35 = 48 := by decide +kernel
example : ∀ k ∈ [1, 2, 3, 6, 14, 15, 35], a k ∣ (ArithmeticFunction.sigma 1 k : ℤ) := by
  decide +kernel

/- A few k outside the list: a(4) = 3 does not divide 7, a(10) = 4 does not divide 18. -/
example : ∀ k ∈ [4, 5, 7, 10, 21, 22], ¬ a k ∣ (ArithmeticFunction.sigma 1 k : ℤ) := by
  decide +kernel

end MathsFactory.OeisA367175
