import Mathlib
import MathsFactory.OeisA331206.Statement

/-!
# The reciprocal (intended) form of the A331206 comment (claude helper)

The literal comment "A053985(a(n)) / a(n) is always either 1, -1, 3 or -3" is false
(`a = 3` gives `-1/3`; see `Proof.lean`). The reading suggested by the entry's own example
("15 is divisible by -5", quotient `-3`) is the reciprocal: the integer quotient
`k / A053985(k)` is `1`, `-1`, `3` or `-3` for every term `k`. This file proves that
reciprocal statement (`reciprocal`), as a true side result.

Write `f = A053985`. Then `f n = (n % 2) - 2 f (n / 2)` for every `n`.

1. By strong induction, for `n ≥ 1`: either `f n > 0` and `n + 4 ≤ 5 f n`, or `f n < 0` and
   `n + 2 ≤ -5 f n`. Hence if `n = q f n`, then `1 ≤ |q| ≤ 4`.
2. An even quotient is impossible: if `n = 2 m f n` with `n ≥ 1`, then `n` is even and
   `n / 2 = 2 (-m) f (n / 2)`, so infinite descent gives a contradiction.
-/

namespace MathsFactory.OeisA331206.Claude

open MathsFactory.OeisA331206

/-- The recurrence `f n = (n % 2) - 2 f (n / 2)`. -/
theorem rec (n : ℕ) : A053985 n = ((n % 2 : ℕ) : ℤ) - 2 * A053985 (n / 2) := by
  rcases Nat.eq_zero_or_pos n with rfl | hn
  · simp [A053985, Nat.ofDigits]
  · unfold A053985
    rw [Nat.digits_def' (by norm_num) hn]
    simp only [Nat.ofDigits]
    ring

/-- The size and sign invariant. -/
theorem inv (n : ℕ) (hn : 1 ≤ n) :
    (0 < A053985 n ∧ (n : ℤ) + 4 ≤ 5 * A053985 n) ∨
      (A053985 n < 0 ∧ (n : ℤ) + 2 ≤ -5 * A053985 n) := by
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    rcases Nat.lt_or_ge n 2 with h | h
    · have : n = 1 := by omega
      subst this
      left
      norm_num [A053985, Nat.ofDigits]
    · have hj : 1 ≤ n / 2 := by omega
      have hlt : n / 2 < n := by omega
      have hr := rec n
      have hn2 : (n : ℤ) = 2 * ((n / 2 : ℕ) : ℤ) + ((n % 2 : ℕ) : ℤ) := by
        have : n = 2 * (n / 2) + n % 2 := by omega
        exact_mod_cast this
      have hm : ((n % 2 : ℕ) : ℤ) ≤ 1 := by
        have : n % 2 ≤ 1 := by omega
        exact_mod_cast this
      have hm0 : (0 : ℤ) ≤ ((n % 2 : ℕ) : ℤ) := by positivity
      rcases ih (n / 2) hlt hj with ⟨h1, h2⟩ | ⟨h1, h2⟩
      · right
        constructor <;> linarith
      · left
        constructor <;> linarith

theorem ne_zero (n : ℕ) (hn : 1 ≤ n) : A053985 n ≠ 0 := by
  rcases inv n hn with ⟨h, -⟩ | ⟨h, -⟩ <;> omega

/-- No even quotient. -/
theorem no_even (n : ℕ) (hn : 1 ≤ n) (m : ℤ) : (n : ℤ) ≠ 2 * m * A053985 n := by
  induction n using Nat.strong_induction_on generalizing m with
  | _ n ih =>
    intro h
    have he : n % 2 = 0 := by
      have h' : (n : ℤ) = 2 * (m * A053985 n) := by rw [h]; ring
      omega
    have hr := rec n
    rw [he] at hr
    have hn2 : (n : ℤ) = 2 * ((n / 2 : ℕ) : ℤ) := by
      have : n = 2 * (n / 2) := by omega
      exact_mod_cast this
    have key : 2 * ((n / 2 : ℕ) : ℤ) = 2 * (2 * (-m) * A053985 (n / 2)) := by
      push_cast at hr
      linear_combination h - hn2 + 2 * m * hr
    have key' : ((n / 2 : ℕ) : ℤ) = 2 * (-m) * A053985 (n / 2) := by linarith
    exact ih (n / 2) (by omega) (by omega) (-m) key'

/-- The reciprocal form: for every term `k` of A331206, the integer quotient
`k / A053985(k)` is `1`, `-1`, `3` or `-3`. -/
theorem reciprocal : ∀ k ∈ A331206,
    (k : ℤ) / A053985 k = 1 ∨ (k : ℤ) / A053985 k = -1 ∨
      (k : ℤ) / A053985 k = 3 ∨ (k : ℤ) / A053985 k = -3 := by
  rintro k ⟨hk, ⟨q, hq⟩⟩
  have hf := ne_zero k hk
  have hdiv : (k : ℤ) / A053985 k = q := by
    rw [hq, Int.mul_ediv_cancel_left _ hf]
  rw [hdiv]
  have hk' : (1 : ℤ) ≤ (k : ℤ) := by exact_mod_cast hk
  have hne := no_even k hk
  rcases inv k hk with ⟨h1, h2⟩ | ⟨h1, h2⟩
  · have hq1 : 1 ≤ q := by
      by_contra hc
      push_neg at hc
      nlinarith
    have hq4 : q ≤ 4 := by
      by_contra hc
      push_neg at hc
      nlinarith
    interval_cases q
    · left; rfl
    · exact absurd (by rw [hq]; ring) (hne 1)
    · right; right; left; rfl
    · exact absurd (by rw [hq]; ring) (hne 2)
  · have hq1 : q ≤ -1 := by
      by_contra hc
      push_neg at hc
      nlinarith
    have hq4 : -4 ≤ q := by
      by_contra hc
      push_neg at hc
      nlinarith
    interval_cases q
    · exact absurd (by rw [hq]; ring) (hne (-2))
    · right; right; right; rfl
    · exact absurd (by rw [hq]; ring) (hne (-1))
    · right; left; rfl

end MathsFactory.OeisA331206.Claude
