import Mathlib

/-!
# Erdős Problem 458

Adapted from formal-conjectures FormalConjectures/ErdosProblems/458.lean (Apache-2.0).

*Reference:* [erdosproblems.com/458](https://www.erdosproblems.com/458)

Let $\operatorname{lcm}(1, \dots, n)$ denote the least common multiple of $\{1, \dots, n\}$.
Let $p_k$ be the $k$-th prime. Is it true that for all $k \geq 1$,
$\operatorname{lcm}(1, \dots, p_{k+1}-1) < p_k \cdot \operatorname{lcm}(1, \dots, p_k)$?

Upstream indexes primes from zero (`Nat.nth Prime 0 = 2`), so `∀ k : ℕ` below covers exactly
the source's `k ≥ 1`. As upstream, `Prime` is the root `Prime` predicate, which agrees with
`Nat.Prime` on `ℕ` (`Nat.prime_iff`).
-/

namespace MathsFactory.Erdos458

/--
The least common multiple of the integers in the set $\{1, \dots, n\}$.
-/
def lcm_upto (n : ℕ) : ℕ :=
  (Finset.Icc 1 n).lcm id

/--
Let $\operatorname{lcm}(1, \dots, n)$ denote the least common multiple of $\{1, \dots, n\}$.
Let $p_k$ be the $k$-th prime.
Is it true that for all $k \geq 1$, $\operatorname{lcm}(1, \dots, p_{k+1}-1) < p_k \cdot \operatorname{lcm}(1, \dots, p_k)$?
(upstream theorem `erdos_458`)
-/
def Claim : Prop :=
  ∀ k : ℕ, lcm_upto ((k + 1).nth Prime - 1)
     < k.nth Prime * lcm_upto (k.nth Prime)

/-- Sanity checks of `lcm_upto` against OEIS A003418: lcm(1..6) = 60, lcm(1..10) = 2520. -/
example : lcm_upto 6 = 60 := by decide
example : lcm_upto 10 = 2520 := by decide

end MathsFactory.Erdos458
