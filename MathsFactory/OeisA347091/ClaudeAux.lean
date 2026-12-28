import Mathlib
import MathsFactory.OeisA347091.Statement

/-!
# OEIS A347091: helper lemmas (claude)

Plan. `F = sig * SqI` (sigma times the indicator of nonzero squares) equals A332844. The closed
form `G` of its Dirichlet inverse is multiplicative with
`G(p) = -(p+1), G(p^2) = p-1, G(p^3) = p+1, G(p^4) = -p, G(p^e) = 0 (e ≥ 5)`.
We show `F * G = 1` via `G = Gs * T`, `sig * Gs = 1`, `SqI * T = 1` (all on prime powers),
then that the recursion `A347090` equals `G`, and finally compare `|G n|` with `F n`.
-/

namespace MathsFactory.OeisA347091.ClaudeAux

open ArithmeticFunction Finset

/-! ## General tools -/

/-- A multiplicative function given by its values `c p e` on prime powers. -/
def ofPP (c : ℕ → ℕ → ℤ) : ArithmeticFunction ℤ :=
  ⟨fun n => if n = 0 then 0 else n.factorization.prod c, by simp⟩

lemma ofPP_apply (c : ℕ → ℕ → ℤ) {n : ℕ} (hn : n ≠ 0) : ofPP c n = n.factorization.prod c := by
  show (if n = 0 then 0 else n.factorization.prod c) = _
  rw [if_neg hn]

lemma isMultiplicative_ofPP (c : ℕ → ℕ → ℤ) : IsMultiplicative (ofPP c) := by
  rw [IsMultiplicative.iff_ne_zero]
  refine ⟨?_, fun {m n} hm hn hmn => ?_⟩
  · rw [ofPP_apply c one_ne_zero, Nat.factorization_one, Finsupp.prod_zero_index]
  · rw [ofPP_apply c (mul_ne_zero hm hn), ofPP_apply c hm, ofPP_apply c hn,
      Nat.factorization_mul_of_coprime hmn,
      Finsupp.prod_add_index_of_disjoint (by
        rw [Nat.support_factorization, Nat.support_factorization]
        exact hmn.disjoint_primeFactors)]

lemma ofPP_prime_pow (c : ℕ → ℕ → ℤ) (hc : ∀ p, c p 0 = 1) {p : ℕ} (hp : p.Prime) (k : ℕ) :
    ofPP c (p ^ k) = c p k := by
  rw [ofPP_apply c (pow_ne_zero _ hp.ne_zero), hp.factorization_pow,
    Finsupp.prod_single_index (hc p)]

lemma pp_ne_one {p : ℕ} (hp : p.Prime) (k : ℕ) (hk : k ≠ 0) : p ^ k ≠ 1 := by
  intro h
  have h1 : (1 : ℤ) < p := by exact_mod_cast hp.one_lt
  have h2 : (1 : ℤ) < (p : ℤ) ^ k := one_lt_pow₀ h1 hk
  have h3 : (p : ℤ) ^ k = 1 := by exact_mod_cast h
  linarith

/-- Dirichlet convolution at a prime power. -/
lemma mul_prime_pow (f g : ArithmeticFunction ℤ) {p : ℕ} (hp : p.Prime) (k : ℕ) :
    (f * g) (p ^ k) = ∑ i ∈ range (k + 1), f (p ^ i) * g (p ^ (k - i)) := by
  rw [ArithmeticFunction.mul_apply, Nat.sum_divisorsAntidiagonal (fun a b => f a * g b),
    Nat.sum_divisors_prime_pow hp]
  refine sum_congr rfl fun i hi => ?_
  rw [Nat.pow_div (Nat.lt_succ_iff.mp (mem_range.mp hi)) hp.pos]

/-! ## Squares -/

/-- Indicator of the nonzero squares. -/
def SqI : ArithmeticFunction ℤ :=
  ⟨fun n => if n ≠ 0 ∧ IsSquare n then 1 else 0, by simp⟩

lemma SqI_apply (n : ℕ) : SqI n = if n ≠ 0 ∧ IsSquare n then 1 else 0 := rfl

lemma isSquare_of_coprime_mul {m n : ℕ} (h : Nat.Coprime m n) (hs : IsSquare (m * n)) :
    IsSquare m := by
  obtain ⟨r, hr⟩ := hs
  have hu : IsUnit (gcd m n) := by
    rw [Nat.isUnit_iff]
    exact h
  obtain ⟨d, hd⟩ := exists_eq_pow_of_mul_eq_pow (k := 2) (c := r) hu (by rw [hr]; ring)
  exact ⟨d, by rw [hd, sq]⟩

lemma isMultiplicative_SqI : IsMultiplicative SqI := by
  rw [IsMultiplicative.iff_ne_zero]
  refine ⟨by simp [SqI_apply], fun {m n} hm hn hmn => ?_⟩
  have hmn0 : m * n ≠ 0 := mul_ne_zero hm hn
  by_cases h1 : IsSquare m <;> by_cases h2 : IsSquare n
  · simp [SqI_apply, hm, hn, hmn0, h1, h2, h1.mul h2]
  · have h3 : ¬ IsSquare (m * n) := fun h =>
      h2 (isSquare_of_coprime_mul hmn.symm (by rwa [mul_comm]))
    simp [SqI_apply, hm, hn, hmn0, h1, h2, h3]
  · have h3 : ¬ IsSquare (m * n) := fun h => h1 (isSquare_of_coprime_mul hmn h)
    simp [SqI_apply, hm, hn, hmn0, h1, h2, h3]
  · have h3 : ¬ IsSquare (m * n) := fun h => h1 (isSquare_of_coprime_mul hmn h)
    simp [SqI_apply, hm, hn, hmn0, h1, h2, h3]

lemma isSquare_prime_pow {p : ℕ} (hp : p.Prime) (j : ℕ) : IsSquare (p ^ j) ↔ Even j := by
  constructor
  · rintro ⟨r, hr⟩
    have hdvd : r ∣ p ^ j := ⟨r, hr⟩
    obtain ⟨i, -, rfl⟩ := (Nat.dvd_prime_pow hp).1 hdvd
    rw [← pow_add] at hr
    exact ⟨i, Nat.pow_right_injective hp.two_le hr⟩
  · intro h
    exact h.isSquare_pow p

lemma SqI_prime_pow {p : ℕ} (hp : p.Prime) (j : ℕ) :
    SqI (p ^ j) = if Even j then 1 else 0 := by
  have h0 : p ^ j ≠ 0 := pow_ne_zero _ hp.ne_zero
  rw [SqI_apply]
  by_cases he : Even j
  · rw [if_pos ⟨h0, (isSquare_prime_pow hp j).2 he⟩, if_pos he]
  · rw [if_neg (fun h => he ((isSquare_prime_pow hp j).1 h.2)), if_neg he]

lemma SqI_prime {p : ℕ} (hp : p.Prime) : SqI p = 0 := by
  have h := SqI_prime_pow hp 1
  rw [pow_one] at h
  rw [h, if_neg Nat.not_even_one]

/-! ## sigma -/

/-- `sigma 1` as an integer-valued arithmetic function. -/
def sig : ArithmeticFunction ℤ := ((sigma 1 : ArithmeticFunction ℕ) : ArithmeticFunction ℤ)

lemma sig_apply (n : ℕ) : sig n = ((sigma 1 n : ℕ) : ℤ) := rfl

lemma isMultiplicative_sig : IsMultiplicative sig := isMultiplicative_sigma.natCast

lemma sig_prime_pow {p : ℕ} (hp : p.Prime) (i : ℕ) :
    sig (p ^ i) = ∑ x ∈ range (i + 1), (p : ℤ) ^ x := by
  simp [sig_apply, sigma_one_apply_prime_pow hp]

lemma sig_succ {p : ℕ} (hp : p.Prime) (i : ℕ) :
    sig (p ^ (i + 1)) = sig (p ^ i) + (p : ℤ) ^ (i + 1) := by
  rw [sig_prime_pow hp, sig_prime_pow hp, sum_range_succ _ (i + 1)]

lemma sig_prime {p : ℕ} (hp : p.Prime) : sig p = (p : ℤ) + 1 := by
  have h := sig_succ hp 0
  simp only [zero_add, pow_one, pow_zero, isMultiplicative_sig.map_one] at h
  linarith

lemma sigma_ge (n : ℕ) (hn : 2 ≤ n) : n + 1 ≤ sigma 1 n := by
  rw [sigma_one_apply, Nat.sum_divisors_eq_sum_properDivisors_add_self]
  have h1 : 1 ∈ n.properDivisors := Nat.one_mem_properDivisors_iff_one_lt.mpr (by omega)
  have : 1 ≤ ∑ i ∈ n.properDivisors, i :=
    Finset.single_le_sum (f := fun i => i) (fun _ _ => Nat.zero_le _) h1
  omega

/-! ## F = A332844 -/

def F : ArithmeticFunction ℤ := sig * SqI

lemma isMultiplicative_F : IsMultiplicative F := isMultiplicative_sig.mul isMultiplicative_SqI

lemma F_eq (n : ℕ) : F n = A332844 n := by
  rw [F, ArithmeticFunction.mul_apply, Nat.sum_divisorsAntidiagonal (fun a b => sig a * SqI b),
    A332844]
  refine sum_congr rfl fun d hd => ?_
  have hnd : n / d ≠ 0 :=
    (Nat.div_pos (Nat.divisor_le hd) (Nat.pos_of_mem_divisors hd)).ne'
  show sig d * SqI (n / d) = _
  rw [sig_apply, SqI_apply]
  simp only [ne_eq, hnd, not_false_eq_true, true_and]
  split_ifs <;> simp

lemma F_prime {p : ℕ} (hp : p.Prime) : F p = (p : ℤ) + 1 := by
  have h := mul_prime_pow sig SqI hp 1
  rw [sum_range_succ, sum_range_one] at h
  simp only [pow_one, Nat.sub_zero, Nat.sub_self, pow_zero, isMultiplicative_sig.map_one,
    isMultiplicative_SqI.map_one, sig_prime hp, SqI_prime hp] at h
  show (sig * SqI) p = _
  rw [h]
  ring

lemma F_ge (n : ℕ) (hn : 1 ≤ n) : ((sigma 1 n : ℕ) : ℤ) ≤ F n := by
  rw [F_eq, A332844]
  have hmem : n ∈ n.divisors := Nat.mem_divisors_self n (by omega)
  have h := Finset.single_le_sum
    (f := fun d => if IsSquare (n / d) then ((sigma 1 d : ℕ) : ℤ) else 0)
    (fun d _ => by
      show 0 ≤ (if IsSquare (n / d) then ((sigma 1 d : ℕ) : ℤ) else 0)
      split_ifs <;> positivity) hmem
  simpa [Nat.div_self (show 0 < n by omega)] using h

lemma F_pos {n : ℕ} (hn : 1 ≤ n) : 0 < F n := by
  rcases Nat.lt_or_ge n 2 with h | h
  · have h1 : n = 1 := by omega
    subst h1
    rw [isMultiplicative_F.map_one]
    norm_num
  · have h1 := sigma_ge n h
    have h2 := F_ge n hn
    omega

lemma F_pp_ge {p e : ℕ} (hp : p.Prime) (he : 1 ≤ e) : (p : ℤ) ^ e + 1 ≤ F (p ^ e) := by
  have h2 : 2 ≤ p ^ e := le_trans hp.two_le (le_self_pow hp.one_lt.le (by omega))
  have h1 := sigma_ge (p ^ e) h2
  have h3 := F_ge (p ^ e) (by omega)
  have h4 : (p : ℤ) ^ e + 1 ≤ ((sigma 1 (p ^ e) : ℕ) : ℤ) := by exact_mod_cast h1
  linarith

/-! ## The closed form of the inverse -/

/-- Prime-power values of the inverse of `sig`: Bell series `(1 - x)(1 - p x)`. -/
def gS (p : ℕ) : ℕ → ℤ
  | 0 => 1
  | 1 => -((p : ℤ) + 1)
  | 2 => (p : ℤ)
  | _ + 3 => 0

/-- Prime-power values of the inverse of `SqI`: Bell series `1 - x^2`. -/
def tS (_p : ℕ) : ℕ → ℤ
  | 0 => 1
  | 1 => 0
  | 2 => -1
  | _ + 3 => 0

/-- Prime-power values of the inverse of `F`: Bell series `(1 - x)(1 - p x)(1 - x^2)`. -/
def gG (p : ℕ) : ℕ → ℤ
  | 0 => 1
  | 1 => -((p : ℤ) + 1)
  | 2 => (p : ℤ) - 1
  | 3 => (p : ℤ) + 1
  | 4 => -(p : ℤ)
  | _ + 5 => 0

def G : ArithmeticFunction ℤ := ofPP gG

lemma isMultiplicative_G : IsMultiplicative G := isMultiplicative_ofPP gG

lemma sig_mul_Gs : sig * ofPP gS = 1 := by
  rw [IsMultiplicative.eq_iff_eq_on_prime_powers _
    (isMultiplicative_sig.mul (isMultiplicative_ofPP gS)) _ isMultiplicative_one]
  intro p k hp
  rw [mul_prime_pow _ _ hp, ArithmeticFunction.one_apply]
  simp only [ofPP_prime_pow gS (fun _ => rfl) hp]
  match k with
  | 0 => simp [isMultiplicative_sig.map_one, gS]
  | 1 => simp [sum_range_succ, isMultiplicative_sig.map_one, sig_prime hp, gS, hp.ne_one] <;> ring
  | m + 1 + 1 =>
    have h0 : ∑ i ∈ range m, sig (p ^ i) * gS p (m + 1 + 1 - i) = 0 := by
      refine sum_eq_zero fun i hi => ?_
      have hi' := mem_range.mp hi
      rw [show m + 1 + 1 - i = (m - 1 - i) + 3 by omega]
      exact mul_eq_zero_of_right _ rfl
    rw [sum_range_succ, sum_range_succ, sum_range_succ, h0,
      if_neg (pp_ne_one hp (m + 1 + 1) (by omega)),
      show m + 1 + 1 - m = 2 by omega, show m + 1 + 1 - (m + 1) = 1 by omega, Nat.sub_self,
      sig_succ hp (m + 1), sig_succ hp m]
    simp only [gS]
    ring

lemma SqI_mul_T : SqI * ofPP tS = 1 := by
  rw [IsMultiplicative.eq_iff_eq_on_prime_powers _
    (isMultiplicative_SqI.mul (isMultiplicative_ofPP tS)) _ isMultiplicative_one]
  intro p k hp
  rw [mul_prime_pow _ _ hp, ArithmeticFunction.one_apply]
  simp only [ofPP_prime_pow tS (fun _ => rfl) hp, SqI_prime_pow hp]
  match k with
  | 0 =>
    simp only [zero_add, sum_range_one]
    simp [tS]
  | 1 => simp [sum_range_succ, tS, hp.ne_one]
  | m + 1 + 1 =>
    have h0 : ∑ i ∈ range m, (if Even i then (1 : ℤ) else 0) * tS p (m + 1 + 1 - i) = 0 := by
      refine sum_eq_zero fun i hi => ?_
      have hi' := mem_range.mp hi
      rw [show m + 1 + 1 - i = (m - 1 - i) + 3 by omega]
      exact mul_eq_zero_of_right _ rfl
    rw [sum_range_succ, sum_range_succ, sum_range_succ, h0,
      if_neg (pp_ne_one hp (m + 1 + 1) (by omega)),
      show m + 1 + 1 - m = 2 by omega, show m + 1 + 1 - (m + 1) = 1 by omega, Nat.sub_self]
    simp only [tS]
    by_cases he : Even m <;> simp [he, Nat.even_add_one]

lemma Gs_mul_T : ofPP gS * ofPP tS = G := by
  rw [IsMultiplicative.eq_iff_eq_on_prime_powers _
    ((isMultiplicative_ofPP gS).mul (isMultiplicative_ofPP tS)) _ isMultiplicative_G]
  intro p k hp
  rw [mul_prime_pow _ _ hp, G]
  simp only [ofPP_prime_pow gS (fun _ => rfl) hp, ofPP_prime_pow tS (fun _ => rfl) hp,
    ofPP_prime_pow gG (fun _ => rfl) hp]
  match k with
  | 0 => simp [gS, tS, gG]
  | 1 => simp [sum_range_succ, gS, tS, gG] <;> ring
  | 2 => simp [sum_range_succ, gS, tS, gG] <;> ring
  | 3 => simp [sum_range_succ, gS, tS, gG] <;> ring
  | 4 => simp [sum_range_succ, gS, tS, gG] <;> ring
  | m + 5 =>
    rw [show gG p (m + 5) = 0 from rfl]
    refine sum_eq_zero fun i hi => ?_
    have hi' := mem_range.mp hi
    rcases Nat.lt_or_ge i 3 with h | h
    · rw [show m + 5 - i = (m + 2 - i) + 3 by omega]
      exact mul_eq_zero_of_right _ rfl
    · obtain ⟨j, rfl⟩ : ∃ j, i = j + 3 := ⟨i - 3, by omega⟩
      exact mul_eq_zero_of_left rfl _

theorem F_mul_G : F * G = 1 := by
  rw [← Gs_mul_T, F, mul_mul_mul_comm, sig_mul_Gs, SqI_mul_T, one_mul]

/-! ## The recursion A347090 equals G -/

lemma G_rec {n : ℕ} (hn : 2 ≤ n) :
    G n = -∑ d ∈ n.properDivisors, F (n / d) * G d := by
  have h : (F * G) n = (1 : ArithmeticFunction ℤ) n := by rw [F_mul_G]
  rw [ArithmeticFunction.mul_apply, ArithmeticFunction.one_apply_ne (show n ≠ 1 by omega),
    Nat.sum_divisorsAntidiagonal' (fun a b => F a * G b),
    ← Nat.insert_self_properDivisors (show n ≠ 0 by omega),
    sum_insert Nat.self_notMem_properDivisors,
    Nat.div_self (show 0 < n by omega), isMultiplicative_F.map_one, one_mul] at h
  linarith

lemma aux_eq (k : ℕ) : ∀ n, 1 ≤ n → n ≤ k → A347090Aux k n = G n := by
  induction k with
  | zero => intro n h1 h2; omega
  | succ k ih =>
    intro n h1 h2
    rw [A347090Aux]
    split_ifs with hn1
    · subst hn1
      exact isMultiplicative_G.map_one.symm
    · rw [G_rec (n := n) (by omega)]
      congr 1
      refine sum_congr rfl fun d hd => ?_
      obtain ⟨hdvd, hdlt⟩ := Nat.mem_properDivisors.mp hd
      have hdpos : 0 < d := Nat.pos_of_dvd_of_pos hdvd (by omega)
      rw [ih d hdpos (by omega), F_eq]

lemma A347090_eq (n : ℕ) (hn : 1 ≤ n) : A347090 n = G n := aux_eq n n hn le_rfl

/-! ## The comparison -/

lemma gG_abs_le (p e : ℕ) : |gG p e| ≤ (p : ℤ) + 1 := by
  have h0 : (0 : ℤ) ≤ p := Nat.cast_nonneg p
  match e with
  | 0 => simp only [gG]; rw [abs_le]; constructor <;> linarith
  | 1 => simp only [gG]; rw [abs_le]; constructor <;> linarith
  | 2 => simp only [gG]; rw [abs_le]; constructor <;> linarith
  | 3 => simp only [gG]; rw [abs_le]; constructor <;> linarith
  | 4 => simp only [gG]; rw [abs_le]; constructor <;> linarith
  | _ + 5 => simp only [gG]; rw [abs_le]; constructor <;> linarith

lemma gG_le_F {p e : ℕ} (hp : p.Prime) (he : 1 ≤ e) : |gG p e| ≤ F (p ^ e) := by
  have h1 := gG_abs_le p e
  have h2 := F_pp_ge hp he
  have hp1 : (1 : ℤ) < p := by exact_mod_cast hp.one_lt
  have h3 : (p : ℤ) ^ 1 ≤ (p : ℤ) ^ e := pow_le_pow_right₀ hp1.le he
  rw [pow_one] at h3
  linarith

lemma gG_lt_F {p e : ℕ} (hp : p.Prime) (he : 2 ≤ e) : |gG p e| < F (p ^ e) := by
  have h1 := gG_abs_le p e
  have h2 := F_pp_ge hp (by omega : 1 ≤ e)
  have hp1 : (1 : ℤ) < p := by exact_mod_cast hp.one_lt
  have h3 : (p : ℤ) ^ 1 < (p : ℤ) ^ e := pow_lt_pow_right₀ hp1 (by omega)
  rw [pow_one] at h3
  linarith

lemma fact_pos {n p : ℕ} (hn0 : n ≠ 0) (hp : p ∈ n.primeFactors) : 1 ≤ n.factorization p :=
  (Nat.prime_of_mem_primeFactors hp).factorization_pos_of_dvd hn0
    (Nat.dvd_of_mem_primeFactors hp)

theorem claim_true : Claim := by
  unfold Claim
  intro n hn
  have hn0 : n ≠ 0 := by omega
  unfold A347091 A030059
  rw [A347090_eq n hn, ← F_eq]
  have hF : F n = ∏ p ∈ n.primeFactors, F (p ^ n.factorization p) :=
    (IsMultiplicative.multiplicative_factorization F isMultiplicative_F hn0).trans rfl
  have hG : G n = ∏ p ∈ n.primeFactors, gG p (n.factorization p) :=
    (ofPP_apply gG hn0).trans rfl
  have hP := F_pos hn
  by_cases hsq : Squarefree n
  · have he : ∀ p ∈ n.primeFactors, n.factorization p = 1 := by
      intro p hp
      have h1 := (Nat.squarefree_iff_factorization_le_one hn0).mp hsq p
      have h2 := fact_pos hn0 hp
      omega
    have hG' : G n = (-1) ^ n.primeFactors.card * F n := by
      rw [hG, hF, ← Finset.prod_neg]
      refine prod_congr rfl fun p hp => ?_
      rw [he p hp, pow_one, F_prime (Nat.prime_of_mem_primeFactors hp)]
      try rfl
    rw [hG']
    rcases Nat.even_or_odd n.primeFactors.card with h | h
    · rw [h.neg_one_pow]
      constructor
      · intro h0
        linarith
      · intro h1
        obtain ⟨a, ha⟩ := h1.2
        obtain ⟨b, hb⟩ := h
        omega
    · rw [h.neg_one_pow]
      constructor
      · intro _
        exact ⟨hsq, h⟩
      · intro _
        ring
  · have hex : ∃ q ∈ n.primeFactors, 2 ≤ n.factorization q := by
      by_contra hcon
      push_neg at hcon
      apply hsq
      rw [Nat.squarefree_iff_factorization_le_one hn0]
      intro p
      by_cases hp : p ∈ n.primeFactors
      · have := hcon p hp
        omega
      · have h0 : n.factorization p = 0 := by
          by_contra h0
          exact hp (Finsupp.mem_support_iff.mpr h0)
        omega
    obtain ⟨q, hq, hq2⟩ := hex
    have hle : ∏ p ∈ n.primeFactors.erase q, |gG p (n.factorization p)| ≤
        ∏ p ∈ n.primeFactors.erase q, F (p ^ n.factorization p) := by
      apply Finset.prod_le_prod₀
      · intro p _
        exact abs_nonneg _
      · intro p hp
        have hp' := mem_of_mem_erase hp
        exact gG_le_F (Nat.prime_of_mem_primeFactors hp') (fact_pos hn0 hp')
    have hpos : 0 < ∏ p ∈ n.primeFactors.erase q, F (p ^ n.factorization p) := by
      apply Finset.prod_pos
      intro p hp
      have hp' := mem_of_mem_erase hp
      have h1 := gG_le_F (Nat.prime_of_mem_primeFactors hp') (fact_pos hn0 hp')
      have h2 := F_pp_ge (Nat.prime_of_mem_primeFactors hp') (fact_pos hn0 hp')
      have h3 : (0 : ℤ) ≤ (p : ℤ) ^ n.factorization p := by positivity
      linarith
    have hq' : |gG q (n.factorization q)| < F (q ^ n.factorization q) :=
      gG_lt_F (Nat.prime_of_mem_primeFactors hq) hq2
    have hlt : |G n| < F n := by
      rw [hG, hF, Finset.abs_prod,
        ← Finset.mul_prod_erase n.primeFactors (fun p => |gG p (n.factorization p)|) hq,
        ← Finset.mul_prod_erase n.primeFactors (fun p => F (p ^ n.factorization p)) hq]
      calc |gG q (n.factorization q)| *
            ∏ p ∈ n.primeFactors.erase q, |gG p (n.factorization p)|
          ≤ |gG q (n.factorization q)| *
            ∏ p ∈ n.primeFactors.erase q, F (p ^ n.factorization p) :=
            mul_le_mul_of_nonneg_left hle (abs_nonneg _)
        _ < F (q ^ n.factorization q) *
            ∏ p ∈ n.primeFactors.erase q, F (p ^ n.factorization p) :=
            mul_lt_mul_of_pos_right hq' hpos
    constructor
    · intro h
      exfalso
      have := neg_abs_le (G n)
      linarith
    · intro h
      exact absurd h.1 hsq

end MathsFactory.OeisA347091.ClaudeAux
