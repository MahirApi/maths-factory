import Mathlib
import MathsFactory.Mo516850.Statement

/-!
Sanity checks (claude) for the draft statement of mo-516850:
the single edge `K₂` is half connected (1 of its 2 spanning subgraphs), the one-vertex graph
is not (its only spanning subgraph is connected).
-/

namespace MathsFactory.Mo516850

theorem fin2_cases (H : SimpleGraph (Fin 2)) : H = ⊥ ∨ H = ⊤ := by
  by_cases h : H.Adj 0 1
  · right
    have h10 : H.Adj 1 0 := h.symm
    ext a b
    fin_cases a <;> fin_cases b <;> simp [h, h10]
  · left
    have h10 : ¬ H.Adj 1 0 := fun h' => h h'.symm
    ext a b
    fin_cases a <;> fin_cases b <;> simp [h, h10]

theorem top_fin2_connected : (⊤ : SimpleGraph (Fin 2)).Connected := by
  exact SimpleGraph.connected_top

theorem bot_fin2_not_connected : ¬ (⊥ : SimpleGraph (Fin 2)).Connected := by
  intro h
  have := h.preconnected (0 : Fin 2) 1
  rw [SimpleGraph.reachable_bot] at this
  exact absurd this (by decide)

example : IsHalfConnected (⊤ : SimpleGraph (Fin 2)) := by
  unfold IsHalfConnected
  have h1 : Nat.card {H : SimpleGraph (Fin 2) // H ≤ ⊤ ∧ H.Connected} = 1 := by
    rw [Nat.card_eq_one_iff_exists]
    refine ⟨⟨⊤, le_rfl, top_fin2_connected⟩, ?_⟩
    rintro ⟨H, -, hc⟩
    rcases fin2_cases H with rfl | rfl
    · exact absurd hc bot_fin2_not_connected
    · rfl
  have h2 : Nat.card {H : SimpleGraph (Fin 2) // H ≤ ⊤} = 2 := by
    rw [Nat.card_eq_two_iff]
    refine ⟨⟨⊥, bot_le⟩, ⟨⊤, le_rfl⟩, ?_, ?_⟩
    · intro h
      apply bot_fin2_not_connected
      have hv : (⊥ : SimpleGraph (Fin 2)) = ⊤ := congrArg Subtype.val h
      rw [hv]
      exact top_fin2_connected
    · ext ⟨H, hH⟩
      simp only [Set.mem_insert_iff, Set.mem_singleton_iff, Set.mem_univ, iff_true]
      rcases fin2_cases H with rfl | rfl
      · first | (left; rfl) | simp
      · first | (right; rfl) | simp
  rw [h1, h2]

example : ¬ IsHalfConnected (⊥ : SimpleGraph (Fin 1)) := by
  unfold IsHalfConnected
  have hsub : ∀ H : SimpleGraph (Fin 1), H = ⊥ := fun H => by
    ext a b
    have hab : a = b := Subsingleton.elim a b
    subst hab
    simp
  have h1 : Nat.card {H : SimpleGraph (Fin 1) // H ≤ ⊥ ∧ H.Connected} = 1 := by
    rw [Nat.card_eq_one_iff_exists]
    refine ⟨⟨⊥, le_rfl, SimpleGraph.connected_bot_iff.mpr ⟨inferInstance, inferInstance⟩⟩, ?_⟩
    rintro ⟨H, -, -⟩
    exact Subtype.ext (hsub H)
  have h2 : Nat.card {H : SimpleGraph (Fin 1) // H ≤ ⊥} = 1 := by
    rw [Nat.card_eq_one_iff_exists]
    refine ⟨⟨⊥, le_rfl⟩, ?_⟩
    rintro ⟨H, -⟩
    exact Subtype.ext (hsub H)
  rw [h1, h2]
  decide

end MathsFactory.Mo516850
