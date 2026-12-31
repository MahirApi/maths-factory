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
