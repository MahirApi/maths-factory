"""Probe for MathOverflow 516491 (conjecture on 2-dense squarefree numbers, A380328).

T(j, m) = least k >= 1 with gcd(j + (2m-1)*C(k,2), (2m-1)*k) > 1   (PARI `until` tests k = 1 first)
b(n)    = least q >= 1 with T(j, n) = T(j+q, n) for all 1 <= j <= q.
a       = A380328: squarefree numbers whose consecutive divisors have ratio <= 2.
Claims tested: (1) b(n) is in A380328; (2, UPD1) b(n) = largest d | 4n-2 with d in A380328.

Usage: python experiments/mo-516491/claude/probe.py [N]   (default N = 300)
"""
import sys
import time
from math import gcd, comb

N = int(sys.argv[1]) if len(sys.argv) > 1 else 300
t0 = time.time()


def T(j, m):
    M = 2 * m - 1
    k = 1
    while gcd(j + M * comb(k, 2), M * k) <= 1:
        k += 1
        if k > 10 ** 6:
            raise RuntimeError("T did not terminate")
    return k


def in_a(x):
    d = 2
    y = x
    while d * d <= y:
        if y % (d * d) == 0:
            return False
        if y % d == 0:
            y //= d
        d += 1
    ds = [e for e in range(1, x + 1) if x % e == 0]
    return all(ds[i + 1] <= 2 * ds[i] for i in range(len(ds) - 1))


def b(n):
    cache = {}

    def t(j):
        if j not in cache:
            cache[j] = T(j, n)
        return cache[j]

    q = 1
    while True:
        if all(t(j) == t(j + q) for j in range(1, q + 1)):
            return q
        q += 1


fail1 = []
fail2 = []
for n in range(1, N + 1):
    v = b(n)
    target = max(d for d in range(1, 4 * n - 1) if (4 * n - 2) % d == 0 and in_a(d))
    if not in_a(v):
        fail1.append((n, v))
    if v != target:
        fail2.append((n, v, target))
print("n = 1..%d" % N)
print("b(1..12) =", [b(n) for n in range(1, 13)])
print("claim 1 failures:", fail1[:20])
print("claim 2 failures:", fail2[:20])
print("time %.1f s" % (time.time() - t0))
