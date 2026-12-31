import Mathlib

/-!
# MathOverflow 516850

Source: Philip Weiss, "Can arbitrarily large graphs have exactly half their spanning subgraphs
connected?", MathOverflow question 516850 (2026-11-12),
https://mathoverflow.net/questions/516850/can-arbitrarily-large-graphs-have-exactly-half-their-spanning-subgraphs-connecte

Question (as recorded in `problems/mo-516850/problem.md`): "Are there infinitely many integers
n for which some simple graph on n vertices has exactly half of its spanning subgraphs
connected?"  A spanning subgraph of `G` is any subset of its edges taken on the full vertex
set, i.e. a simple graph `H` on the same vertex type with `H ≤ G`; it is connected when that
graph on all `n` vertices is connected.

`Claim` is the affirmative answer.  A disproof is a proof of `¬ Claim`.
-/

namespace MathsFactory.Mo516850

/-- `G` has exactly half of its spanning subgraphs connected: twice the number of connected
spanning subgraphs `H ≤ G` equals the number of all spanning subgraphs `H ≤ G`. -/
def IsHalfConnected {V : Type*} [Fintype V] (G : SimpleGraph V) : Prop :=
  2 * Nat.card {H : SimpleGraph V // H ≤ G ∧ H.Connected} = Nat.card {H : SimpleGraph V // H ≤ G}

/-- There are infinitely many `n` such that some simple graph on `n` vertices has exactly half
of its spanning subgraphs connected. -/
def Claim : Prop :=
  Set.Infinite {n : ℕ | ∃ G : SimpleGraph (Fin n), IsHalfConnected G}

end MathsFactory.Mo516850
