import Mathlib

/-!
# mo-516513: are odd primitive abundant numbers quasi practical?

Source: G. Melfi, MathOverflow question 516513 (2026-10-29),
https://mathoverflow.net/questions/516513/are-odd-primitive-abundant-numbers-quasi-practical

Quoted question: "If $n$ is an odd primitive abundant number (i.e., not a multiple of other
abundant numbers), is it true that $(n+1)/2$ is a sum of distinct divisors of $n$?"

Formalisation choices (kept literal):
* abundant means `σ(n) > 2n`, with `σ(n)` the sum of all positive divisors of `n`;
* primitive follows the source's gloss "not a multiple of other abundant numbers": every abundant
  `m` dividing `n` equals `n` (so a perfect proper divisor is allowed, exactly as in the source);
* "a sum of distinct divisors" is a finite set of divisors of `n` with that sum.
For odd `n`, `(n + 1) / 2` is exact natural-number division.

Note for the reviewer: for odd `n` this "no abundant proper divisor" reading differs from
"all proper divisors deficient" only if an odd perfect number `P` exists. In that case `p * P`
for any prime `p > 4P` would be primitive abundant in the source's sense and would fail the
claim (see problems/mo-516513/notes/claude.md), so `Claim` implies that no odd perfect number
exists. We keep the source's literal wording.
-/

namespace MathsFactory.Mo516513

/-- `n` is abundant: the sum of its divisors exceeds `2n`. -/
def IsAbundant (n : ℕ) : Prop := 2 * n < ∑ d ∈ n.divisors, d

/-- `n` is primitive abundant: abundant and not a multiple of any other abundant number. -/
def IsPrimitiveAbundant (n : ℕ) : Prop :=
  IsAbundant n ∧ ∀ m : ℕ, IsAbundant m → m ∣ n → m = n

/-- Melfi's question, as a claim: for every odd primitive abundant `n`, `(n + 1) / 2` is a sum
of distinct divisors of `n`. -/
def Claim : Prop :=
  ∀ n : ℕ, Odd n → IsPrimitiveAbundant n →
    ∃ s : Finset ℕ, s ⊆ n.divisors ∧ ∑ d ∈ s, d = (n + 1) / 2

/-! Sanity checks on the smallest odd abundant number, 945 = 3^3 * 5 * 7 (OEIS A006038(1)). -/

theorem divisors_945 : (945 : ℕ).divisors =
    {1, 3, 5, 7, 9, 15, 21, 27, 35, 45, 63, 105, 135, 189, 315, 945} := by
  simp only [Nat.divisors_ofNat]

/-- σ(945) = 1920 > 1890. -/
theorem isAbundant_945 : IsAbundant 945 := by
  unfold IsAbundant
  rw [divisors_945]
  decide

/-- 945 is primitive abundant: no proper divisor of 945 is abundant. -/
example : IsPrimitiveAbundant 945 := by
  refine ⟨isAbundant_945, fun m hm hd => ?_⟩
  have hmem : m ∈ (945 : ℕ).divisors := Nat.mem_divisors.2 ⟨hd, by norm_num⟩
  rw [divisors_945] at hmem
  simp only [Finset.mem_insert, Finset.mem_singleton] at hmem
  rcases hmem with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl |
    rfl | rfl | rfl | rfl
  all_goals first
    | rfl
    | (exfalso; revert hm; simp only [IsAbundant, Nat.divisors_ofNat]; decide)

/-- 945 divides 2835 = 3 * 945 and is abundant, so 2835 is not primitive. -/
example : ¬ IsPrimitiveAbundant 2835 := by
  rintro ⟨-, h⟩
  have := h 945 isAbundant_945 (by norm_num)
  omega

/-- The claim holds for 945: 473 = 315 + 105 + 45 + 7 + 1. -/
example : ∃ s : Finset ℕ, s ⊆ (945 : ℕ).divisors ∧ ∑ d ∈ s, d = (945 + 1) / 2 :=
  ⟨{315, 105, 45, 7, 1}, by rw [divisors_945]; decide, by decide⟩

end MathsFactory.Mo516513
