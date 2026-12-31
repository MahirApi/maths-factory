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
