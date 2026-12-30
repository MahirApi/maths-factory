import Mathlib

/-!
# OEIS A270392: digit sum of the repetend of 1/n

Source: https://oeis.org/A270392 (Neville Styles, Mar 16 2016).

Name, quoted: "The sum of the digits in the periodic part of the decimal expansion of 1/n."
(The entry gives a(n) = 0 when 1/n terminates, e.g. a(1) = a(2) = a(4) = a(5) = 0.)

Comment, quoted: "It appears that all nonzero terms in this sequence are divisible by 3
unless n is divisible by 9."

Data a(1..30) = 0, 0, 3, 0, 0, 6, 27, 0, 1, 0, 9, 3, 27, 27, 6, 0, 72, 5, 81, 0, 27, 9, 99, 6,
0, 27, 10, 27, 126, 3.

Formalization. The decimal expansion of 1/n = 0.d₁d₂d₃... is computed by long division:
remainders r₀ = 1 mod n, rᵢ₊₁ = 10 rᵢ mod n, and digits dᵢ₊₁ = ⌊10 rᵢ / n⌋.
Here `rem n i` is rᵢ and `digit n i` is dᵢ₊₁ (the digit produced from rᵢ).
The preperiod s is the least index whose remainder recurs, and the period L is the least
L > 0 with r_{s+L} = r_s. The periodic part is d_{s+1} ... d_{s+L}, and `a n` is its digit sum.
When 1/n terminates, the remainders reach 0 and stay 0, so the periodic part is the single
digit 0 and `a n = 0`, as in the entry.

`Claim`: for every n ≥ 1 that is not divisible by 9, 3 divides a(n). ("Nonzero terms" adds
nothing, since 3 ∣ 0.)
-/

namespace MathsFactory.OeisA270392

/-- Long-division remainders of 1/n: `rem n 0 = 1 % n`, `rem n (i+1) = 10 * rem n i % n`. -/
def rem (n : ℕ) : ℕ → ℕ
  | 0 => 1 % n
  | i + 1 => 10 * rem n i % n

/-- `digit n i` is the (i+1)-th decimal digit of 1/n: `⌊10 * rem n i / n⌋`. -/
def digit (n i : ℕ) : ℕ := 10 * rem n i / n

/-- The preperiod: the least index `s` whose remainder recurs later. -/
noncomputable def preperiod (n : ℕ) : ℕ :=
  sInf {s : ℕ | ∃ L, 0 < L ∧ rem n (s + L) = rem n s}

/-- The (minimal) period: the least `L > 0` with `rem n (s + L) = rem n s`, `s` the preperiod. -/
noncomputable def period (n : ℕ) : ℕ :=
  sInf {L : ℕ | 0 < L ∧ rem n (preperiod n + L) = rem n (preperiod n)}

/-- A270392(n): the sum of the digits d_{s+1}, ..., d_{s+L} of the periodic part of 1/n. -/
noncomputable def a (n : ℕ) : ℕ :=
  ∑ i ∈ Finset.range (period n), digit n (preperiod n + i)

/-- The OEIS comment, for every n ≥ 1: if 9 does not divide n, then 3 divides a(n). -/
def Claim : Prop :=
  ∀ n : ℕ, 0 < n → ¬ 9 ∣ n → 3 ∣ a n

/-! ### Sanity checks against the data -/

/-- Helper for the checks: if r_L = r_0 for some L > 0, the preperiod is 0. -/
theorem preperiod_eq_zero_of {n L : ℕ} (hL : 0 < L) (h : rem n (0 + L) = rem n 0) :
    preperiod n = 0 := by
  unfold preperiod
  apply Nat.eq_zero_of_le_zero
  apply Nat.sInf_le
  show ∃ L, 0 < L ∧ rem n (0 + L) = rem n 0
  exact ⟨L, hL, h⟩

/-- Helper for the checks: the period is the least `L > 0` with r_{s+L} = r_s. -/
theorem period_eq_of {n s L : ℕ} (hs : preperiod n = s) (hL : 0 < L)
    (h : rem n (s + L) = rem n s)
    (hmin : ∀ L' < L, 0 < L' → rem n (s + L') ≠ rem n s) : period n = L := by
  unfold period
  rw [hs]
  apply le_antisymm
  · apply Nat.sInf_le
    show 0 < L ∧ rem n (s + L) = rem n s
    exact ⟨hL, h⟩
  · apply le_csInf
    · exact ⟨L, show 0 < L ∧ rem n (s + L) = rem n s from ⟨hL, h⟩⟩
    · intro L' hmem
      have hmem' : 0 < L' ∧ rem n (s + L') = rem n s := hmem
      by_contra hlt
      exact hmin L' (by omega) hmem'.1 hmem'.2

/-- 1/7 = 0.(142857): a(7) = 27. -/
example : a 7 = 27 := by
  have h1 : preperiod 7 = 0 := preperiod_eq_zero_of (L := 6) (by decide) (by decide)
  have h2 : period 7 = 6 := period_eq_of h1 (by decide) (by decide) (by decide)
  unfold a
  rw [h1, h2]
  decide

/-- 1/9 = 0.(1): a(9) = 1. -/
example : a 9 = 1 := by
  have h1 : preperiod 9 = 0 := preperiod_eq_zero_of (L := 1) (by decide) (by decide)
  have h2 : period 9 = 1 := period_eq_of h1 (by decide) (by decide) (by decide)
  unfold a
  rw [h1, h2]
  decide

/-- 1/27 = 0.(037): a(27) = 10. -/
example : a 27 = 10 := by
  have h1 : preperiod 27 = 0 := preperiod_eq_zero_of (L := 3) (by decide) (by decide)
  have h2 : period 27 = 3 := period_eq_of h1 (by decide) (by decide) (by decide)
  unfold a
  rw [h1, h2]
  decide

/-- 1/6 = 0.1(6), with a preperiod of length 1: a(6) = 6. -/
example : a 6 = 6 := by
  have hr : ∀ L, rem 6 (L + 1) = 4 := by
    intro L
    induction L with
    | zero => decide
    | succ L ih => show 10 * rem 6 (L + 1) % 6 = 4; rw [ih]
  have h1 : preperiod 6 = 1 := by
    unfold preperiod
    apply le_antisymm
    · apply Nat.sInf_le
      show ∃ L, 0 < L ∧ rem 6 (1 + L) = rem 6 1
      exact ⟨1, by decide, by decide⟩
    · apply le_csInf
      · exact ⟨1, show ∃ L, 0 < L ∧ rem 6 (1 + L) = rem 6 1 from ⟨1, by decide, by decide⟩⟩
      · intro s hmem
        obtain ⟨L, hL, h⟩ : ∃ L, 0 < L ∧ rem 6 (s + L) = rem 6 s := hmem
        rcases Nat.eq_zero_or_pos s with rfl | hs
        · obtain ⟨L', rfl⟩ : ∃ L', L = L' + 1 := ⟨L - 1, by omega⟩
          rw [Nat.zero_add, hr] at h
          exact absurd h (by decide)
        · exact hs
  have h2 : period 6 = 1 := period_eq_of h1 (by decide) (by decide) (by decide)
  unfold a
  rw [h1, h2]
  decide

/-- 1/1 terminates: a(1) = 0 (every remainder and digit is 0). -/
example : a 1 = 0 := by
  unfold a
  apply Finset.sum_eq_zero
  intro i _
  have : ∀ j, rem 1 j = 0 := by
    intro j
    cases j <;> exact Nat.mod_one _
  simp [digit, this]

end MathsFactory.OeisA270392
