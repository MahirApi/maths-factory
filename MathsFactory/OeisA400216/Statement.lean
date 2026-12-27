import Mathlib

/-!
OEIS A400216, A400217, A400218 (offset 0, Peter Kagey, Sep 2026):
https://oeis.org/A400216, https://oeis.org/A400217, https://oeis.org/A400218

A400216 name: "Scaled x-coordinates of the vertices of a Boerdijk-Coxeter helix starting at a
tetrahedron with vertices (-1,-1,-1), (1, -1, 1), (-1, 1, 1), and (1, 1, -1)."
(A400217 and A400218 say "y-coordinates" and "z-coordinates".)
Comment (all three): "Each coordinate is scaled by a factor of k, where k = 1 if n <= 3,
otherwise k = 3^(n-3)."
Comment (all three): "There are 24 possible choices for Boerdijk-Coxeter helices with this
starting tetrahedron, one for each symmetry of the tetrahedron. This helix is the choice that
asymptotically maximizes the x-value and then maximizes the y-value."
Example (all three): "The first ten vertices are at
  (-1/1, -1/1, -1/1), (-1/1, 1/1, 1/1), (1/1, -1/1, 1/1), (1/1, 1/1, -1/1), (5/3, 5/3, 5/3),
  (31/9, 1/9, 1/9), (83/27, 77/27, -13/27), (361/81, 169/81, 151/81),
  (1373/243, 413/243, -163/243), and (3895/729, 3145/729, 265/729)."
Data A400216: -1, -1, 1, 1, 5, 31, 83, 361, 1373, 3895, 15803, 50449, ...
Data A400217: -1, 1, -1, 1, 5, 1, 77, 169, 413, 3145, 5573, 23761, ...
Data A400218: -1, 1, 1, -1, 5, 1, -13, 151, -163, 265, 3323, -6929, ...

Formulas, each marked "(conjectured)" on OEIS:
* A400216: "G.f.: (54*x^6 - 84*x^5 - 66*x^4 + 23*x^3 + 9*x^2 + x - 1)/((3*x - 1)^2 *
  (9*x^2 + 4*x + 1))"
* A400217: "G.f.: (-54*x^6 + 84*x^5 - 90*x^4 + 15*x^3 + 3*x^2 + 3*x - 1)/((3*x - 1)^2*(9*x^2 +
  4*x + 1))"
* A400218: "G.f.: (18*x^5 + 26*x^4 - 24*x^3 - 5*x^2 + 1)/(27*x^3 + 3*x^2 - x - 1)"

Formalization choices:
* A Boerdijk-Coxeter helix (tetrahelix) is a chain of regular tetrahedra, each glued to the
  previous one along a face, so that every four consecutive vertices `v n, ..., v (n+3)` form a
  regular tetrahedron. Given `v (n+1), v (n+2), v (n+3)`, the only points completing them to a
  regular tetrahedron are `v n` and its mirror image in the plane through those three points, so
  the chain continues with `v (n+4) = reflect (v n) (v (n+1)) (v (n+2)) (v (n+3))`.
* The starting order of the four vertices is the order of the entries' example and data
  (`a(1)` is `-1`, `1`, `1` in the three entries, so `v 1 = (-1, 1, 1)`): the name lists the
  starting tetrahedron as a set. This order is what selects one of the 24 helices; the
  `example`s below check the first ten vertices of the entries' example.
* `reflect p a b c` is the mirror image of `p` in the plane through `a, b, c`, with the normal
  `nrm = (b - a) × (c - a)`: `p - (2 ((p - a) · nrm) / (nrm · nrm)) nrm`. Lean's `x / 0 = 0`
  would make it the identity for collinear `a, b, c`; that never happens on this helix (the
  checks below and the data show genuine reflections), and it does not change the sequence.
* Coordinates are rational, and the scaled coordinate is `k * (v n) i` with `k = 1` for
  `n ≤ 3` and `k = 3^(n-3)` otherwise, as in the comment. Natural subtraction `n - 3` is only
  used when `n ≥ 4`.
* "G.f.: N(x)/D(x)" is stated as the formal power series identity `A(x) * D(x) = N(x)` in
  `ℚ⟦X⟧`, where `A(x) = ∑ a(n) x^n`. Each `D` has constant term `±1`, a unit, so this is the
  same as `A = N / D`. It also forces every `a(n)` to be an integer.
* `Claim` is the conjunction of the three conjectured g.f.s.
-/

namespace MathsFactory.OeisA400216

open PowerSeries

/-- The mirror image of `p` in the plane through `a`, `b`, `c`. -/
def reflect (p a b c : Fin 3 → ℚ) : Fin 3 → ℚ :=
  p - (2 * dotProduct (p - a) (crossProduct (b - a) (c - a)) /
      dotProduct (crossProduct (b - a) (c - a)) (crossProduct (b - a) (c - a))) •
    crossProduct (b - a) (c - a)

/-- The vertices of the helix: the starting tetrahedron in the order of the OEIS example, then
each new vertex is the mirror image of the vertex four steps back in the face formed by the
three vertices in between. -/
def vertex : ℕ → Fin 3 → ℚ
  | 0 => ![-1, -1, -1]
  | 1 => ![-1, 1, 1]
  | 2 => ![1, -1, 1]
  | 3 => ![1, 1, -1]
  | n + 4 => reflect (vertex n) (vertex (n + 1)) (vertex (n + 2)) (vertex (n + 3))

/-- The scaled coordinate `i` (0 = x, 1 = y, 2 = z) of vertex `n`: `k = 1` if `n ≤ 3`,
otherwise `k = 3^(n-3)`. `scaled 0`, `scaled 1`, `scaled 2` are A400216, A400217, A400218. -/
def scaled (i : Fin 3) (n : ℕ) : ℚ :=
  (if n ≤ 3 then 1 else 3 ^ (n - 3)) * vertex n i

/-- The three conjectured generating functions of A400216, A400217 and A400218. -/
def Claim : Prop :=
  PowerSeries.mk (scaled 0) * ((3 * X - 1) ^ 2 * (9 * X ^ 2 + 4 * X + 1)) =
      54 * X ^ 6 - 84 * X ^ 5 - 66 * X ^ 4 + 23 * X ^ 3 + 9 * X ^ 2 + X - 1 ∧
    PowerSeries.mk (scaled 1) * ((3 * X - 1) ^ 2 * (9 * X ^ 2 + 4 * X + 1)) =
      -54 * X ^ 6 + 84 * X ^ 5 - 90 * X ^ 4 + 15 * X ^ 3 + 3 * X ^ 2 + 3 * X - 1 ∧
    PowerSeries.mk (scaled 2) * (27 * X ^ 3 + 3 * X ^ 2 - X - 1) =
      18 * X ^ 5 + 26 * X ^ 4 - 24 * X ^ 3 - 5 * X ^ 2 + 1

-- Sanity checks: the first ten vertices of the OEIS example, each computed from the previous
-- four by the reflection rule.
theorem vertex_zero : vertex 0 = ![-1, -1, -1] := rfl
theorem vertex_one : vertex 1 = ![-1, 1, 1] := rfl
theorem vertex_two : vertex 2 = ![1, -1, 1] := rfl
theorem vertex_three : vertex 3 = ![1, 1, -1] := rfl

theorem vertex_add_four (n : ℕ) :
    vertex (n + 4) = reflect (vertex n) (vertex (n + 1)) (vertex (n + 2)) (vertex (n + 3)) :=
  rfl

theorem vertex_four : vertex 4 = ![5 / 3, 5 / 3, 5 / 3] := by
  rw [vertex_add_four 0, vertex_zero, vertex_one, vertex_two, vertex_three]
  ext i; fin_cases i <;>
    simp [reflect, crossProduct, dotProduct, Fin.sum_univ_three] <;> norm_num

theorem vertex_five : vertex 5 = ![31 / 9, 1 / 9, 1 / 9] := by
  rw [vertex_add_four 1, vertex_one, vertex_two, vertex_three, vertex_four]
  ext i; fin_cases i <;>
    simp [reflect, crossProduct, dotProduct, Fin.sum_univ_three] <;> norm_num

theorem vertex_six : vertex 6 = ![83 / 27, 77 / 27, -13 / 27] := by
  rw [vertex_add_four 2, vertex_two, vertex_three, vertex_four, vertex_five]
  ext i; fin_cases i <;>
    simp [reflect, crossProduct, dotProduct, Fin.sum_univ_three] <;> norm_num

theorem vertex_seven : vertex 7 = ![361 / 81, 169 / 81, 151 / 81] := by
  rw [vertex_add_four 3, vertex_three, vertex_four, vertex_five, vertex_six]
  ext i; fin_cases i <;>
    simp [reflect, crossProduct, dotProduct, Fin.sum_univ_three] <;> norm_num

theorem vertex_eight : vertex 8 = ![1373 / 243, 413 / 243, -163 / 243] := by
  rw [vertex_add_four 4, vertex_four, vertex_five, vertex_six, vertex_seven]
  ext i; fin_cases i <;>
    simp [reflect, crossProduct, dotProduct, Fin.sum_univ_three] <;> norm_num

theorem vertex_nine : vertex 9 = ![3895 / 729, 3145 / 729, 265 / 729] := by
  rw [vertex_add_four 5, vertex_five, vertex_six, vertex_seven, vertex_eight]
  ext i; fin_cases i <;>
    simp [reflect, crossProduct, dotProduct, Fin.sum_univ_three] <;> norm_num

-- The scaled coordinates match the first ten data terms of A400216, A400217, A400218.
example : (List.range 10).map (scaled 0) = [-1, -1, 1, 1, 5, 31, 83, 361, 1373, 3895] := by
  simp only [List.range_succ, List.range_zero, List.nil_append, List.cons_append,
    List.map_cons, List.map_nil, scaled, vertex_zero, vertex_one, vertex_two, vertex_three,
    vertex_four, vertex_five, vertex_six, vertex_seven, vertex_eight, vertex_nine]
  norm_num

example : (List.range 10).map (scaled 1) = [-1, 1, -1, 1, 5, 1, 77, 169, 413, 3145] := by
  simp only [List.range_succ, List.range_zero, List.nil_append, List.cons_append,
    List.map_cons, List.map_nil, scaled, vertex_zero, vertex_one, vertex_two, vertex_three,
    vertex_four, vertex_five, vertex_six, vertex_seven, vertex_eight, vertex_nine]
  norm_num

example : (List.range 10).map (scaled 2) = [-1, 1, 1, -1, 5, 1, -13, 151, -163, 265] := by
  simp only [List.range_succ, List.range_zero, List.nil_append, List.cons_append,
    List.map_cons, List.map_nil, scaled, vertex_zero, vertex_one, vertex_two, vertex_three,
    vertex_four, vertex_five, vertex_six, vertex_seven, vertex_eight, vertex_nine]
  norm_num

end MathsFactory.OeisA400216
