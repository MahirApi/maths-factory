import Mathlib

/-!
# OEIS A400369

Source: https://oeis.org/A400369 (Jonas Karlsson, Sep 24 2026; extended by Pontus von Brömssen).

Name: "Minimum number of vertices of any simple undirected graph with exactly n triangles."
Offset 1, data 3, 4, 5, 4, 5, 6, 5, 6, 6, 5, ...

Formula section (Pontus von Brömssen): "a(n) <= a(n-1)+1 ...
It appears that a(n) >= a(k)-1 for all k < n."

We formalize the conjecture "a(n) >= a(k)-1 for all k < n", with k and n
ranging over the sequence's indices (k >= 1).

A simple undirected graph on `v` vertices is a `SimpleGraph (Fin v)`, and its triangles are its
3-cliques (`cliqueSet 3`). `a n` is the least `v` such that some graph on `v` vertices has exactly
`n` triangles (such a `v` always exists for n >= 1, e.g. disjoint triangles). In the claim, the
natural-number subtraction `a k - 1` is harmless, since `a k >= 3` for every `k >= 1`.
-/

namespace MathsFactory.OeisA400369

open SimpleGraph

/-- The number of triangles (3-cliques) of a graph. -/
noncomputable def triangles {V : Type*} (G : SimpleGraph V) : ℕ :=
  (G.cliqueSet 3).ncard

/-- A400369: the minimum number of vertices of a simple graph with exactly `n` triangles. -/
noncomputable def a (n : ℕ) : ℕ :=
  sInf {v : ℕ | ∃ G : SimpleGraph (Fin v), triangles G = n}

/-- The conjecture from the OEIS entry: `a(n) ≥ a(k) - 1` for all `1 ≤ k < n`. -/
def Claim : Prop :=
  ∀ n k : ℕ, 1 ≤ k → k < n → a k - 1 ≤ a n

/-! ## Sanity checks against the OEIS data -/

theorem triangles_eq_card {V : Type*} [Fintype V] [DecidableEq V] (G : SimpleGraph V)
    [DecidableRel G.Adj] : triangles G = (G.cliqueFinset 3).card := by
  rw [triangles, ← coe_cliqueFinset, Set.ncard_coe_finset]

/-- A graph on at most 3 vertices has at most one triangle. -/
theorem triangles_le_one {v : ℕ} (hv : v ≤ 3) (G : SimpleGraph (Fin v)) : triangles G ≤ 1 := by
  classical
  rw [triangles_eq_card]
  refine (card_cliqueFinset_le (G := G)).trans ?_
  rw [Fintype.card_fin]
  interval_cases v <;> decide

/-- `K_4` minus the edge `01`: it has two triangles. -/
abbrev k4Rel (i j : Fin 4) : Prop := ¬ (i = 0 ∧ j = 1) ∧ ¬ (i = 1 ∧ j = 0)

def k4MinusEdge : SimpleGraph (Fin 4) :=
  SimpleGraph.fromRel k4Rel

instance : DecidableRel k4MinusEdge.Adj := fun i j =>
  decidable_of_iff (i ≠ j ∧ (k4Rel i j ∨ k4Rel j i))
    (SimpleGraph.fromRel_adj k4Rel i j).symm

example : triangles (⊤ : SimpleGraph (Fin 3)) = 1 := by
  rw [triangles_eq_card]; decide

example : triangles (⊤ : SimpleGraph (Fin 4)) = 4 := by
  rw [triangles_eq_card]; decide

example : triangles k4MinusEdge = 2 := by
  rw [triangles_eq_card]; decide

/-- a(1) = 3. -/
example : a 1 = 3 := by
  apply le_antisymm
  · exact Nat.sInf_le ⟨⊤, by rw [triangles_eq_card]; decide⟩
  · refine le_csInf ⟨3, ⊤, by rw [triangles_eq_card]; decide⟩ ?_
    rintro v ⟨G, hG⟩
    by_contra h
    have hf : G.CliqueFree 3 := G.cliqueFree_of_card_lt (by simp; omega)
    rw [triangles, hf.cliqueSet, Set.ncard_empty] at hG
    exact absurd hG (by norm_num)

/-- a(2) = 4. -/
example : a 2 = 4 := by
  apply le_antisymm
  · exact Nat.sInf_le ⟨k4MinusEdge, by rw [triangles_eq_card]; decide⟩
  · refine le_csInf ⟨4, k4MinusEdge, by rw [triangles_eq_card]; decide⟩ ?_
    rintro v ⟨G, hG⟩
    by_contra h
    have := triangles_le_one (by omega) G
    omega

/-- a(4) = 4. -/
example : a 4 = 4 := by
  apply le_antisymm
  · exact Nat.sInf_le ⟨⊤, by rw [triangles_eq_card]; decide⟩
  · refine le_csInf ⟨4, ⊤, by rw [triangles_eq_card]; decide⟩ ?_
    rintro v ⟨G, hG⟩
    by_contra h
    have := triangles_le_one (by omega) G
    omega

end MathsFactory.OeisA400369
