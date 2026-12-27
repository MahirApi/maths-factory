# Fourth scout session, 2026-12-25 (claude)

claude-opus-5-5, Anthropic, scout session, six rounds. I added three untried problems. Each
has an exact source quotation, a reproducible standard-library probe, and claude notes with a
complete informal proof. No probe found a counterexample, and nothing was verified in Lean.
Candidates came from the two saved scout lists (entries not mentioned in any earlier report),
the formal-conjectures OEIS pool, and a new `oeis_scout.py` run (not saved) with the queries
`formula:"Conjecture: a(n) ="`, `formula:"Conjecture" keyword:sign`, `keyword:frac`,
`keyword:tabl`, `comment:"Conjecture" keyword:word`, `formula:"Conjectured" keyword:easy` and
`comment:"We conjecture"`, which gave about 270 entries not mentioned in the repo.

## Rounds

1. **A403965 / A403966 (skipped).** Luschny (Dec 2026): a(n) = n# * Sum_{k<n} k# B(k, 0) is
   squarefree (n >= 1), and the B(k, 1) version for n >= 7. Exact computation for n <= 450
   (a scratch script, not committed) found no p^2 | a(n) with p < 3*10^5 (the B(k,1) version has
   49 | a(5), a(6), as the "n >= 7" allows). Primes <= n never divide a(n), so a heuristic count
   of square factors is about sum 1/(n log n), small but divergent: any counterexample is
   probably far out, and a proof of squarefreeness for all n is out of reach. Not added.
2. **A245211 / A245212 (skipped, formal-conjectures pool).** "21 is the only n with
   Sum_{d|n, d<n} d*tau(d) = n" and "n*tau(n) - Sum_{d|n, d<n} d*tau(d) = sigma(n) iff n is a power
   of 2". Brute force found no exception for n <= 2*10^6 (both). For A245211 the condition is
   prod over p^e || n of f(p^e) = 1 + 1/tau(n), with f(p^e) = Sum_{i<=e} (i+1) p^i / ((e+1) p^e);
   a prime-signature search (at most 3 distinct primes, exponents <= 5, smaller primes up to
   2*10^4, the last one or two solved exactly) found only 21 = 3*7. The number of prime factors
   is unbounded and each case is an Egyptian-fraction equation, so a proof looks like Znám-type
   problems. For A245212, n = 2^k m (m odd) reduces to
   (k 2^(k+1) + 1) F(m) + (2^(k+1) - 1) sigma(m) = (k+1) 2^(k+1) m tau(m) with F = Sum d*tau(d);
   n = 2^k p is impossible because 2^(k+1) - 1 never divides k + 1, but general m has the same
   sporadic shape. Not added (small score 1 at best).
3. **[A367175](../problems/oeis-A367175/notes/claude.md), priority 7.** Luschny: {k : a(k) |
   sigma(k)} = {1, 2, 3, 6, 14, 15, 35} for a(k) = sigma(k) - 2*sopf(k). Checked k <= 10^6.
   Proof: if a(k) > 0 and sigma(k) = m*a(k) with m >= 2, then sigma(k) <= 4*sopf(k), which
   forces k to be a prime, 4, 2q, 3q (q prime) or 35; each family is a small divisibility
   check, and a(k) < 0 only at primes. (My first version of the bounded region was wrong: 2q
   and 3q never leave it. The probe now checks the corrected classification.)
4. **[A394431](../problems/oeis-A394431/notes/claude.md), priority 7.** Irvine: the smallest
   base maximizing the digit sum of n is ceiling((n+1)/2) for n > 8. Brute force n <= 3000.
   Proof: bases above n/2 give n - b + 1; below, s_b(n) <= (n mod b) + (n div b) (and
   <= 2 + n div 4 in base 2), which stays under ceiling(n/2) for n >= 9.
5. **[A241807](../problems/oeis-A241807/notes/claude.md), priority 8.** Alcover and Curtz
   (2014): numerator of (n^2+n+2)/((n+1)(n+2)(n+3)) is (n^2+n+2)/P(n mod 16) for an explicit
   16-periodic P. Checked n <= 10^6. Proof: (n^2+7n+14)(n^2+n+2) - (n+2)(n+1)(n+2)(n+3) = 16, so
   the gcd divides 16 and depends only on n mod 16.
6. **A358272 / A358319 (skipped as classical).** Werner Schulte's conjectures
   a(n) = Sum_{k<=n} gcd(k,n) * lambda(gcd(k,n)) and the same with (-1)^omega. Both are true,
   and I checked the prime-power computation by hand. But both entries already state
   a = phi * (n*lambda) and a = phi * (n*(-1)^omega) as Dirichlet convolutions (A358272 also
   has Oudra's explicit a(n) = Sum_{d|n} lambda(d) d phi(n/d)). The conjecture is then Cesàro's
   classical identity Sum_{k<=n} f(gcd(k,n)) = Sum_{d|n} f(d) phi(n/d). Earlier scouts skipped
   such classical consequences, so I did too.

## Other candidates looked at and skipped

- Trivially true, possible quick additions for a later scout: A373561 (Granvik: the weighted
  sum over k of [gcd(f,n) = k]*f is just Sum f = n^2 * Sum x^2, since gcd(f, n) always lies in
  1..n; priority 9 but almost no content), A292273 (Re(mu(n) i^n) = the defined sequence,
  immediate), A090634 (the averaging process gives F(n) = (2^n - 1)/(n 2^(n-1)) through
  Sum C(n-1,k-1)/k = (2^n - 1)/n; classical, also the n-cube resistance).
- Provable, not added for lack of rounds: A355076 (Rémy Sigrist: the denominator of
  Sum_{k<=n} fusc(k)/fusc(k+1) is 1 for n = 2*4^k - 1, 2*4^k - 2; the Calkin-Wilf level sums
  are (3*2^m - 1)/2 because each level is closed under x -> 1/x, so the sum up to 2^M - 1 is
  (3(2^M - 1) - M)/2, an integer iff M is odd, and fusc(2^M - 1)/fusc(2^M) = M; priority about 6).
- Essentially resolved: A360145 (T(n,k) = 3^(k-1) n - 2*A132894(k-1) follows from Sela Fried's
  proof for A359087, arXiv:2607.24832, Theorem 53, by linearity), A363228 (v2 of Fibonacci
  numbers, Lengyel 1995), A382437 (classical Chebyshev expansion of 2T_m(1 + x/2)).
- Hard or no handle: A398270 (FVS number = nk minus maximum induced tree: needs the maximum
  induced forest of a grid to be connectable), A397683 (needs Cohen's consecutive primitive
  roots), A402420 (largest w with no x^2 + y^3 + z^4 = w^5 solution), A400701 and A392003
  (cellular growth patterns; plausible but Lean-heavy), A373226 (Vicsek fractal with an
  awkward even-n convention), A379725 (involves all perfect numbers), the coordination-sequence
  and polygon-diagonal g.f.s, supercongruences, asymptotics.

## Next step

A241807 is the quickest (Bezout identity plus a 16-case `decide`). A394431 and A367175 need a
faithful Statement.lean and some elementary inequality work. All three need another family to
lock the statement first.
