import Mathlib
import MathsFactory.OeisA400369.ClaudeGraph

/-!
# OEIS A400369: the six exceptional windows (claude)

`familyC`: `K_m` plus `x ~ X`, `y ~ Y ∪ {x}`, `z ~ Z ∪ {x, y}` has
`C(m,3) + C(|X|,2) + C(|Y|,2) + |Y ∩ X| + C(|Z|,2) + |Z ∩ X| + |Z ∩ Y| + 1` triangles.

The six exceptional pairs `(J, r)` of family B, `(9,32), (10,44), (11,52), (15,103), (19,161),
(21,203)`, are covered by explicit choices of `X, Y, Z` (from `exc3.py`).
-/

namespace MathsFactory.OeisA400369

open SimpleGraph Finset

variable {m : ℕ}

/-- `S` viewed in `Fin (m+1)`, together with the new last vertex. -/
def nIns (S : Finset (Fin m)) : Finset (Fin (m + 1)) :=
  insert (Fin.last m) (S.map Fin.castSuccEmb)

@[simp] lemma pre_nIns (S : Finset (Fin m)) : pre (nIns S) = S := by
  simp [nIns]

lemma last_mem_nIns (S : Finset (Fin m)) : Fin.last m ∈ nIns S := mem_insert_self _ _

lemma nIns_inter (S T : Finset (Fin m)) : nIns S ∩ nIns T = nIns (S ∩ T) := by
  ext y
  induction y using Fin.lastCases with
  | last => simp [nIns]
  | cast x => simp [nIns, Fin.castSucc_ne_last]

lemma cnt_ext_univ (H : SimpleGraph (Fin m)) (N : Finset (Fin m)) (k : ℕ) :
    cnt (extend H N) (k + 1) univ = cnt H (k + 1) univ + cnt H k N := by
  rw [cnt_extend, pre_univ, univ_inter, if_pos (mem_univ _)]

lemma cnt_ext_nIns (H : SimpleGraph (Fin m)) (N S : Finset (Fin m)) (k : ℕ) :
    cnt (extend H N) (k + 1) (nIns S) = cnt H (k + 1) S + cnt H k (S ∩ N) := by
  rw [cnt_extend, pre_nIns, if_pos (last_mem_nIns S)]

/-- Family C: `K_m` plus three mutually adjacent vertices with neighbourhoods `X, Y, Z`. -/
theorem familyC (m : ℕ) (X Y Z : Finset (Fin m)) :
    Ach (m + 3) (m.choose 3 + (#X).choose 2 + (#Y).choose 2 + #(Y ∩ X) + (#Z).choose 2 +
      #(Z ∩ X) + #(Z ∩ Y) + 1) := by
  refine ⟨extend (extend (extend ⊤ X) (nIns Y)) (nIns (nIns Z)), ?_⟩
  rw [triangles_eq_cnt]
  have e1 := cnt_ext_univ (extend (extend ⊤ X) (nIns Y)) (nIns (nIns Z)) 2
  have e2 := cnt_ext_univ (extend ⊤ X) (nIns Y) 2
  have e3 := cnt_ext_univ (⊤ : SimpleGraph (Fin m)) X 2
  have e4 := cnt_ext_nIns (⊤ : SimpleGraph (Fin m)) X Y 1
  have e5 := cnt_ext_nIns (extend ⊤ X) (nIns Y) (nIns Z) 1
  have e6 := cnt_ext_nIns (⊤ : SimpleGraph (Fin m)) X Z 1
  have e7 := cnt_ext_nIns (⊤ : SimpleGraph (Fin m)) X (Z ∩ Y) 0
  rw [nIns_inter] at e5
  simp only [cnt_top, card_univ, Fintype.card_fin, Nat.reduceAdd,
    show (2 : ℕ) + 1 = 3 from rfl, show (1 : ℕ) + 1 = 2 from rfl,
    show (0 : ℕ) + 1 = 1 from rfl, Nat.choose_one_right,
    Nat.choose_zero_right] at e1 e2 e3 e4 e5 e6 e7 ⊢
  omega

/-! ## The six witnesses -/

def X9 : Finset (Fin 8) := {0, 1, 2, 3, 7}
def Y9 : Finset (Fin 8) := {0, 1, 2, 4, 5, 6}
def Z9 : Finset (Fin 8) := {0, 1, 2, 3, 4, 5, 6}

theorem exc9 : Ach (9 + 2) (Nat.choose 9 3 + 32) := by
  have h := familyC 8 X9 Y9 Z9
  rw [show #X9 = 5 by decide, show #Y9 = 6 by decide, show #(Y9 ∩ X9) = 3 by decide,
    show #Z9 = 7 by decide, show #(Z9 ∩ X9) = 4 by decide, show #(Z9 ∩ Y9) = 6 by decide,
    show Nat.choose 8 3 + Nat.choose 5 2 + Nat.choose 6 2 + 3 + Nat.choose 7 2 + 4 + 6 + 1 =
      Nat.choose 9 3 + 32 by decide] at h
  exact h

def X10 : Finset (Fin 9) := {0, 1, 2, 3, 4, 5}
def Y10 : Finset (Fin 9) := {0, 1, 2, 3, 6, 7, 8}
def Z10 : Finset (Fin 9) := {0, 1, 2, 4, 5, 6, 7, 8}

theorem exc10 : Ach (10 + 2) (Nat.choose 10 3 + 44) := by
  have h := familyC 9 X10 Y10 Z10
  rw [show #X10 = 6 by decide, show #Y10 = 7 by decide, show #(Y10 ∩ X10) = 4 by decide,
    show #Z10 = 8 by decide, show #(Z10 ∩ X10) = 5 by decide, show #(Z10 ∩ Y10) = 6 by decide,
    show Nat.choose 9 3 + Nat.choose 6 2 + Nat.choose 7 2 + 4 + Nat.choose 8 2 + 5 + 6 + 1 =
      Nat.choose 10 3 + 44 by decide] at h
  exact h

def X11 : Finset (Fin 10) := {0, 1, 2, 3, 4, 9}
def Y11 : Finset (Fin 10) := {0, 1, 2, 3, 5, 6, 7, 8}
def Z11 : Finset (Fin 10) := {0, 1, 2, 3, 4, 5, 6, 7, 8}

theorem exc11 : Ach (11 + 2) (Nat.choose 11 3 + 52) := by
  have h := familyC 10 X11 Y11 Z11
  rw [show #X11 = 6 by decide, show #Y11 = 8 by decide, show #(Y11 ∩ X11) = 4 by decide,
    show #Z11 = 9 by decide, show #(Z11 ∩ X11) = 5 by decide, show #(Z11 ∩ Y11) = 8 by decide,
    show Nat.choose 10 3 + Nat.choose 6 2 + Nat.choose 8 2 + 4 + Nat.choose 9 2 + 5 + 8 + 1 =
      Nat.choose 11 3 + 52 by decide] at h
  exact h

def X15 : Finset (Fin 14) := {0, 1, 2, 3, 4, 5}
def Y15 : Finset (Fin 14) := {0, 1, 2, 3, 4, 6, 7, 8, 9, 10, 11, 12, 13}
def Z15 : Finset (Fin 14) := {0, 1, 2, 3, 5, 6, 7, 8, 9, 10, 11, 12, 13}

theorem exc15 : Ach (15 + 2) (Nat.choose 15 3 + 103) := by
  have h := familyC 14 X15 Y15 Z15
  rw [show #X15 = 6 by decide, show #Y15 = 13 by decide, show #(Y15 ∩ X15) = 5 by decide,
    show #Z15 = 13 by decide, show #(Z15 ∩ X15) = 5 by decide,
    show #(Z15 ∩ Y15) = 12 by decide,
    show Nat.choose 14 3 + Nat.choose 6 2 + Nat.choose 13 2 + 5 + Nat.choose 13 2 + 5 + 12 + 1 =
      Nat.choose 15 3 + 103 by decide] at h
  exact h

def X19 : Finset (Fin 18) := {0, 1, 2, 3, 4, 5}
def Y19 : Finset (Fin 18) := {0, 1, 2, 3, 4, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17}
def Z19 : Finset (Fin 18) := {0, 1, 2, 3, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17}

theorem exc19 : Ach (19 + 2) (Nat.choose 19 3 + 161) := by
  have h := familyC 18 X19 Y19 Z19
  rw [show #X19 = 6 by decide, show #Y19 = 17 by decide, show #(Y19 ∩ X19) = 5 by decide,
    show #Z19 = 17 by decide, show #(Z19 ∩ X19) = 5 by decide,
    show #(Z19 ∩ Y19) = 16 by decide,
    show Nat.choose 18 3 + Nat.choose 6 2 + Nat.choose 17 2 + 5 + Nat.choose 17 2 + 5 + 16 + 1 =
      Nat.choose 19 3 + 161 by decide] at h
  exact h

def X21 : Finset (Fin 20) := {0, 1, 2, 3, 4, 5, 6, 7, 8}
def Y21 : Finset (Fin 20) :=
  {0, 1, 2, 3, 4, 5, 6, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19}
def Z21 : Finset (Fin 20) :=
  {0, 1, 2, 3, 4, 5, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19}

theorem exc21 : Ach (21 + 2) (Nat.choose 21 3 + 203) := by
  have h := familyC 20 X21 Y21 Z21
  rw [show #X21 = 9 by decide, show #Y21 = 18 by decide, show #(Y21 ∩ X21) = 7 by decide,
    show #Z21 = 19 by decide, show #(Z21 ∩ X21) = 8 by decide,
    show #(Z21 ∩ Y21) = 17 by decide,
    show Nat.choose 20 3 + Nat.choose 9 2 + Nat.choose 18 2 + 7 + Nat.choose 19 2 + 8 + 17 + 1 =
      Nat.choose 21 3 + 203 by decide] at h
  exact h

end MathsFactory.OeisA400369
