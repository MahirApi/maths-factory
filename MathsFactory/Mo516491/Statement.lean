import Mathlib

/-!
# MathOverflow 516491: conjecture on 2-dense squarefree numbers (A380328), UPD1

Source: https://mathoverflow.net/questions/516491/conjecture-on-2-dense-squarefree-numbers-a380328
(user600777, 2026-10-28).

Quoted from the question:
* `a(n)` is A380328: squarefree numbers whose divisors increase by a factor of 2 at most
  (consecutive divisors `d < d'` satisfy `d' ≤ 2 d`).
* "T(n,m) = k with smallest k such that gcd(n+(2m-1)binom(k,2),(2m-1)k)>1 with n,m,k in N."
* "b(n) = q with smallest q in N such that sum_{j=1}^{q} [T(j,n) = T(j+q,n)] = q"
  (Iverson bracket), i.e. `T(j,n) = T(j+q,n)` for all `1 ≤ j ≤ q`.
* UPD1: "Is also seems that b(n) = d with largest d such that d | (4n-2), d in {a}."

The asker's PARI code tests `k = 1, 2, ...` and `q = 1, 2, ...`, so `k ≥ 1` and `q ≥ 1`, and
`n ≥ 1`. Least elements are taken with `sInf`; both sets are nonempty for `n ≥ 1` (`T ≤ 4`, and
the claimed value of `b` is itself a valid shift), so `sInf` is the true minimum there.
-/

namespace MathsFactory.Mo516491

/-- `T(j, m)`: the least `k ≥ 1` with `gcd(j + (2m-1)·C(k,2), (2m-1)·k) > 1`. -/
noncomputable def T (j m : ℕ) : ℕ :=
  sInf {k : ℕ | 1 ≤ k ∧ 1 < Nat.gcd (j + (2 * m - 1) * Nat.choose k 2) ((2 * m - 1) * k)}

/-- `b(n)`: the least `q ≥ 1` with `T(j, n) = T(j + q, n)` for every `1 ≤ j ≤ q`. -/
noncomputable def b (n : ℕ) : ℕ :=
  sInf {q : ℕ | 1 ≤ q ∧ ∀ j : ℕ, 1 ≤ j → j ≤ q → T j n = T (j + q) n}

/-- Membership in A380328: `d ≥ 1` is squarefree and every divisor `e < d` of `d` has a larger
divisor `e'` with `e' ≤ 2e` (equivalently, consecutive divisors grow by a factor at most 2). -/
def InA (d : ℕ) : Prop :=
  1 ≤ d ∧ Squarefree d ∧ ∀ e ∈ Nat.divisors d, e < d → ∃ e' ∈ Nat.divisors d, e < e' ∧ e' ≤ 2 * e

/-- UPD1: for every `n ≥ 1`, `b(n)` is the largest divisor of `4n - 2` lying in A380328. -/
def Claim : Prop :=
  ∀ n : ℕ, 1 ≤ n → IsGreatest {d : ℕ | d ∣ 4 * n - 2 ∧ InA d} (b n)

/-! Sanity checks of the divisor condition (A380328 begins 1, 2, 6, 30, 42, 66, 78, ...). -/

example : ∀ e ∈ Nat.divisors 30, e < 30 → ∃ e' ∈ Nat.divisors 30, e < e' ∧ e' ≤ 2 * e := by
  decide

example : ¬ ∀ e ∈ Nat.divisors 10, e < 10 → ∃ e' ∈ Nat.divisors 10, e < e' ∧ e' ≤ 2 * e := by
  decide

/-- The first gcd test of `T(1, 1)`: `k = 1` fails, `k = 2` succeeds, so `T(1,1) = 2`. -/
example : Nat.gcd (1 + (2 * 1 - 1) * Nat.choose 1 2) ((2 * 1 - 1) * 1) = 1 ∧
    1 < Nat.gcd (1 + (2 * 1 - 1) * Nat.choose 2 2) ((2 * 1 - 1) * 2) := by
  decide

end MathsFactory.Mo516491
