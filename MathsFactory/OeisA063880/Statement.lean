import Mathlib

/-!
# Conjectures associated with A063880

Adapted from formal-conjectures FormalConjectures/OEIS/63880.lean (Apache-2.0).

A063880 lists numbers $n$ such that $\sigma(n) = 2 \cdot \text{usigma}(n)$, where $\sigma(n)$ is the
sum of all divisors and $\text{usigma}(n)$ is the sum of unitary divisors.

Equivalently, these are numbers whose unitary and non-unitary divisors have equal sum.

The conjecture adapted here (upstream theorem `mod_216_of_a`) states that all members satisfy
$n \equiv 108 \pmod{216}$.

*References:*
- [A063880](https://oeis.org/A063880)
-/

namespace MathsFactory.OeisA063880

open scoped ArithmeticFunction.sigma

/-- The set of unitary divisors of $n$: divisors $d$ such that $\gcd(d, n/d) = 1$. -/
def unitaryDivisors (n : ℕ) : Finset ℕ :=
  {d ∈ n.divisors | d.Coprime (n / d)}

/-- The sum of unitary divisors of $n$, denoted $\text{usigma}(n)$. -/
def usigma (n : ℕ) : ℕ :=
  ∑ d ∈ unitaryDivisors n, d

/-- A number $n$ is in the sequence A063880 if $\sigma(n) = 2 \cdot \text{usigma}(n)$. -/
def A (n : ℕ) : Prop :=
  0 < n ∧ σ 1 n = 2 * usigma n

/-- All members of the sequence satisfy $n \equiv 108 \pmod{216}$
(upstream theorem `mod_216_of_a`). -/
def Claim : Prop := ∀ n : ℕ, A n → n % 216 = 108

end MathsFactory.OeisA063880
