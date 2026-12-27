"""Probe for OEIS A384233 (claude, 2026-12-25).

A384233: T(n,k) = the n-th number whose largest odd noncomposite divisor is its k-th divisor
(divisors in increasing order; "noncomposite" = 1 or a prime).
Conjecture (formula section): T(n,2) = A061345(n), where A061345 = 1, 3, 5, 7, 9, 11, 13, 17,
... (1 and the odd prime powers, offset 0), so T(n,2) is the n-th odd prime power p^e, e >= 1.

Run: python experiments/oeis-A384233/claude/probe.py [M]   (M = 300000: about 15 s)
"""
import sys

M = int(sys.argv[1]) if len(sys.argv) > 1 else 300000

# smallest prime factor sieve
spf = list(range(M + 1))
for i in range(2, int(M ** 0.5) + 1):
    if spf[i] == i:
        for j in range(i * i, M + 1, i):
            if spf[j] == j:
                spf[j] = i

def divisors(m):
    ds = [1]
    x = m
    while x > 1:
        p, e = spf[x], 0
        while x % p == 0:
            x //= p
            e += 1
        ds = [d * p ** k for d in ds for k in range(e + 1)]
    return sorted(ds)

def column(m):
    """k such that the largest odd noncomposite divisor of m is its k-th divisor."""
    ds = divisors(m)
    best = max(d for d in ds if d % 2 == 1 and (d == 1 or spf[d] == d))
    return ds.index(best) + 1

cols = {}
for m in range(1, M + 1):
    cols.setdefault(column(m), []).append(m)

# Check the table data (upward antidiagonals: T(d,1), T(d-1,2), ..., T(1,d)).
DATA = [1, 2, 3, 4, 5, 6, 8, 7, 10, 20, 16, 9, 12, 28, 42, 32, 11, 14, 30, 60, 84, 64, 13, 15,
        40, 66, 132, 156, 128, 17, 18, 44, 78, 168, 204, 312, 256, 19, 21, 52, 88, 198, 228,
        408, 684, 512, 23, 22, 56, 102, 210, 264, 456, 696, 1020, 1024, 25, 24, 68, 104, 220,
        276, 468, 744, 1140, 1380]
got, d = [], 1
while len(got) < len(DATA):
    for k in range(1, d + 1):
        got.append(cols[k][d - k])
    d += 1
print("table matches the OEIS data:", got[:len(DATA)] == DATA)

def is_odd_prime_power(m):
    if m < 3 or m % 2 == 0:
        return False
    p = spf[m]
    while m % p == 0:
        m //= p
    return m == 1

opp = [m for m in range(1, M + 1) if is_odd_prime_power(m)]
col2 = cols[2]
print(f"numbers <= {M}: column 2 has {len(col2)} terms; odd prime powers: {len(opp)}")
print("column 2 == odd prime powers (so T(n,2) = A061345(n), n >= 1):", col2 == opp)
