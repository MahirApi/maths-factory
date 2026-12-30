import Mathlib
import MathsFactory.Arxiv261229742.Statement
import MathsFactory.Arxiv261229742.ClaudeSingle

/-!
# arxiv-2612-29742, claude helper: the Claim holds for every forest

If `G` is acyclic, then for any two labellings `lab, lab'` there is a switching
`D : Fin n → ℤ` with `D v * D v = 1` and `B_{lab'} = D B_{lab} D`. Hence all the determinants
`det (x I + i B_λ)` are equal, `abar G` is the determinant of one labelling, and its roots are
real by `det_matchingMatrix_real_roots`. This is a special case of Conjecture 6.6 only.
-/

namespace MathsFactory.Arxiv261229742

open Polynomial

variable {n : ℕ}

/-- `+1` if the edge `uv` has the same orientation under `lab` and `lab'`, `-1` otherwise. -/
def revSign (lab lab' : Equiv.Perm (Fin n)) (u v : Fin n) : ℤ :=
  if (lab u < lab v ↔ lab' u < lab' v) then 1 else -1

lemma revSign_mul_self (lab lab' : Equiv.Perm (Fin n)) (u v : Fin n) :
    revSign lab lab' u v * revSign lab lab' u v = 1 := by
  unfold revSign; split_ifs <;> norm_num

lemma revSign_symm (lab lab' : Equiv.Perm (Fin n)) {u v : Fin n} (huv : u ≠ v) :
    revSign lab lab' v u = revSign lab lab' u v := by
  have h1 : lab u ≠ lab v := fun e => huv (lab.injective e)
  have h2 : lab' u ≠ lab' v := fun e => huv (lab'.injective e)
  have e1 : (lab v < lab u ↔ ¬ lab u < lab v) := by
    constructor
    · intro h h'; exact lt_asymm h h'
    · intro h; exact lt_of_le_of_ne (not_lt.mp h) (Ne.symm h1)
  have e2 : (lab' v < lab' u ↔ ¬ lab' u < lab' v) := by
    constructor
    · intro h h'; exact lt_asymm h h'
    · intro h; exact lt_of_le_of_ne (not_lt.mp h) (Ne.symm h2)
  unfold revSign
  simp only [e1, e2, not_iff_not]

lemma skewAdj_eq_revSign_mul (G : SimpleGraph (Fin n)) [DecidableRel G.Adj]
    (lab lab' : Equiv.Perm (Fin n)) (u v : Fin n) :
    skewAdj G lab' u v = revSign lab lab' u v * skewAdj G lab u v := by
  unfold skewAdj revSign
  simp only [Matrix.of_apply]
  by_cases h : G.Adj u v
  · by_cases ha : lab u < lab v <;> by_cases hb : lab' u < lab' v <;> simp [h, ha, hb]
  · simp [h]

/-- Switching: conjugating by a `±1` diagonal matrix does not change the determinant. -/
lemma det_eq_of_switch (G : SimpleGraph (Fin n)) [DecidableRel G.Adj]
    (lab lab' : Equiv.Perm (Fin n)) (D : Fin n → ℤ) (hD : ∀ v, D v * D v = 1)
    (h : ∀ u v, skewAdj G lab' u v = D u * D v * skewAdj G lab u v) :
    (matchingMatrix G lab').det = (matchingMatrix G lab).det := by
  let d : Fin n → ℂ[X] := fun v => ((D v : ℤ) : ℂ[X])
  have hD' : ∀ v, d v * d v = 1 := by
    intro v; simp only [d]; exact_mod_cast hD v
  have entry : ∀ u v, matchingMatrix G lab' u v = d u * matchingMatrix G lab u v * d v := by
    intro u v
    simp only [matchingMatrix, Matrix.of_apply, h u v, Int.cast_mul]
    by_cases huv : u = v
    · subst huv
      have hu := hD' u
      simp only [d] at hu ⊢
      simp only [eq_self_iff_true, if_true]
      linear_combination (-(X : ℂ[X])) * hu
    · simp only [d, huv, if_false, zero_add]
      ring
  set M : Matrix (Fin n) (Fin n) ℂ[X] := Matrix.diagonal d with hM
  have key : matchingMatrix G lab' = M * matchingMatrix G lab * M := by
    ext u v
    rw [hM, Matrix.mul_diagonal, Matrix.diagonal_mul, entry]
  have hdetM : M.det * M.det = 1 := by
    rw [hM, Matrix.det_diagonal, ← Finset.prod_mul_distrib]
    exact Finset.prod_eq_one (fun v _ => hD' v)
  rw [key, Matrix.det_mul, Matrix.det_mul]
  linear_combination (matchingMatrix G lab).det * hdetM

/-- If every labelling gives the same determinant, `abar G` is that determinant. -/
lemma abar_eq_of_const (G : SimpleGraph (Fin n)) [DecidableRel G.Adj]
    (h : ∀ lab : Equiv.Perm (Fin n), (matchingMatrix G lab).det = (matchingMatrix G 1).det) :
    abar G = (matchingMatrix G 1).det := by
  unfold abar
  rw [Finset.sum_congr rfl (fun lab _ => h lab), Finset.sum_const, Finset.card_univ,
    Fintype.card_perm, Fintype.card_fin, nsmul_eq_mul, ← Polynomial.C_eq_natCast, ← mul_assoc,
    ← C_mul, inv_mul_cancel₀ (Nat.cast_ne_zero.mpr (Nat.factorial_ne_zero n)), C_1, one_mul]

/-- The product of the edge signs along a walk. -/
def walkSign (G : SimpleGraph (Fin n)) (lab lab' : Equiv.Perm (Fin n)) {a b : Fin n}
    (p : G.Walk a b) : ℤ :=
  (p.darts.map fun d => revSign lab lab' d.fst d.snd).prod

lemma walkSign_concat (G : SimpleGraph (Fin n)) (lab lab' : Equiv.Perm (Fin n))
    {a b c : Fin n} (p : G.Walk a b) (h : G.Adj b c) :
    walkSign G lab lab' (p.concat h) = walkSign G lab lab' p * revSign lab lab' b c := by
  simp [walkSign, SimpleGraph.Walk.darts_concat]

lemma list_prod_mul_self (l : List (Fin n × Fin n)) (f : Fin n × Fin n → ℤ)
    (hf : ∀ x, f x * f x = 1) : (l.map f).prod * (l.map f).prod = 1 := by
  induction l with
  | nil => simp
  | cons a l ih =>
    simp only [List.map_cons, List.prod_cons]
    rw [mul_mul_mul_comm, hf a, ih, one_mul]

lemma walkSign_mul_self (G : SimpleGraph (Fin n)) (lab lab' : Equiv.Perm (Fin n))
    {a b : Fin n} (p : G.Walk a b) : walkSign G lab lab' p * walkSign G lab lab' p = 1 := by
  have := list_prod_mul_self (p.darts.map fun d => d.toProd)
    (fun x => revSign lab lab' x.1 x.2) (fun x => revSign_mul_self lab lab' x.1 x.2)
  simpa [walkSign, List.map_map, Function.comp_def] using this

/-- In a forest, the signs of the paths from a root to two adjacent vertices differ by the
sign of the edge between them. -/
lemma walkSign_adj (G : SimpleGraph (Fin n)) (hG : G.IsAcyclic) (lab lab' : Equiv.Perm (Fin n))
    {r u v : Fin n} (p : G.Path r u) (q : G.Path r v) (h : G.Adj u v) :
    walkSign G lab lab' q.1 = walkSign G lab lab' p.1 * revSign lab lab' u v := by
  by_cases hv : v ∈ p.1.support
  · by_cases hu : u ∈ q.1.support
    · exfalso
      have e1 : q = ⟨p.1.takeUntil v hv, p.2.takeUntil hv⟩ := hG.path_unique _ _
      have e2 : p = ⟨q.1.takeUntil u hu, q.2.takeUntil hu⟩ := hG.path_unique _ _
      have l1 := congrArg SimpleGraph.Walk.length (p.1.take_spec hv)
      have l2 := congrArg SimpleGraph.Walk.length (q.1.take_spec hu)
      rw [SimpleGraph.Walk.length_append] at l1 l2
      have m1 : q.1.length = (p.1.takeUntil v hv).length := by rw [e1]
      have m2 : p.1.length = (q.1.takeUntil u hu).length := by rw [e2]
      have hz : (p.1.dropUntil v hv).length = 0 := by omega
      exact h.ne (SimpleGraph.Walk.eq_of_length_eq_zero hz).symm
    · have e : p = ⟨q.1.concat h.symm, q.2.concat hu h.symm⟩ := hG.path_unique _ _
      rw [e, walkSign_concat, mul_assoc, revSign_symm lab lab' h.ne, revSign_mul_self, mul_one]
  · have e : q = ⟨p.1.concat h, p.2.concat hv h⟩ := hG.path_unique _ _
    rw [e, walkSign_concat]

/-- In a forest, any two labellings differ by a switching. -/
lemma exists_switch (G : SimpleGraph (Fin n)) [DecidableRel G.Adj] (hG : G.IsAcyclic)
    (lab lab' : Equiv.Perm (Fin n)) :
    ∃ D : Fin n → ℤ, (∀ v, D v * D v = 1) ∧
      ∀ u v, skewAdj G lab' u v = D u * D v * skewAdj G lab u v := by
  classical
  let S : Fin n → Fin n → ℤ := fun r v =>
    if h : G.Reachable r v then
      walkSign G lab lab' (Classical.choice (α := G.Walk r v) h).bypass
    else 1
  let root : Fin n → Fin n := fun v => (G.connectedComponentMk v).out
  have hroot : ∀ v, G.Reachable (root v) v := fun v =>
    SimpleGraph.ConnectedComponent.exact (Quot.out_eq (G.connectedComponentMk v))
  have hSsq : ∀ r v, S r v * S r v = 1 := by
    intro r v
    simp only [S]
    split_ifs
    · exact walkSign_mul_self _ _ _ _
    · norm_num
  have hSadj : ∀ r u v, G.Reachable r u → G.Reachable r v → G.Adj u v →
      S r v = S r u * revSign lab lab' u v := by
    intro r u v hu hv h
    simp only [S, dif_pos hu, dif_pos hv]
    exact walkSign_adj G hG lab lab'
      ⟨_, SimpleGraph.Walk.bypass_isPath _⟩ ⟨_, SimpleGraph.Walk.bypass_isPath _⟩ h
  refine ⟨fun v => S (root v) v, fun v => hSsq _ _, ?_⟩
  intro u v
  by_cases h : G.Adj u v
  · have hr : root u = root v := by
      simp only [root]
      rw [SimpleGraph.ConnectedComponent.sound h.reachable]
    have hu : G.Reachable (root v) u := hr ▸ hroot u
    have key := hSadj (root v) u v hu (hroot v) h
    have hDD : S (root u) u * S (root v) v = revSign lab lab' u v := by
      rw [hr, key, ← mul_assoc, hSsq, one_mul]
    simp only
    rw [hDD, skewAdj_eq_revSign_mul G lab lab']
  · have h0 : ∀ l : Equiv.Perm (Fin n), skewAdj G l u v = 0 := by
      intro l; unfold skewAdj; simp [h]
    rw [h0, h0, mul_zero]

/-- **Forest case of Conjecture 6.6**: if `G` is acyclic, `Abar(G; x, -1)` has only real
roots. -/
theorem claim_of_isAcyclic (G : SimpleGraph (Fin n)) [DecidableRel G.Adj] (hG : G.IsAcyclic)
    (z : ℂ) (hz : (abar G).IsRoot z) : z.im = 0 := by
  have hconst : ∀ lab : Equiv.Perm (Fin n),
      (matchingMatrix G lab).det = (matchingMatrix G 1).det := by
    intro lab
    obtain ⟨D, hD, hsw⟩ := exists_switch G hG 1 lab
    exact det_eq_of_switch G 1 lab D hD hsw
  rw [abar_eq_of_const G hconst] at hz
  exact det_matchingMatrix_real_roots G 1 z hz

end MathsFactory.Arxiv261229742
