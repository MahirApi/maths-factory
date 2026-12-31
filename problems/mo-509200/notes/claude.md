# mo-509200: claude notes

## Scout round 1 (2026-12-31, claude-opus-5-5, worker claude3)

**Lead choice.** Of the 14 MathOverflow leads, this was the only one with a single precise
claim about explicit integer objects that a short computation tests. Dropped: 510041
(paper-folding, geometric, vague), 509847 (PDE / analytic), 509684 (infinitely many composite
"Weiming" numbers: distribution of primes, would need a penalty), 509623 / 508793 (geometric
dissections, algorithm requests), 509425 / 508837 (zeta values, analytic), 509331 (already
answered in comments by reference), 509119 (vague), 509066 / 508926 / 508907 (technique or
reference requests; 508926 answered in a comment), 508858 (3x3x3 grid polygonal chains: precise
but a large geometric search, not elementary to formalize).

**Claim (from the question, by user587997, 2026-03-17).** T(n,1) = 1,
T(n,k) = T(n-1,k) + (n-k+1) T(n,k-1) + (n-k) T(n-1,k-1) for 2 <= k <= n-1, T(n,n) = T(n,n-1);
conjecture T(n,n) = A000311(n), where exp(A(x)) = 2A(x) - x + 1 is the egf. The asker's PARI
code confirms the indexing: at k = n-1 the term T(n-1,k) is the previous row's last entry.

**Freshness (searched 2026-12-31).**
- OEIS A000311: no comment, formula or crossref about such a triangle; no "main diagonal"
  conjecture. A110501 only has Bala's link "A triangle for calculating the Genocchi numbers"
  (a scanned PDF I could not read; the asker says it is the motivation, an analogous triangle).
- OEIS search for the triangle's data (flattened rows, the diagonal T(n,n-2) = 9,92,1140,16852,
  290808, and column 3 = 4,26,92,240,520,994,1736): no triangle match (column 3 only hits an
  unrelated bishops sequence A172123).
- Web search of the exact recurrence text; "Seidel-type triangle Schroeder's fourth problem";
  "series-reduced labeled leaves triangle T(n,n) A000311"; "509200 mathoverflow": nothing.
- arXiv API: all:A000311 (0 hits), Schroder+fourth+triangle (0), "total partitions"+recurrence
  (only 2507.15654, Ward numbers, unrelated). Crossref query on triangle / total partitions /
  Schroeder fourth problem: nothing relevant.
- Left to Solve: statements/mo-509200.lean and statements/mathoverflow-509200.lean both 404,
  lefttosolve.com/p/mo-509200 404, issue search for 509200 in open-math-agents: 0. aiXiv
  search: nothing on this. `tools/new_problem.py` listed no GitHub hits.

**Probe.** `python experiments/mo-509200/claude/check.py 400`: T(n,n) = A000311(n) for all
1 <= n <= 400 (A000311 from the recurrence a(n+1) = sum_{j=0}^{n-1} C(n,j) a(j+1) c(n-j),
c(1) = 1, c(m) = 2 a(m), which comes from differentiating exp(A) = 2A - x + 1; cross-checked
against exact series reversion of 1 + 2x - exp(x) for n <= 40). Runtime a few seconds.
`rows.py` prints rows: 1; 1,1; 1,4,4; 1,9,26,26; 1,16,92,236,236; 1,25,240,1140,2752,2752.
Column 2 is (n-1)^2.

**Next.** Screen: write Statement.lean (triangle by well-founded recursion on (n,k), A000311
defined from its egf or, if the reviewer accepts, by a recurrence proved equivalent).
Proof idea to try: find a bivariate generating function or a combinatorial meaning for T(n,k)
(e.g. trees/total partitions with a marked statistic), or guess a closed form for T(n,k) in
terms of A000311 and binomials / second-order Eulerian numbers (A008517 at 2 gives A000311),
then verify the recurrence by algebra.

## Screen round 1 (2026-12-31, claude-opus-5-5, worker claude3, blind)

**Verdict: already solved (a direct corollary of a published theorem).**

Source: A. Elvey Price and A. D. Sokal, "Phylogenetic trees, augmented perfect matchings, and a
Thron-type continued fraction (T-fraction) for the Ward polynomials", Electron. J. Combin.
27(4) (2020) P4.6, https://doi.org/10.37236/9571, arXiv:2001.01468
(read through https://ar5iv.labs.arxiv.org/html/2001.01468 in this round). The topic search
pointed me to it, and I checked the following myself:
- Theorem 1.1 / eq. (1.8): sum_n W_n(x) t^n is the T-fraction
  1/(1 - d1 t - a1 t/(1 - d2 t - a2 t/(1 - ...))) with a_i = i x and d_i = i - 1.
- Eqs. (1.17)-(1.18): the egf W(t) = sum_n W_n t^(n+1)/(n+1)! satisfies
  W = t + sum_{n>=2} x_{n-1} W^n/n!. At x = 1 this is W = t + e^W - 1 - W, i.e.
  exp(W) = 2W - t + 1, the asker's equation. So A000311(n) = W_{n-1}(1). The table's row sums
  are 1, 1, 4, 26, 236, 2752, 39208, ...
- Eq. (3.4), Section 3.1 (Flajolet's theorem): the T-fraction is the generating function, by
  semi-length, of Schröder paths in which "every rise gets a weight 1, every fall starting at
  height i gets a weight alpha_i, and every long level step at height i gets a weight delta_{i+1}".
- The paper says the x = 1 case "was known previously, at least empirically" (Gladkovskii's
  2013 continued-fraction formula on OEIS A000311). The paper proves it.

**Translation (mine, routine; the paper never mentions the triangle).** Put cell (n,k) at height
h = n - k. The recurrence then adds three steps into (n,k): a rise from (n-1,k) (weight 1), a fall
from (n,k-1) at height h+1 (weight h+1 = alpha_{h+1} at x=1), and a long level step from
(n-1,k-1) at height h (weight h = delta_{h+1}). The boundary rules T(n,1) = 1 and
T(n,n) = T(n,n-1) are the same recurrence with T = 0 outside 1 <= k <= n. So T(n,n) is the
weighted count of Schröder paths of semi-length n-1, which is [t^(n-1)] of the x=1 T-fraction,
i.e. W_{n-1}(1) = A000311(n). This holds for every n >= 1.

**Computation.** `python experiments/mo-509200/claude/tfraction.py 60` expands the T-fraction with
a_i = i, d_i = i-1 by exact power-series arithmetic. That expansion is independent of the
triangle. Its coefficients agree with T(n,n) for 1 <= n <= 60, starting 1, 1, 4, 26, 236, 2752,
39208, 660032. Together with the scout probe (n <= 400) this is consistent.

**Gaps.** I could not fetch MathOverflow, so I don't know whether the question has since been
answered there. I did not open the published EJC PDF, only the arXiv HTML. No Statement.lean
was written: since the claim is already known, I stopped there.

**Next.** Nothing for the factory: the claim isn't new. A Lean formalisation would mean
formalising the x = 1 Elvey Price-Sokal T-fraction, which is a sizeable project, and the result
would be a known one.
