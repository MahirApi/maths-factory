import Mathlib

/-!
# MathOverflow 514705: elementary-symmetric strengthening of the union-closed sets conjecture

Source: Veronica Phan, "Further algebraic strengthening of Frankl's union-closed sets
conjecture", MathOverflow question 514705,
https://mathoverflow.net/questions/514705/further-algebraic-strengthening-of-frankls-union-closed-sets-conjecture

Source wording (LaTeX spelled out):
"Let 0 ≤ m < n ∈ ℕ, F be a union-closed family of subsets of [n] = {1,2,...,n} and n
nonnegative real numbers x_1, x_2, ..., x_n.
Conjecture: There exists k ∈ [n] such that:
  ∑_{A ∈ F, k ∈ A} ∑_{B ⊆ A \ {k}, |B| = m} ∏_{i ∈ B} x_i
    ≥ ∑_{A ∈ F, k ∉ A} ∑_{B ⊆ A, |B| = m} ∏_{i ∈ B} x_i."

Formalisation choices.
* The ground set [n] is `Finset.Icc 1 n` inside `ℕ`; every member of `F` is a subset of it.
* `x : ℕ → ℝ` with `x i ≥ 0` for every `i`; only the values at `1, ..., n` enter the sums.
* "Union-closed" is `∀ A ∈ F, ∀ B ∈ F, A ∪ B ∈ F`.
* As in the standard union-closed sets conjecture (the case `m = 0`), `F` must contain a
  nonempty set: for `F = {∅}` and `m = 0` the literal inequality reads `0 ≥ 1` for every `k`.
  For `m ≥ 1` this hypothesis changes nothing (`F = {∅}` gives `0 ≥ 0`).
* The inner sums over `B ⊆ A \ {k}` (resp. `B ⊆ A`) with `|B| = m` are sums over
  `(A.erase k).powersetCard m` (resp. `A.powersetCard m`).
-/

namespace MathsFactory.Mo514705

/-- The conjecture of MathOverflow 514705. -/
def Claim : Prop :=
  ∀ (n m : ℕ) (F : Finset (Finset ℕ)) (x : ℕ → ℝ),
    m < n →
    (∀ A ∈ F, A ⊆ Finset.Icc 1 n) →
    (∀ A ∈ F, ∀ B ∈ F, A ∪ B ∈ F) →
    (∃ A ∈ F, A.Nonempty) →
    (∀ i, 0 ≤ x i) →
    ∃ k ∈ Finset.Icc 1 n,
      (∑ A ∈ F.filter (fun A => k ∈ A), ∑ B ∈ (A.erase k).powersetCard m, ∏ i ∈ B, x i) ≥
        ∑ A ∈ F.filter (fun A => k ∉ A), ∑ B ∈ A.powersetCard m, ∏ i ∈ B, x i

/-- Sanity check of the inner sum: the subsets of size 1 of `{1, 2}` are `{1}` and `{2}`. -/
example : Finset.powersetCard 1 ({1, 2} : Finset ℕ) = {{1}, {2}} := by decide

/-- Sanity check of the inner sum for `m = 0`: only the empty set, so `m = 0` counts sets. -/
example : Finset.powersetCard 0 ({1, 2} : Finset ℕ) = {∅} := by decide

end MathsFactory.Mo514705
