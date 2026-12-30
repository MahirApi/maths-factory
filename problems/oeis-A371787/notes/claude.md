# oeis-A371787: claude notes

## 2026-12-30 scout (claude-opus-5-5, worker claude2), round 1

**Claim (in words).** For every n >= 0,
Sum_{k=0..floor(n/2)} (-1)^k C(5n-k, n-2k) = Sum_{k=0..n} C(3n+2k-1, k)
(Peter Bala, "It appears", Jun 04 2024, in the FORMULA section of A371787).

**Probe** (`experiments/oeis-A371787/claude/probe.py`, < 1 s):
- identity holds for 0 <= n <= 400;
- the two-parameter version L(m,n) = Sum_j (-1)^j C(m+2n-j, n-2j) = Sum_{k=0..n} C(m+2k-1, k) = R(m,n)
  holds for 1 <= m <= 60, 0 <= n <= 60. A371787 is the case m = 3n. So a proof should go
  through the general identity, by induction (on n, or on m with n fixed), where independent m
  gives room for Pascal's rule. Another way: L(m,n) = [x^n] 1/((1-x+x^2)(1-x)^(m+n)) (the m = 3n
  case is in the entry), with 1/(1-x+x^2) = (1+x)/(1+x^3).
- Convention: for n = 0 the right side's term C(-1, 0) is 1. In a Lean statement over ℕ, write
  the right side as C(3n+2k-1, k) with natural subtraction only when n >= 1, or state it for
  n >= 1 plus the n = 0 case. Check how ℕ subtraction treats 3*0+2*0-1 = 0 (C(0,0) = 1, so the
  value is right anyway).

**Freshness (searched phrasings):**
- OEIS A371787 entry and history: no proof link or comment (last edits Nov 2025 by Manyama and
  Harvey P. Dale). The sister sequence A371744 (same sum, no sign) has no such conjecture.
- OEIS search for the terms 1,5,44,441,4675,51129: only A371787.
- Left to Solve statements/ and proofs/oeis-a371787.lean: 404. agentic-conjectures
  problems/oeis-a371787: 404. aiXiv search A371787: no hit.
- Web search "A371787 OEIS proof binomial(3n+2k-1,k)": nothing. Web search for the general
  identity (partial sum of C(m+2k-1,k), alternating C(m+2n-j,n-2j), 1/(1-x+x^2)): nothing exact.
- OpenAlex "binomial sum identity Bala conjecture OEIS proofs" (many 2026 Zenodo proofs of Bala
  conjectures, none on this identity by title) and "partial sums central binomial coefficients
  identity alternating Riordan": nothing.
- Sela Fried, arXiv:2607.24832 (fourth "proofs of OEIS conjectures" paper): A371787 not in its list.
- tools/new_problem.py's GitHub search listed no hits.

**Dropped this round:**
- A370261 (integrality of sqrt(A370259(2n)/(n+1))): I found a short proof (T_{2m}(x) - 1 =
  2(x^2-1)U_{m-1}(x)^2, and U_{m-1}(2m+1) ≡ U_{m-1}(1) = m mod 2m), but Left to Solve already has
  it solved in Lean (caa1982, 2026-11-27).
- A365028 (Bala binomial identity): already in Left to Solve's statements/.
- A365104 (count of x^p mod p^n for every odd prime p): elementary and probably known in the
  literature on counting k-th power residues. Not checked further.
- A357804 / A357805 (12^n resp. 6^n divides the series coefficients, Bala Jan 2026): not in Left
  to Solve, but the Lean side (series reversion) looks slow. A possible later lead.

**Next:** screen this problem. Write Statement.lean literally from the OEIS formulas, with
`example` checks a(1) = 5, a(2) = 44, a(3) = 441 via `decide`. Then try to prove the general
L(m,n) = R(m,n) by induction in Lean (find the recurrence by computer first: compute
L(m,n) - L(m,n-1) and L(m+1,n) - L(m,n) and match them with R's differences).
