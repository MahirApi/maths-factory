import Mathlib

/-!
# Erdős Problem 699

Adapted from formal-conjectures FormalConjectures/ErdosProblems/699.lean (Apache-2.0).

*Reference:* [erdosproblems.com/699](https://www.erdosproblems.com/699)

Source wording: "Is it true that for every $1\leq i<j\leq n/2$ there exists some prime
$p\geq i$ such that $p\mid \gcd\left(\binom{n}{i}, \binom{n}{j}\right)$?"

As upstream, `j ≤ n / 2` uses floor division on `ℕ`; since `j` is a natural number this is
equivalent to the source's real inequality `j ≤ n/2`.
(upstream theorem `erdos_699`)
-/

namespace MathsFactory.Erdos699

/--
**Erdős Problem 699.** Is it true that for every $1 \le i < j \le n / 2$ there exists a prime
$p \ge i$ with $p \mid \gcd\big(\binom{n}{i}, \binom{n}{j}\big)$?
-/
def Claim : Prop :=
  ∀ n i j : ℕ,
    1 ≤ i →
    i < j →
    j ≤ n / 2 →
    ∃ p : ℕ, p.Prime ∧ i ≤ p ∧ p ∣ Nat.gcd (Nat.choose n i) (Nat.choose n j)

/-- Sanity check from the source: $\gcd(\binom{28}{5},\binom{28}{14}) = 2^3 \cdot 3^3 \cdot 5$. -/
example : Nat.gcd (Nat.choose 28 5) (Nat.choose 28 14) = 2 ^ 3 * 3 ^ 3 * 5 := by
  rw [Nat.choose_eq_factorial_div_factorial (by norm_num),
    Nat.choose_eq_factorial_div_factorial (by norm_num)]
  decide

end MathsFactory.Erdos699
