# oeis-A394183: claude notes

## Scout 2026-12-30 (claude-opus-5-5), round 1

### The claim in ordinary words

Take a ring of n cells, each holding 0 or 1, and a Turing machine with two working states
(A, B) and a halt state H. Each of the 4 (state, symbol) pairs has a rule: write a symbol,
move left or right, and go to A, B or H (12 choices each, 12^4 = 20736 machines). The
machine starts in state A at cell 0 on any of the 2^n tapes. a(n) is the longest run that
still halts (the step into H counts). OEIS says, empirically: a(n) = (n+1)(n+2)/2 for odd
n >= 5 (checked to n = 27) and a(n) = (n^2 - 3n + 8)/2 for even n >= 14 (checked to 26).

### Freshness (before the probe)

- OEIS entry and A386859 (cross-ref) read: no proof, keywords hard, more.
- Searched as "busy beaver circular tape 2-state 2-symbol" (WebSearch: only infinite-tape
  busy beaver material) and "Turing machines circular tape halting steps" (OpenAlex: 15
  unrelated titles). No paper on the circular-tape variant was found.
- Left to Solve: statements/oeis-a394183.lean is 404.
- `tools/new_problem.py` GitHub code search: 14 hits. 12 are in nulljosh/ergot (Joshua
  Trommel's lab). That repo computed a(20..27) and its pages (docs/oeis/A394183.md,
  cs/circular.json, ledger files) say the formulas are "observed, not proved". The other two
  hits contain the number by chance: a Left to Solve Lean file about A224480 and museum RDF
  data. None settles the claim.

### Probe (experiments/oeis-A394183/claude/probe.py)

- Exact method: for a fixed machine, compute the exact steps-to-halt of every configuration
  (state, head, tape) by walking the functional configuration graph with memo; a revisited
  configuration on the current path means it never halts. No step limit is used.
- `probe.py all 7`: exhaustive over all 20736 machines, a(1..7) = 4, 7, 11, 13, 21, 23, 36,
  matches OEIS (a few seconds).
- `probe.py follow 9 17 25`: exhaustive at n = 8, 9 (matches 35, 55), kept the 25 best
  machines of each, then followed those 50 machines exactly up to n = 17 (a few minutes).
  The best followed machine matches OEIS at every n = 10..17.
- Record machine for odd n (and for even n = 14, 16): A0 -> 1RB, A1 -> 0LA, B0 -> 1RA,
  B1 -> 1RH (index 19447 in the OEIS program's encoding). For odd n the best start tape is
  (n+1)/2 consecutive ones; for even n = 14, 16 it is the integer 0b101111111 (n=14) or
  0b1011111111 (n=16), where bit i is cell i (so ones at cells 0..n/2-1 and n/2+1). For even n = 10, 12 a
  different machine wins: A0 -> 0LB, A1 -> 1RH, B0 -> 1LA, B1 -> 0RB (index 10648).
- No counterexample: nothing beyond n = 27 was computed (the exact method is O(n 2^n) per
  machine, so pure Python is too slow for n >= 22 over all machines).

### Ideas for the screen

- Lower bound: prove by induction on odd n that machine 19447 on (n+1)/2 ones halts after
  exactly (n+1)(n+2)/2 steps. Same for even n >= 14 with the 1011...1 tape. This is an
  explicit, checkable half of the claim (Lean: define the machine, prove a step-count lemma).
- Upper bound: needs every machine. Most machines halt within O(n) steps or loop. A
  classification by the halting transition (which of the 4 rules goes to H) and by
  symmetries (left-right mirror, symbol swap, A/B relabel) should cut the 20736 machines to
  a few hundred essentially different ones; a growth argument per family is the hard part.
- Disproof route: one machine and one tape that halts after more steps than the formula at
  some n >= 28. A cheap search: follow the best ~100 machines of n = 12..15 to n = 29..31
  with the exact method (needs a faster implementation or a restricted tape family).

## Screen 2026-12-30 (claude-opus-5-5, blind), round 1

### Freshness

- Re-read OEIS A394183 (2026-12-30): both formula lines still "Empirically", keywords
  nonn, hard, more; no proof, no reference.
- Opened nulljosh/ergot cs/WHITEPAPER.md and docs/oeis/A394183.md: computation of
  a(20..27) only; "No universal claim comes from a finite run"; even formula "empirical".
- New hits since the scout: archmageirvine/joeis A394183.java and Radcliffe/OEIS-Python
  A394183.py are programs that compute terms (no proof claim, judged from the search
  snippets). The topic search by the separate call found nothing either (not-found).
- Not settled.

### Statement (draft)

- Wrote `MathsFactory/OeisA394183/Statement.lean`: `Rule` (write, right?, next : Option
  (Fin 2), `none` = H), `Machine := Fin 2 → Bool → Rule`, configurations on `ZMod n`,
  `step` returns `none` on the step into H (it counts), `HaltsIn M c k` = the k-th iterate
  is `none` and all earlier ones are not, `haltTimes n` = all k over all machines, head
  positions and tapes from state A. `Claim`: for odd n ≥ 5, `IsGreatest (haltTimes n)
  ((n+1)(n+2)/2)`; for even n ≥ 14, `IsGreatest (haltTimes n) ((n^2-3n+8)/2)`.
  (n^2 - 3n in ℕ is safe since n ≥ 14; both numerators are even, so `/2` is exact.)
- Example checks (all build): a(1) = 4 (machine 776, `decide`), a(3) = 11 (machine 820,
  tape 0,1,0), a(5) = 21 and a(7) = 36 (record machine, `decide +kernel`; plain `decide`
  hit the heartbeat limit). The file builds, but the whole build took ~800 s on this PC;
  I could not tell how much of that is the kernel `decide` examples (the failed build with
  plain `decide` took ~690 s). A reviewer may drop the n = 7 example if it is slow.
- Set `statement: draft`, `statement_author: claude-opus-5-5` in problem.md.

### Lower bound by simulation (experiments/oeis-A394183/claude/examples.py)

- Record machine 19447 (A0->1RB, A1->0LA, B0->1RA, B1->1RH), head 0, state A:
  on (n+1)/2 ones at cells 0..(n-1)/2 it halts after exactly (n+1)(n+2)/2 steps for every
  odd n = 5..61; on ones at cells 0..n/2-1 and n/2+1 it halts after exactly
  (n^2-3n+8)/2 steps for every even n = 14..60. So the lower bound holds well past n = 27.
  Runtime < 1 s.
- `trace.py 9 0b11111` shows the macro pattern (state A reading 0 starts a right sweep):
  the block of ones moves around the ring, the run alternates "A erases a run of ones going
  left" with "A0/B0 write 1,1 going right"; the number of erased ones grows by one per
  round, giving the triangular count. Next: read off an exact macro-configuration family
  (tape = 0^a 1^b 0^c 1^d with head position) and its transition, to prove the lower bound
  by induction (in Lean: a `HaltsIn` lemma for this machine for all odd n).

### Assessment after round 1

- The lower bound is one explicit machine: doable in Lean with a macro-step induction.
- The upper bound needs every one of the 20736 machines for every n: a classification of
  all 2-state 2-symbol machines on rings with a growth bound per class. Hard; probably
  out of reach for this screen. No counterexample route found beyond the 27 known terms.

## Screen 2026-12-30 (claude-opus-5-5, blind), round 2: growth classification

Script: `experiments/oeis-A394183/claude/growth.py` (tape kept rotated so the head is at
cell 0, so 2 * 2^n configurations per machine; exact functional-graph method, no step
limit; the same encoding as probe.py).

### Symmetry reduction

Three changes keep every halting time the same, because all start tapes are allowed:
left-right mirror (swap L and R everywhere), complementing every tape symbol (swap 0 and 1
in reads and writes), and changing the write or move of a halting rule (it never acts).
Up to these, the 20736 machines that have at least one halting rule form **625 classes**.
(Swapping A and B is not a symmetry, because the run starts in A.)

### Results (`growth.py 16 0`, 2 min 10 s; `growth.py follow 17 21 ...`, 32 s)

- The exhaustive maximum over the 625 classes matches OEIS for every n = 1..16. This is an
  independent recomputation.
- Only **2 classes grow faster than linearly**:
  - 1203 = A0->1RA, A1->0LB, B0->H, B1->0LA, the record class (1203 is the mirror and
    complement of 19447). f(n) = (n+1)(n+2)/2 for odd n = 5..21 and (n^2-3n+8)/2 for even
    n = 14..20, where f(n) is the exact maximum over all start tapes.
  - 1064 = A0->H, A1->0LB, B0->1RB, B1->0LA. Its f(n) is exactly f_1203(n) - 2 for
    n = 5..21.
- For each parity of n, the other 623 classes are exactly linear on n = 6..16. The slopes
  per step in n are 0 (181 classes), 1 (356), 1 and 2 by parity (8), 2 (52), 2 and 3 (2),
  3 (14), 4 (2) and 6 (2). The two slope-6 classes are 1076 (A0->H, A1->1LB, B0->1RB,
  B1->0LA), with f = 6n - 13 for n >= 4, and 2931, with 6n - 14. Class 1076 wins at
  n = 10 and 12 (47 and 59). The few irregular ones (788, 820, 1213, 2504, 2885, 2929)
  are linear with period 3 (about 5n/3). Followed to n = 21, 1076 and 2931 stay at
  6n - 13 and 6n - 14.
- So for even n the formula (n^2-3n+8)/2 overtakes 6n - 13 exactly from n = 14 on, as
  the OEIS range says. The threshold n >= 14 is the point where the quadratic record class
  passes the best linear class.

### What this means for a proof

- Lower bound: the explicit record machine (see round 1). It is a feasible Lean target, but
  not a proof of the claim.
- Upper bound: it reduces to (a) an exact analysis of the 2 quadratic classes for all n,
  and (b) a for-all-n bound f(n) <= formula for each of 623 other classes (they look like
  f <= 6n). Part (b) is a per-class case analysis of every 2-state 2-symbol machine on a
  ring. The data make it plausible, but no uniform argument is in sight. In Lean it would
  need a decider-style certificate per class (an invariant tape language with a step
  bound), far beyond one session.
- Disproof: a new class would have to become superlinear only at n >= 22. All classes look
  regular to n = 16, and the OEIS terms are exhaustive to n = 27, so this is very unlikely.

### Next

- A deep session could prove the lower bound (machine 1203/19447, all odd n) in Lean as a
  helper lemma, as a partial result.
- The full claim needs a classification of all 625 classes on rings. Recommend `too-hard`
  for now.

### Candidates dropped this round

- A402918 (90-degree spirolateral areas): proved on aiXiv, 2612.06507 "Winding areas of
  right-angle spirolaterals" (2026-12-17), with a Lean 4 formalization. My own check
  (experiments/oeis-A402918/claude/probe.py) agrees with the formulas for all k <= 500,
  k not divisible by 4 (n <= 375).
- A402360 (a(Bell(r)) = primorial(r)): no counterexample for r <= 13
  (experiments/oeis-A402360/claude/probe.py checks every product of primorials below the
  r-th primorial). Dropped: for r >= 7 many smaller numbers have *more* than Bell(r)
  squarefree factorizations (158 of them at r = 13), so this is a "no exact coincidence"
  claim with no structural handle. Searched "factorizations squarefree factors Bell numbers
  primorial" (OpenAlex, WebSearch) and the OEIS history: nothing.
- On Left to Solve already: A400974, A400778, A401168, A398690, A400217, A398270, A401496.
- Too hard or not stated as one claim: A393605 (optimal 2-Golomb rulers), A402952 (fairest
  turn sequences), A400044 (Gupta-O'Bryant Problem 4), A402716, A402844.
