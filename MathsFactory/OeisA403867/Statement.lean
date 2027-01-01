import Mathlib

/-!
OEIS A403867, https://oeis.org/A403867 (offset 1).

Name, quoted from the entry: "Starting with 1, repeatedly insert, from left to right, the least
unused positive integer such that it is coprime to and differs by more than 1 from each neighbor.
The sequence lists the numbers in their order of introduction."

Example, quoted from the entry: "Starting with 1, we append 3. In the next iteration, we insert 5
between 1 and 3 and append 7, obtaining 1, 5, 3, 7. In the following iteration, we insert 8, 11
and 10 and append 2, obtaining 1, 8, 5, 11, 3, 10, 7, 2. The sequence lists the new entries in
each iteration in their order of introduction, starting with the initial 1."

Conjecture, quoted from the entry: "The sequence is a permutation of the positive integers."

Encoding:
* `state k = (L, used)`: `L` is the list after `k` iterations, and `used` is the list of all
  numbers introduced so far, in order of introduction, so `used` is the first `2^k` terms of the
  sequence.
* One iteration (`pass`) goes through `L` from left to right. Between each pair of adjacent
  terms `x, y` of the current list it inserts `least used [x, y]`; after the last term `x` it
  appends `least used [x]`. `used` grows after every insertion, so each new number is unused
  at the moment it is inserted (the entry's data, e.g. 8, 11, 10, 2 in the third iteration,
  confirm this left-to-right order).
* `least used nbrs` is the least `v` with `Valid used nbrs v`: `v` is positive, not in `used`,
  and for every neighbour `a`, `gcd(v, a) = 1` and `|v - a| > 1` (computed in `ℤ`). If no such
  `v` existed it would return `0`; this never happens, because for positive neighbours every
  `v = 1 + (product of neighbours) * (3 + sum of used and neighbours)` is valid (`exists_valid`).
* The terms are distinct by construction, so "permutation of the positive integers" is the
  claim that every positive integer is introduced at some iteration.
-/

namespace MathsFactory.OeisA403867

/-- `v` is a valid choice: a positive integer not used so far, coprime to each neighbour and
differing from each neighbour by more than 1. -/
def Valid (used nbrs : List ℕ) (v : ℕ) : Prop :=
  0 < v ∧ v ∉ used ∧ ∀ a ∈ nbrs, Nat.Coprime v a ∧ 1 < |(v : ℤ) - (a : ℤ)|

instance (used nbrs : List ℕ) : DecidablePred (Valid used nbrs) := fun v => by
  unfold Valid; infer_instance

open Classical in
/-- The least valid choice (`0` if there is none, which never happens: see `exists_valid`). -/
noncomputable def least (used nbrs : List ℕ) : ℕ :=
  if h : ∃ v, Valid used nbrs v then Nat.find h else 0

/-- One iteration on the list, from left to right, threading the list `used` of numbers
introduced so far (new numbers are appended at its end). Returns the new list and `used`. -/
noncomputable def pass : List ℕ → List ℕ → List ℕ × List ℕ
  | used, [] => ([], used)
  | used, [x] => ([x, least used [x]], used ++ [least used [x]])
  | used, x :: y :: rest =>
      let v := least used [x, y]
      let r := pass (used ++ [v]) (y :: rest)
      (x :: v :: r.1, r.2)

/-- `state k = (list after k iterations, numbers introduced so far in order)`. -/
noncomputable def state : ℕ → List ℕ × List ℕ
  | 0 => ([1], [1])
  | k + 1 => pass (state k).2 (state k).1

/-! ### Sanity lemmas -/

theorem least_eq {used nbrs : List ℕ} {v : ℕ} (h : Valid used nbrs v)
    (hmin : ∀ w < v, ¬ Valid used nbrs w) : least used nbrs = v := by
  unfold least
  split
  · exact (Nat.find_eq_iff _).mpr ⟨h, hmin⟩
  · rename_i hne
    exact absurd ⟨v, h⟩ hne

theorem exists_valid (used nbrs : List ℕ) (hpos : ∀ a ∈ nbrs, 0 < a) :
    ∃ v, Valid used nbrs v := by
  have hp : 0 < nbrs.prod := List.prod_pos hpos
  have hX : 3 + used.sum + nbrs.sum ≤ nbrs.prod * (3 + used.sum + nbrs.sum) :=
    Nat.le_mul_of_pos_left _ hp
  refine ⟨1 + nbrs.prod * (3 + used.sum + nbrs.sum), ?_, ?_, ?_⟩
  · omega
  · intro hmem
    have hle := List.le_sum_of_mem hmem
    omega
  · intro a ha
    have hdvd : a ∣ nbrs.prod := List.dvd_prod ha
    have hale : a ≤ nbrs.sum := List.le_sum_of_mem ha
    constructor
    · obtain ⟨c, hc⟩ := hdvd
      rw [hc, Nat.Coprime, mul_assoc, Nat.gcd_comm]
      simp
    · generalize hN : nbrs.prod * (3 + used.sum + nbrs.sum) = N at hX ⊢
      have hlt : a + 1 < 1 + N := by omega
      have hlt' : (a : ℤ) + 1 < ((1 + N : ℕ) : ℤ) := by exact_mod_cast hlt
      rw [abs_of_pos (by linarith)]
      linarith

/-! ### The first terms agree with the entry: 1, 3, 5, 7, 8, 11, 10, 2 -/

theorem state_one : state 1 = ([1, 3], [1, 3]) := by
  have h : least [1] [1] = 3 := least_eq (by decide) (by decide)
  simp [state, pass, h]

theorem state_two : state 2 = ([1, 5, 3, 7], [1, 3, 5, 7]) := by
  have h1 : least [1, 3] [1, 3] = 5 := least_eq (by decide) (by decide)
  have h2 : least [1, 3, 5] [3] = 7 := least_eq (by decide) (by decide)
  rw [show state 2 = pass (state 1).2 (state 1).1 from rfl, state_one]
  simp [pass, h1, h2]

theorem state_three :
    state 3 = ([1, 8, 5, 11, 3, 10, 7, 2], [1, 3, 5, 7, 8, 11, 10, 2]) := by
  have h1 : least [1, 3, 5, 7] [1, 5] = 8 := least_eq (by decide) (by decide)
  have h2 : least [1, 3, 5, 7, 8] [5, 3] = 11 := least_eq (by decide) (by decide)
  have h3 : least [1, 3, 5, 7, 8, 11] [3, 7] = 10 := least_eq (by decide) (by decide)
  have h4 : least [1, 3, 5, 7, 8, 11, 10] [7] = 2 := least_eq (by decide) (by decide)
  rw [show state 3 = pass (state 2).2 (state 2).1 from rfl, state_two]
  simp [pass, h1, h2, h3, h4]

/-- The conjecture: every positive integer is introduced at some iteration (the terms are
distinct by construction, so the sequence is then a permutation of the positive integers). -/
def Claim : Prop := ∀ n : ℕ, 0 < n → ∃ k, n ∈ (state k).2

end MathsFactory.OeisA403867
