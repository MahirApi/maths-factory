import MathsFactory.OeisA401106.Statement

/-!
Answer to the Question of A401106: yes, every odd composite c has a partner.

Let c be an odd composite and m = c + 3, so 2^m >= c + 3. Then r = 2^m - c is odd and at least
3, so its least prime factor p is an odd prime. Put d = 2^(m+p-1) - c. By Fermat's little
theorem 2^(p-1) ≡ 1 (mod p), so d + c = 2^m * 2^(p-1) ≡ 2^m = r + c (mod p), hence p divides d.
As p - 1 >= 2, d + c >= 4 * 2^m, so d > r >= p (d is a proper multiple of p, hence composite)
and d > c. Finally d is odd because d + c is even and c is odd, and c + d = 2^(m+p-1).
-/

namespace MathsFactory.OeisA401106

theorem proof : Claim := by
  intro c ⟨hc, hc1, hcp⟩
  -- a number whose sum with `c` is a positive power of 2 is odd
  have parity : ∀ x e : ℕ, x + c = 2 ^ e → e ≠ 0 → Odd x := by
    intro x e hx he
    have hev : Even (x + c) := by rw [hx]; exact Nat.even_pow.mpr ⟨even_two, he⟩
    rcases Nat.even_or_odd x with h | h
    · exact absurd ((Nat.even_add.mp hev).mp h) (Nat.not_even_iff_odd.mpr hc)
    · exact h
  obtain ⟨m, hm⟩ : ∃ m, m = c + 3 := ⟨_, rfl⟩
  have hA : c + 3 < 2 ^ m := by rw [hm]; exact Nat.lt_two_pow_self
  set r := 2 ^ m - c with hr
  have hrc : r + c = 2 ^ m := by omega
  have hrodd : Odd r := parity r m hrc (by omega)
  -- the least prime factor `p` of `r` is an odd prime
  set p := r.minFac with hpdef
  have hp : p.Prime := Nat.minFac_prime (by omega)
  have hpr : p ∣ r := Nat.minFac_dvd r
  have hple : p ≤ r := Nat.minFac_le (by omega)
  have hp2 : p ≠ 2 := by
    intro h
    rw [h] at hpr
    have := Nat.odd_iff.mp hrodd
    omega
  have hp3 : 3 ≤ p := by have := hp.two_le; omega
  -- Fermat's little theorem
  have hF : 2 ^ (p - 1) ≡ 1 [MOD p] := by
    have hcop : Nat.Coprime 2 p := (Nat.coprime_primes Nat.prime_two hp).mpr (Ne.symm hp2)
    have := Nat.ModEq.pow_totient hcop
    rwa [Nat.totient_prime hp] at this
  have h4 : 2 ^ 2 ≤ 2 ^ (p - 1) := Nat.pow_le_pow_right (by norm_num) (by omega)
  have hbig : 4 * 2 ^ m ≤ 2 ^ (m + (p - 1)) := by
    rw [pow_add 2 m (p - 1), mul_comm 4]
    exact Nat.mul_le_mul_left _ (by simpa using h4)
  set d := 2 ^ (m + (p - 1)) - c with hd
  have hdc : d + c = 2 ^ (m + (p - 1)) := by omega
  -- `p` divides `d`
  have hmod : d + c ≡ r + c [MOD p] := by
    rw [hdc, hrc, pow_add 2 m (p - 1)]
    have := Nat.ModEq.mul_left (2 ^ m) hF
    rwa [mul_one] at this
  have hpd : p ∣ d := by
    have h1 : d ≡ r [MOD p] := Nat.ModEq.add_right_cancel' c hmod
    have h2 : r ≡ 0 [MOD p] := Nat.modEq_zero_iff_dvd.mpr hpr
    exact Nat.modEq_zero_iff_dvd.mp (h1.trans h2)
  have hrd : r < d := by omega
  have hcd : c < d := by omega
  refine ⟨d, m + (p - 1), ⟨parity d _ hdc (by omega), by omega, ?_⟩, by omega, by omega⟩
  intro hdp
  rcases hdp.eq_one_or_self_of_dvd p hpd with h | h
  · exact hp.one_lt.ne' h
  · omega

end MathsFactory.OeisA401106
