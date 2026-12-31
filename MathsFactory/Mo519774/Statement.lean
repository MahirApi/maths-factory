import Mathlib

/-!
# The last vertex discovered by a simple random walk (MathOverflow 519774)

Adapted from formal-conjectures FormalConjectures/Mathoverflow/519774.lean (Apache-2.0).

*Reference:* [Philip Weiss, MathOverflow 519774](https://mathoverflow.net/questions/519774)

The upstream theorem `Mathoverflow519774.other_collision` is an existential ("is there another
colliding pair?"); `Claim` is exactly that statement. A proof of `Claim` is an explicit
counterexample pair; a proof of `¬ Claim` settles the question negatively (only `C_n`, `K_n`).

`finishWithin G y t x S` is the probability that, within the next `t` steps, the walk (now at
`x`, having seen the set `S`) steps onto `y` for the first time exactly when all other vertices
have been seen. `finishing G x y` is the supremum over `t`, i.e. the probability that a simple
random walk from `x` visits `y` last.
-/

namespace MathsFactory.Mo519774

open SimpleGraph

open Classical in
/-- Probability of discovering $y$ last within the next $t$ steps, given
that the walk is at $x$ and has seen $S$. A step onto $y$ is terminal. -/
noncomputable def finishWithin {n : ℕ} (G : SimpleGraph (Fin n)) (y : Fin n) :
    ℕ → Fin n → Finset (Fin n) → ℝ
  | 0, _, _ => 0
  | t + 1, x, S =>
    if y ∈ S then 0 else
      (∑ z ∈ G.neighborFinset x,
        if z = y then (if S.card + 1 = n then (1 : ℝ) else 0)
        else finishWithin G y t z (insert z S)) / G.degree x

/-- The finite-horizon events increase to the event of interest. -/
noncomputable def finishing {n : ℕ} (G : SimpleGraph (Fin n)) (x y : Fin n) : ℝ :=
  sSup (Set.range fun t ↦ finishWithin G y t x {x})

/-- Is there a nonisomorphic pair other than a cycle and a complete graph
with equal finishing matrices after a simultaneous relabelling? -/
def Claim : Prop :=
  ∃ n : ℕ, 2 ≤ n ∧ ∃ G H : SimpleGraph (Fin n), G.Connected ∧ H.Connected ∧
    ¬ Nonempty (G ≃g H) ∧
    ¬ (Nonempty (G ≃g cycleGraph n) ∧ H = ⊤) ∧
    ¬ (Nonempty (H ≃g cycleGraph n) ∧ G = ⊤) ∧
    ∃ σ : Equiv.Perm (Fin n), ∀ x y, finishing G x y = finishing H (σ x) (σ y)

end MathsFactory.Mo519774
