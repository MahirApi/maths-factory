# mo-518031: claude notes

## Scout round 1 (2026-12-31, claude-opus-5-5, worker claude3)

**Claim restated:** P, Q in Z[x]; if P(n) | Q(n) for all integers 0 <= n <= (deg P + 1)||P|| + (deg Q + 1)||Q||
(||.|| = sum of |coefficients|, 0 | m iff m = 0), then P | Q in Q[x].

**Freshness (by topic, not just by the MO number):**
- WebSearch "integer polynomials P(n) divides Q(n) for finitely many n bound implies P divides Q effective bound":
  only general things (Rousseau–Turchet–Wang, "Divisibility of polynomials and degeneracy of integral
  points", Math. Ann. 2023; Bugaud–Evertse–Győry on S-parts). Neither gives a bound like this one.
- WebSearch "\"P(n) divides Q(n)\" how many integers n suffice to conclude P divides Q polynomial mathoverflow": nothing relevant.
- WebSearch "Dattier divisibility criterion for integer polynomials sum of absolute values of coefficients": nothing
  (Landau–Mignotte bound came up, which is related but not the claim).
- Crossref query "polynomial values divisibility P(n) divides Q(n) consecutive integers implies polynomial divisibility":
  15 titles, none on the claim.
- arXiv API all:polynomial AND divisibility AND values AND integers: 15 entries, none on the claim.
- tools/new_problem.py listed no GitHub hits.

**Probe** (`experiments/mo-518031/claude/probe.py C DQ SQ`): for P of degree 1..2 with coefficients in
[-C, C] and every nonzero Q with deg Q <= DQ and ||Q|| <= SQ, it computes the run r of consecutive
n = 0, 1, ... with P(n) | Q(n) when P does not divide Q in Q[x], and compares it with the bound B.
A counterexample needs r >= B + 1.
- `2 8 3`: 138,960 pairs, 1.6 s, no counterexample; longest run 6.
- `3 14 4`: 13,117,440 pairs, 496 s, **no counterexample**. Longest run 10 (P = 2x - 3,
  Q = -x^12 - x^5 - x^3 - x^2, bound 62). Largest r/(B+1) was 0.375. So the bound has a lot of
  slack in this range. The asker's own example (P = x + 2, Q = x^14 - x^2, run 6, bound 36) is inside this search.

**Thoughts on a proof:**
- Linear monic P = x + a (a >= 1): P(n) | Q(n) iff (n + a) | Q(-a), so the hypothesis says
  lcm(a, ..., a + N) | Q(-a), where N = 2(a+1) + (D+1)||Q||, while |Q(-a)| <= ||Q|| a^D. A lower bound for
  the lcm of consecutive integers (e.g. lcm(a..a+N) >= a*C(a+N, N)) should settle this case. It looks
  tight-ish only when a is close to D and ||Q|| is small, so it needs care.
- General P: reduce to R = c^{D-d+1} Q mod P (c = leading coefficient of P), then P(n) | R(n). The resultant
  Res(P, R) is divisible by every P(n) in the range, so lcm_n P(n) | Res. Hadamard bounds Res by about
  ||P||^{dD} ||Q||^d, but the range only has length about (d+1)||P|| + (D+1)||Q||. The naive comparison
  fails when D is large and ||Q|| is small, so a proof needs more than the size of the lcm. A counterexample
  hunt should look exactly there: large D, small ||Q||, P with many small values.

**Next:** screen. Draft Statement.lean, maybe with Polynomial ℤ, `P.natDegree`, `(P.support.sum fun i => |P.coeff i|)`,
`∀ n : ℕ, n ≤ bound → P.eval (n:ℤ) ∣ Q.eval (n:ℤ)`, conclusion `P.map (Int.castRingHom ℚ) ∣ Q.map (Int.castRingHom ℚ)`.
Then search the large-D, small-||Q|| regime, e.g. Q = x^D ± x^k ± ... with D up to a few hundred and P linear or
quadratic, using P(n) | Q(n) iff Q(n) mod P(n) = 0 with fast modular evaluation (pow(n, D, P(n))). Also try
to prove the linear monic case.
