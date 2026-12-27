import Mathlib

/-!
Adapted from formal-conjectures FormalConjectures/OEIS/135508.lean (Apache-2.0).
-/

namespace MathsFactory.OeisA135508

/-- Auxiliary sequence $x(n)$ with $x(1)=1$ and $x(n) = 2 x(n-1) + \operatorname{lcm}(x(n-1),n)$. -/
def x : ℕ → ℕ
  | 0 => 0
  | 1 => 1
  | n + 1 => 2 * x n + Nat.lcm (x n) (n + 1)

/-- $a(n) = x(n+1)/x(n) - 2$ for $n \ge 1$, and $a(0) = 0$. -/
def a (n : ℕ) : ℕ :=
  if n = 0 then 0 else (x (n + 1) / x n) - 2

/-- Bill McEachen's conjecture on the terms immediately before primes. -/
def Claim : Prop :=
  ∀ (p : ℕ), p.Prime → ¬ (p - 2).Prime → a (p - 1) = p

end MathsFactory.OeisA135508
