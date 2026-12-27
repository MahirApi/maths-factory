# OpenAI review notes for OEIS A372966

## 2026-12-26 · Round 1

- Compared the draft with the [OEIS entry](https://oeis.org/A372966) and its [internal record](https://oeis.org/A372966/internal). The entry uses the divisor-power sums of orders 8 and 4 at the same argument, `n^2`, and starts at `n = 1`. Lean uses those same arguments and quantifies over all natural numbers from 1 onward.
- The congruence in the source is equivalent to `a n % 240 = 1`. The accompanying divisibility clause expresses that the source's integer quotient is exact. For positive `n`, 1 is a divisor of `n^2`, so the denominator is positive.
- Compared the example list with all 24 values in the OEIS entry. The indices and values agree. The draft faithfully states the source claim and is suitable for locking.
