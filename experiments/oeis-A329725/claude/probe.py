"""Probe for OEIS A329725 (claude scout, 2026-12-26).

a(1) = 0, a(n) = n - P(n) - a(n-1), where P(n) is the product of the nonzero decimal
digits of n. Conjecture (Joshua Oliver, 2019): a(10n+1) - a(10n-1) = 1 for all n >= 1.

Checks the conjecture for n*10+1 <= N (default N = 10^6) and the first terms against the
OEIS data. Standard library only; runs in about 2 s.
"""
import sys
import time

N = int(sys.argv[1]) if len(sys.argv) > 1 else 10**6
DATA = [0, 0, 0, 0, 0, 0, 0, 0, 0, 9, 1, 9, 1, 9, 1, 9, 1, 9, 1, 17, 2, 16, 1, 15, 0, 14, -1,
        13, -2, 29, -1, 27, -3, 25, -5, 23, -7, 21, -9, 45, -8, 42, -11, 39, -14, 36, -17]


def P(n: int) -> int:
    p = 1
    while n:
        d = n % 10
        if d:
            p *= d
        n //= 10
    return p


t = time.time()
a = [0] * (N + 2)
for n in range(2, N + 2):
    a[n] = n - P(n) - a[n - 1]
assert a[1:1 + len(DATA)] == DATA
bad = [n for n in range(1, (N + 1) // 10 + 1) if 10 * n + 1 <= N + 1 and a[10 * n + 1] - a[10 * n - 1] != 1]
print(f"checked 10n+1 <= {N + 1}: failures {bad[:10]} ({time.time() - t:.1f}s)")
