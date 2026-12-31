import Mathlib

/-!
# MathOverflow 519638: partition the unit fractions 1/n, n ≥ 4, into additive triples

Source: Philip Weiss, "Can the harmonic series starting at 1/4 be partitioned into additive
triples?", MathOverflow question 519638 (December 2026),
https://mathoverflow.net/questions/519638/can-the-harmonic-series-starting-at-frac14-be-partitioned-into-additive

Quoted question: "Can {1/n}_{n >= 4} be partitioned into triples satisfying x + y = z?"

Formalisation. Since `n ↦ 1/n` is injective on positive integers, a partition of the set
`{1/n : n ≥ 4}` into 3-element blocks `{x, y, z}` with `x + y = z` is the same as a partition of
the integers `n ≥ 4` into 3-element blocks `{a, b, c}` with `1/a + 1/b = 1/c` (in `ℚ`). We state
it on the denominators. A block is a `Finset ℕ` equal to `{a, b, c}` with `a ≠ b`; then `c` differs
from `a` and `b` automatically (as `1/a, 1/b > 0`), so every block has exactly three elements.
-/

namespace MathsFactory.Mo519638

/-- `s` is an additive triple of denominators: `s = {a, b, c}` with `a ≠ b` and
`1/a + 1/b = 1/c` in `ℚ`. -/
def IsAdditiveTriple (s : Finset ℕ) : Prop :=
  ∃ a b c : ℕ, s = {a, b, c} ∧ a ≠ b ∧ (1 : ℚ) / a + 1 / b = 1 / c

/-- The claim: there is a family `P` of additive triples, all of whose elements are `≥ 4`, such
that every integer `n ≥ 4` lies in exactly one block of `P` (a partition of `{n : n ≥ 4}`). -/
def Claim : Prop :=
  ∃ P : Set (Finset ℕ),
    (∀ s ∈ P, IsAdditiveTriple s) ∧
    (∀ s ∈ P, ∀ n ∈ s, 4 ≤ n) ∧
    (∀ n : ℕ, 4 ≤ n → ∃! s, s ∈ P ∧ n ∈ s)

/-- Sanity check: `1/5 + 1/20 = 1/4`, so `{5, 20, 4}` is an additive triple. -/
example : IsAdditiveTriple {5, 20, 4} := ⟨5, 20, 4, rfl, by decide, by norm_num⟩

/-- Sanity check: `1/12 + 1/12 = 1/6` does not give a block (the two summands must differ). -/
example : (1 : ℚ) / 12 + 1 / 12 = 1 / 6 := by norm_num

/-- Sanity check: `1/6 + 1/7 ≠ 1/3`. -/
example : (1 : ℚ) / 6 + 1 / 7 ≠ 1 / 3 := by norm_num

end MathsFactory.Mo519638
