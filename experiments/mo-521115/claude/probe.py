"""Probe for mo-521115 (generalised IMO 1988 Q6).

Property P(n): for all positive integers x_1..x_n, if
    k = (sum x_i^2) / (prod x_i + 1)
is an integer, then k is a sum of n-1 POSITIVE squares.

Call k "bad" for n if k is not a sum of exactly n-1 positive squares.
P(n) fails iff some solution has bad k.

Vieta jumping: replacing x_i by k*prod_{j!=i} x_j - x_i = (S_i - k)/x_i keeps k.
If the new value is 0 then k = S_i is a sum of n-1 positive squares (good k).
So for a bad k we can descend to a solution that is minimal: for every i the
jumped value is either < 0 or >= x_i.  Writing x for the largest entry,
y for the second largest and Q for the product of the other n-2 entries:

  case A (jump of x is negative): x(x - kP) = k - S with x - kP >= 1, so
          every entry is < k and the other squares sum to less than k.
  case B (jump of x is >= x): x^2 <= S - k, jump <= (n-1)y, so
          kQ <= n-1+sqrt(n-1); with C = sum of squares of the n-2 small
          entries, y^2 + x^2 + C = k(Qxy+1) and x^2 <= y^2 + C - k.
          kQ >= 3 forces y^2 <= 3C; kQ <= 2 gives no bad solution for n >= 3
          (checked below by the same search with k*Q <= 2 included).

The search below enumerates both cases completely (this is an informal
argument, not a proof) and also records witnesses for the failing n.
Standard library only.  Usage: python probe.py [N]  (default N = 400).
"""
import math
import sys
from functools import lru_cache


def bad_k(k, m):
    """True if k is NOT a sum of exactly m positive squares."""
    if k < m:
        return True
    r = k - m  # write r as a sum of at most m numbers from {3, 8, 15, ...}
    vals = [t * t - 1 for t in range(2, math.isqrt(r + 1) + 1)]
    INF = 10 ** 9
    best = [0] + [INF] * r
    for s in range(1, r + 1):
        for v in vals:
            if v > s:
                break
            if best[s - v] + 1 < best[s]:
                best[s] = best[s - v] + 1
    return best[r] > m


def mult_partitions(q, minf=2):
    """Multisets of factors >= minf (non-decreasing) with product q."""
    if q == 1:
        yield ()
        return
    f = minf
    while f * f <= q:
        if q % f == 0:
            for rest in mult_partitions(q // f, f):
                yield (f,) + rest
        f += 1
    if q >= minf:
        yield (q,)


def witnesses(n, stop_at_first=False):
    """Return list of (k, tuple-description) with bad k found by the search."""
    m = n - 1
    found = []
    bad_cache = {}

    def isbad(k):
        if k not in bad_cache:
            bad_cache[k] = bad_k(k, m)
        return bad_cache[k]

    # case B: n-2 small entries with product Q, two large entries y <= x
    qmax = int(n - 1 + math.isqrt(n - 1) + 1)
    for Q in range(1, qmax + 1):
        for part in mult_partitions(Q):
            if len(part) > n - 2:
                continue
            C = (n - 2 - len(part)) + sum(f * f for f in part)
            ymax = math.isqrt(3 * C) + 1
            for y in range(1, ymax + 1):
                xmax = math.isqrt(y * y + C)
                for x in range(y, xmax + 1):
                    num = x * x + y * y + C
                    den = Q * x * y + 1
                    if num % den == 0:
                        k = num // den
                        if isbad(k):
                            found.append((k, ("B", part, y, x)))
                            if stop_at_first:
                                return found
    # case A: largest entry x < k, others have square sum < k
    kmax = m + 14
    for k in range(1, kmax + 1):
        if not isbad(k):
            continue
        extra = k - m  # others: n-1 entries, sum of squares < k
        # non-1 entries among the others: sum of (f^2-1) < extra
        def gen(budget, minf):
            yield ()
            f = minf
            while f * f - 1 < budget:
                for rest in gen(budget - (f * f - 1), f):
                    yield (f,) + rest
                f += 1
        if extra <= 0:
            continue
        for part in gen(extra, 2):
            if len(part) > n - 1:
                continue
            S = (n - 1 - len(part)) + sum(f * f for f in part)
            P = 1
            for f in part:
                P *= f
            for x in range(1, k):
                if x * x + S == k * (x * P + 1):
                    found.append((k, ("A", part, x)))
                    if stop_at_first:
                        return found
    return found


def main():
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 400
    holds = []
    sample = {}
    for n in range(2, N + 1):
        w = witnesses(n, stop_at_first=(n > 60))
        if not w:
            holds.append(n)
        elif n <= 60 or all(n % p for p in range(2, math.isqrt(n) + 1)):
            sample[n] = w[0]
    print("n in [2,%d] where the search finds no bad k:" % N, holds)
    for n in sorted(sample):
        if n <= 60 or n % 50 == 1 or all(n % p for p in range(2, math.isqrt(n) + 1)) and n < 200:
            print(n, sample[n])


if __name__ == "__main__":
    main()
