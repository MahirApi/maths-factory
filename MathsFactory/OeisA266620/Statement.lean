import Mathlib

/-!
# OEIS A266620: the least non-divisor of n! is the next prime (n ≠ 3)

Source: https://oeis.org/A266620 (offset 1)

* Name: "a(n) = least non-divisor of n!."
* Comment (Robert Israel, Jan 13 2016): "It appears that a(n) = A151800(n) with the
  exception of n = 3."
* A151800 (https://oeis.org/A151800): "Least prime > n (version 2 of the "next prime"
  function)."

We define both sequences literally, as the least element of the defining set
(`sInf` on `ℕ`): `a n` is the least positive integer `k` with `¬ k ∣ n!`, and
`nextPrime n` is the least prime `p` with `n < p`. Both sets are nonempty
(`n! + 1` is a non-divisor, and there are infinitely many primes), so `sInf` is
the genuine minimum.

The claim: for every `n ≥ 1` with `n ≠ 3`, `a n = nextPrime n`.
-/

namespace MathsFactory.OeisA266620

/-- A266620: the least positive integer that does not divide `n!`. -/
noncomputable def a (n : ℕ) : ℕ := sInf {k : ℕ | 0 < k ∧ ¬ k ∣ n.factorial}

/-- A151800: the least prime greater than `n`. -/
noncomputable def nextPrime (n : ℕ) : ℕ := sInf {p : ℕ | p.Prime ∧ n < p}

/-- Robert Israel's observation on A266620 (offset 1). -/
def Claim : Prop := ∀ n : ℕ, 1 ≤ n → n ≠ 3 → a n = nextPrime n

/-! ### Sanity checks of the first terms (for the reviewer) -/

lemma a_eq_of {n k : ℕ} (hk : 0 < k) (hnd : ¬ k ∣ n.factorial)
    (hlt : ∀ j, j < k → 0 < j → j ∣ n.factorial) : a n = k := by
  unfold a
  apply le_antisymm
  · exact Nat.sInf_le (show k ∈ {k : ℕ | 0 < k ∧ ¬ k ∣ n.factorial} from ⟨hk, hnd⟩)
  · apply le_csInf ⟨k, show k ∈ {k : ℕ | 0 < k ∧ ¬ k ∣ n.factorial} from ⟨hk, hnd⟩⟩
    rintro j ⟨hj, hjd⟩
    by_contra h
    exact hjd (hlt j (by omega) hj)

lemma nextPrime_eq_of {n p : ℕ} (hp : p.Prime) (hnp : n < p)
    (hlt : ∀ q, q < p → n < q → ¬ q.Prime) : nextPrime n = p := by
  unfold nextPrime
  apply le_antisymm
  · exact Nat.sInf_le (show p ∈ {p : ℕ | p.Prime ∧ n < p} from ⟨hp, hnp⟩)
  · apply le_csInf ⟨p, show p ∈ {p : ℕ | p.Prime ∧ n < p} from ⟨hp, hnp⟩⟩
    rintro q ⟨hq, hnq⟩
    by_contra h
    exact hlt q (by omega) hnq hq

-- A266620 data: 2, 3, 4, 5, 7, 7, 11, 11, 11, 11, ...
example : a 1 = 2 := a_eq_of (by norm_num) (by decide) (by decide)
example : a 2 = 3 := a_eq_of (by norm_num) (by decide) (by decide)
example : a 3 = 4 := a_eq_of (by norm_num) (by decide) (by decide)
example : a 4 = 5 := a_eq_of (by norm_num) (by decide) (by decide)
example : a 5 = 7 := a_eq_of (by norm_num) (by decide) (by decide)
example : a 6 = 7 := a_eq_of (by norm_num) (by decide) (by decide)
example : a 7 = 11 := a_eq_of (by norm_num) (by decide) (by decide)

-- A151800 data (from n = 1): 2, 3, 5, 5, 7, 7, 11, ...
example : nextPrime 1 = 2 := nextPrime_eq_of (by norm_num) (by norm_num) (by decide)
example : nextPrime 3 = 5 := nextPrime_eq_of (by norm_num) (by norm_num) (by decide)
example : nextPrime 6 = 7 := nextPrime_eq_of (by norm_num) (by norm_num) (by decide)
example : nextPrime 7 = 11 := nextPrime_eq_of (by norm_num) (by norm_num) (by decide)

end MathsFactory.OeisA266620
