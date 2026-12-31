"""Search for collisions sigma_{-k}(m) = sigma_{-k}(n), m != n, m, n <= N.

Since 1 <= sigma_k(n)/n^k < zeta(k) < 2 for k >= 2, equal fractional parts is the
same as equal values.  We sieve float values of sum_{d|n} d^{-k}, sort, and check
every pair closer than TOL exactly with Fractions (via multiplicativity).

Usage: python experiments/oeis-A001157/claude/collisions.py N k [k ...]
"""
import sys
import time
from fractions import Fraction

TOL = 1e-11


def exact(n, k):
    # sigma_k(n) / n^k as a Fraction, from the factorisation
    num = 0
    m = n
    s = 1
    p = 2
    while p * p <= m:
        if m % p == 0:
            t = 1
            pk = 1
            while m % p == 0:
                m //= p
                pk *= p ** k
                t = t * p ** k + 1
            s *= t
        p += 1
    if m > 1:
        s *= m ** k + 1
    return Fraction(s, n ** k)


def run(N, k):
    t0 = time.time()
    v = [0.0] * (N + 1)
    for d in range(1, N + 1):
        w = 1.0 / float(d) ** k
        for m in range(d, N + 1, d):
            v[m] += w
    order = sorted(range(1, N + 1), key=v.__getitem__)
    near = 0
    hits = []
    for i in range(len(order) - 1):
        a = order[i]
        j = i + 1
        while j < len(order) and v[order[j]] - v[a] < TOL:
            b = order[j]
            near += 1
            if exact(a, k) == exact(b, k):
                hits.append((a, b))
            j += 1
    # minimal positive gap among adjacent sorted values (float)
    mingap = min(v[order[i + 1]] - v[order[i]] for i in range(len(order) - 1))
    print(f"k={k} N={N}: near pairs (<{TOL}) checked exactly: {near}, "
          f"exact collisions: {hits}, min float gap {mingap:.3e}, "
          f"time {time.time() - t0:.1f}s", flush=True)


if __name__ == "__main__":
    N = int(sys.argv[1])
    for k in map(int, sys.argv[2:]):
        run(N, k)
