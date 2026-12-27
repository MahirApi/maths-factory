"""Probe for OEIS A384531 (claude, 2026-12-25).

A384531: multiplicative with a(p^e) = ((2e+1)p - 2e) p^(e-1).
Conjecture (formula section): a(n) = Sum_{i=1..n} gcd(i, n) * gcd(i+1, n).

Run: python experiments/oeis-A384531/claude/probe.py [N]   (N = 4000: about 10 s)
"""
import sys
from math import gcd

N = int(sys.argv[1]) if len(sys.argv) > 1 else 4000

def factor(n):
    f, p = {}, 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f

def a(n):
    r = 1
    for p, e in factor(n).items():
        r *= ((2 * e + 1) * p - 2 * e) * p ** (e - 1)
    return r

DATA = [1, 4, 7, 12, 13, 28, 19, 32, 33, 52, 31, 84, 37, 76, 91, 80, 49, 132, 55, 156, 133,
        124, 67, 224, 105, 148, 135, 228, 85, 364, 91, 192, 217, 196, 247, 396, 109, 220, 259,
        416, 121, 532, 127, 372, 429, 268, 139, 560, 217, 420, 343, 444, 157, 540, 403, 608,
        385, 340, 175, 1092]
print("formula matches the OEIS data:", [a(n) for n in range(1, len(DATA) + 1)] == DATA)

bad = []
for n in range(1, N + 1):
    s = sum(gcd(i, n) * gcd(i + 1, n) for i in range(1, n + 1))
    if s != a(n):
        bad.append(n)
print(f"n <= {N}: mismatches {bad[:10]} (count {len(bad)})")

# Ingredients of the proof, checked numerically:
# (1) gcd(i,n)*gcd(i+1,n) = gcd(i*(i+1), n), since gcd(i, i+1) = 1.
ok1 = all(gcd(i, n) * gcd(i + 1, n) == gcd(i * (i + 1), n)
          for n in range(1, 300) for i in range(1, n + 1))
# (2) sum_{i=1..n} gcd(i(i+1), n) = n * sum_{d | n} phi(d) * 2^omega(d) / d.
def phi(n):
    r = n
    for p in factor(n):
        r = r // p * (p - 1)
    return r
ok2 = all(sum(gcd(i * (i + 1), n) for i in range(1, n + 1))
          == sum(phi(d) * 2 ** len(factor(d)) * (n // d) for d in range(1, n + 1) if n % d == 0)
          for n in range(1, 600))
print("gcd(i,n)gcd(i+1,n) = gcd(i(i+1),n):", ok1, "| divisor-sum form:", ok2)
