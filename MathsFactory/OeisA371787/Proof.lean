import Mathlib
import MathsFactory.OeisA371787.Statement

/-!
# Proof of Bala's formula for OEIS A371787

Write `S M n = ∑_{j ≤ n/2} (-1)^j C(M-j, n-2j)`, so `a n = S (5n) n`.

* `S M 0 = 1`, `S M 1 = M`, and peeling off `j = 0` gives `S M (n+2) = C(M, n+2) - S (M-1) n`.
* From these three facts, `S` satisfies Pascal's rule `S (N+1) (n+1) = S N (n+1) + S N n`
  whenever `n ≤ N` (two-step induction on `n`).
* Hence `S (N+2) (n+1) = S N n + C(N+1, n+1)` for `n ≤ N`, and by induction on `n`,
  `S (m+2n) n = ∑_{k ≤ n} C(m+2k-1, k)` for every `m`. Take `m = 3n`.
-/

namespace MathsFactory.OeisA371787

open Finset

/-- `S M n = ∑_{j ≤ n/2} (-1)^j C(M-j, n-2j)`. -/
def S (M n : ℕ) : ℤ :=
  ∑ j ∈ range (n / 2 + 1), (-1 : ℤ) ^ j * ((M - j).choose (n - 2 * j) : ℤ)

lemma S_zero (M : ℕ) : S M 0 = 1 := by
  simp [S]

lemma S_one (M : ℕ) : S M 1 = M := by
  simp [S]

lemma S_add_two (M n : ℕ) : S M (n + 2) = (M.choose (n + 2) : ℤ) - S (M - 1) n := by
  unfold S
  have h : (n + 2) / 2 + 1 = (n / 2 + 1) + 1 := by omega
  rw [h, sum_range_succ']
  have key : ∀ i ∈ range (n / 2 + 1),
      (-1 : ℤ) ^ (i + 1) * ((M - (i + 1)).choose (n + 2 - 2 * (i + 1)) : ℤ)
        = -((-1 : ℤ) ^ i * ((M - 1 - i).choose (n - 2 * i) : ℤ)) := by
    intro i _
    rw [show M - (i + 1) = M - 1 - i by omega, show n + 2 - 2 * (i + 1) = n - 2 * i by omega,
      pow_succ]
    ring
  rw [sum_congr rfl key, sum_neg_distrib]
  simp
  ring

lemma S_pascal : ∀ n N : ℕ, n ≤ N → S (N + 1) (n + 1) = S N (n + 1) + S N n
  | 0, N, _ => by
      rw [S_one, S_one, S_zero]
      push_cast
      ring
  | 1, N, _ => by
      have e1 : S (N + 1) (0 + 2) = ((N + 1).choose (0 + 2) : ℤ) - S (N + 1 - 1) 0 :=
        S_add_two _ _
      have e2 : S N (0 + 2) = (N.choose (0 + 2) : ℤ) - S (N - 1) 0 := S_add_two _ _
      have pas : (N + 1).choose (1 + 1) = N.choose 1 + N.choose (1 + 1) :=
        Nat.choose_succ_succ N 1
      simp only [Nat.zero_add, Nat.add_sub_cancel, S_zero] at e1 e2
      simp only [Nat.reduceAdd, Nat.choose_one_right] at pas
      show S (N + 1) 2 = S N 2 + S N 1
      rw [e1, e2, S_one, pas]
      push_cast
      ring
  | n + 2, N, h => by
      have ih := S_pascal n (N - 1) (by omega)
      rw [show N - 1 + 1 = N by omega] at ih
      have e1 : S (N + 1) (n + 1 + 2) = ((N + 1).choose (n + 1 + 2) : ℤ) - S (N + 1 - 1) (n + 1) :=
        S_add_two _ _
      have e2 : S N (n + 1 + 2) = (N.choose (n + 1 + 2) : ℤ) - S (N - 1) (n + 1) := S_add_two _ _
      have e3 : S N (n + 2) = (N.choose (n + 2) : ℤ) - S (N - 1) n := S_add_two _ _
      have pas : (N + 1).choose (n + 2 + 1) = N.choose (n + 2) + N.choose (n + 2 + 1) :=
        Nat.choose_succ_succ N (n + 2)
      rw [Nat.add_sub_cancel] at e1
      rw [show n + 1 + 2 = n + 2 + 1 by ring] at e1 e2
      have pas' : ((N + 1).choose (n + 2 + 1) : ℤ) = N.choose (n + 2) + N.choose (n + 2 + 1) := by
        exact_mod_cast pas
      rw [e1, e2, e3, pas', ih]
      ring

lemma S_step (N n : ℕ) (h : n ≤ N) :
    S (N + 2) (n + 1) = S N n + ((N + 1).choose (n + 1) : ℤ) := by
  cases n with
  | zero =>
      rw [S_one, S_zero]
      simp
      ring
  | succ k =>
      have p1 : S (N + 1 + 1) (k + 1 + 1) = S (N + 1) (k + 1 + 1) + S (N + 1) (k + 1) :=
        S_pascal (k + 1) (N + 1) (by omega)
      have p2 : S (N + 1) (k + 1) = S N (k + 1) + S N k := S_pascal k N (by omega)
      have r : S (N + 1) (k + 2) = ((N + 1).choose (k + 2) : ℤ) - S (N + 1 - 1) k :=
        S_add_two _ _
      rw [Nat.add_sub_cancel] at r
      show S (N + 1 + 1) (k + 1 + 1) = S N (k + 1) + ((N + 1).choose (k + 1 + 1) : ℤ)
      rw [p1, p2]
      rw [show k + 1 + 1 = k + 2 by ring, r]
      ring

lemma S_main (m : ℕ) :
    ∀ n : ℕ, S (m + 2 * n) n = ∑ k ∈ range (n + 1), ((m + 2 * k - 1).choose k : ℤ)
  | 0 => by simp [S_zero]
  | n + 1 => by
      rw [sum_range_succ, ← S_main m n]
      rw [show m + 2 * (n + 1) = m + 2 * n + 2 by ring,
        show m + 2 * n + 2 - 1 = m + 2 * n + 1 by omega]
      exact S_step _ _ (by omega)

theorem proof : Claim := by
  intro n
  have h := S_main (3 * n) n
  rw [show 3 * n + 2 * n = 5 * n by ring] at h
  exact h

end MathsFactory.OeisA371787
