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
