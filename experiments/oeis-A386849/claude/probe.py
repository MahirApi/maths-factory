"""Probe for OEIS A386849 (claude scout, 2026-12-26).

A386849(n): least t >= 1 such that n^2 + 8t is a square and t is triangular, or -1.
A082183(n): smallest k > 0 such that T(n) + T(k) is triangular (n > 1).
Conjecture (Michel Marcus, Sep 2025): A386849(2n+3) = T(A082183(n+1)), T(k) = k(k+1)/2.

Part 1: both sequences by brute force straight from their definitions, for 2n+3 <= 401.
Part 2: both via the factorization (s-2k-1)(s+2k+1) = N^2 - 1, resp. (m-k)(m+k+1) = 2T(j),
for 2n+3 <= 20001. Standard library only; about 1 minute.
"""
import math
import time

T = lambda k: k * (k + 1) // 2


def a386849_brute(n):
    if n in (0, 2, 3):          # no solution (checked separately below for small k)
        return -1
    k = 1
    while True:
        q = n * n + 8 * T(k)
        r = math.isqrt(q)
        if r * r == q:
            return T(k)
        k += 1


def a082183_brute(n):
    k = 1
    while True:
        u = T(n) + T(k)
        m = (math.isqrt(8 * u + 1) - 1) // 2
        if T(m) == u:
            return k
        k += 1


def divisors(x):
    small = [d for d in range(1, math.isqrt(x) + 1) if x % d == 0]
    return small


def a386849_fact(n):
    # n^2 + 4k(k+1) = s^2  <=>  (s-2k-1)(s+2k+1) = n^2 - 1
    best = None
    x = n * n - 1
    for d in divisors(x):
        e = x // d
        if (d + e) % 2 == 0 and (e - d - 2) % 4 == 0 and (e - d - 2) // 4 >= 1:
            k = (e - d - 2) // 4
            best = k if best is None else min(best, k)
    return -1 if best is None else T(best)


def a082183_fact(j):
    # T(j) + T(k) = T(m)  <=>  (m-k)(m+k+1) = j(j+1), factors of opposite parity
    best = None
    x = j * (j + 1)
    for d in divisors(x):
        e = x // d
        if (e - d) % 2 == 1 and (e - d - 1) // 2 >= 1:
            k = (e - d - 1) // 2
            best = k if best is None else min(best, k)
    return best


t = time.time()
# n = 2, 3 really have no solution: n^2 + 4k(k+1) = s^2 forces (s-2k-1)(s+2k+1) = n^2-1 <= 8;
# n = 0 has none since (2k+1)^2 - s^2 = 1 forces k = 0.
for n in (2, 3):
    assert a386849_fact(n) == -1
for n in range(0, 200):
    N = 2 * n + 3
    lhs = a386849_brute(N)
    rhs = T(a082183_brute(n + 1)) if n >= 1 else -1
    assert lhs == rhs, (n, lhs, rhs)
print(f"part 1 (brute force, 2n+3 <= 401): ok ({time.time() - t:.1f}s)")
for n in range(1, 10000):
    assert a386849_fact(2 * n + 3) == T(a082183_fact(n + 1)), n
for n in range(4, 400):
    assert a386849_fact(n) == a386849_brute(n), n
print(f"part 2 (factorization, 2n+3 <= 20001): ok ({time.time() - t:.1f}s)")
