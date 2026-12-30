import Mathlib

/-!
# Mira-Albanés, Conjecture 6.6: the average matching-matrix determinant is real-rooted

Source: Jhon Jader Mira-Albanés, "On matching polynomials and matching matrices of graphs",
arXiv 2612.29742 v1 (17 Dec 2026), https://arxiv.org/abs/2612.29742 , Conjecture 6.6
(exact wording, https://arxiv.org/html/2612.29742v1 ):
"For every graph $G$, the polynomial $\bar{A}(G;x,-1)$ has only real roots."
The paper introduces `Abar` after Theorem 6.3 as the average over all labellings of
`det A(G, λ, w)`: "We write $\bar{A}(G;\mathbf{w})$ for this average."

The paper's objects, for a simple graph `G` on vertex set `V` with `|V| = n`:
* a labelling `λ` is a bijection `V → {1, …, n}`; it induces the acyclic orientation
  `u → v` iff `λ(u) < λ(v)`, with skew-adjacency matrix `B_λ`
  (`B_λ[u][v] = 1` if `uv ∈ E` and `λ(u) < λ(v)`, `-1` if `uv ∈ E` and `λ(u) > λ(v)`, else `0`);
* the matching matrix is `A(G, λ, w) = w₁ I + s B_λ` with `s² = w₂`;
* `Abar(G; w) = (1/n!) ∑_λ det A(G, λ, w)`, the average over all `n!` labellings.
At `w₁ = x`, `w₂ = -1` (so `s = i`) this is `(1/n!) ∑_λ det (x I + i B_λ)`.

Here `V = Fin n` and a labelling is a permutation `lab` of `Fin n` (labels `0, …, n-1` instead of
`1, …, n`, which gives the same order comparisons and hence the same `B_λ`).
"Only real roots" is stated as: every complex root has imaginary part `0`.
-/

namespace MathsFactory.Arxiv261229742

open Polynomial

/-- The skew-adjacency matrix `B_λ` of the acyclic orientation of `G` induced by the
labelling `lab`. -/
def skewAdj {n : ℕ} (G : SimpleGraph (Fin n)) [DecidableRel G.Adj]
    (lab : Equiv.Perm (Fin n)) : Matrix (Fin n) (Fin n) ℤ :=
  Matrix.of fun u v => if G.Adj u v then (if lab u < lab v then 1 else -1) else 0

/-- The matching matrix `A(G, λ; x, -1) = x I + i B_λ`, with entries in `ℂ[X]`. -/
noncomputable def matchingMatrix {n : ℕ} (G : SimpleGraph (Fin n)) [DecidableRel G.Adj]
    (lab : Equiv.Perm (Fin n)) : Matrix (Fin n) (Fin n) ℂ[X] :=
  Matrix.of fun u v =>
    (if u = v then (X : ℂ[X]) else 0) + C Complex.I * ((skewAdj G lab u v : ℤ) : ℂ[X])

/-- `Abar(G; x, -1)`: the average of `det (x I + i B_λ)` over all `n!` labellings. -/
noncomputable def abar {n : ℕ} (G : SimpleGraph (Fin n)) [DecidableRel G.Adj] : ℂ[X] :=
  C ((n.factorial : ℂ)⁻¹) * ∑ lab : Equiv.Perm (Fin n), (matchingMatrix G lab).det

/-- Conjecture 6.6: for every graph `G`, `Abar(G; x, -1)` has only real roots. -/
def Claim : Prop :=
  ∀ (n : ℕ) (G : SimpleGraph (Fin n)) [DecidableRel G.Adj] (z : ℂ),
    (abar G).IsRoot z → z.im = 0

/-- Sanity check of `B_λ`: the complete graph on 3 vertices with the identity labelling
is oriented from smaller to larger label. -/
example : skewAdj (⊤ : SimpleGraph (Fin 3)) 1 = !![0, 1, 1; -1, 0, 1; -1, -1, 0] := by
  decide

/-- Sanity check of `B_λ`: reversing the labels reverses every edge. -/
example : skewAdj (⊤ : SimpleGraph (Fin 3)) (Equiv.swap 0 2) =
    !![0, -1, -1; 1, 0, -1; 1, 1, 0] := by
  decide

end MathsFactory.Arxiv261229742
