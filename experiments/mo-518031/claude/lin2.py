"""Linear monic P, two-term Q, for mo-518031.

P = x + a with a >= 2, Q = c1 x^i + c2 x^(i+j) with c1, c2 = +-1, so ||Q|| = 2,
D = i + j, ||P|| = a + 1 and the bound is N = 2(a+1) + 2(D+1).
(a <= 0 is trivial or impossible: if 0 <= -a <= N then P(-a) = 0 forces Q(-a) = 0,
i.e. P | Q; if -a > N then N >= 2|a| + 2 > 2N, absurd. a = 1: the values 1..N+1
must all divide Q(-1), which has |Q(-1)| <= 2, impossible for N >= 2.)

P(n) | Q(n) for n = 0..N  <=>  every m in [a, a+N] divides Q(-a) = +-a^i (a^j - eta)
with eta = +-1. m = a+1 is coprime to a, so eta = (-1)^j (a >= 2).
For each m, the part of m coprime to a must divide a^j - eta; the a-part of m
divides a^i once i is large, which only helps a counterexample, so we ignore it
(this over-approximates the set of counterexamples).

For each (a, j) we find the first k >= 1 such that the a-coprime part of a+k does
not divide a^j - eta. A counterexample needs k_fail > N >= 2a + 2j + 4.
Usage: python lin2.py AMAX JMAX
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
    JMAX = int(sys.argv[2])
    t0 = time.time()
    best = (0.0, None)
    hits = []
    for a in range(2, AMAX + 1):
        for j in range(1, JMAX + 1):
            eta = 1 if j % 2 == 0 else -1
            need = 2 * a + 2 * j + 4  # k must survive up to N >= need
            k = 1
            while k <= need:
                m = coprime_part(a + k, a)
                if m > 1 and (pow(a, j, m) - eta) % m:
                    break
                k += 1
            ratio = (k - 1) / need
            if ratio > best[0]:
                best = (ratio, (a, j, k - 1, need))
            if k > need:
                hits.append((a, j))
    print(f"a in [2,{AMAX}], j in [1,{JMAX}]")
    print("best surviving fraction (a, j, k survived, needed):", best)
    print("candidates surviving the necessary test:", hits[:20], "count", len(hits))
    print(f"time {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()
