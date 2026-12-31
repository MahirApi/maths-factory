import Mathlib
import MathsFactory.OeisA400369.Statement

/-!
# OEIS A400369: graph infrastructure (claude)

* `extend H N`: add a new last vertex to a graph on `Fin n`, joined to the set `N`.
* `cnt G k M`: the number of `k`-cliques of `G` inside `M`.
* `cnt_extend`: the recursion for `cnt` under `extend`.
* `familyB`: `K_J` plus two vertices `v ~ A`, `w ~ B ∪ {v}` has
  `C(J,3) + C(a,2) + C(b,2) + c` triangles, for any feasible `a, b, c`.
* `claim_of_window`: the Claim follows from the window statement
  `∀ J r, 1 ≤ r ≤ C(J,2) → some graph on J+2 vertices has C(J,3) + r triangles`.
-/

namespace MathsFactory.OeisA400369

open SimpleGraph Finset

section Extend

variable {n : ℕ}

/-- Add a new last vertex to `H`, adjacent exactly to the vertices in `N`. -/
def extend (H : SimpleGraph (Fin n)) (N : Finset (Fin n)) : SimpleGraph (Fin (n + 1)) where
  Adj x y := (∃ x' y', x = Fin.castSucc x' ∧ y = Fin.castSucc y' ∧ H.Adj x' y') ∨
    (∃ y', x = Fin.last n ∧ y = Fin.castSucc y' ∧ y' ∈ N) ∨
    (∃ x', y = Fin.last n ∧ x = Fin.castSucc x' ∧ x' ∈ N)
  symm := ⟨by
    intro x y h
    rcases h with ⟨x', y', h1, h2, h⟩ | ⟨y', h1, h2, h⟩ | ⟨x', h1, h2, h⟩
    · exact Or.inl ⟨y', x', h2, h1, h.symm⟩
    · exact Or.inr (Or.inr ⟨y', h1, h2, h⟩)
    · exact Or.inr (Or.inl ⟨x', h1, h2, h⟩)⟩
  loopless := ⟨by
    intro x h
    rcases h with ⟨x', y', h1, h2, h⟩ | ⟨y', h1, h2, h⟩ | ⟨x', h1, h2, h⟩
    · have e : x' = y' := Fin.castSucc_injective _ (h1.symm.trans h2)
      subst e
      exact H.ne_of_adj h rfl
    · exact Fin.castSucc_ne_last y' (h2.symm.trans h1)
    · exact Fin.castSucc_ne_last x' (h2.symm.trans h1)⟩

@[simp] lemma extend_adj_cc (H : SimpleGraph (Fin n)) (N : Finset (Fin n)) (x y : Fin n) :
    (extend H N).Adj x.castSucc y.castSucc ↔ H.Adj x y := by
  constructor
  · rintro (⟨x', y', h1, h2, h⟩ | ⟨y', h1, h2, h⟩ | ⟨x', h1, h2, h⟩)
    · have e1 := Fin.castSucc_injective _ h1
      have e2 := Fin.castSucc_injective _ h2
      subst e1; subst e2; exact h
    · exact absurd h1 (Fin.castSucc_ne_last x)
    · exact absurd h1 (Fin.castSucc_ne_last y)
  · intro h; exact Or.inl ⟨x, y, rfl, rfl, h⟩

@[simp] lemma extend_adj_cl (H : SimpleGraph (Fin n)) (N : Finset (Fin n)) (x : Fin n) :
    (extend H N).Adj x.castSucc (Fin.last n) ↔ x ∈ N := by
  constructor
  · rintro (⟨x', y', h1, h2, h⟩ | ⟨y', h1, h2, h⟩ | ⟨x', h1, h2, h⟩)
    · exact absurd h2.symm (Fin.castSucc_ne_last y')
    · exact absurd h1 (Fin.castSucc_ne_last x)
    · have e := Fin.castSucc_injective _ h2
      subst e; exact h
  · intro h; exact Or.inr (Or.inr ⟨x, rfl, rfl, h⟩)

@[simp] lemma extend_adj_lc (H : SimpleGraph (Fin n)) (N : Finset (Fin n)) (x : Fin n) :
    (extend H N).Adj (Fin.last n) x.castSucc ↔ x ∈ N := by
  rw [SimpleGraph.adj_comm]; exact extend_adj_cl H N x

/-- Preimage of a finset of `Fin (n+1)` under `castSucc`. -/
def pre (M : Finset (Fin (n + 1))) : Finset (Fin n) := univ.filter (fun x => x.castSucc ∈ M)

@[simp] lemma mem_pre {M : Finset (Fin (n + 1))} {x : Fin n} : x ∈ pre M ↔ x.castSucc ∈ M := by
  simp [pre]

lemma pre_mono {M M' : Finset (Fin (n + 1))} (h : M ⊆ M') : pre M ⊆ pre M' := by
  intro x hx; rw [mem_pre] at hx ⊢; exact h hx

@[simp] lemma pre_univ : pre (univ : Finset (Fin (n + 1))) = univ := by
  ext x; simp

@[simp] lemma pre_map (p : Finset (Fin n)) : pre (p.map Fin.castSuccEmb) = p := by
  ext x; simp

@[simp] lemma pre_insert_last (s : Finset (Fin (n + 1))) :
    pre (insert (Fin.last n) s) = pre s := by
  ext x; simp [Fin.castSucc_ne_last]

lemma last_notMem_map (p : Finset (Fin n)) : Fin.last n ∉ p.map Fin.castSuccEmb := by
  simp [Fin.castSucc_ne_last]

lemma map_pre (s : Finset (Fin (n + 1))) (hs : Fin.last n ∉ s) :
    (pre s).map Fin.castSuccEmb = s := by
  ext y
  induction y using Fin.lastCases with
  | last => simp [hs, Fin.castSucc_ne_last]
  | cast x => simp

lemma insert_map_pre (s : Finset (Fin (n + 1))) (hs : Fin.last n ∈ s) :
    insert (Fin.last n) ((pre s).map Fin.castSuccEmb) = s := by
  ext y
  induction y using Fin.lastCases with
  | last => simp [hs]
  | cast x => simp [Fin.castSucc_ne_last]

lemma isClique_map_iff' (H : SimpleGraph (Fin n)) (N : Finset (Fin n)) (p : Finset (Fin n)) :
    (extend H N).IsClique (↑(p.map Fin.castSuccEmb) : Set (Fin (n + 1))) ↔
      H.IsClique (p : Set (Fin n)) := by
  simp only [isClique_iff, Set.Pairwise, coe_map, Set.mem_image, mem_coe, Fin.coe_castSuccEmb]
  constructor
  · intro h x hx y hy hxy
    have := h ⟨x, hx, rfl⟩ ⟨y, hy, rfl⟩ (fun e => hxy (Fin.castSucc_injective _ e))
    simpa using this
  · rintro h _ ⟨x, hx, rfl⟩ _ ⟨y, hy, rfl⟩ hxy
    rw [extend_adj_cc]
    exact h hx hy (fun e => hxy (e ▸ rfl))

lemma isNClique_map_iff' (H : SimpleGraph (Fin n)) (N : Finset (Fin n)) (k : ℕ)
    (p : Finset (Fin n)) :
    (extend H N).IsNClique k (p.map Fin.castSuccEmb) ↔ H.IsNClique k p := by
  rw [isNClique_iff, isNClique_iff, card_map, isClique_map_iff']

lemma isNClique_insert_last_iff (H : SimpleGraph (Fin n)) (N : Finset (Fin n)) (k : ℕ)
    (p : Finset (Fin n)) :
    (extend H N).IsNClique (k + 1) (insert (Fin.last n) (p.map Fin.castSuccEmb)) ↔
      H.IsNClique k p ∧ p ⊆ N := by
  rw [isNClique_iff, card_insert_of_notMem (last_notMem_map p), card_map, coe_insert,
    isClique_insert, isClique_map_iff', isNClique_iff]
  constructor
  · rintro ⟨⟨hcl, hall⟩, hcard⟩
    refine ⟨⟨hcl, by omega⟩, fun x hx => ?_⟩
    have := hall (Fin.castSucc x) (by simpa using hx) (Fin.castSucc_ne_last x).symm
    simpa using this
  · rintro ⟨⟨hcl, hcard⟩, hsub⟩
    refine ⟨⟨hcl, ?_⟩, by omega⟩
    intro b hb _
    simp only [mem_coe, mem_map, Fin.coe_castSuccEmb] at hb
    obtain ⟨x, hx, rfl⟩ := hb
    rw [extend_adj_lc]
    exact hsub hx

end Extend

section Count

open Classical in
/-- The number of `k`-cliques of `G` contained in `M`. -/
noncomputable def cnt {V : Type*} [Fintype V] (G : SimpleGraph V) (k : ℕ) (M : Finset V) : ℕ :=
  #(M.powerset.filter (fun s => G.IsNClique k s))

lemma triangles_eq_cnt {V : Type*} [Fintype V] (G : SimpleGraph V) :
    triangles G = cnt G 3 univ := by
  classical
  unfold triangles cnt
  rw [← Set.ncard_coe_finset]
  congr 1
  ext s
  simp [mem_cliqueSet_iff]

lemma cnt_top {V : Type*} [Fintype V] (k : ℕ) (M : Finset V) :
    cnt (⊤ : SimpleGraph V) k M = (#M).choose k := by
  classical
  unfold cnt
  rw [← card_powersetCard]
  congr 1
  ext s
  simp [mem_powersetCard, isNClique_iff, SimpleGraph.IsClique.top]

lemma cnt_empty_succ {V : Type*} [Fintype V] (G : SimpleGraph V) (k : ℕ) :
    cnt G (k + 1) ∅ = 0 := by
  classical
  unfold cnt
  simp

variable {n : ℕ}

theorem cnt_extend (H : SimpleGraph (Fin n)) (N : Finset (Fin n)) (k : ℕ)
    (M : Finset (Fin (n + 1))) :
    cnt (extend H N) (k + 1) M =
      cnt H (k + 1) (pre M) + (if Fin.last n ∈ M then cnt H k (pre M ∩ N) else 0) := by
  unfold cnt
  rw [← card_filter_add_card_filter_not (p := fun s => Fin.last n ∉ s), filter_filter,
    filter_filter]
  congr 1
  · -- cliques avoiding the new vertex
    apply card_nbij' (fun s => pre s) (fun p => p.map Fin.castSuccEmb)
    · intro s hs
      simp only [coe_filter, mem_powerset, Set.mem_ofPred_eq] at hs ⊢
      obtain ⟨hsM, hcl, hl⟩ := hs
      refine ⟨pre_mono hsM, ?_⟩
      rw [← isNClique_map_iff' H N, map_pre s hl]
      exact hcl
    · intro p hp
      simp only [coe_filter, mem_powerset, Set.mem_ofPred_eq] at hp ⊢
      obtain ⟨hpM, hcl⟩ := hp
      refine ⟨?_, (isNClique_map_iff' H N _ p).2 hcl, last_notMem_map p⟩
      intro y hy
      simp only [mem_map, Fin.coe_castSuccEmb] at hy
      obtain ⟨x, hx, rfl⟩ := hy
      exact mem_pre.1 (hpM hx)
    · intro s hs
      simp only [coe_filter, mem_powerset, Set.mem_ofPred_eq] at hs
      exact map_pre s hs.2.2
    · intro p _
      exact pre_map p
  · split_ifs with hM
    · apply card_nbij' (fun s => pre s) (fun p => insert (Fin.last n) (p.map Fin.castSuccEmb))
      · intro s hs
        simp only [coe_filter, mem_powerset, Set.mem_ofPred_eq, not_not] at hs ⊢
        obtain ⟨hsM, hcl, hl⟩ := hs
        rw [← insert_map_pre s hl, isNClique_insert_last_iff] at hcl
        exact ⟨subset_inter (pre_mono hsM) hcl.2, hcl.1⟩
      · intro p hp
        simp only [coe_filter, mem_powerset, Set.mem_ofPred_eq, not_not] at hp ⊢
        obtain ⟨hpM, hcl⟩ := hp
        refine ⟨?_, (isNClique_insert_last_iff H N k p).2 ⟨hcl, fun x hx => (mem_inter.1
          (hpM hx)).2⟩, mem_insert_self _ _⟩
        intro y hy
        rw [mem_insert] at hy
        rcases hy with rfl | hy
        · exact hM
        · simp only [mem_map, Fin.coe_castSuccEmb] at hy
          obtain ⟨x, hx, rfl⟩ := hy
          exact mem_pre.1 (mem_inter.1 (hpM hx)).1
      · intro s hs
        simp only [coe_filter, mem_powerset, Set.mem_ofPred_eq, not_not] at hs
        exact insert_map_pre s hs.2.2
      · intro p _
        simp
    · rw [card_eq_zero]
      apply eq_empty_of_forall_notMem
      intro s hs
      simp only [mem_filter, mem_powerset, not_not] at hs
      exact hM (hs.1 hs.2.2)

end Count

section Achievable

/-- `t` is the triangle count of some graph on `v` vertices. -/
def Ach (v t : ℕ) : Prop := ∃ G : SimpleGraph (Fin v), triangles G = t

theorem ach_succ {v t : ℕ} (h : Ach v t) : Ach (v + 1) t := by
  obtain ⟨G, hG⟩ := h
  refine ⟨extend G ∅, ?_⟩
  rw [triangles_eq_cnt, show (3 : ℕ) = 2 + 1 from rfl, cnt_extend, pre_univ, inter_empty,
    cnt_empty_succ, ← triangles_eq_cnt, hG]
  simp

theorem ach_mono {v w t : ℕ} (h : Ach v t) (hvw : v ≤ w) : Ach w t := by
  induction hvw with
  | refl => exact h
  | step _ ih => exact ach_succ ih

theorem ach_le_choose {v t : ℕ} (h : Ach v t) : t ≤ v.choose 3 := by
  classical
  obtain ⟨G, rfl⟩ := h
  rw [triangles_eq_card]
  simpa using G.card_cliqueFinset_le (n := 3)

lemma card_fin_Ico (J lo hi : ℕ) (h : hi ≤ J) :
    #(univ.filter (fun x : Fin J => lo ≤ x.val ∧ x.val < hi)) = hi - lo := by
  rw [← Nat.card_Ico lo hi, ← card_map Fin.valEmbedding]
  congr 1
  ext m
  simp only [mem_map, mem_filter, mem_univ, true_and, Fin.valEmbedding_apply, mem_Ico]
  constructor
  · rintro ⟨x, hx, rfl⟩; exact hx
  · rintro hm; exact ⟨⟨m, by omega⟩, hm, rfl⟩

/-- Family B: `K_J` plus `v ~ A` (`|A| = a`) and `w ~ B ∪ {v}` (`|B| = b`, `|A ∩ B| = c`). -/
theorem familyB (J a b c : ℕ) (ha : a ≤ J) (hca : c ≤ a) (hcb : c ≤ b) (hab : a + b ≤ J + c) :
    Ach (J + 2) (J.choose 3 + a.choose 2 + b.choose 2 + c) := by
  classical
  set A : Finset (Fin J) := univ.filter (fun x : Fin J => 0 ≤ x.val ∧ x.val < a) with hA
  set B : Finset (Fin J) := univ.filter (fun x : Fin J => a - c ≤ x.val ∧ x.val < a - c + b)
    with hB
  have cA : #A = a := by rw [hA, card_fin_Ico J 0 a ha]; simp
  have cB : #B = b := by rw [hB, card_fin_Ico J _ _ (by omega)]; omega
  have hBA : B ∩ A = univ.filter (fun x : Fin J => a - c ≤ x.val ∧ x.val < a) := by
    ext x; simp only [hA, hB, mem_inter, mem_filter, mem_univ, true_and]; omega
  have cBA : #(B ∩ A) = c := by rw [hBA, card_fin_Ico J _ _ ha]; omega
  let G1 : SimpleGraph (Fin (J + 1)) := extend (⊤ : SimpleGraph (Fin J)) A
  let N2 : Finset (Fin (J + 1)) := insert (Fin.last J) (B.map Fin.castSuccEmb)
  refine ⟨extend G1 N2, ?_⟩
  have h1 : cnt G1 3 univ = J.choose 3 + a.choose 2 := by
    rw [show (3 : ℕ) = 2 + 1 from rfl, cnt_extend, pre_univ, cnt_top, cnt_top]
    simp [cA]
  have h2 : cnt G1 2 N2 = b.choose 2 + c := by
    rw [show (2 : ℕ) = 1 + 1 from rfl, cnt_extend, if_pos (mem_insert_self _ _)]
    simp only [N2, pre_insert_last, pre_map, cnt_top, cB, cBA, Nat.choose_one_right]
  rw [triangles_eq_cnt, show (3 : ℕ) = 2 + 1 from rfl, cnt_extend, pre_univ, univ_inter,
    if_pos (mem_univ _), h1, h2]
  ring

end Achievable

section Reduction

lemma le_choose_three (n : ℕ) : n ≤ (n + 2).choose 3 := by
  induction n with
  | zero => simp
  | succ m ih =>
    have h : (m + 3).choose 3 = (m + 2).choose 2 + (m + 2).choose 3 :=
      Nat.choose_succ_succ' (m + 2) 2
    rw [show m + 1 + 2 = m + 3 from rfl, h]
    have : 0 < (m + 2).choose 2 := Nat.choose_pos (by omega)
    omega

/-- The window statement implies `[1, C(m,3)] ⊆ T_{m+1}` for all `m`. -/
theorem ach_all (hW : ∀ J r, 1 ≤ r → r ≤ J.choose 2 → Ach (J + 2) (J.choose 3 + r)) :
    ∀ m t, 1 ≤ t → t ≤ m.choose 3 → Ach (m + 1) t := by
  intro m
  induction m with
  | zero => intro t h1 h2; simp at h2; omega
  | succ m ih =>
    intro t h1 h2
    have h : (m + 1).choose 3 = m.choose 2 + m.choose 3 := Nat.choose_succ_succ' m 2
    rw [h] at h2
    by_cases ht : t ≤ m.choose 3
    · exact ach_succ (ih t h1 ht)
    · have := hW m (t - m.choose 3) (by omega) (by omega)
      rw [show m.choose 3 + (t - m.choose 3) = t by omega] at this
      exact this

theorem claim_of_window (hW : ∀ J r, 1 ≤ r → r ≤ J.choose 2 → Ach (J + 2) (J.choose 3 + r)) :
    Claim := by
  intro n k hk hkn
  have hall := ach_all hW
  have hex : Ach (n + 3) n := hall (n + 2) n (by omega) (le_choose_three n)
  have hmem : Ach (a n) n :=
    Nat.sInf_mem (s := {v : ℕ | ∃ G : SimpleGraph (Fin v), triangles G = n}) ⟨n + 3, hex⟩
  have hle : n ≤ (a n).choose 3 := ach_le_choose hmem
  have hk' : Ach (a n + 1) k := hall (a n) k hk (by omega)
  have : a k ≤ a n + 1 :=
    Nat.sInf_le (s := {v : ℕ | ∃ G : SimpleGraph (Fin v), triangles G = k}) hk'
  omega

end Reduction

end MathsFactory.OeisA400369
