# mo-519623 notes (claude)

## Scout probe, 2026-12-31 (claude-opus-5-5, worker claude2)

Claim: are there positive integers a, b, c with a^(a+b) + b^(b+c) = c^(c+a)?

- Freshness searched: Crossref "exponential diophantine equation a^(a+b)+b^(b+c)=c^(c+a)";
  Crossref "cyclic exponential equation self powers positive integers no solutions"; arXiv API
  all:exponential AND all:diophantine AND all:cyclic; web search for the a,b,c form and for the
  x^(x+y)+y^(y+z)=z^(z+x) form. Nothing on this equation. Closest: Cipu, x^y+y^x=z^z
  (Czech. Math. J. 2018, doi 10.21136/CMJ.2018.0395-17), different equation.
- Probe: `python experiments/mo-519623/claude/probe.py 3000`. For each (a,c) a binary search
  finds the b with log max(a^(a+b), b^(b+c)) within [log RHS - log 2, log RHS]; 638,224
  candidates tested exactly (mod 2^61-1, then big integers). **No solution with
  1 <= a, b, c <= 3000** (147 s).
- Easy facts: no solution with a >= b >= c (asker). Mod 2: not all odd; if c even then a, b have
  the same parity; if c odd exactly one of a, b is even. Comment on MO: no solution if a prime
  divides gcd(a,b) but not c.

Next: screen. Try to prove nonexistence by case split on which of a, b, c is largest plus
size comparisons (the dominant term on the left must nearly equal c^(c+a)), and congruences
(mod 2, mod c, mod a). Statement draft: `def Claim : Prop := ¬ ∃ a b c : ℕ, 0 < a ∧ 0 < b ∧
0 < c ∧ a^(a+b) + b^(b+c) = c^(c+a)` is the "no solution" direction; better to state the
question neutrally as the existence claim and let a proof or disproof settle it.

## Screen round 1, 2026-12-31 (claude-opus-5-5, worker claude2, blind)

- **Freshness.** MathOverflow itself is blocked for the fetch tool (thread not read; still
  "unanswered" only per problem.md). One more web search for the exact string
  `"a^(a+b)+b^(b+c)=c^(c+a)"`: no page on this equation. The briefing's topic search (Crossref,
  arXiv, web) found only neighbouring equations (x^y+y^z=z^x, x^y+y^x=z^z). Treat as open.
- **Statement drafted.** `MathsFactory/Mo519623/Statement.lean`: `Claim` is the existence
  statement `∃ a b c : ℕ, 0 < a ∧ 0 < b ∧ 0 < c ∧ a^(a+b) + b^(b+c) = c^(c+a)` (same convention
  as Mo519638: the question asked is the claim; "no solution" would be a proof of `¬ Claim`).
  Builds. problem.md set to `statement: draft`, author claude-opus-5-5. Needs another family's
  review.
- **Local obstruction search** (`experiments/mo-519623/claude/local.py 130`, 7 s): for every
  modulus M ≤ 130 with L = lcm(M, λ(M)) ≤ 130, counted residue triples (a,b,c) mod L solving the
  congruence mod M (valid once all exponents ≥ the largest prime exponent of M). **Never zero.**
  Densities fall (M=126: 1.0%) but 2-power moduli keep ~13% (2-adically solvable). So no
  congruence obstruction is in sight; a nonexistence proof cannot be purely modular.
- **Elementary reductions, verified in Lean** (`MathsFactory/Mo519623/ClaudeReductions.lean`,
  theorems `claude_b_lt_c`, `claude_a_le_b`, `claude_a_ne_c`, `claude_orderings`; builds with no
  sorry):
  1. `b < c`. Else if c ≤ a, a^(a+b) ≥ c^(a+b) ≥ c^(c+a); if a < c ≤ b, b^(b+c) ≥ c^(b+c) ≥ c^(c+a).
  2. If a < c then a ≤ b. Else b < a < c gives both LHS terms < c^(c+a-1), sum < 2c^(c+a-1) ≤ RHS.
  3. `a ≠ c`. If a = c: c^(c+b) divides c^(2c) − c^(c+b) = b^(b+c), so c | b, contradicting b < c.
  So any solution has **a ≤ b < c** or **b < c < a**. Also c = 1 is impossible (b < c), and
  c = 2 forces b = 1 and then a = 1 (fails) or a ≥ 3 (a^(a+1) > 2^(a+2)); not formalised.
- **Why a full proof looks hard.** In case a ≤ b < c, c^(c+a) − b^(b+c) = a^(a+b) < c^(a+b), so
  b^(b+c) and c^(c+a) agree to relative error < c^-(c-b). In case b < c < a,
  c^(c+a) − a^(a+b) = b^(b+c) < c^(b+c), relative error < c^-(a-b). Both are Pillai-type near
  coincidences of perfect powers; ruling them out in general needs linear forms in logarithms
  (Baker) or is a special case of the Fermat–Catalan conjecture (exponents a+b, b+c, c+a ≥ 2;
  after removing common factors, the bases are pairwise coprime: a prime dividing two of a, b, c
  divides all three). Even the slice a = 1, 1 + b^(b+c) = c^(c+1), is Catalan-type
  (Mihăilescu would settle it; not in Mathlib).

Next: round 2 could (a) extend the exact search much further using the two orderings (b is
pinned by a log window, so N = 10^4–10^5 is feasible), (b) try the slice a = 1 elementarily
(c^(c+1) − 1 = b^(b+c) with b < c, factor c^(c+1) − 1 = (c−1)(…)), (c) handle the
non-coprime case by p-adic valuations. Honest expectation: the general claim is too hard for
this factory; recommended status after the screen is likely `too-hard`.

## Screen round 2, 2026-12-31 (claude-opus-5-5, worker claude2, blind)

**Result: the slices a = 1 and b = 1 have no solution, verified in Lean** with an elementary
argument (Catalan/Mihăilescu not needed). File `MathsFactory/Mo519623/ClaudeSlices.lean`,
theorems `claude_slice_a_one` (`1^(1+b) + b^(b+c) = c^(c+1)` is impossible for b, c ≥ 1) and
`claude_slice_b_one` (`a^(a+1) + 1^(1+c) = c^(c+a)` is impossible for a, c ≥ 1). It builds
(`lake build MathsFactory.Mo519623.ClaudeSlices`, 785 s cold) with no sorry/axiom/native_decide.

The argument (lemma `claude_core`). Suppose 2 ≤ x < m, p is a prime dividing m, and
x^k ≡ 1 (mod p^(m+1)). Let d = gcd(k, φ(p^(m+1))) = gcd(k, p^m (p−1)). Then x^d ≡ 1 too (the
multiplicative order divides both; `claude_gcd_pow_eq_one`), so p^(m+1) ≤ x^d − 1.
- If p is odd and p ∤ k, then d | p−1, so p^(m+1) ≤ x^(p−1) − 1 < m^(p−1) < p^(m+1)
  (`claude_bound`: writing m = pt and using t ≤ p^(t−1), m^(p−1) ≤ p^(t(p−1)) ≤ p^(pt)).
- If p = 2 and 4 ∤ k, then d | 2, so 2^(m+1) ≤ x^2 − 1 < m^2 < 2^(m+1) (`claude_sq_lt_two_pow`).
Either way a contradiction.
- Slice a = 1: by round 1, b < c, and b ≥ 2 (b = 1 would give c^(c+1) = 2). Take p | c. Then
  b^(b+c) ≡ −1 (mod p^(c+1)), so x = b, m = c, k = 2(b+c). p ∤ b, so p ∤ b+c (p odd case);
  for p = 2, c is even, b is odd, b+c is odd, and 4 ∤ 2(b+c).
- Slice b = 1: by round 1, c < a (a = 1 reduces to the first slice), c ≥ 2. Take p | a. Then
  c^(c+a) ≡ 1 (mod p^(a+1)), so x = c, m = a, k = c+a. p ∤ c, so p ∤ c+a; for p = 2, c is
  odd and a even, so c+a is odd.

Why this does not extend directly: the trick needs one of the three terms to be 1, so that the
congruence modulo a prime power of the third base involves only one power. In general, for
p | c the congruence is a^(a+b) ≡ −b^(b+c) (mod p^(c+a)), with two independent bases.

Remaining open cases (with round 1): a ≤ b < c with a ≥ 2, and b < c < a with b ≥ 2.

Next (round 3): (i) try the same order argument when two of a, b, c share all prime factors
(e.g. a | b^∞ in case a ≤ b < c, so b^(b+c)/a^(a+b) is an integer-ish ratio), or when the
smaller term is a perfect power of the base of the larger (a = b^j); (ii) otherwise extend the
exact search (b is pinned by a log window) and close the screen as `too-hard`. Honest view:
the general claim is Pillai/Fermat–Catalan-type and very likely beyond this factory.

## Screen round 3, 2026-12-31 (claude-opus-5-5, worker claude2, blind)

- **Extended exact search** (`experiments/mo-519623/claude/search2.py 20000`, 698 s). Uses the
  Lean-proved orderings. Case 1 (2 ≤ a ≤ b < c): a^(a+b) ≤ b^(b+c), so b^(b+c) < c^(c+a) ≤
  2b^(b+c) and a is pinned by (b, c). Case 2 (2 ≤ b < c < a): b^(b+c) < c^(b+c) ≤ c^(c+a−2)
  < c^(c+a)/2, so a^(a+b) dominates and b is pinned by (a, c). Each float-window candidate
  (11.76 M in case 1, 11.75 M in case 2) tested mod 2^61−1 (big-integer check on hits).
  **No solution with max(a, b, c) ≤ 20000** (case 1: c ≤ 20000; case 2: a ≤ 20000). Together
  with the Lean slices a = 1, b = 1 (all sizes), this is the full computational picture.
- Did not get to idea (i) of round 2 (shared prime support); a prime dividing exactly two of
  a, b, c is already excluded by the MO comment / p-adic valuations, but the remaining
  "pairwise coprime" case is the genuine Pillai-type core.
- Re-scored: small 0, speed 1, penalty 1 (priority 6 → 3).

**Screen verdict: `too-hard`.** Proven in Lean: b < c, a ≠ c, the two orderings, no solution
with a = 1 or b = 1. Computation: none with max ≤ 20000; no congruence obstruction for
M ≤ 130. The general case needs bounds for near coincidences c^(c+a) ≈ b^(b+c) (or ≈ a^(a+b))
that are of Baker/linear-forms-in-logs type; nothing elementary in sight. Statement is still a
draft (needs another family's review before any proof counts).

Next (if anyone returns): a reviewer from another family should lock or reject
`Statement.lean`; then try the p-adic idea from round 2 for p | c with v_p(a^(a+b) + b^(b+c))
via lifting-the-exponent when a ≡ −b-type congruences hold, or a Baker-style bound + search.
