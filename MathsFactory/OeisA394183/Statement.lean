import Mathlib

/-!
# OEIS A394183: longest halting run of a 2-state 2-symbol Turing machine on a circular tape

Source: https://oeis.org/A394183 (Reed Silverstein, May 2026; a(20)-a(27) and the formula
lines by Joshua Trommel, Oct 28 2026).

Name, quoted: "The maximum number of steps before halting among all 2-state, 2-symbol Turing
machines on an n-cell circular tape, over all binary starting tapes and starting head
positions."

Comments (condensed from the entry): the machines have working states A and B, a halt state
H and symbols 0 and 1; each (state, symbol) pair gives a symbol to write, a move left or
right on the circular tape, and a next state among A, B, H, so there are 12^4 = 20736
transition tables, with A as the initial state. The maximum is over all tables, all binary
tapes of length n and all starting head positions. The step into H counts as a step.

Formula lines, quoted:
"Empirically, for odd n = 5, 7, ..., 27, a(n) = (n+1)*(n+2)/2."
"Empirically, for even n = 14, 16, ..., 26, a(n) = (n^2 - 3*n + 8)/2."

The open claim formalized here: both formulas hold for every odd `n ≥ 5` and every even
`n ≥ 14`. The value a(n) is expressed as "the greatest element of the set of halting times",
so `Claim` also says that the maximum exists.

Data a(1..27) = 4, 7, 11, 13, 21, 23, 36, 35, 55, 47, 78, 59, 105, 81, 136, 108, 171, 139,
210, 174, 253, 213, 300, 256, 351, 303, 406.
-/

namespace MathsFactory.OeisA394183

/-- One transition: the symbol written (`false` = 0, `true` = 1), the move (`true` = right,
head `+ 1`; `false` = left, head `- 1`) and the next state (`none` = the halt state H,
`some 0` = A, `some 1` = B). -/
structure Rule where
  write : Bool
  right : Bool
  next : Option (Fin 2)
  deriving DecidableEq

/-- A transition table: one rule for each (working state, read symbol). State `0` is A,
state `1` is B. -/
abbrev Machine := Fin 2 → Bool → Rule

/-- A configuration on an `n`-cell circular tape: working state, head position, tape. -/
abbrev Config (n : ℕ) := Fin 2 × ZMod n × (ZMod n → Bool)

/-- One step. `none` means the machine has just entered the halt state H (that step counts). -/
def step {n : ℕ} (M : Machine) : Config n → Option (Config n)
  | (q, h, t) =>
    match (M q (t h)).next with
    | none => none
    | some q' =>
      some (q', if (M q (t h)).right then h + 1 else h - 1,
        Function.update t h (M q (t h)).write)

/-- The step map extended to the halted state `none`. -/
def stepO {n : ℕ} (M : Machine) : Option (Config n) → Option (Config n)
  | none => none
  | some c => step M c

/-- Started from configuration `c`, machine `M` halts after exactly `k` steps (the step into
H included). -/
def HaltsIn {n : ℕ} (M : Machine) (c : Config n) (k : ℕ) : Prop :=
  (stepO M)^[k] (some c) = none ∧ ∀ j < k, (stepO M)^[j] (some c) ≠ none

instance {n : ℕ} (M : Machine) (c : Config n) (k : ℕ) : Decidable (HaltsIn M c k) := by
  unfold HaltsIn; infer_instance

/-- All halting times on an `n`-cell circular tape: over all machines, all starting head
positions `h` and all binary starting tapes `t`, starting in state A. -/
def haltTimes (n : ℕ) : Set ℕ :=
  {k | ∃ (M : Machine) (h : ZMod n) (t : ZMod n → Bool), HaltsIn M (0, h, t) k}

/-- The empirical formulas of OEIS A394183 hold for all odd `n ≥ 5` and all even `n ≥ 14`. -/
def Claim : Prop :=
  ∀ n : ℕ,
    (Odd n → 5 ≤ n → IsGreatest (haltTimes n) ((n + 1) * (n + 2) / 2)) ∧
    (Even n → 14 ≤ n → IsGreatest (haltTimes n) ((n ^ 2 - 3 * n + 8) / 2))

/-! ### Sanity checks against the data -/

/-- The machine A0 -> 1RB, A1 -> 0LA, B0 -> 1RA, B1 -> 1RH. -/
def recordMachine : Machine := fun q b =>
  if q = 0 then (if b then ⟨false, false, some 0⟩ else ⟨true, true, some 1⟩)
  else (if b then ⟨true, true, none⟩ else ⟨true, true, some 0⟩)

/-- a(5) = 21 is attained: the machine above, tape 1,1,1,0,0, head at cell 0. -/
example : HaltsIn (n := 5) recordMachine (0, 0, fun i => decide (i.val < 3)) 21 := by
  decide +kernel

/-- a(7) = 36 is attained: tape 1,1,1,1,0,0,0. -/
example : HaltsIn (n := 7) recordMachine (0, 0, fun i => decide (i.val < 4)) 36 := by
  decide +kernel

/-- a(3) = 11 is attained by A0 -> 0LB, A1 -> 0LH, B0 -> 1LB, B1 -> 0LA on the tape 0,1,0. -/
example : HaltsIn (n := 3)
    (fun q b => if q = 0 then (if b then ⟨false, false, none⟩ else ⟨false, false, some 1⟩)
      else (if b then ⟨false, false, some 0⟩ else ⟨true, false, some 1⟩))
    (0, 0, fun i => decide (i.val = 1)) 11 := by
  decide +kernel

/-- a(1) = 4 is attained by A0 -> 0LH, A1 -> 0LB, B0 -> 1LB, B1 -> 0LA on the tape 1. -/
example : HaltsIn (n := 1)
    (fun q b => if q = 0 then (if b then ⟨false, false, some 1⟩ else ⟨false, false, none⟩)
      else (if b then ⟨false, false, some 0⟩ else ⟨true, false, some 1⟩))
    (0, 0, fun _ => true) 4 := by
  decide

end MathsFactory.OeisA394183
