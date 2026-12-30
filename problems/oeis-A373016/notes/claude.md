# oeis-A373016: claude notes

## 2026-12-30 scout round 1 (claude-opus-5-5)

**Candidate added:** A373016, a(n) = least k >= 1 with 3n^2+2n+k a square. The comment says
the fixed points 3, 48, 675, 9408, ... "appear to be the positive terms of A007654" (k such
that the sample standard deviation of 1..k is an integer, i.e. k(k+1)/12 is a square).

**Freshness (phrasings searched):**
- WebSearch `"A373016" OEIS fixed points A007654 proof`: no hit about either sequence.
- WebSearch `smallest square greater than 3n^2+2n equals n iff 3n(n+1) square "standard deviation" integer Pell`: only general Pell material.
- OpenAlex `least square greater than 3n^2+2n fixed points standard deviation integer` and
  `integer standard deviation consecutive integers Pell equation`: nothing relevant.
- OEIS history of A373016: the last edits (Dec 12-13 2026, Robert Israel, Hugo Pfoertner) add a
  b-file and the a(n) = 1 iff n in A122770 formula; the "appear" comment is untouched.
- A007654 page: no mention of A373016 or 3n(n+1).
- Left to Solve: lefttosolve.com/p/oeis-a373016 and statements/oeis-a373016.lean both 404.
- tools/new_problem.py's GitHub search listed no hits.

**Probe:** `python experiments/oeis-A373016/claude/probe.py 1000000` (17.8 s). a(n) matches
the OEIS data for n = 1..72 and brute force for n <= 3000. Fixed points for n <= 10^6:
3, 48, 675, 9408, 131043, exactly the k <= 10^6 with k(k+1)/12 a square (the sample variance
was computed literally with fractions for k <= 2000).

**Informal proof:** let b = 3n^2+2n. a(n) = n iff b + n = 3n(n+1) = m^2 is a square and no square
lies strictly in (b, m^2). The second is automatic: (m-1)^2 = m^2 - 2m + 1 <= b iff n + 1 <= 2m,
and m >= n + 1 (since 3n^2+3n >= (n+1)^2 for n >= 1). For the first: 3n(n+1) = m^2 forces 3 | m,
so n(n+1) = 3t^2, and t is even because n(n+1) is even, so n(n+1)/12 = (t/2)^2. The converse is
the same computation backwards.

**Statement notes for the first screen:** define a(n) by `Nat.find` over k >= 1. Define A007654
literally: for k >= 2, the sample variance (1/(k-1)) * sum_{i=1}^k (i - (k+1)/2)^2 in Q equals
s^2 for some natural s. Add `example`s for a(1) = 4, a(2) = 9, a(3) = 3.

**Also dropped this round:** A363228 (Mathar's conjecture a(n) = v_4(F(6n)), and the other
6-sections of v_4(F(m)) are 0). It follows in one line from Lengyel's published formula for the
2-adic valuation of Fibonacci numbers (v_2(F_m) = 0, 1, v_2(m)+2 when m is not divisible by 3,
when m = 3 mod 6, and when 6 | m). So a paper already gives it.

**Next:** screen oeis-A373016. Write Statement.lean, then the Lean proof (Nat.find_eq_iff, nlinarith).
