import Mathlib

/-!
# MathOverflow 510810: does a simple save/bump rule give one cycle of length m^3?

Source: Sergiu Alexandru Bîsceanu, "Does this rule always produce a cycle of length m^3?",
MathOverflow question 510810 (2026-04-30),
https://mathoverflow.net/questions/510810/does-this-rule-always-produce-a-cycle-of-length-m3

Quoted from the question:

"Work over (Z/mZ)^3. We define a rule on triples (a,b,c). At each step we drop the first entry
and append either a or a+1. Thus, the next state is either (b,c,a) or (b,c,a+1). The choice will
only depend on the visible pair (b,c). So, define an m x m matrix, whose cells of the form (b,c)
tell us what to do with a given triple, when its last two entries are b,c. A marked cell means
we're going to 'append a'. An unmarked cell means 'append a+1'. Now, for the marking rule: set
h = floor(m/2), mark every cell with 0 <= b < h and h <= c < m and mark the cells (b, m-1-b)
with h < b < m. If m is odd: unmark (0,h) and mark (m-1,h) instead. Define T_m by
T_m(a,b,c) = (b,c,a) if (b,c) is marked, and by T_m(a,b,c) = (b,c,a+1) otherwise. This gives a
permutation T_m of (Z/mZ)^3. The question is: does this simple 'rule' / permutation always give
one cycle of length m^3? More concretely: starting from (0,0,0) and repeatedly applying T_m, do
we visit every triple in (Z/mZ)^3 exactly once before returning to (0,0,0)?"

Formalization. Elements of Z/mZ are represented by their residues `0, ..., m-1` in `ℕ`, and
`a+1` is computed as `(a + 1) % m`. A triple is `ℕ × ℕ × ℕ`; starting from `(0,0,0)` every
iterate stays in `{0,...,m-1}^3`, a set of `m^3` triples. So "starting from (0,0,0) we visit
every triple exactly once before returning to (0,0,0)" says exactly that the minimal period of
`(0,0,0)` under `T m` is `m^3`. For `m = 1` the order of "unmark (0,h)" and "mark (m-1,h)" does
not matter, since `Z/1Z` has a single triple.
-/

namespace MathsFactory.Mo510810

/-- The marked cells `(b,c)` (with `b, c < m`) of the question's `m × m` matrix:
with `h = ⌊m/2⌋`, the block `0 ≤ b < h`, `h ≤ c < m`, and the cells `(b, m-1-b)` with
`h < b < m`; for odd `m`, the cell `(0,h)` is unmarked and the cell `(m-1,h)` is marked. -/
def marked (m b c : ℕ) : Prop :=
  if m % 2 = 1 then
    ((b < m / 2 ∧ m / 2 ≤ c ∧ c < m ∧ ¬ (b = 0 ∧ c = m / 2)) ∨
      (m / 2 < b ∧ b < m ∧ c = m - 1 - b)) ∨ (b = m - 1 ∧ c = m / 2)
  else
    (b < m / 2 ∧ m / 2 ≤ c ∧ c < m) ∨ (m / 2 < b ∧ b < m ∧ c = m - 1 - b)

instance (m b c : ℕ) : Decidable (marked m b c) := by
  unfold marked; infer_instance

/-- The question's map `T_m`: `(a,b,c) ↦ (b,c,a)` if `(b,c)` is marked,
and `(a,b,c) ↦ (b,c,a+1)` otherwise, with residues mod `m`. -/
def T (m : ℕ) (x : ℕ × ℕ × ℕ) : ℕ × ℕ × ℕ :=
  if marked m x.2.1 x.2.2 then (x.2.1, x.2.2, x.1) else (x.2.1, x.2.2, (x.1 + 1) % m)

/-- The question's claim: for every `m ≥ 1`, the orbit of `(0,0,0)` under `T_m` is a single
cycle through all `m^3` triples of `(Z/mZ)^3`. -/
def Claim : Prop :=
  ∀ m : ℕ, 1 ≤ m → Function.minimalPeriod (T m) (0, 0, 0) = m ^ 3

/-! Sanity checks against the question's rule. -/

-- m = 4, h = 2: marked cells are (0,2),(0,3),(1,2),(1,3) and the antidiagonal cell (3,0).
example : marked 4 0 2 ∧ marked 4 0 3 ∧ marked 4 1 2 ∧ marked 4 1 3 ∧ marked 4 3 0 := by
  decide
example : ¬ marked 4 2 1 ∧ ¬ marked 4 0 0 ∧ ¬ marked 4 2 2 ∧ ¬ marked 4 3 3 := by decide

-- m = 5, h = 2: block (0,2),(0,3),(0,4),(1,2),(1,3),(1,4) minus (0,2);
-- antidiagonal (3,1),(4,0); plus (4,2).
example : ¬ marked 5 0 2 ∧ marked 5 0 3 ∧ marked 5 1 2 ∧ marked 5 3 1 ∧ marked 5 4 0 ∧
    marked 5 4 2 := by decide
example : ¬ marked 5 2 2 ∧ ¬ marked 5 2 1 ∧ ¬ marked 5 1 1 := by decide

-- The first steps from (0,0,0) for m = 4.
example : T 4 (0, 0, 0) = (0, 0, 1) := by decide
example : T 4 (0, 0, 1) = (0, 1, 1) := by decide
example : T 4 (1, 0, 2) = (0, 2, 1) := by decide
example : T 4 (2, 1, 1) = (1, 1, 3) := by decide
example : T 4 (3, 1, 1) = (1, 1, 0) := by decide

end MathsFactory.Mo510810
