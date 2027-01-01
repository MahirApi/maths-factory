import Mathlib
import MathsFactory.OeisA400369.Statement
import MathsFactory.OeisA400369.ClaudeGraph
import MathsFactory.OeisA400369.ClaudeArith
import MathsFactory.OeisA400369.ClaudeExc

/-!
# OEIS A400369: a(n) ≥ a(k) - 1 for all 1 ≤ k < n

Let `T_v` be the set of triangle counts of graphs on `v` vertices. The claim follows from
`[1, C(m,3)] ⊆ T_{m+1}` for every `m` (`claim_of_window`), and by induction on `m` (adding an
isolated vertex) it is enough to show that every `C(J,3) + r`, `1 ≤ r ≤ C(J,2)`, lies in
`T_{J+2}` (the window statement).

* Family B (`familyB`): `K_J` plus `v ~ A`, `w ~ B ∪ {v}` gives `C(J,3) + C(a,2) + C(b,2) + c`.
  The arithmetic lemma `good_all` shows these values cover every window except six pairs.
* Family C (`familyC`, `exc9` ... `exc21`): `K_{J-1}` plus three mutually adjacent vertices
  covers the six exceptions.
-/

namespace MathsFactory.OeisA400369

theorem window (J r : ℕ) (h1 : 1 ≤ r) (h2 : r ≤ J.choose 2) : Ach (J + 2) (J.choose 3 + r) := by
  rcases good_all J r h1 h2 with h | ⟨A, B, c, ha, hca, hcb, hab, rfl⟩
  · simp only [isExc, Bool.or_eq_true, Bool.and_eq_true, beq_iff_eq] at h
    rcases h with ((((⟨rfl, hD⟩ | ⟨rfl, hD⟩) | ⟨rfl, hD⟩) | ⟨rfl, hD⟩) | ⟨rfl, hD⟩) |
      ⟨rfl, hD⟩
    · have e : Nat.choose 9 2 = 36 := by decide
      obtain rfl : r = 32 := by omega
      exact exc9
    · have e : Nat.choose 10 2 = 45 := by decide
      obtain rfl : r = 44 := by omega
      exact exc10
    · have e : Nat.choose 11 2 = 55 := by decide
      obtain rfl : r = 52 := by omega
      exact exc11
    · have e : Nat.choose 15 2 = 105 := by decide
      obtain rfl : r = 103 := by omega
      exact exc15
    · have e : Nat.choose 19 2 = 171 := by decide
      obtain rfl : r = 161 := by omega
      exact exc19
    · have e : Nat.choose 21 2 = 210 := by decide
      obtain rfl : r = 203 := by omega
      exact exc21
  · have h := familyB J A B c ha hca hcb hab
    simpa only [add_assoc] using h

theorem proof : Claim := claim_of_window window

end MathsFactory.OeisA400369
