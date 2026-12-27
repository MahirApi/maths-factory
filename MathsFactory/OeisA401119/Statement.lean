import Mathlib

/-!
OEIS A401119, https://oeis.org/A401119 (offset 3).

"Conjecture: for even n >= 12, a(n) = 2*phi(n/2) + 1 if n == 2 (mod 4);
a(n) = 3 if n == 4 (mod 8); a(n) = 1 if n == 0 (mod 8), where phi is A000010."
-/

namespace MathsFactory.OeisA401119

/-- Count solutions in the field, including zero. -/
noncomputable def solutions (d : ℕ) {K : Type*} [Field K] (u v : K) : ℕ :=
  {x : K | (x + u) ^ d + x ^ d = v}.ncard

/-- The maximum over all nonzero steps and all targets is exactly four. -/
def FourUniform (K : Type*) [Field K] (d : ℕ) : Prop :=
  (∀ u : K, u ≠ 0 → ∀ v : K, solutions d u v ≤ 4) ∧
    ∃ u : K, u ≠ 0 ∧ ∃ v : K, solutions d u v = 4

/-- Doubling n times returns to the starting point modulo 2^n - 1. -/
def orbit (n d : ℕ) : Finset ℕ :=
  (Finset.range n).image fun i => (2 ^ i * d) % (2 ^ n - 1)

/-- Take each qualifying exponent to its entire orbit. Image removes duplicates. -/
def orbitCount (n : ℕ) (p : ℕ → Prop) [DecidablePred p] : ℕ :=
  ((((Finset.Icc 1 (2 ^ n - 2)).filter fun d => Nat.Coprime d (2 ^ n - 1)).filter p).image
    (orbit n)).card

open scoped Classical in
noncomputable def a (n : ℕ) : ℕ :=
  orbitCount n (FourUniform (GaloisField 2 n))

/- Check the counting step on the first four rows, supplying the qualifying
exponents separately because the abstract Galois field is noncomputable. -/
example : orbitCount 3 (fun _ => False) = 0 := by decide
example : orbit 4 14 = {7, 11, 13, 14} := by decide
example : orbitCount 4 (fun d => d ∈ ({7, 11, 13, 14} : Finset ℕ)) = 1 := by decide
example : orbitCount 5 (fun _ => False) = 0 := by decide
example : orbitCount 6 (fun d => d ∈ orbit 6 5 ∪ orbit 6 13 ∪ orbit 6 31) = 3 := by decide

def Claim : Prop :=
  ∀ n : ℕ, 12 ≤ n → Even n →
    (n % 4 = 2 → a n = 2 * Nat.totient (n / 2) + 1) ∧
    (n % 8 = 4 → a n = 3) ∧
    (n % 8 = 0 → a n = 1)

end MathsFactory.OeisA401119
