import Mathlib

/-!
OEIS A401106, https://oeis.org/A401106 (offset 0; entry by Ali Sada, Oct 14 2026, revision 18):
"Number of unordered representations of 2^n as a sum of two distinct positive integers, each an
odd composite number multiplied by a power of 2."
Data: 0, 0, 0, 0, 0, 0, 3, 8, 26, 68, 174, 402, 915, ...
Comments:
"a(n) counts the unordered representations 2^n = c1*2^k1 + c2*2^k2, where c1 and c2 are distinct
odd composite numbers greater than 1, and k1, k2 are positive integers."
"Question: Does every odd composite number c > 1 occur in at least one pair (c, d) of distinct
odd composite numbers such that c + d is a power of 2?"
Example: "a(7) = 8 because the representations of 128 are: 128 = 9 + 119, 128 = 2*9 + 2*55,
128 = 2*15 + 2*49, 128 = 2*25 + 2*39, 128 = 33 + 95, 128 = 35 + 93, 128 = 51 + 77,
128 = 63 + 65."

This file formalizes the Question only. The Question defines its pairs itself ("pairs (c, d) of
distinct odd composite numbers such that c + d is a power of 2"), so the count a(n) is not
needed. (If c occurs in a representation 2^n = c*2^k + d*2^k of the sequence, then
c + d = 2^(n-k), so reading "pair" as "representation counted by a(n)" gives the same question.)

Formalization choices:
* "odd composite number greater than 1": `Odd c ∧ 1 < c ∧ ¬ c.Prime` (`OddComposite`).
* "distinct": `d ≠ c`.
* "c + d is a power of 2": `c + d = 2 ^ n` for some natural number `n`.
* `Claim` is "every odd composite c has such a partner d". A proof of `Claim` answers the
  Question "yes", a proof of `¬ Claim` answers "no".
-/

namespace MathsFactory.OeisA401106

/-- `c` is an odd composite number greater than 1. -/
def OddComposite (c : ℕ) : Prop := Odd c ∧ 1 < c ∧ ¬ c.Prime

/-- The Question of A401106: every odd composite number `c > 1` occurs in at least one pair
`(c, d)` of distinct odd composite numbers such that `c + d` is a power of 2. -/
def Claim : Prop :=
  ∀ c : ℕ, OddComposite c → ∃ d n : ℕ, OddComposite d ∧ d ≠ c ∧ c + d = 2 ^ n

/- The pairs of the worked example a(7) = 8 (with the factor 2 divided out of the four
representations 2*c1 + 2*c2, which become sums equal to 64): both numbers are odd composites. -/
example : OddComposite 9 ∧ OddComposite 119 ∧ 9 + 119 = 2 ^ 7 := by
  unfold OddComposite; decide
example : OddComposite 9 ∧ OddComposite 55 ∧ 9 + 55 = 2 ^ 6 := by
  unfold OddComposite; decide
example : OddComposite 15 ∧ OddComposite 49 ∧ 15 + 49 = 2 ^ 6 := by
  unfold OddComposite; decide
example : OddComposite 25 ∧ OddComposite 39 ∧ 25 + 39 = 2 ^ 6 := by
  unfold OddComposite; decide
example : OddComposite 63 ∧ OddComposite 65 ∧ 63 + 65 = 2 ^ 7 := by
  unfold OddComposite; decide

/- Numbers that are not odd composites: 1, an odd prime, an even composite. -/
example : ¬ OddComposite 1 ∧ ¬ OddComposite 17 ∧ ¬ OddComposite 4 := by
  unfold OddComposite; decide

end MathsFactory.OeisA401106
