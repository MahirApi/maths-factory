import Mathlib

/-!
OEIS A399793, https://oeis.org/A399793 (offset 2, Yifan Xie, Sep 2026)

Name: "a(n) is the largest size of a subset S of {1, ..., n} such that there does not exist a
function f: S -> {-1,1} satisfying |Sum_{x in S} x*f(x)| <= 1."

Comment: "A set S consisting of positive integers is called good if there exists a function
f: S -> {-1,1} satisfying |Sum_{x in S} x*f(x)| <= 1. Otherwise it is called bad."
"a(n) is the largest size of a bad subset of {1, ..., n}."

Formula section: "a(n) >= floor(n/2) if n == 2, 3, 4, 5 (mod 8);
a(n) >= floor(n/2) - 1 if n == 0, 1, 6, 7 (mod 8).
The equality is achieved when n >= 564.
Conjecture: The equality is achieved when n >= 13."

Data (a(2), a(3), ...): 1, 2, 2, 3, 4, 4, 5, 5, 5, 6, 6, 7, 7, 7, 8, 8, 9, 9, 10, ...

Formalization choices:
* `Good S` quantifies over `f : ℕ → ℤ` that take the values `1` or `-1` on `S`; the values of
  `f` outside `S` play no role, so this is the same as a function `S → {-1, 1}`.
* `a n` is the supremum of the sizes of bad subsets of `Finset.Icc 1 n`. The set of sizes is
  bounded by `n` and contains `1` for `n ≥ 2` (the set `{2}` is bad), so it is a maximum.
* `bound n` is the right-hand side of the formula section: `n / 2` (natural division, i.e.
  floor) for `n % 8 ∈ {2, 3, 4, 5}`, and `n / 2 - 1` otherwise. For `n ≥ 13` the truncated
  subtraction never truncates.
* `Claim` is the conjecture: equality `a n = bound n` for every `n ≥ 13`.
-/

namespace MathsFactory.OeisA399793

/-- `S` is good if some `f : S → {-1, 1}` has `|∑_{x ∈ S} x * f x| ≤ 1`. -/
def Good (S : Finset ℕ) : Prop :=
  ∃ f : ℕ → ℤ, (∀ x ∈ S, f x = 1 ∨ f x = -1) ∧ |∑ x ∈ S, (x : ℤ) * f x| ≤ 1

/-- A399793(n): the largest size of a bad (not good) subset of `{1, ..., n}`. -/
noncomputable def a (n : ℕ) : ℕ :=
  sSup {k : ℕ | ∃ S : Finset ℕ, S ⊆ Finset.Icc 1 n ∧ ¬ Good S ∧ S.card = k}

/-- The lower bound from the formula section of A399793. -/
def bound (n : ℕ) : ℕ :=
  if n % 8 = 2 ∨ n % 8 = 3 ∨ n % 8 = 4 ∨ n % 8 = 5 then n / 2 else n / 2 - 1

/-- The conjecture as printed: equality holds for all `n ≥ 13`. -/
def Claim : Prop := ∀ n : ℕ, 13 ≤ n → a n = bound n

-- Sanity checks of the definitions.
example : bound 13 = 6 := by decide
example : bound 18 = 9 := by decide
example : bound 24 = 11 := by decide

/-- `{1, 3}` is bad: the signed sums are `±2` and `±4`. -/
example : ¬ Good {1, 3} := by
  rintro ⟨f, hf, hs⟩
  rcases hf 1 (by decide) with h1 | h1 <;> rcases hf 3 (by decide) with h3 | h3 <;>
    simp [h1, h3] at hs

/-- `{1, 2, 3}` is good: `1 + 2 - 3 = 0`. -/
example : Good {1, 2, 3} :=
  ⟨fun x => if x = 3 then -1 else 1, by decide, by decide⟩

end MathsFactory.OeisA399793
