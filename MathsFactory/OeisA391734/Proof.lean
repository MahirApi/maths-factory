import Mathlib
import MathsFactory.OeisA391734.Statement

/-!
# OEIS A391734: proof of Karttunen's formula a(n) = A245458(n) - 2 for n ≥ 3

Let `p = prime(n)` and `Q = A002110(n-1)` (the product of the primes below `p`), so
`prime(n)# = Q * p`. Every prime below `p` is at most `p - 2` (for `n ≥ 3` both are odd), so
`Q ∣ (p-2)!`; Wilson's theorem gives `(p-2)! ≡ 1 (mod p)`. With `k = A079276(n) < p` we have
`Q * k ≡ 1 (mod p)` and `Q * k ≡ 0 (mod Q)`, so by the Chinese remainder theorem
`(p-2)! ≡ Q * k (mod Q * p)`. Since `Q * k + 2 ≤ Q * (p - 1) + 2 < Q * p` (as `Q ≥ 6`),
`((p-2)! + 2) mod (Q * p) = Q * k + 2`.
-/

namespace MathsFactory.OeisA391734

open Nat

theorem proof : Claim := by
  intro n hn
  obtain ⟨m, rfl⟩ : ∃ m, n = m + 1 := ⟨n - 1, by omega⟩
  have hm : 2 ≤ m := by omega
  have hmono : StrictMono (Nat.nth Nat.Prime) := Nat.nth_strictMono Nat.infinite_setOfPred_prime
  -- name the prime p = prime(m+1) and the primorial Q = A002110 m
  obtain ⟨p, hp⟩ : ∃ p, Nat.nth Nat.Prime m = p := ⟨_, rfl⟩
  have hpm : prime (m + 1) = p := by simp [prime, hp]
  have hA : A002110 (m + 1) = A002110 m * p := by
    simp [A002110, Finset.prod_range_succ, hp]
  obtain ⟨Q, hQ⟩ : ∃ Q, A002110 m = Q := ⟨_, rfl⟩
  unfold A002110 at hQ
  have hpP : p.Prime := hp ▸ Nat.prime_nth_prime m
  have hp3 : 3 < p := by
    have := hmono (show 1 < m by omega)
    simpa [hp] using this
  -- Q is coprime to p
  have hcop : Nat.Coprime Q p := by
    rw [← hQ]
    apply Nat.Coprime.prod_left
    intro i hi
    rw [Finset.mem_range] at hi
    exact (Nat.coprime_primes (Nat.prime_nth_prime i) hpP).mpr (hp ▸ (hmono hi).ne)
  -- Q divides (p - 2)!
  have hdvd : Q ∣ (p - 2)! := by
    have key : ∀ j, j ≤ m → (∏ i ∈ Finset.range j, Nat.nth Nat.Prime i) ∣ (p - 2)! := by
      intro j
      induction j with
      | zero => intro _; simp
      | succ j ih =>
        intro hj
        rw [Finset.prod_range_succ]
        have hq : (Nat.nth Nat.Prime j).Prime := Nat.prime_nth_prime j
        have hjm : Nat.nth Nat.Prime j < p := hp ▸ hmono (by omega)
        have hle : Nat.nth Nat.Prime j ≤ p - 2 := by
          rcases Nat.eq_zero_or_pos j with h0 | hpos
          · subst h0
            simp only [Nat.nth_prime_zero_eq_two]
            omega
          · have h1 : 3 ≤ Nat.nth Nat.Prime j := by
              have := hmono.monotone (show 1 ≤ j by omega)
              simpa using this
            have hqodd := hq.odd_of_ne_two (by omega)
            have hpodd := hpP.odd_of_ne_two (by omega)
            rw [Nat.odd_iff] at hqodd hpodd
            omega
        apply Nat.Coprime.mul_dvd_of_dvd_of_dvd
        · apply Nat.Coprime.prod_left
          intro i hi
          rw [Finset.mem_range] at hi
          exact (Nat.coprime_primes (Nat.prime_nth_prime i) hq).mpr (hmono hi).ne
        · exact ih (by omega)
        · exact Nat.dvd_factorial hq.pos hle
    rw [← hQ]
    exact key m le_rfl
  -- Q ≥ 6
  have h2 : 2 ∣ Q := by
    rw [← hQ]
    have := Finset.dvd_prod_of_mem (fun i => Nat.nth Nat.Prime i)
      (show 0 ∈ Finset.range m by simp; omega)
    simpa using this
  have h3 : 3 ∣ Q := by
    rw [← hQ]
    have := Finset.dvd_prod_of_mem (fun i => Nat.nth Nat.Prime i)
      (show 1 ∈ Finset.range m by simp; omega)
    simpa using this
  have hQpos : 0 < Q := by
    rw [← hQ]
    exact Finset.prod_pos (fun i _ => (Nat.prime_nth_prime i).pos)
  -- rewrite the goal in terms of p, Q
  unfold A391734 A079276 A245458
  rw [Nat.add_sub_cancel, hA, hpm]
  have hQ' : A002110 m = Q := hQ
  rw [hQ']
  have : Fact p.Prime := ⟨hpP⟩
  obtain ⟨k, hk⟩ : ∃ k, ((Q : ZMod p)⁻¹).val = k := ⟨_, rfl⟩
  rw [hk]
  have hklt : k < p := hk ▸ ZMod.val_lt _
  have hQk : ((Q * k : ℕ) : ZMod p) = 1 := by
    rw [Nat.cast_mul, ← hk, ZMod.natCast_zmod_val]
    exact ZMod.coe_mul_inv_eq_one Q hcop
  -- Wilson: (p - 2)! ≡ 1 (mod p)
  have hW : (((p - 2)! : ℕ) : ZMod p) = 1 := by
    have hw := ZMod.wilsons_lemma (p := p)
    have he : p - 1 = (p - 2) + 1 := by omega
    rw [he, Nat.factorial_succ, Nat.cast_mul] at hw
    have hc : ((p - 2 + 1 : ℕ) : ZMod p) = -1 := by
      have hpp : p - 2 + 1 + 1 = p := by omega
      have hz : ((p - 2 + 1 + 1 : ℕ) : ZMod p) = 0 := by rw [hpp, ZMod.natCast_self]
      rw [eq_neg_iff_add_eq_zero]
      rw [Nat.cast_add (p - 2 + 1) 1, Nat.cast_one] at hz
      exact hz
    rw [hc] at hw
    simpa using hw
  have hmodp : (p - 2)! ≡ Q * k [MOD p] :=
    (ZMod.natCast_eq_natCast_iff _ _ _).mp (hW.trans hQk.symm)
  have hmodQ : (p - 2)! ≡ Q * k [MOD Q] :=
    (Nat.modEq_zero_iff_dvd.mpr hdvd).trans
      (Nat.modEq_zero_iff_dvd.mpr (dvd_mul_right Q k)).symm
  have hcrt : (p - 2)! ≡ Q * k [MOD Q * p] :=
    (Nat.modEq_and_modEq_iff_modEq_mul hcop).mp ⟨hmodQ, hmodp⟩
  have hlt : Q * k + 2 < Q * p := by
    have := Nat.mul_le_mul_left Q (show k + 1 ≤ p by omega)
    rw [Nat.mul_add, Nat.mul_one] at this
    omega
  have hfin : ((p - 2)! + 2) % (Q * p) = (Q * k + 2) % (Q * p) := Nat.ModEq.add_right 2 hcrt
  rw [hfin, Nat.mod_eq_of_lt hlt]
  omega

end MathsFactory.OeisA391734
