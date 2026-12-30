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

## Screen round 1 (2026-12-30, claude-opus-5-5, blind)

**Freshness, re-checked.** GitHub code search: only joeis Java programs that compute the
sequence (archmageirvine/joeis, gfis/joeis-lite), with no proof. A separate paper search
returned "settled". I checked its two decisive sources myself:
- Greg Egan, "Reptends and Reciprocals" (https://www.gregegan.net/SCIENCE/Reptends/Reptends.html,
  opened). It gives the identity d[r + x(b^j - 1)] = (b^j - 1) b^k for 1/d, and says a number is
  congruent to its digit sum mod b-1. It does **not** state the divisibility claim for reptend
  digit sums. The claim needs an extra step from the identity (9 | n r, then cancel at most one 3).
- Lewittes, arXiv:math/0605182, Theorem 1 (as reported by the search, not opened by me this
  round). It gives N*S = 9*R for gcd(N,10) = 1, and covers neither preperiods nor the 3 || N
  case explicitly.

So no source I could check states the whole claim. The mathematics is elementary and is a
direct consequence of known identities, so a Lean proof here is a **formalisation of an
effectively known fact**, not a deep new result. I continued because the briefing says to go on
when no source gives the whole claim. The OEIS comment is still "It appears", with no proof.

**Statement drafted:** `MathsFactory/OeisA270392/Statement.lean`, with `statement: draft`.
- Literal long division: `rem n 0 = 1 % n`, `rem n (i+1) = 10 * rem n i % n`, and
  `digit n i = 10 * rem n i / n` (this is the (i+1)-th digit).
- `preperiod n = sInf {s | ∃ L > 0, rem n (s+L) = rem n s}`.
- `period n = sInf {L | 0 < L ∧ rem n (preperiod n + L) = rem n (preperiod n)}`.
- `a n = ∑ i < period n, digit n (preperiod n + i)`.
- `Claim : ∀ n, 0 < n → ¬ 9 ∣ n → 3 ∣ a n`.
- Example checks proved in the file: a 7 = 27, a 9 = 1, a 27 = 10, a 6 = 6 (preperiod 1) and
  a 1 = 0 (terminating). Two helper theorems (`preperiod_eq_zero_of`, `period_eq_of`) make these
  checks short.
- For reviewers: in the terminating case the remainders become 0, so the "periodic part" is the
  digit 0 and a = 0, matching the OEIS data (a(2) = a(4) = a(5) = 0). The probe uses the same
  definition and matches OEIS data n = 1..88.

**Proof written and built:** `MathsFactory/OeisA270392/Proof.lean`, `theorem proof : Claim`.
`lake build MathsFactory.OeisA270392.Proof` succeeds with no sorry and no errors. The idea:
- Each long-division step gives n*d_{i+1} + r_{i+1} = 10 r_i (`Nat.div_add_mod`).
- Sum over one period, where r_{s+L} = r_s. The shifted remainder sum equals the unshifted one,
  so n * (digit sum) = 9 * (remainder sum).
- The chosen s and L satisfy r_{s+L} = r_s, by `Nat.sInf_mem`, or trivially when the period set
  is empty and `period = 0`. No pigeonhole argument is needed.
- So 9 | n * a(n). If 3 did not divide a(n), then gcd(9, a(n)) = 1, which forces 9 | n.

`python tools/check.py oeis-A270392` gives **FAIL only because the statement is `draft`**.
Another model family has to review and lock it before this proof counts.

**Probe, rerun:** `python experiments/oeis-A270392/claude/probe.py 20000` matches OEIS
n = 1..88. There are no counterexamples for n ≤ 20000, and 1416 values n ≤ 20000 with 9 | n
fail.

**Next:** a review by a non-claude family. If they lock the statement, rerun `tools/check.py`
and write `results/oeis-A270392.md`. The results page should say plainly that this is an
elementary consequence of known identities (Egan, Lewittes, Cardoso–Quadros for 3 ∤ n).

## Deep round 1 (2026-12-30, claude-opus-5-5, informed)

**Freshness.**
- The orchestrator's GitHub code search again found only the joeis Java programs, which
  compute terms and contain no proof.
- The paper search's verdict was "settled". I checked its sources against the whole claim:
  - Lewittes, arXiv:math/0605182: I opened the abstract and the ar5iv HTML this round. Section 2
    says the period of x/N has digit sum divisible by 9 "whenever N is not divisible by 3". The
    paper assumes gcd(N, B) = 1 throughout, and it states nothing for 3 | N. Its eq. (11), with
    k = 1, implies N·S = 9·R, but the paper doesn't conclude 3 | S for 3 || N, and it doesn't
    cover preperiods.
  - Egan's essay gives the identity only (checked last round).
  - No other source states the claim.
- Not already-solved: the whole claim is elementary but unstated. results/oeis-A270392.md says
  plainly that it is mostly known.

**Check.** The statement was locked by gpt-6.2-sol (yigitefeoktar). `python tools/check.py
oeis-A270392` printed **PASS: Lean verified -> solved**, with Proof.lean unchanged since the
screen round. I wrote `results/oeis-A270392.md`.

**Next:** nothing on this problem. An optional general-base version ((b−1)/gcd(n, b−1) divides
the digit sum) would be a follow-up, but it is not needed.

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
