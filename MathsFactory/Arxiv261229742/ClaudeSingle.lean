import Mathlib
import MathsFactory.Arxiv261229742.Statement

/-!
# arxiv-2612-29742, claude helper: each single labelling gives a real-rooted determinant

For every graph `G` and every labelling `lab`, `det (x I + i B_lab)` has only real roots,
because it is the characteristic polynomial of the Hermitian matrix `-i B_lab`.
This is the easy fact the paper notes before Conjecture 6.6. The conjecture is about the
*average* over all labellings, which this file does not prove.
-/

namespace MathsFactory.Arxiv261229742

open Polynomial

/-- `B_λ` is skew-symmetric. -/
lemma skewAdj_swap {n : ℕ} (G : SimpleGraph (Fin n)) [DecidableRel G.Adj]
    (lab : Equiv.Perm (Fin n)) (u v : Fin n) :
    skewAdj G lab v u = - skewAdj G lab u v := by
  unfold skewAdj
  simp only [Matrix.of_apply]
  by_cases h : G.Adj u v
  · have h' : G.Adj v u := h.symm
    have hne : lab u ≠ lab v := fun e => h.ne (lab.injective e)
    rw [if_pos h, if_pos h']
    rcases lt_or_gt_of_ne hne with hlt | hlt
    · rw [if_pos hlt, if_neg (not_lt.mpr hlt.le)]
    · rw [if_neg (not_lt.mpr hlt.le), if_pos hlt]; norm_num
  · have h' : ¬ G.Adj v u := fun e => h e.symm
    rw [if_neg h, if_neg h']; simp

/-- The Hermitian matrix `-i B_λ`. -/
noncomputable def hermMat {n : ℕ} (G : SimpleGraph (Fin n)) [DecidableRel G.Adj]
    (lab : Equiv.Perm (Fin n)) : Matrix (Fin n) (Fin n) ℂ :=
  Matrix.of fun u v => -(Complex.I * ((skewAdj G lab u v : ℤ) : ℂ))

lemma hermMat_isHermitian {n : ℕ} (G : SimpleGraph (Fin n)) [DecidableRel G.Adj]
    (lab : Equiv.Perm (Fin n)) : (hermMat G lab).IsHermitian := by
  ext u v
  simp only [Matrix.conjTranspose_apply, hermMat, Matrix.of_apply, skewAdj_swap G lab u v]
  simp [Complex.ext_iff]

lemma matchingMatrix_eq_charmatrix {n : ℕ} (G : SimpleGraph (Fin n)) [DecidableRel G.Adj]
    (lab : Equiv.Perm (Fin n)) :
    matchingMatrix G lab = Matrix.charmatrix (hermMat G lab) := by
  ext u v
  rw [Matrix.charmatrix_apply]
  simp only [matchingMatrix, hermMat, Matrix.of_apply, Matrix.diagonal_apply]
  simp [map_neg, map_mul, sub_eq_add_neg]

/-- `det (x I + i B_λ)` is the characteristic polynomial of `-i B_λ`. -/
lemma det_matchingMatrix_eq_charpoly {n : ℕ} (G : SimpleGraph (Fin n)) [DecidableRel G.Adj]
    (lab : Equiv.Perm (Fin n)) :
    (matchingMatrix G lab).det = (hermMat G lab).charpoly := by
  rw [matchingMatrix_eq_charmatrix]; rfl

/-- For a single labelling, every complex root of `det (x I + i B_λ)` is real. -/
theorem det_matchingMatrix_real_roots {n : ℕ} (G : SimpleGraph (Fin n)) [DecidableRel G.Adj]
    (lab : Equiv.Perm (Fin n)) (z : ℂ) (hz : (matchingMatrix G lab).det.IsRoot z) :
    z.im = 0 := by
  have hA := hermMat_isHermitian G lab
  rw [det_matchingMatrix_eq_charpoly, hA.charpoly_eq, IsRoot, eval_prod,
    Finset.prod_eq_zero_iff] at hz
  obtain ⟨i, -, hi⟩ := hz
  simp only [eval_sub, eval_X, eval_C, sub_eq_zero] at hi
  rw [hi]
  simp

end MathsFactory.Arxiv261229742
