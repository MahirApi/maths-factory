import Mathlib

/-!
Claude family draft of the statement for oeis-A110854 (not the official `Statement.lean`).
Adapted from formal-conjectures FormalConjectures/OEIS/110854.lean (Apache-2.0).

$a(n) = \mathrm{prime}(2n+2) - \mathrm{prime}(2n+1) - \mathrm{prime}(2n) + \mathrm{prime}(2n-1)$,
where $\mathrm{prime}(k)$ is the $k$-th prime number.
-/

namespace MathsFactory.OeisA110854.ClaudeDraft

open Nat

/--
The primary defining sequence `a`.
$a(n)$ is $\mathrm{prime}(2n+2) - \mathrm{prime}(2n+1) - \mathrm{prime}(2n) + \mathrm{prime}(2n-1)$.
-/
noncomputable def a (n : ℕ) : ℤ :=
  let p (k : ℕ) : ℤ := (Nat.nth Nat.Prime (k - 1)).cast
  if n = 0 then 0
  else p (2 * n + 2) - p (2 * n + 1) - p (2 * n) + p (2 * n - 1)

/-- Do the absolute values of `a` cover A004275 (1 together with the nonnegative evens)? -/
def Claim : Prop :=
  ∀ d : ℕ, (d = 1 ∨ Even d) → ∃ n > 0, d = (a n).natAbs

/-- Sanity check: a(1) = 7 - 5 - 3 + 2 = 1. -/
theorem a_one : a 1 = 1 := by
  simp only [a]
  norm_num [Nat.nth_prime_zero_eq_two, Nat.nth_prime_one_eq_three,
    Nat.nth_prime_two_eq_five, Nat.nth_prime_three_eq_seven]

/-- The two small cases of the claim: `d = 1` (n = 1). -/
theorem claim_one : ∃ n > 0, (1 : ℕ) = (a n).natAbs :=
  ⟨1, by norm_num, by rw [a_one]; rfl⟩

end MathsFactory.OeisA110854.ClaudeDraft
