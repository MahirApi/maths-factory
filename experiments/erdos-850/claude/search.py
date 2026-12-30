"""Erdos 850 sanity search: pairs x < y <= N with rad(x+i) = rad(y+i), i = 0,1,2.

Key fact: every prime p | (y+i) also divides x+i, hence p | y - x.  So
R = rad(y(y+1)(y+2)) divides y - x, and x = y - k*R with k >= 1, x >= 1.
Also reports two-term (Benelux) pairs as a check against known data (75, 1215).
Standard library only; deterministic.
"""
import sys
import time

N = int(sys.argv[1]) if len(sys.argv) > 1 else 10**6
t0 = time.time()
M = N + 3
rad = [1] * M
for p in range(2, M):
    if rad[p] == 1:  # p is prime (no smaller prime factor recorded)
        for m in range(p, M, p):
            rad[m] *= p
rad[0] = 0

def lcm_rad(a, b):
    from math import gcd
    return a * b // gcd(a, b)

three = []
two = []
for y in range(2, N + 1):
    r01 = lcm_rad(rad[y], rad[y + 1])
    if r01 >= y:
        continue
    for x in range(y - r01, 0, -r01):
        if rad[x] == rad[y] and rad[x + 1] == rad[y + 1]:
            two.append((x, y))
            if rad[x + 2] == rad[y + 2]:
                three.append((x, y))
print("N =", N)
print("two-term pairs (x<y<=N):", two[:20], "count", len(two))
print("three-term pairs:", three)
print("time %.1fs" % (time.time() - t0))
