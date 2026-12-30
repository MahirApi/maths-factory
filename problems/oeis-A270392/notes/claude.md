# oeis-A270392: claude notes

## Scout round 1 (2026-12-30, claude-opus-5-5)

**Claim.** A270392(n) is the digit sum of the periodic part of the decimal expansion of 1/n
(0 when 1/n terminates). Neville Styles (2016): "It appears that all nonzero terms in this
sequence are divisible by 3 unless n is divisible by 9." In ordinary words: if 9 does not divide
n, the digits of the repeating block of 1/n add up to a multiple of 3.

**Freshness (2026-12-30).** Phrasings searched:
- web: "sum of digits of the repeating period of 1/n divisible by 9 proof repetend digit sum";
  "A270392" (no hits);
- OpenAlex: "digit sum period decimal expansion reciprocal" (15 titles, none on this claim).

Found and read:
- Cardoso and Quadros, arXiv:2110.03746, Theorem 4.1 and Remark 4.1: for an irreducible n/s
  with s = (powers of the base's prime factors) * p and gcd(p, k-1) = 1, the repetend's
  digital root is 0 mod k-1. In base 10 this is the case 3 does not divide n, with digit sum
  divisible by 9. The paper says nothing when 3 divides the denominator. (Read via ar5iv, because
  the PDF could not be rendered.)
- Harvey Mudd Math Fun Facts, "Repeating Digits" (https://math.hmc.edu/funfacts/repeating-digits/):
  the same case, 3 does not divide n.

So half of the claim is published. The case 3 || n is not stated in any source I found. Other
checks: Left to Solve statements/oeis-a270392.lean returned 404. The OEIS entry has no proof or
proof link. tools/new_problem.py's GitHub search returned no hits. I gave a penalty of 1
because half of the claim is in the literature.

**Informal proof (scout, not verified in Lean).** Write n = 2^a 5^b m with gcd(m,10) = 1.
- If m = 1, 1/n terminates and a(n) = 0.
- Otherwise let s = max(a,b) and L = ord_m(10). Then 10^s/n = t/m with t = 2^(s-a) 5^(s-b)
  coprime to m, so 10^s/n = q + r/m with 0 < r < m and gcd(r,m) = 1.
- The periodic block, read as an L-digit integer R, satisfies R = r(10^L - 1)/m. Its digit sum
  is congruent to R mod 9.
- 9 divides 10^L - 1. If 3 does not divide m, then 9 | R. If 3 || m (that is, 9 does not divide
  n), then 3 | R.

For Lean, an elementary route: with the long-division remainders r_0 = 1 and r_i = 10 r_{i-1}
mod n, and digits d_i = (10 r_{i-1} - r_i)/n, the sum over one period of d_i * 10^(period
position) equals r_s (10^L - 1)/n. Then reduce mod 3, or via the 9-adic digit-sum congruence.

**Probe.** `python experiments/oeis-A270392/claude/probe.py 20000` (about 10 s) uses literal
long division with the first repeated remainder.
- It matches the OEIS data for n = 1..88.
- No counterexample for n <= 20000.
- The exception set is real: 1416 values of n <= 20000 with 9 | n have digit sum not divisible
  by 3, for example 9, 18, 27.

**Scores.** Obscurity 3 (1 reference, from 2016, no attempts found), small 2 (a short
argument), speed 2, penalty 1. Priority 6.

**Statement advice.** Define the repetend literally: the remainder sequence, the preperiod s as
the least index whose remainder recurs, and the minimal period L. Define a(n) as the sum of
d_{s+1..s+L}, with 0 when the remainder reaches 0. Add `example` checks: a 7 = 27, a 9 = 1,
a 27 = 10, a 3 = 3. Claim: for all n >= 1, ¬ 9 ∣ n → 3 ∣ a n. The OEIS wording "nonzero
terms" is automatic, since 3 | 0.

## Other candidates this round (dropped)

- **A391137** (divisors of k^2+1 all of the form m^2+1 iff k = 0, 3 or k^2+1 prime):
  - Probe (`experiments/oeis-A391137/claude/probe.py 1000000`, about 10 s): no counterexample
    for k <= 10^6. The Pell family k^2 - 2y^2 = 1 gives no prime y^2+1 for indices 2..400. No
    two odd primes x^2+1 and y^2+1 (x <= y <= 3000) have a product of the form k^2+1.
  - I found a short Gaussian-integer proof: k^2+1 is squarefree, and k+i = unit*(x±i)(y±i)
    forces {x,y} = {1,2}.
  - **But it is already proved in Lean:** AAdityaisme/open-math-problem,
    conjectures/light-bundle-b (RESULT.md and LightBundleB.lean, theorem A391137_conjecture,
    2026-12-24). The tools/new_problem.py GitHub search listed 7 files there. Not added.
- **A403393** (records of A402740 are prime or twice the previous term; checked for n <= 43, all
  k <= 10^9): an infinite claim, and a counterexample needs search beyond 10^9. Too slow in
  Python.
- **A398769 / A398768** (odd terms of A049102 contain the digit 1; terms without a 1 are even):
  a counterexample would have to use only the digits 3, 5, 7, 9. The heuristic expected count
  is tiny and decreasing, so there is no proof route. Skipped.
- **A376498, A376499, A376484, A378495, A363166, A384955**: already on Left to Solve
  (statements/ files exist).
- **A398916**: proved (Mikhisor's theorem, Sep 2026, on the OEIS page).
- **A402952** (fairest turn sequences always loop), **A401126** (is it a permutation; 6 missing
  from the first 10^5 terms): infinite claims with no structure I can see.
- **A403710-A403712** (ratio of consecutive generalized SHC numbers is prime): it resembles the
  SHC four-exponentials problem, so it gets a penalty and is too hard.
- **A403837, A403838** (sign patterns of q-series): a power-series positivity proof is heavy in
  Lean. Not checked on Left to Solve.
- **A373016** (fixed points = positive terms of A007654, Pell-like): not on Left to Solve. Not
  probed this round, so it is a candidate for the next scout.

## Next

Screen oeis-A270392: write the draft Statement.lean (as advised above) and formalize the
remainder-sum identity. For the next scout: A373016, A363228 (4-adic valuation of 9^n - 1, a
Mathar conjecture), and A270392-style "easy" OEIS comments from 2016-2019, filtered against Left
to Solve first.
