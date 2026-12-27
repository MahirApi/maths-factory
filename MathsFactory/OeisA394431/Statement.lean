import Mathlib

/-!
OEIS A394431, https://oeis.org/A394431 (offset 1,3; entry by Jean-Marc Rebert, Mar 20 2026):
"The smallest base b < n where the sum of the digits for the number n in the base b is the
largest, with 1 < b < n and a(1) = a(2) = 1."
Data: 1, 1, 2, 3, 3, 4, 4, 3, 5, 6, 6, 7, 7, 8, 8, 9, 9, 10, 10, 11, ... (71 terms).
Formula section: "Conjecture: a(n) = ceiling((n+1)/2) for n>8. - Sean A. Irvine, Mar 25 2026"

Formalization choices:
* The sum of the digits of `n` in base `b` is `(Nat.digits b n).sum` (`digitSum b n`).
* `IsMaxBase n b` says that `b` is a base with `1 < b < n` and that no base `c` with `1 < c < n`
  gives `n` a larger digit sum, i.e. the digit sum of `n` in base `b` "is the largest".
* `a n` is the smallest such base, `sInf {b | IsMaxBase n b}`, for `n ≥ 3` (where the range
  `1 < b < n` is nonempty, so the largest digit sum is attained), and `a 1 = a 2 = 1` as in the
  entry. (`a 0 = 1` too; `0` is not an index of the sequence and plays no role in the claim.)
* "ceiling((n+1)/2)" is taken literally as `⌈((n : ℚ) + 1) / 2⌉₊` (`Nat.ceil`; the argument is
  positive, so this is the usual ceiling).
* The claim is the formula for every natural number `n > 8`.
-/

namespace MathsFactory.OeisA394431

/-- The sum of the digits of `n` written in base `b`. -/
def digitSum (b n : ℕ) : ℕ := (Nat.digits b n).sum

/-- `b` is a base with `1 < b < n` in which the digit sum of `n` is the largest among all bases
`c` with `1 < c < n`. -/
def IsMaxBase (n b : ℕ) : Prop :=
  1 < b ∧ b < n ∧ ∀ c < n, 1 < c → digitSum c n ≤ digitSum b n

instance (n b : ℕ) : Decidable (IsMaxBase n b) := by
  unfold IsMaxBase; infer_instance

/-- A394431: the smallest base `b`, `1 < b < n`, in which the digit sum of `n` is the largest;
`a(1) = a(2) = 1`. -/
noncomputable def a (n : ℕ) : ℕ :=
  if n ≤ 2 then 1 else sInf {b | IsMaxBase n b}

/-- The conjecture in A394431: `a(n) = ceiling((n+1)/2)` for `n > 8`. -/
def Claim : Prop :=
  ∀ n : ℕ, 8 < n → a n = ⌈((n : ℚ) + 1) / 2⌉₊

/-! ### Sanity checks against the entry -/

/- Digit sums from the entry's example `n = 5`: base 2 gives 2, base 3 gives 3, base 4 gives 2. -/
example : digitSum 2 5 = 2 ∧ digitSum 3 5 = 3 ∧ digitSum 4 5 = 2 := by decide

/- If `b` is a maximizing base and no smaller base is one, then `a n = b` (for `n ≥ 3`). -/
example (n b : ℕ) (hn : 2 < n) (hb : IsMaxBase n b) (hmin : ∀ c < b, ¬ IsMaxBase n c) :
    a n = b := by
  have hle : sInf {b | IsMaxBase n b} ≤ b := Nat.sInf_le hb
  have hmem : sInf {b | IsMaxBase n b} ∈ {b | IsMaxBase n b} := Nat.sInf_mem ⟨b, hb⟩
  have hge : b ≤ sInf {b | IsMaxBase n b} := by
    by_contra h
    exact hmin _ (by omega) hmem
  unfold a
  split_ifs <;> omega

/- The entry's 71 data terms: for `3 ≤ n ≤ 71` the listed value is a maximizing base and no smaller
base is one (by the previous example this means `a n` equals the listed value), and `a 1 = a 2 = 1`. -/
def data : List ℕ := [1, 1, 2, 3, 3, 4, 4, 3, 5, 6, 6, 7, 7, 8, 8, 9, 9, 10, 10, 11, 11, 12, 12,
  13, 13, 14, 14, 15, 15, 16, 16, 17, 17, 18, 18, 19, 19, 20, 20, 21, 21, 22, 22, 23, 23, 24, 24,
  25, 25, 26, 26, 27, 27, 28, 28, 29, 29, 30, 30, 31, 31, 32, 32, 33, 33, 34, 34, 35, 35, 36, 36]

example : data.length = 71 := by decide

example : ∀ i < 69, IsMaxBase (i + 3) (data.getD (i + 2) 0) ∧
    ∀ c < data.getD (i + 2) 0, ¬ IsMaxBase (i + 3) c := by
  decide +kernel

example : a 1 = 1 ∧ a 2 = 1 := by simp [a]

/- The formula's right-hand side: ceiling((9+1)/2) = 5, ceiling((10+1)/2) = 6. -/
example : ⌈((9 : ℚ) + 1) / 2⌉₊ = 5 ∧ ⌈((10 : ℚ) + 1) / 2⌉₊ = 6 := by
  constructor <;> norm_num [Nat.ceil_eq_iff]

end MathsFactory.OeisA394431
