"""Erdos 366 sanity search (claude family).

Enumerate all 3-full (cube-full) m <= X and test whether m-1 is 2-full (powerful).
Also records m+1 powerful (the reverse order, known examples 8 and 12167) as a
self-check of the code.

Cube-full m = a^3 * b^4 * c^5 with b, c squarefree and coprime (unique form);
we simply enumerate by products of prime powers p^e, e >= 3, via DFS.

Powerful test for N <= X: trial-divide by primes p <= X^(1/3); any p dividing
exactly once -> not powerful. Remaining cofactor r has all prime factors
> X^(1/3), so r has at most 2 prime factors (with multiplicity): r is powerful
iff r == 1 or r is a perfect square.

Usage: python experiments/erdos-366/claude/search.py [exponent]   (X = 10^exponent, default 15)
"""
import sys
from math import isqrt

E = int(sys.argv[1]) if len(sys.argv) > 1 else 15
X = 10 ** E


def icbrt(n):
    r = int(round(n ** (1 / 3)))
    while r ** 3 > n:
        r -= 1
    while (r + 1) ** 3 <= n:
        r += 1
    return r


B = icbrt(X) + 1
sieve = bytearray([1]) * (B + 1)
sieve[0] = sieve[1] = 0
for i in range(2, isqrt(B) + 1):
    if sieve[i]:
        sieve[i * i :: i] = bytearray(len(sieve[i * i :: i]))
primes = [i for i in range(B + 1) if sieve[i]]

# enumerate cube-full numbers <= X
cubefull = []


def dfs(idx, val):
    cubefull.append(val)
    for j in range(idx, len(primes)):
        p = primes[j]
        v = val * p ** 3
        if v > X:
            break
        while v <= X:
            dfs(j + 1, v)
            v *= p


dfs(0, 1)
cubefull.sort()


def powerful(n):
    if n <= 0:
        return False
    for p in primes:
        if p * p * p > n and n > 1:
            # all remaining prime factors > p >= cube root of current n:
            # at most 2 prime factors left
            break
        if n % p == 0:
            n //= p
            if n % p:
                return False
            while n % p == 0:
                n //= p
        if n == 1:
            return True
    if n == 1:
        return True
    s = isqrt(n)
    return s * s == n


hits_366 = [m for m in cubefull if m >= 2 and powerful(m - 1)]
hits_rev = [m for m in cubefull if powerful(m + 1)]
print("X = 10^%d, cube-full numbers <= X: %d" % (E, len(cubefull)))
print("cube-full m with m-1 powerful (Erdos 366 order, n = m-1 > 0):", [m for m in hits_366 if m - 1 > 0])
print("cube-full m with m+1 powerful (reverse order):", hits_rev)
