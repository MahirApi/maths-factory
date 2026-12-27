import Mathlib

/-!
OEIS A403522, https://oeis.org/A403522 (offset 0).

Name: "Sprague-Grundy value of a Pyranim game starting with a full pyramid on n tiers."

Formula, quoted from the entry:
"a(0) = 0.
Let g(X) denote the Sprague-Grundy value of a position X, and let P(n) = {[i,j] : 1 <= i <= j <= n}.
Then a(n) = g(P(n)), where g({}) = 0 and
g(X) = mex{g(X \ {[u,v] in X : u <= i <= j <= v}) : [i,j] in X, and at least one of [i-1,j] and
[i,j+1] is not in X}.
Here mex(S) denotes the least nonnegative integer not belonging to S."

Conjecture, quoted from the entry: "a(2*n+1) = 1 for all n >= 0."

Encoding: an interval `[i,j]` is the pair `(i, j) : ℕ × ℕ`, and a position is a finite set of
such pairs.

* Every position that arises is a subset of `P n`, so `i ≥ 1` and `i - 1` below is exact. For
  `i = 1` the pair `(0, j)` is never in the position, as `[0, j]` is never in `X` in the source.
* In `play` the condition `u ≤ i ≤ j ≤ v` is written `u ≤ i ∧ j ≤ v`: the middle inequality
  `i ≤ j` holds for every interval `[i,j]`. Dropping it also makes the chosen pair itself
  removed in every case, which `g_eq` uses.
* `g` is computed by a recursion with depth bound `X.card`. The theorems `g_empty` and `g_eq`
  below prove that `g` satisfies exactly the source's two defining equations. Those equations
  determine `g` uniquely (by strong induction on `X.card`), so `g` is the source's `g`.
-/

namespace MathsFactory.OeisA403522

/-- `P n = {[i,j] : 1 ≤ i ≤ j ≤ n}`, with `[i,j]` encoded as `(i, j)`. -/
def P (n : ℕ) : Finset (ℕ × ℕ) :=
  (Finset.Icc 1 n ×ˢ Finset.Icc 1 n).filter fun p => p.1 ≤ p.2

/-- The move at `[i,j] = p`: the position `X \ {[u,v] ∈ X : u ≤ i ≤ j ≤ v}`. -/
def play (X : Finset (ℕ × ℕ)) (p : ℕ × ℕ) : Finset (ℕ × ℕ) :=
  X.filter fun q => ¬ (q.1 ≤ p.1 ∧ p.2 ≤ q.2)

/-- The legal moves of `X`: the `[i,j] ∈ X` such that at least one of `[i-1,j]` and `[i,j+1]`
is not in `X`. -/
def moves (X : Finset (ℕ × ℕ)) : Finset (ℕ × ℕ) :=
  X.filter fun p => (p.1 - 1, p.2) ∉ X ∨ (p.1, p.2 + 1) ∉ X

/-- Look at `k, k + 1, …, k + fuel - 1` in turn and return the first one not in `s`
(or `k + fuel` if they all are in `s`). -/
def mexFrom (s : Finset ℕ) : ℕ → ℕ → ℕ
  | 0, k => k
  | fuel + 1, k => if k ∈ s then mexFrom s fuel (k + 1) else k

/-- `mex s`: the least natural number not in `s` (proved in `mex_not_mem`, `mem_of_lt_mex`).
It is at most `s.card`, so `s.card` search steps suffice. -/
def mex (s : Finset ℕ) : ℕ := mexFrom s s.card 0

/-- The recursion for `g`, cut off at depth `k`. -/
def grundyAux : ℕ → Finset (ℕ × ℕ) → ℕ
  | 0, _ => 0
  | k + 1, X => mex ((moves X).image fun p => grundyAux k (play X p))

/-- The Sprague-Grundy value `g(X)`. Each move removes at least the chosen interval, so depth
`X.card` is enough; see `g_empty` and `g_eq`. -/
def g (X : Finset (ℕ × ℕ)) : ℕ := grundyAux X.card X

/-- `a(n) = g(P(n))`. -/
def a (n : ℕ) : ℕ := g (P n)

/-! ### Sanity lemmas: `mex` and `g` are the source's `mex` and `g` -/

theorem mexFrom_spec (s : Finset ℕ) : ∀ (fuel k : ℕ), (∀ i < k, i ∈ s) →
    (∀ i < mexFrom s fuel k, i ∈ s) ∧ (mexFrom s fuel k ∉ s ∨ mexFrom s fuel k = k + fuel) := by
  intro fuel
  induction fuel with
  | zero => intro k hk; exact ⟨hk, Or.inr rfl⟩
  | succ f ih =>
    intro k hk
    by_cases h : k ∈ s
    · have hk' : ∀ i < k + 1, i ∈ s := by
        intro i hi
        rcases Nat.lt_succ_iff_lt_or_eq.mp hi with hi | hi
        · exact hk i hi
        · exact hi ▸ h
      obtain ⟨h1, h2⟩ := ih (k + 1) hk'
      rw [mexFrom, if_pos h]
      refine ⟨h1, ?_⟩
      rcases h2 with h2 | h2
      · exact Or.inl h2
      · exact Or.inr (by omega)
    · rw [mexFrom, if_neg h]
      exact ⟨hk, Or.inl h⟩

theorem mem_of_lt_mex {s : Finset ℕ} {i : ℕ} (hi : i < mex s) : i ∈ s :=
  (mexFrom_spec s s.card 0 (fun _ h => absurd h (Nat.not_lt_zero _))).1 i hi

theorem mex_not_mem (s : Finset ℕ) : mex s ∉ s := by
  obtain ⟨h1, h2⟩ := mexFrom_spec s s.card 0 (fun _ h => absurd h (Nat.not_lt_zero _))
  rcases h2 with h2 | h2
  · exact h2
  · intro hmem
    have hsub : Finset.range (s.card + 1) ⊆ s := by
      intro i hi
      rcases Nat.lt_succ_iff_lt_or_eq.mp (Finset.mem_range.mp hi) with hi | hi
      · exact h1 i (by omega)
      · rw [hi]; unfold mex at hmem; rwa [h2, zero_add] at hmem
    have := Finset.card_le_card hsub
    simp at this

theorem card_play_lt {X : Finset (ℕ × ℕ)} {p : ℕ × ℕ} (hp : p ∈ X) :
    (play X p).card < X.card := by
  apply Finset.card_lt_card
  refine ⟨Finset.filter_subset _ _, fun h => ?_⟩
  have := Finset.mem_filter.mp (h hp)
  exact this.2 ⟨le_refl _, le_refl _⟩

theorem grundyAux_succ : ∀ (k : ℕ) (X : Finset (ℕ × ℕ)), X.card ≤ k →
    grundyAux (k + 1) X = grundyAux k X := by
  intro k
  induction k with
  | zero =>
    intro X hX
    have hX0 : X = ∅ := Finset.card_eq_zero.mp (Nat.le_zero.mp hX)
    subst hX0
    rfl
  | succ k ih =>
    intro X hX
    show mex ((moves X).image fun p => grundyAux (k + 1) (play X p)) =
      mex ((moves X).image fun p => grundyAux k (play X p))
    congr 1
    apply Finset.image_congr
    intro p hp
    have hpX : p ∈ X := (Finset.mem_filter.mp hp).1
    have := card_play_lt hpX
    exact ih _ (by omega)

theorem grundyAux_eq_g : ∀ (d : ℕ) (X : Finset (ℕ × ℕ)),
    grundyAux (X.card + d) X = g X := by
  intro d
  induction d with
  | zero => intro X; rfl
  | succ d ih =>
    intro X
    rw [← Nat.add_assoc, grundyAux_succ _ X (by omega), ih]

theorem g_empty : g ∅ = 0 := rfl

theorem g_eq (X : Finset (ℕ × ℕ)) :
    g X = mex ((moves X).image fun p => g (play X p)) := by
  rcases Nat.eq_zero_or_pos X.card with h | h
  · have hX : X = ∅ := Finset.card_eq_zero.mp h
    subst hX
    rfl
  · obtain ⟨c, hc⟩ : ∃ c, X.card = c + 1 := ⟨X.card - 1, by omega⟩
    unfold g
    rw [hc]
    show mex ((moves X).image fun p => grundyAux c (play X p)) = _
    congr 1
    apply Finset.image_congr
    intro p hp
    have hpX : p ∈ X := (Finset.mem_filter.mp hp).1
    have hlt := card_play_lt hpX
    obtain ⟨d, hd⟩ : ∃ d, c = (play X p).card + d := ⟨c - (play X p).card, by omega⟩
    show grundyAux c (play X p) = g (play X p)
    rw [hd, grundyAux_eq_g]

/-! ### The first terms agree with the entry: 0, 1, 2, 1

(`a 4 = 4` also checks with `decide +kernel`, but takes minutes, so it is left out. The script
`experiments/oeis-A403522/claude/grundy.py` reproduces a(0..11) from the same recursion.) -/

example : a 0 = 0 := by decide
example : a 1 = 1 := by decide
example : a 2 = 2 := by decide
example : a 3 = 1 := by decide

/-- The conjecture: `a(2n+1) = 1` for all `n ≥ 0`. -/
def Claim : Prop := ∀ n : ℕ, a (2 * n + 1) = 1

end MathsFactory.OeisA403522
