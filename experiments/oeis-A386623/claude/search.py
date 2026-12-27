"""Search for k with k - A224787(k) = 1 (A224787 = sum of cubes of prime factors with multiplicity).

Write k = m * P with P the smallest prime factor of k.  Since s is totally additive,
s(k) = s(m) + P^3, so k - s(k) = 1 becomes  P * (m - P^2) = 1 + s(m).
For each cofactor m <= N we solve this cubic in P (at most two positive roots, found by
bisection on the two monotone pieces of P*(m - P^2)) and test the roots.

Coverage: every k with k / spf(k) <= N.  A solution with >= 3 prime factors has
spf(k)^3 <= k, so m = k/P >= P^2; k prime or a product of two primes never works
(P*Q - P^3 - Q^3 < 0).  So all solutions k <= 2N are found, and every solution whose cofactor
k/spf(k) is at most N.

Usage: python experiments/oeis-A386623/claude/search.py [N]      (default N = 2*10^7)
Result (2026-12-25): N = 2*10^7 in about 75 s, ~250 MB RAM: solutions 1925 and
8025266717 = 13*383*827*1949 (k = 1 is the trivial extra solution, not searched).
"""
import math
import sys
import time
from array import array

N = int(sys.argv[1]) if len(sys.argv) > 1 else 2 * 10**7
CAP = 2**63
t0 = time.time()
spf = array('I', [0]) * (N + 1)
for i in range(2, N + 1):
    if spf[i] == 0:
        for j in range(i, N + 1, i):
            if spf[j] == 0:
                spf[j] = i
s = array('Q', [0]) * (N + 1)  # s(m), saturated at CAP (large values can never match)
for m in range(2, N + 1):
    p = spf[m]
    s[m] = min(s[m // p] + p * p * p, CAP)


def isprime(n: int) -> bool:
    if n < 2:
        return False
    if n <= N:
        return spf[n] == n
    return all(n % q for q in range(2, math.isqrt(n) + 1))


sols = set()
for m in range(2, N + 1):
    t = 1 + s[m]
    if 27 * t * t > 4 * m ** 3:  # t exceeds max of P*(m - P^2), attained at P = sqrt(m/3)
        continue
    r, c = math.isqrt(m), math.isqrt(m // 3)
    for lo, hi, increasing in ((1, c + 1, True), (c, r + 1, False)):
        a, b = lo, hi
        while a < b:
            mid = (a + b) // 2
            if (mid * (m - mid * mid) < t) == increasing:
                a = mid + 1
            else:
                b = mid
        for P in (a - 1, a, a + 1):
            if P >= 2 and P * P < m and P * (m - P * P) == t and isprime(P):
                sols.add(m * P)

for k in sorted(sols):
    f, n, q = [], k, 2
    while q * q <= n:
        while n % q == 0:
            f.append(q)
            n //= q
        q += 1
    if n > 1:
        f.append(n)
    print(k, f, "k - sum p^3 =", k - sum(x ** 3 for x in f))
print(f"N = {N}, {time.time() - t0:.1f} s")
