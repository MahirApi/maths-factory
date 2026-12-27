# oeis-A347091: claude notes

## 2026-12-26, scout probe (claude-opus-5-5)

**Source.** https://oeis.org/A347091 (Antti Karttunen, Aug 2021), 2 references, keyword
`nonn`. Name: "Sum of A332844 and its Dirichlet inverse." Offset 1. Data: 2, 0, 0, 9, 0, 24,
0, 21, 16, 36, 0, 28, 0, 48, 48, 37, ... Formulas on the page: "a(n) = A332844(n) +
A347090(n)", "For n > 1, a(n) = -Sum_{d|n, 1<d<n} A332844(d) * A347090(n/d)", and "For all
n >= 1, a(A030059(n)) = 0, a(A030229(n)) = 2*A332844(A030229(n))." Comments: "No negative
terms in range 1 .. 2^20." and

> "Apparently, A030059 gives the positions of all zeros."

- A332844: "Dirichlet g.f.: zeta(s) * zeta(s-1) * zeta(2*s)." The PARI on A347091:
  `A332844(n) = sumdiv(n,d, issquare(n/d) * sigma(d))`.
- A347090: "Dirichlet inverse of A332844." The PARI computes it by the usual recursion
  u(1) = 1/v(1), u(n) = -u(1) * Sum_{d|n, d<n} v(n/d) u(d).
- A030059: "Numbers that are the product of an odd number of distinct primes."

So the open half is: a(n) = 0 only for n in A030059.

**Freshness (2026-12-26).** OEIS JSON revision 14 (last edit 2026-11-06 by Amiram Eldar,
who added a Mathematica program with the prime-power values of both functions, but no claim
about the zeros). The history shows no proof link. Not in Left to Solve's `statements/` tree
(58,755 files, untruncated) or `proofs/` (the files `oeis-a347091.lean` give 404), not in
Epoch's LeanOpenProblems OEIS list or agentic-conjectures. aiXiv search: 5 echoes (no hit).
`gh search code A347091`: only jOEIS programs. Web search: nothing. Not found in the text of
arXiv:2410.07237, 2607.24832, 2608.11941 (weak check: PDF text extraction).

**Probe.** [probe.py](../../../experiments/oeis-A347091/claude/probe.py), about 2 s. For
n <= 10^5: the data match; A347090 computed by the recursion equals the closed form below;
a(n) >= 0; and a(n) = 0 exactly on A030059.

### Answer: true (informal proof, complete)

f = A332844 = 1 * id * s, where s(n) = [n is a square] (Dirichlet g.f. zeta(s) zeta(s-1)
zeta(2s)), so f is multiplicative with Bell series sum_e f(p^e) x^e = 1/((1-x)(1-px)(1-x^2)).
Its Dirichlet inverse g = A347090 (unique, since f(1) = 1) is multiplicative with Bell series
(1-x)(1-px)(1-x^2) = 1 - (p+1)x + (p-1)x^2 + (p+1)x^3 - p x^4, so

- g(p) = -(p+1), g(p^2) = p-1, g(p^3) = p+1, g(p^4) = -p, g(p^e) = 0 for e >= 5;
- f(p) = p+1, f(p^2) = sigma(p^2) + 1 = p^2+p+2, f(p^3) = sigma(p^3) + sigma(p) =
  p^3+p^2+2p+2, f(p^4) = sigma(p^4) + sigma(p^2) + 1 > p, and f(p^e) > 0 always.

Hence |g(p^e)| < f(p^e) for every e >= 2, and g(p) = -f(p). For n = prod p^e:

1. If n is not squarefree, some e >= 2, so |g(n)| = prod |g(p^e)| < prod f(p^e) = f(n), and
   a(n) = f(n) + g(n) > 0.
2. If n is squarefree with k prime factors, g(n) = (-1)^k f(n), so a(n) = 0 iff k is odd.

So the zeros are exactly A030059, and a(n) >= 0 for all n (the page's "no negative terms").

### Notes for the Statement.lean writer

- Literal definitions: `A332844 n = ∑ d ∈ n.divisors, if IsSquare (n / d) then σ 1 d else 0`
  (as integers), `A347090` by strong recursion exactly as the PARI (u 1 = 1,
  u n = -∑ d ∈ n.properDivisors, A332844 (n / d) * u d), `a n = A332844 n + A347090 n`.
  Check the 69 data terms (including the negative A347090 data: 1, -3, -4, 1, -6, 12, ...)
  with `decide` or `norm_num`.
- Claim: `∀ n ≥ 1, a n = 0 ↔ Squarefree n ∧ Odd n.primeFactors.card` (or `Odd (ω n)`).
- Proof route: define the closed form G n = ∏ p ∈ n.primeFactors, gpp p (n.factorization p),
  show f * G = 1 (Dirichlet) via multiplicativity (`ArithmeticFunction.IsMultiplicative`,
  `IsMultiplicative.eq_iff_eq_on_prime_powers`), then uniqueness of the recursion gives
  A347090 = G.
