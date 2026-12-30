import Mathlib

/-!
# Erdős Problem 366

Adapted from formal-conjectures FormalConjectures/ErdosProblems/366.lean (Apache-2.0).

*Reference:* [erdosproblems.com/366](https://www.erdosproblems.com/366)

The definition `Full` is copied verbatim from formal-conjectures
`FormalConjecturesForMathlib/Data/Nat/Full.lean` (there it is `Nat.Full`, used as `(2).Full n`);
here it lives in this file's namespace and is applied as `Full 2 n`.
-/

namespace MathsFactory.Erdos366

/--
A natural number $n$ is said to be $k$-full (or $k$-powerful) if for every prime factor $p$ of $n$,
the $k$-th power $p^k$ also divides $n$.
-/
def Full (k : ℕ) (n : ℕ) : Prop := ∀ p ∈ n.primeFactors, p^k ∣ n

/--
Are there any $2$-full $n$ such that $n+1$ is $3$-full?
-/
def Claim : Prop := ∃ n > 0, Full 2 n ∧ Full 3 (n + 1)

/-- Sanity check (upstream test lemma, reverse order): $8$ is $3$-full and $9$ is $2$-full. -/
example : ∃ n > 0, Full 3 n ∧ Full 2 (n + 1) := by
  use 8
  norm_num +contextual [Full, Nat.primeFactors, Nat.primeFactorsList]

end MathsFactory.Erdos366
