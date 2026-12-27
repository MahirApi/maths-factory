import MathsFactory.OeisA400216.Statement

/-!
Proof of the three conjectured generating functions of A400216, A400217, A400218.

Idea: one rational screw motion `S p = L p + (2/3, 2/3, 2/3)`, with `L` orthogonal of
determinant 1, maps every vertex of the helix to the next one. Reflection in a plane commutes
with such a motion, so `vertex (n+1) = S (vertex n)` follows by strong induction. The
characteristic polynomial of the affine map `S` gives the vector recurrence
`v(n+4) = (2/3) (v(n+3) + v(n+2) + v(n+1)) - v(n)`, and the axis direction `(2, 1, 0)` of `S`
gives the shorter recurrence `v(n+3) + v(n+2)/3 - v(n+1)/3 - v(n) = (8/3, 4/3, 0)` (whose
z-coordinate is 0). Multiplying by `3^(n-3)` turns these into the denominators of the g.f.s, and
the first few terms fix the numerators.
-/

namespace MathsFactory.OeisA400216

open PowerSeries

/-- The linear part of the screw motion: an orthogonal matrix of determinant 1. -/
def L (v : Fin 3 → ℚ) : Fin 3 → ℚ :=
  ![(2 * v 0 + 2 * v 1 + v 2) / 3, (2 * v 0 - v 1 - 2 * v 2) / 3,
    (-v 0 + 2 * v 1 - 2 * v 2) / 3]

/-- The screw motion that maps each vertex of the helix to the next one. -/
def S (v : Fin 3 → ℚ) : Fin 3 → ℚ := L v + ![2 / 3, 2 / 3, 2 / 3]

theorem L_sub (u w : Fin 3 → ℚ) : L (u - w) = L u - L w := by
  ext i; fin_cases i <;> simp [L] <;> ring

theorem L_smul (k : ℚ) (u : Fin 3 → ℚ) : L (k • u) = k • L u := by
  ext i; fin_cases i <;> simp [L] <;> ring

theorem S_sub_S (u w : Fin 3 → ℚ) : S u - S w = L (u - w) := by
  ext i; fin_cases i <;> simp [S, L] <;> ring

theorem dot_L (u w : Fin 3 → ℚ) : dotProduct (L u) (L w) = dotProduct u w := by
  simp [dotProduct, Fin.sum_univ_three, L]; ring

theorem cross_L (u w : Fin 3 → ℚ) : crossProduct (L u) (L w) = L (crossProduct u w) := by
  ext i; fin_cases i <;> simp [L, crossProduct] <;> ring

/-- Reflection in the plane through three points commutes with the screw motion. -/
theorem reflect_S (p a b c : Fin 3 → ℚ) :
    reflect (S p) (S a) (S b) (S c) = S (reflect p a b c) := by
  unfold reflect
  simp only [S_sub_S, cross_L, dot_L]
  set k := 2 * dotProduct (p - a) (crossProduct (b - a) (c - a)) /
    dotProduct (crossProduct (b - a) (c - a)) (crossProduct (b - a) (c - a))
  set nrm := crossProduct (b - a) (c - a)
  have h : S (p - k • nrm) = S p - k • L nrm := by
    simp only [S, L_sub, L_smul]; abel
  rw [h]

/-- Every vertex is the image of the previous one under the screw motion. -/
theorem vertex_succ (n : ℕ) : vertex (n + 1) = S (vertex n) := by
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    match n, ih with
    | 0, _ =>
      rw [vertex_one, vertex_zero]
      ext i; fin_cases i <;> simp [S, L] <;> norm_num
    | 1, _ =>
      rw [vertex_two, vertex_one]
      ext i; fin_cases i <;> simp [S, L] <;> norm_num
    | 2, _ =>
      rw [vertex_three, vertex_two]
      ext i; fin_cases i <;> simp [S, L] <;> norm_num
    | 3, _ =>
      rw [vertex_four, vertex_three]
      ext i; fin_cases i <;> simp [S, L] <;> norm_num
    | n + 4, ih =>
      rw [vertex_add_four n, ← reflect_S, ← ih n (by omega), ← ih (n + 1) (by omega),
        ← ih (n + 2) (by omega), ← ih (n + 3) (by omega)]
      rfl

/-- The vector recurrence from the characteristic polynomial
`(λ - 1)^2 (λ^2 + (4/3) λ + 1)` of the screw motion. -/
theorem vertex_rec (n : ℕ) :
    vertex (n + 4) = (2 / 3 : ℚ) • (vertex (n + 3) + vertex (n + 2) + vertex (n + 1)) -
      vertex n := by
  induction n with
  | zero =>
    show vertex 4 = (2 / 3 : ℚ) • (vertex 3 + vertex 2 + vertex 1) - vertex 0
    rw [vertex_four, vertex_three, vertex_two, vertex_one, vertex_zero]
    ext i; fin_cases i <;> simp <;> norm_num
  | succ n ih =>
    have key : ∀ a b c d : Fin 3 → ℚ,
        S ((2 / 3 : ℚ) • (a + b + c) - d) = (2 / 3 : ℚ) • (S a + S b + S c) - S d := by
      intro a b c d
      ext i; fin_cases i <;> simp [S, L] <;> ring
    show vertex (n + 5) =
      (2 / 3 : ℚ) • (vertex (n + 4) + vertex (n + 3) + vertex (n + 2)) - vertex (n + 1)
    calc vertex (n + 5) = S (vertex (n + 4)) := vertex_succ (n + 4)
      _ = S ((2 / 3 : ℚ) • (vertex (n + 3) + vertex (n + 2) + vertex (n + 1)) - vertex n) :=
          congrArg S ih
      _ = (2 / 3 : ℚ) • (S (vertex (n + 3)) + S (vertex (n + 2)) + S (vertex (n + 1))) -
          S (vertex n) := key _ _ _ _
      _ = (2 / 3 : ℚ) • (vertex (n + 4) + vertex (n + 3) + vertex (n + 2)) - vertex (n + 1) := by
          rw [← vertex_succ (n + 3), ← vertex_succ (n + 2), ← vertex_succ (n + 1),
            ← vertex_succ n]

/-- The shorter recurrence along the screw axis `(2, 1, 0)`. -/
theorem vertex_rec_short (n : ℕ) :
    vertex (n + 3) + (1 / 3 : ℚ) • vertex (n + 2) - (1 / 3 : ℚ) • vertex (n + 1) - vertex n =
      ![8 / 3, 4 / 3, 0] := by
  induction n with
  | zero =>
    show vertex 3 + (1 / 3 : ℚ) • vertex 2 - (1 / 3 : ℚ) • vertex 1 - vertex 0 = _
    rw [vertex_three, vertex_two, vertex_one, vertex_zero]
    ext i; fin_cases i <;> simp <;> norm_num
  | succ n ih =>
    have key : ∀ a b c d : Fin 3 → ℚ,
        S a + (1 / 3 : ℚ) • S b - (1 / 3 : ℚ) • S c - S d =
          L (a + (1 / 3 : ℚ) • b - (1 / 3 : ℚ) • c - d) := by
      intro a b c d
      ext i; fin_cases i <;> simp [S, L] <;> ring
    show vertex (n + 4) + (1 / 3 : ℚ) • vertex (n + 3) - (1 / 3 : ℚ) • vertex (n + 2) -
      vertex (n + 1) = _
    calc vertex (n + 4) + (1 / 3 : ℚ) • vertex (n + 3) - (1 / 3 : ℚ) • vertex (n + 2) -
          vertex (n + 1)
        = S (vertex (n + 3)) + (1 / 3 : ℚ) • S (vertex (n + 2)) -
          (1 / 3 : ℚ) • S (vertex (n + 1)) - S (vertex n) := by
          rw [← vertex_succ (n + 3), ← vertex_succ (n + 2), ← vertex_succ (n + 1),
            ← vertex_succ n]
      _ = L (vertex (n + 3) + (1 / 3 : ℚ) • vertex (n + 2) - (1 / 3 : ℚ) • vertex (n + 1) -
          vertex n) := key _ _ _ _
      _ = L ![8 / 3, 4 / 3, 0] := by rw [ih]
      _ = ![8 / 3, 4 / 3, 0] := by ext i; fin_cases i <;> simp [L] <;> norm_num

theorem vertex_rec_coord (n : ℕ) (i : Fin 3) :
    vertex (n + 7) i = 2 / 3 * (vertex (n + 6) i + vertex (n + 5) i + vertex (n + 4) i) -
      vertex (n + 3) i := by
  have h := congrFun (vertex_rec (n + 3)) i
  simp only [Pi.sub_apply, Pi.smul_apply, Pi.add_apply, smul_eq_mul] at h
  exact h

theorem vertex_rec_short_z (n : ℕ) :
    vertex (n + 6) 2 = -(1 / 3) * vertex (n + 5) 2 + 1 / 3 * vertex (n + 4) 2 +
      vertex (n + 3) 2 := by
  have h := congrFun (vertex_rec_short (n + 3)) 2
  simp at h
  linarith

theorem scaled_add_three (i : Fin 3) (m : ℕ) :
    scaled i (m + 3) = 3 ^ m * vertex (m + 3) i := by
  unfold scaled
  rcases m with _ | m
  · simp
  · simp only [show ¬ (m + 1 + 3 ≤ 3) by omega, ↓reduceIte, show m + 1 + 3 - 3 = m + 1 by omega]

/-- The scaled form of `vertex_rec`: the denominator `1 - 2x - 6x^2 - 18x^3 + 81x^4`. -/
theorem scaled_rec (i : Fin 3) (m : ℕ) :
    scaled i (m + 7) = 2 * scaled i (m + 6) + 6 * scaled i (m + 5) + 18 * scaled i (m + 4) -
      81 * scaled i (m + 3) := by
  have a7 := scaled_add_three i (m + 4)
  have a6 := scaled_add_three i (m + 3)
  have a5 := scaled_add_three i (m + 2)
  have a4 := scaled_add_three i (m + 1)
  have a3 := scaled_add_three i m
  rw [show m + 4 + 3 = m + 7 by omega] at a7
  rw [show m + 3 + 3 = m + 6 by omega] at a6
  rw [show m + 2 + 3 = m + 5 by omega] at a5
  rw [show m + 1 + 3 = m + 4 by omega] at a4
  rw [a7, a6, a5, a4, a3, vertex_rec_coord m i]
  ring

/-- The scaled form of `vertex_rec_short_z`: the denominator `-1 - x + 3x^2 + 27x^3`. -/
theorem scaled_rec_z (m : ℕ) :
    scaled 2 (m + 6) = -scaled 2 (m + 5) + 3 * scaled 2 (m + 4) + 27 * scaled 2 (m + 3) := by
  have a6 := scaled_add_three 2 (m + 3)
  have a5 := scaled_add_three 2 (m + 2)
  have a4 := scaled_add_three 2 (m + 1)
  have a3 := scaled_add_three 2 m
  rw [show m + 3 + 3 = m + 6 by omega] at a6
  rw [show m + 2 + 3 = m + 5 by omega] at a5
  rw [show m + 1 + 3 = m + 4 by omega] at a4
  rw [a6, a5, a4, a3, vertex_rec_short_z m]
  ring

theorem gf_x : PowerSeries.mk (scaled 0) * ((3 * X - 1) ^ 2 * (9 * X ^ 2 + 4 * X + 1)) =
    54 * X ^ 6 - 84 * X ^ 5 - 66 * X ^ 4 + 23 * X ^ 3 + 9 * X ^ 2 + X - 1 := by
  have e : PowerSeries.mk (scaled 0) * ((3 * X - 1) ^ 2 * (9 * X ^ 2 + 4 * X + 1)) =
      PowerSeries.mk (scaled 0) - 2 * (PowerSeries.mk (scaled 0) * X ^ 1) -
        6 * (PowerSeries.mk (scaled 0) * X ^ 2) - 18 * (PowerSeries.mk (scaled 0) * X ^ 3) +
        81 * (PowerSeries.mk (scaled 0) * X ^ 4) := by ring
  rw [e]
  ext n
  simp only [map_sub, map_add, coeff_ofNat_mul, coeff_mul_X_pow', coeff_mk, coeff_X_pow,
    coeff_X, coeff_one]
  rcases Nat.lt_or_ge n 7 with hn | hn
  · interval_cases n <;>
      simp [scaled, vertex_zero, vertex_one, vertex_two, vertex_three, vertex_four,
        vertex_five, vertex_six] <;> norm_num
  · obtain ⟨m, rfl⟩ : ∃ m, n = m + 7 := ⟨n - 7, by omega⟩
    have := scaled_rec 0 m
    simp
    linarith

theorem gf_y : PowerSeries.mk (scaled 1) * ((3 * X - 1) ^ 2 * (9 * X ^ 2 + 4 * X + 1)) =
    -54 * X ^ 6 + 84 * X ^ 5 - 90 * X ^ 4 + 15 * X ^ 3 + 3 * X ^ 2 + 3 * X - 1 := by
  have e : PowerSeries.mk (scaled 1) * ((3 * X - 1) ^ 2 * (9 * X ^ 2 + 4 * X + 1)) =
      PowerSeries.mk (scaled 1) - 2 * (PowerSeries.mk (scaled 1) * X ^ 1) -
        6 * (PowerSeries.mk (scaled 1) * X ^ 2) - 18 * (PowerSeries.mk (scaled 1) * X ^ 3) +
        81 * (PowerSeries.mk (scaled 1) * X ^ 4) := by ring
  have e' : (-54 * X ^ 6 + 84 * X ^ 5 - 90 * X ^ 4 + 15 * X ^ 3 + 3 * X ^ 2 + 3 * X - 1 : ℚ⟦X⟧) =
      84 * X ^ 5 + 15 * X ^ 3 + 3 * X ^ 2 + 3 * X ^ 1 - 54 * X ^ 6 - 90 * X ^ 4 - 1 := by ring
  rw [e, e']
  ext n
  simp only [map_sub, map_add, coeff_ofNat_mul, coeff_mul_X_pow', coeff_mk, coeff_X_pow,
    coeff_one]
  rcases Nat.lt_or_ge n 7 with hn | hn
  · interval_cases n <;>
      simp [scaled, vertex_zero, vertex_one, vertex_two, vertex_three, vertex_four,
        vertex_five, vertex_six] <;> norm_num
  · obtain ⟨m, rfl⟩ : ∃ m, n = m + 7 := ⟨n - 7, by omega⟩
    have := scaled_rec 1 m
    simp
    linarith

theorem gf_z : PowerSeries.mk (scaled 2) * (27 * X ^ 3 + 3 * X ^ 2 - X - 1) =
    18 * X ^ 5 + 26 * X ^ 4 - 24 * X ^ 3 - 5 * X ^ 2 + 1 := by
  have e : PowerSeries.mk (scaled 2) * (27 * X ^ 3 + 3 * X ^ 2 - X - 1) =
      27 * (PowerSeries.mk (scaled 2) * X ^ 3) + 3 * (PowerSeries.mk (scaled 2) * X ^ 2) -
        PowerSeries.mk (scaled 2) * X ^ 1 - PowerSeries.mk (scaled 2) := by ring
  rw [e]
  ext n
  simp only [map_sub, map_add, coeff_ofNat_mul, coeff_mul_X_pow', coeff_mk, coeff_X_pow,
    coeff_one]
  rcases Nat.lt_or_ge n 6 with hn | hn
  · interval_cases n <;>
      simp [scaled, vertex_zero, vertex_one, vertex_two, vertex_three, vertex_four,
        vertex_five] <;> norm_num
  · obtain ⟨m, rfl⟩ : ∃ m, n = m + 6 := ⟨n - 6, by omega⟩
    have := scaled_rec_z m
    simp
    linarith

theorem proof : Claim := ⟨gf_x, gf_y, gf_z⟩

end MathsFactory.OeisA400216
