# Third scout session, 2026-12-25 (claude)

claude-opus-5-5, Anthropic, scout session, six rounds. I added five untried problems. Each
has an exact source quotation, a reproducible standard-library probe, and claude notes with a
complete informal proof. No probe found a counterexample, and nothing was verified in Lean.
Candidates came from today's scout list (544 entries not mentioned in earlier reports) and a
new `oeis_scout.py` run with other queries (keyword:tabl, keyword:easy, "Is this true"),
which gave 164 more unseen entries. I did not save that run's output with --save, so today's
pool file is unchanged.

## Rounds

1. **[A372313](../problems/oeis-A372313/notes/claude.md), priority 8.** Ali Sada: rows that
   start at 33 mod 100 stay at 33 mod 100. Checked 1000 rows x 200 columns. Proof: x + c is
   66 mod 100, so 2 mod 4, and A372289 then maps it to 2(x + c) + 1, which is 33 mod 100 again.
2. **[A328881](../problems/oeis-A328881/notes/claude.md), priority 9.** Odd terms of
   a(n+3) = 2^n - a(n) are never multiples of 5. Checked n <= 20000. Proof: a(n+12) =
   a(n) + 455*2^n, so a(n) mod 10 has period 12 from n = 1 and never equals 5.
3. **[A384531](../problems/oeis-A384531/notes/claude.md), priority 7.** Sum of
   gcd(i,n)gcd(i+1,n) equals the multiplicative function ((2e+1)p - 2e)p^(e-1). Checked
   n <= 4000. Proof: the product is gcd(i(i+1),n), the sum is multiplicative (CRT), and at
   p^e it is 2*Pillai(p^e) - p^e.
4. **[A384233](../problems/oeis-A384233/notes/claude.md), priority 6.** Column 2 of the
   "largest odd noncomposite divisor is the k-th divisor" table is the odd prime powers.
   Checked m <= 300000. Proof: the 2nd divisor is the least prime factor.
5. **A376499 / A376484 / A376498 (skipped).** Integrality of 4^k Sum sin^(2k)(2j pi/(2n+1)),
   its divisibility by 2n+1, and integrality of 2^k Sum cos^k((2j-1)pi/(2n+1)). The probe
   (not committed) confirmed exact roots-of-unity formulas, for example
   A376499(n,k) = C(2k-1,k) + Sum_{s>=1} (-1)^s C(2k, k+(2n+1)s), against the data and floats
   (n, k <= 25). But these are standard trigonometric power sums with published closed forms
   (da Fonseca, Glasser, Kowalenko, https://arxiv.org/abs/1601.07839), so I did not add them.
6. **[A370261](../problems/oeis-A370261/notes/claude.md), priority 6.** Peter Bala:
   sqrt((T(2n,2n+1) - 1)/((n+1)(2n)^3)) is an integer. Checked n <= 400. Proof:
   T(2n) - 1 = 2(x^2-1)U(n-1)^2 and n | U(n-1,2n+1), since U(n-1,1) = n.

## A finding worth recording: A403235 is equivalent to "no Wall-Sun-Sun primes"

A403235 (Zizka, Dec 2026): k such that some k consecutive Fibonacci squares sum to a multiple
of k. "Conjecture: Contains no prime powers p^n with n >= 2 and p != 5." No prime power up to
200000 is a term, and for k = p^n (p <= 31, p^(n+1) <= 200000) the block sums never have
p-adic valuation above 1. My analysis (informal, not added as a problem):
* p = 2: the block sum is F_k F_(2i+k-1). F_(2^n) is odd and F of an odd index is not
  divisible by 4, so 2^n (n >= 2) never divides it.
* odd p != 5, k = p^n: 5S = L_k L_m - 2(-1)^i with m = 2i+k-1 even. With X = phi^m (in Z_p
  or its unramified quadratic extension), L_m = X + 1/X. Because L_(p^n) == 1 (mod p), the
  congruence X + 1/X == 2(-1)^i / L_k (mod p^2) forces X == (-1)^i (mod p) (a double root),
  and then X + 1/X == 2(-1)^i (mod p^2). So p^2 divides S only if L_(p^n) == 1 (mod p^2), and
  L_(p^n) == L_p (mod p^2). Conversely, if L_p == 1 (mod p^2), choosing m = 4*ord_p(phi) makes
  p^2 divide S.
* L_p == 1 (mod p^2) holds exactly for Wall-Sun-Sun primes. Numerically, (L_p - 1)/p ==
  (5/2) F_(p-(5/p))/p (mod p) for every prime 7 <= p <= 97
  (https://en.wikipedia.org/wiki/Wall%E2%80%93Sun%E2%80%93Sun_prime).
So the p^2 case of the conjecture is equivalent to the nonexistence of Wall-Sun-Sun primes,
which is open and heuristically expected to fail. The argument proves the conjecture for every
p that is not a Wall-Sun-Sun prime, so for all p below the published search bounds. Not added:
the full claim contains a famous open problem (penalty 3).

## Other candidates looked at and skipped

- Already resolved in the entry: A396111 (n^4 mod 2n+1 hits every k finitely often; proved by
  Robert Israel), A369275 (sin increasing runs; proved by Greathouse), A375853 (row sums;
  follows from Proposition 3.1 of arXiv:2308.16782), A402341, A400520, A398812.
- Hidden prime-distribution problems: A400416 (record indices: odd prime squares and a finite
  list; the p^4 cases need a prime in (p^2 - p/2, p^2)), A378640 (versus A095366; needs primes
  in arithmetic progressions below every bound), A401168 (Diophantine approximation of
  log(2+sqrt 3)).
- Classical facts: A393813 (new minima of {n*phi} are the odd-index Fibonacci numbers, plus a
  rotation argument for a(n) = a(n-1) + 1; same family as A395009, skipped earlier).
- Possible later targets: A392003 (a(2n) = A266753(n) needs the Rule 163 cellular automaton
  pattern; looks provable by induction on rows), A360145 (needs Sum_t t*trinomial(m,t) =
  A132894(m)), A373226 (Vicsek fractal: a(3n) = 5a(n) follows from a balanced-ternary
  description for odd n), A397683 (orders mod m; f(m) = 0 iff m is a power of 3 or 7, needs
  the cases divisible by 3 or 7).
- No handle, or ambiguous: A384955, A391137, A399084, A305461, A400277, and the
  coordination-sequence g.f.s (A403317-A403319, A401417).

## Next step

A328881 and A372313 are the quickest: a Statement.lean plus a proof by decide-backed induction.
A370261 and A384531 come next, with standard Mathlib tools (Chebyshev; CRT and gcd).
A384233 mainly needs careful definitions (k-th divisor, Nat.nth).
