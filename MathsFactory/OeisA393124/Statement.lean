import Mathlib

/-!
# OEIS A393124: with palindromes allowed, the sequence is A048268

Source: https://oeis.org/A393124 (comment).

A393124(n): "The smallest non-palindromic number greater than n whose digit reversals in
base n and base n+1, when read as a number in those bases, are equal."

Comment: "Note that if palindromes are allowed then the sequence appears to be the same as
A048268 except for the first term, which would equal 47 instead of 6643."

A048268(n) (https://oeis.org/A048268, offset 2): "Smallest palindrome greater than n in bases
n and n+1." Data: 6643, 10, 46, 67, 92, ... for n = 2, 3, 4, 5, 6, ...

Both sequences start at n = 2, so "the first term" is the n = 2 term.

Formalization:
* `rev b k` is the base-`b` digit reversal of `k`, read as a number in base `b`
  (`Nat.digits` lists digits least significant first, without leading zeros; reversing and
  reading back with `Nat.ofDigits` drops the zeros that become leading).
* `A048268 n` is defined literally as the least `k > n` that is a palindrome in base `n`
  and in base `n + 1`.
* `Claim`: for every `n ≥ 3`, `A048268 n` is the least `k > n` with
  `rev n k = rev (n + 1) k`; for `n = 2` that least `k` is `47`.
-/

namespace MathsFactory.OeisA393124

/-- The base-`b` digit reversal of `k`, read as a number in base `b`. -/
def rev (b k : ℕ) : ℕ := Nat.ofDigits b (Nat.digits b k).reverse

/-- A048268(n): the smallest palindrome greater than `n` in bases `n` and `n + 1`. -/
noncomputable def A048268 (n : ℕ) : ℕ :=
  sInf {k : ℕ | n < k ∧ (Nat.digits n k).reverse = Nat.digits n k ∧
    (Nat.digits (n + 1) k).reverse = Nat.digits (n + 1) k}

/-- The A393124 comment: allowing palindromes, the sequence equals A048268 from `n = 3` on,
and its `n = 2` term is `47`. -/
def Claim : Prop :=
  (∀ n : ℕ, 3 ≤ n → IsLeast {k : ℕ | n < k ∧ rev n k = rev (n + 1) k} (A048268 n)) ∧
  IsLeast {k : ℕ | 2 < k ∧ rev 2 k = rev 3 k} 47

/-! Sanity checks against the OEIS data. -/

-- 6643 (the A048268 term for n = 2) is a palindrome in bases 2 and 3.
example : Nat.digits 2 6643 = [1, 1, 0, 0, 1, 1, 1, 1, 1, 0, 0, 1, 1] := by norm_num
example : Nat.digits 3 6643 = [1, 0, 0, 0, 1, 0, 0, 0, 1] := by norm_num
-- 10 = 101 in base 3 = 22 in base 4; 46 = 232 in base 4 = 141 in base 5.
example : Nat.digits 3 10 = [1, 0, 1] ∧ Nat.digits 4 10 = [2, 2] := by norm_num
example : Nat.digits 4 46 = [2, 3, 2] ∧ Nat.digits 5 46 = [1, 4, 1] := by norm_num
-- 47 = 101111 in base 2 = 1202 in base 3: both reversals equal 61 (111101 in base 2,
-- 2021 in base 3).
example : rev 2 47 = 61 ∧ rev 3 47 = 61 := by norm_num [rev, Nat.ofDigits_cons]
-- A non-palindrome example of `rev`: 12 = 1100 in base 2 reverses to 0011 = 3.
example : rev 2 12 = 3 := by norm_num [rev, Nat.ofDigits_cons]

end MathsFactory.OeisA393124
