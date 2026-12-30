import Mathlib

/-!
MathOverflow 521121 (asked 2026-12-30 by Tony Lee),
https://mathoverflow.net/questions/521121/convex-order-for-sums-of-consecutive-antichain-sizes-under-rowmotion

Question, as quoted in `problems/mo-521121/problem.md` (LaTeX written in plain text):
"Let 2 <= a <= b, n = a+b, and consider the posets R = [a] x [b] and
T = the set of (i,j) in Z^2 with 1 <= i <= a and i <= j <= n-i, ordered componentwise.
Write A(P) for the set of antichains of P and rho(A) = min(P minus downset(A)).
Put S_{P,k}(A) = sum_{t=0}^{k-1} #rho^t(A) and F_{P,k}(q) = sum over A in A(P) of q^{S_{P,k}(A)}.
Question: For 1 <= k <= n, is H_k(q) := (F_{R,k}(q) - F_{T,k}(q))/(1-q)^2 in Z_{>=0}[q],
with H_k = 0 precisely for k in {1, n-1, n}?"

Encoding:
* Both posets are finite sets of pairs `(i, j) : ℕ × ℕ` with the componentwise order
  `x ≤ y ↔ x.1 ≤ y.1 ∧ x.2 ≤ y.2`, written out explicitly below. All coordinates are `≥ 1`,
  so working in `ℕ × ℕ` instead of `ℤ × ℤ` changes nothing. In `trap`, `a + b - p.1` is exact
  because `p.1 ≤ a`.
* `[a] = {1, …, a}`, so `R = [a] × [b] = Icc 1 a ×ˢ Icc 1 b`.
* `downset P A` is `{x ∈ P : x ≤ y for some y ∈ A}`, and `rho P A` is the set of minimal
  elements of `P \ downset P A`.
* `S P k A = ∑_{t < k} #(rho^t A)`, with `rho^0 = id`.
* `F P k = ∑_{A antichain of P} X ^ S P k A` in `ℤ[X]`.
* "`H_k ∈ Z_{≥0}[q]`" is read as: there is a polynomial `H` with integer coefficients, all
  `≥ 0`, such that `F_{R,k} - F_{T,k} = (1 - X)^2 * H`. Such an `H` is unique (`ℤ[X]` is a
  domain), so "`H_k = 0` precisely for `k ∈ {1, n-1, n}`" is `H = 0 ↔ k = 1 ∨ k = n-1 ∨ k = n`
  for that `H`. Here `n - 1` is exact since `n ≥ 4`.
* The question is a yes/no question; `Claim` is the "yes" answer for all `2 ≤ a ≤ b` and all
  `1 ≤ k ≤ n`. A counterexample would prove `¬ Claim`.
-/

namespace MathsFactory.Mo521121

open Polynomial

/-- The rectangle `R = [a] × [b]`. -/
def rect (a b : ℕ) : Finset (ℕ × ℕ) :=
  Finset.Icc 1 a ×ˢ Finset.Icc 1 b

/-- The trapezoid `T = {(i, j) : 1 ≤ i ≤ a, i ≤ j ≤ n - i}`, `n = a + b`. -/
def trap (a b : ℕ) : Finset (ℕ × ℕ) :=
  (Finset.Icc 1 a ×ˢ Finset.Icc 1 (a + b)).filter fun p => p.1 ≤ p.2 ∧ p.2 ≤ a + b - p.1

/-- The antichains of `P` (componentwise order). -/
def antichains (P : Finset (ℕ × ℕ)) : Finset (Finset (ℕ × ℕ)) :=
  P.powerset.filter fun A => ∀ x ∈ A, ∀ y ∈ A, (x.1 ≤ y.1 ∧ x.2 ≤ y.2) → x = y

/-- The down-set of `A` inside `P`. -/
def downset (P A : Finset (ℕ × ℕ)) : Finset (ℕ × ℕ) :=
  P.filter fun x => ∃ y ∈ A, x.1 ≤ y.1 ∧ x.2 ≤ y.2

/-- Rowmotion: `rho(A) = min(P \ downset(A))`. -/
def rho (P A : Finset (ℕ × ℕ)) : Finset (ℕ × ℕ) :=
  (P \ downset P A).filter fun x =>
    ∀ y ∈ P \ downset P A, (y.1 ≤ x.1 ∧ y.2 ≤ x.2) → y = x

/-- `S_{P,k}(A) = ∑_{t=0}^{k-1} #rho^t(A)`. -/
def S (P : Finset (ℕ × ℕ)) (k : ℕ) (A : Finset (ℕ × ℕ)) : ℕ :=
  ∑ t ∈ Finset.range k, ((rho P)^[t] A).card

/-- `F_{P,k}(q) = ∑_{A ∈ A(P)} q^{S_{P,k}(A)}`. -/
noncomputable def F (P : Finset (ℕ × ℕ)) (k : ℕ) : ℤ[X] :=
  ∑ A ∈ antichains P, (X : ℤ[X]) ^ S P k A

/-! ### Sanity checks against the data (see `experiments/mo-521121/claude/small_cases.py`) -/

-- Both posets have `ab` elements; the trapezoid for `a = b = 2`.
example : (rect 2 3).card = 6 := by decide
example : (trap 2 3).card = 6 := by decide
example : trap 2 2 = {(1, 1), (1, 2), (1, 3), (2, 2)} := by decide

-- Same number of antichains: 6 for `a = b = 2`, 10 for `a = 2, b = 3`.
example : (antichains (rect 2 2)).card = 6 := by decide
example : (antichains (trap 2 2)).card = 6 := by decide
example : (antichains (rect 2 3)).card = 10 := by decide
example : (antichains (trap 2 3)).card = 10 := by decide

-- Rowmotion of the empty antichain is the minimum `(1, 1)`.
example : rho (rect 2 2) ∅ = {(1, 1)} := by decide
example : rho (trap 2 2) ∅ = {(1, 1)} := by decide

-- `a = b = 2`, `k = 2`: on `R`, `S` takes values 1, 2, 3 twice each; on `T`, once, four times,
-- once. So `F_R - F_T = q - 2q^2 + q^3 = (1-q)^2 q`, i.e. `H_2 = q`.
example : ((antichains (rect 2 2)).filter fun A => S (rect 2 2) 2 A = 2).card = 2 := by decide
example : ((antichains (trap 2 2)).filter fun A => S (trap 2 2) 2 A = 2).card = 4 := by decide

-- Full orbits: `S_{P,n} = ab` on every antichain (`n = 4`, `ab = 4`).
example : ∀ A ∈ antichains (rect 2 2), S (rect 2 2) 4 A = 4 := by decide
example : ∀ A ∈ antichains (trap 2 2), S (trap 2 2) 4 A = 4 := by decide

/-- The question's "yes" answer: for all `2 ≤ a ≤ b` and `1 ≤ k ≤ n = a + b`,
`(F_{R,k} - F_{T,k}) / (1 - q)^2` is a polynomial with nonnegative integer coefficients, and it
is zero exactly when `k ∈ {1, n - 1, n}`. -/
def Claim : Prop :=
  ∀ a b : ℕ, 2 ≤ a → a ≤ b → ∀ k : ℕ, 1 ≤ k → k ≤ a + b →
    ∃ H : ℤ[X], F (rect a b) k - F (trap a b) k = (1 - X) ^ 2 * H ∧
      (∀ i, 0 ≤ H.coeff i) ∧
      (H = 0 ↔ (k = 1 ∨ k = a + b - 1 ∨ k = a + b))

end MathsFactory.Mo521121
