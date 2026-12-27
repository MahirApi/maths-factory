import MathsFactory.Erdos677.Statement

/-! Necessary conditions for disjoint blocks to have the same LCM. -/

namespace MathsFactory.Erdos677

open Finset

/-- The sieve used in the bounded search. -/
theorem ne_of_later_prime {m n k p : ℕ} (h : n + k ≤ m)
    (hp : p.Prime) (hlo : m < p) (hhi : p ≤ m + k) :
    lcmInterval m k ≠ lcmInterval n k := by
  intro he
  have hdiv : p ∣ lcmInterval m k :=
    Finset.dvd_lcm (f := id) (Finset.mem_Ioc.mpr ⟨hlo, hhi⟩)
  rw [he] at hdiv
  have hprod := hdiv.trans (Finset.lcm_dvd_prod (Ioc n (n + k)) id)
  have extract (s : Finset ℕ) (hs : p ∣ s.prod id) : ∃ x ∈ s, p ∣ x := by
    induction s using Finset.induction_on with
    | empty => exact (hp.not_dvd_one (by simpa using hs)).elim
    | @insert a s ha ih =>
      rw [prod_insert ha] at hs
      rcases hp.dvd_mul.mp hs with h | h
      · exact ⟨a, mem_insert_self _ _, h⟩
      · obtain ⟨x, hx, hd⟩ := ih h
        exact ⟨x, mem_insert_of_mem hx, hd⟩
  obtain ⟨x, hx, hd⟩ := extract _ hprod
  rw [mem_Ioc] at hx
  have : p ≤ x := Nat.le_of_dvd (by omega : 0 < x) hd
  omega

/-- Divisibility by a positive LCM can be transferred through the pairwise gcds. -/
private theorem via_gcd {a b u k : ℕ} (h : a ∣ lcmInterval u k)
    (hg : ∀ x : ℕ, u < x → x ≤ u + k → a.gcd x ∣ b) : a ∣ b := by
  have hne : lcmInterval u k ≠ 0 := by
    apply Finset.lcm_ne_zero_iff.mpr
    intro x hx
    rw [mem_Ioc] at hx
    change x ≠ 0
    omega
  obtain ⟨c, hc⟩ := h
  rw [mul_comm] at hc
  have hcpos : 0 < c := Nat.pos_of_ne_zero fun he => hne (by simp [hc, he])
  apply Nat.dvd_of_mul_dvd_mul_left hcpos
  rw [← hc]
  apply Finset.lcm_dvd
  intro x hx
  have hxL : x ∣ lcmInterval u k := Finset.dvd_lcm (f := id) hx
  rw [hc] at hxL
  rw [mem_Ioc] at hx
  have hd : x ∣ c * a.gcd x := by
    rw [← Nat.gcd_mul_left]
    exact Nat.dvd_gcd hxL (dvd_mul_left x c)
  exact hd.trans (Nat.mul_dvd_mul_left c (hg x hx.1 hx.2))

private theorem reflect_high {y n k : ℕ} (h : n + k < y) (hd : y ∣ lcmInterval n k) :
    y ∣ lcmInterval (y - n - k - 1) k := by
  apply via_gcd hd
  intro x h₁ h₂
  have mem : y - x ∈ Ioc (y - n - k - 1) (y - n - k - 1 + k) :=
    mem_Ioc.mpr (by omega)
  exact (Nat.dvd_sub (Nat.gcd_dvd_left y x) (Nat.gcd_dvd_right y x)).trans
    (Finset.dvd_lcm (f := id) mem)

private theorem translate_low {x m k : ℕ} (h : x ≤ m) :
    x ∣ lcmInterval m k ↔ x ∣ lcmInterval (m - x) k := by
  constructor
  · intro hd
    apply via_gcd hd
    intro y h₁ h₂
    have mem : y - x ∈ Ioc (m - x) (m - x + k) := mem_Ioc.mpr (by omega)
    exact (Nat.dvd_sub (Nat.gcd_dvd_right x y) (Nat.gcd_dvd_left x y)).trans
      (Finset.dvd_lcm (f := id) mem)
  · intro hd
    apply via_gcd hd
    intro z h₁ h₂
    have mem : x + z ∈ Ioc m (m + k) := mem_Ioc.mpr (by omega)
    exact (dvd_add (Nat.gcd_dvd_left x z) (Nat.gcd_dvd_right x z)).trans
      (Finset.dvd_lcm (f := id) mem)

/-- Pair the earlier block in reverse order with the later block in forward order.
Both entries in each pair must divide one LCM determined solely by the gap, length
and pair index. Together these divisibilities also suffice. -/
theorem gap_iff {m n k : ℕ} (h : n + k ≤ m) :
    lcmInterval m k = lcmInterval n k ↔
    ∀ t < k, n + k - t ∣ lcmInterval (m - n - k + t) k ∧
      m + 1 + t ∣ lcmInterval (m - n - k + t) k := by
  constructor
  · intro he t ht
    constructor
    · have hd : n + k - t ∣ lcmInterval m k := by
        rw [he]
        exact Finset.dvd_lcm (f := id) (mem_Ioc.mpr (by omega))
      rw [show m - n - k + t = m - (n + k - t) by omega]
      exact (translate_low (by omega)).mp hd
    · have hd : m + 1 + t ∣ lcmInterval n k := by
        rw [← he]
        exact Finset.dvd_lcm (f := id) (mem_Ioc.mpr (by omega))
      rw [show m - n - k + t = m + 1 + t - n - k - 1 by omega]
      exact reflect_high (by omega) hd
  · intro H
    apply Nat.dvd_antisymm
    · apply Finset.lcm_dvd
      intro y hy
      rw [mem_Ioc] at hy
      have hd := (H (y - m - 1) (by omega)).2
      rw [show m + 1 + (y - m - 1) = y by omega] at hd
      have hd' := reflect_high (by omega) hd
      rw [show y - (m - n - k + (y - m - 1)) - k - 1 = n by omega] at hd'
      exact hd'
    · apply Finset.lcm_dvd
      intro x hx
      rw [mem_Ioc] at hx
      have hd := (H (n + k - x) (by omega)).1
      rw [show n + k - (n + k - x) = x by omega,
          show m - n - k + (n + k - x) = m - x by omega] at hd
      exact (translate_low (by omega : x ≤ m)).mpr hd

/-- Each pair gives a quadratic divisibility condition with a right-hand
side depending only on the gap, length and index. -/
theorem gap_pair_dvd {m n k t : ℕ} (h : n + k ≤ m)
    (he : lcmInterval m k = lcmInterval n k) (ht : t < k) :
    (n + k - t) * (m + 1 + t) ∣
      (m - n - k + 1 + 2 * t) * lcmInterval (m - n - k + t) k := by
  obtain ⟨hx, hy⟩ := (gap_iff h).mp he t ht
  rw [show m - n - k + 1 + 2 * t = (m + 1 + t) - (n + k - t) by omega,
      Nat.sub_mul (m + 1 + t) (n + k - t)]
  apply Nat.dvd_sub
  · rw [Nat.mul_comm (n + k - t)]
    exact Nat.mul_dvd_mul_left _ hx
  · exact Nat.mul_dvd_mul_left _ hy

end MathsFactory.Erdos677
