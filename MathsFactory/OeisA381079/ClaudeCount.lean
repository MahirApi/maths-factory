import MathsFactory.OeisA381079.ClaudeLemmas

/-!
`a n` equals the number of counted lists in the enumeration `enumAux n n 1` (claude family).
This makes `a n` computable by `decide`, so the data of the entry can be checked
(`ClaudeData.lean`). Not needed by `Proof.lean`.
-/

namespace MathsFactory.OeisA381079

/-- Every list in `enumAux f n lo` is nondecreasing, has entries `≥ lo` and sums to `n`. -/
theorem enumAux_sound : ∀ (f n lo : ℕ) (l : List ℕ), l ∈ enumAux f n lo →
    l.Pairwise (· ≤ ·) ∧ (∀ x ∈ l, lo ≤ x) ∧ l.sum = n := by
  intro f
  induction f with
  | zero =>
    intro n lo l hl
    by_cases hn : n = 0
    · simp only [enumAux, hn, ite_true, List.mem_singleton] at hl
      subst hl
      simp [hn]
    · simp [enumAux, hn] at hl
  | succ f ih =>
    intro n lo l hl
    by_cases hn : n = 0
    · simp only [enumAux, hn, ite_true, List.mem_singleton] at hl
      subst hl
      simp [hn]
    · simp only [enumAux, hn, ite_false, List.mem_flatMap, List.mem_map, List.mem_range'_1] at hl
      obtain ⟨x, ⟨hx1, hx2⟩, t, ht, rfl⟩ := hl
      obtain ⟨hp, hlo, hs⟩ := ih (n - x) x t ht
      refine ⟨List.pairwise_cons.mpr ⟨hlo, hp⟩, ?_, ?_⟩
      · intro y hy
        rcases List.mem_cons.mp hy with rfl | hy
        · exact hx1
        · exact le_trans hx1 (hlo y hy)
      · rw [List.sum_cons, hs]
        omega

theorem enumAux_nodup : ∀ (f n lo : ℕ), (enumAux f n lo).Nodup := by
  intro f
  induction f with
  | zero =>
    intro n lo
    by_cases hn : n = 0 <;> simp [enumAux, hn]
  | succ f ih =>
    intro n lo
    by_cases hn : n = 0
    · simp [enumAux, hn]
    · simp only [enumAux, hn, ite_false]
      rw [List.nodup_flatMap]
      refine ⟨fun x _ => (ih (n - x) x).map List.cons_injective, ?_⟩
      refine List.Pairwise.imp (fun {a b} hab => ?_) (List.nodup_range' (s := lo) (n := n + 1 - lo))
      intro l hl1 hl2
      simp only [List.mem_map] at hl1 hl2
      obtain ⟨t, _, rfl⟩ := hl1
      obtain ⟨t', _, h⟩ := hl2
      exact hab (List.cons.inj h).1.symm

/-- `a n` is the number of lists in `enumAux n n 1` whose multiset is counted. -/
theorem a_eq_length (n : ℕ) :
    a n = ((enumAux n n 1).filter (fun l : List ℕ => decide (Good (l : Multiset ℕ)))).length := by
  rw [← List.toFinset_card_of_nodup ((enumAux_nodup n n 1).filter _)]
  unfold a
  apply Finset.card_nbij (fun p => p.parts.sort)
  · intro p hp
    rw [Finset.mem_coe, Finset.mem_filter] at hp
    rw [Finset.mem_coe, List.mem_toFinset, List.mem_filter, decide_eq_true_eq]
    refine ⟨mem_enumAux _ _ _ _ (Multiset.pairwise_sort _ _) ?_ one_pos ?_ le_rfl, ?_⟩
    · intro x hx
      rw [Multiset.mem_sort] at hx
      exact p.parts_pos hx
    · rw [← Multiset.sum_coe, Multiset.sort_eq, p.parts_sum]
    · rw [Multiset.sort_eq]
      exact hp.2
  · intro p _ q _ h
    apply Nat.Partition.ext
    have := congrArg (fun l : List ℕ => (l : Multiset ℕ)) h
    simpa only [Multiset.sort_eq] using this
  · intro l hl
    rw [Finset.mem_coe, List.mem_toFinset, List.mem_filter, decide_eq_true_eq] at hl
    obtain ⟨hl, hg⟩ := hl
    obtain ⟨hp, hlo, hs⟩ := enumAux_sound n n 1 l hl
    refine ⟨⟨(l : Multiset ℕ), fun {i} hi => lt_of_lt_of_le one_pos (hlo i (Multiset.mem_coe.mp hi)),
      by rw [Multiset.sum_coe, hs]⟩, ?_, ?_⟩
    · rw [Finset.mem_coe, Finset.mem_filter]
      exact ⟨Finset.mem_univ _, hg⟩
    · show Multiset.sort (l : Multiset ℕ) = l
      rw [Multiset.coe_sort]
      exact List.mergeSort_eq_self _ hp

end MathsFactory.OeisA381079
