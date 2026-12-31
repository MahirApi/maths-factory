"""Linear monic P, three-term Q, for mo-518031.

P = x + a (a >= 2; a <= 1 is trivial or impossible, see lin2.py),
Q = x^i (c1 + c2 x^j + c3 x^l), 0 < j < l, c's = +-1, ||Q|| = 3, D = i + l,
bound N = 2(a+1) + 3(D+1) >= 2a + 3l + 5.
P(n) | Q(n) for n = 0..N  <=>  every m in [a, a+N] divides
Q(-a) = (-a)^i * T,  T = c1 + c2 (-a)^j + c3 (-a)^l.
Necessary (ignoring the a-part of m, which large i absorbs): the a-coprime part of
every m = a + k, 1 <= k <= 2a + 3l + 5, divides T. We count (a, j, l, signs)
surviving that test. Usage: python lin3.py AMAX LMAX
"""
import math
import sys
import time


def coprime_part(m, a):
    g = math.gcd(m, a)
    while g > 1:
        m //= g
        g = math.gcd(m, a)
    return m


def main():
    AMAX = int(sys.argv[1])
    LMAX = int(sys.argv[2])
    t0 = time.time()
    best = (0.0, None)
    hits = []
    tests = 0
    for a in range(2, AMAX + 1):
        cp = [coprime_part(a + k, a) for k in range(0, 2 * a + 3 * LMAX + 6)]
        for l in range(2, LMAX + 1):
            need = 2 * a + 3 * l + 5
            for j in range(1, l):
                for c2 in (1, -1):
                    for c3 in (1, -1):
                        tests += 1
                        k = 1
                        while k <= need:
                            m = cp[k]
                            if m > 1 and (1 + c2 * pow(-a, j, m) + c3 * pow(-a, l, m)) % m:
                                break
                            k += 1
                        ratio = (k - 1) / need
                        if ratio > best[0]:
                            best = (ratio, (a, j, l, c2, c3, k - 1, need))
                        if k > need:
                            hits.append((a, j, l, c2, c3))
    print(f"a in [2,{AMAX}], 0<j<l<={LMAX}: {tests} tests (c1 = 1 wlog)")
    print("best surviving fraction (a, j, l, c2, c3, k survived, needed):", best)
    print("candidates surviving the necessary test:", hits[:20], "count", len(hits))
    print(f"time {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()
