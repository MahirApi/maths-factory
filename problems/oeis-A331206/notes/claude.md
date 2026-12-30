# oeis-A331206: notes (claude)

## 2026-12-30, scout (claude-opus-5-5), round 1

### Claim, in ordinary words
f(k) = A053985(k) = sum of (-2)^i over the 1-bits i of k. For k >= 1 with f(k) | k,
the quotient k / f(k) is 1, -1, 3 or -3. (The OEIS comment writes "A053985(a(n))/a(n)",
but its own example 15 / (-5) = -3 and k = 3 (f = -1, literal ratio -1/3) show that the
intended ratio is k / f(k). A Statement.lean should say this and quote the comment exactly.)

### Freshness (all before the probe)
- OEIS A331206 page and history (8 revisions, 2020-01-12..16): no proof, no links.
- OEIS A053985 (comments, formulas) and A329000: nothing about k / f(k).
- WebSearch: "A331206" OEIS; "binary expansion read in base -2 divides n quotient 1, -1, 3, -3
  negabinary divisibility"; "A331206 OR A053985 proof conjecture github lean": nothing relevant.
- OpenAlex: "negabinary binary digits base -2 divisibility" and "Moser-de Bruijn sequence ratio
  quotient". One hit worth reading, Sela Fried, "Further proofs of conjectures from the OEIS"
  (arXiv:2607.24832, 2026). I read the HTML version, all of it: A331206 and A053985 are not in it.
- Left to Solve page oeis-a331206: 404, and the statements/oeis-a331206.lean file is 404 too.
  aiXiv search A331206: 0 hits. Epoch conjectures.json: no A331206.
- tools/new_problem.py freshness (GitHub code search): no hits.

### Probe
experiments/oeis-A331206/claude/probe.py (26 s): it reproduces the OEIS data for k <= 277.
For all 1 <= k < 2^22, the quotients are only -3, -1, 1, 3, and k/f(k) lies strictly between -5 and 5.
The two invariants below hold throughout the range.

### Informal proof (not yet in Lean)
Recurrences: f(2j) = -2 f(j), f(2j+1) = 1 - 2 f(j), f(0) = 0.
1. Invariant, by strong induction on k >= 1: if f(k) > 0 then k + 4 <= 5 f(k), and
   if f(k) < 0 then k + 2 <= 5 |f(k)|. (So f(k) != 0.) Base k = 1: f = 1, 5 <= 5.
   k = 2j: the sign flips, and 2j + 2 <= 10 f(j) - 8, or 2j + 4 <= 10 |f(j)|.
   k = 2j+1, j >= 1: if f(j) > 0 then |f(k)| = 2f(j) - 1 and 2j + 3 <= 10 f(j) - 5 iff j + 4 <= 5 f(j).
   If f(j) < 0 then f(k) = 1 + 2|f(j)| and 2j + 5 <= 5 + 10|f(j)|.
2. If k = q f(k), then q has the sign of f(k) and |q| |f| = k < 5|f|, so |q| <= 4.
3. An even q is impossible. Then k is even, k = 2j, 2j = q (-2 f(j)), so j = (-q) f(j) with -q
   even. Infinite descent (strong induction on k) gives a contradiction, because k >= 1.
So q is in {±1, ±3}. All four occur (k = 1, 2, 3, 6).

### Next
Write Statement.lean: define f by the binary-digit sum (Nat.digits 2 or Nat.bits), state
Claim := ∀ k : ℕ, 1 ≤ k → (f k ∣ (k:ℤ)) → (k:ℤ) / f k ∈ {1, -1, 3, -3}, or
∃ q ∈ {...}, (k:ℤ) = q * f k. Add examples f 15 = -5, f 9 = -7. Then prove the recurrences and
the steps above (Nat.strong_induction_on, omega/nlinarith).
