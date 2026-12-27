"""Construct a counterexample to the first half of the A362334 conjecture (claude, 2026-12-26).

A362334: a(n) = phi(n) + phi(n+2). Conjecture: a(2n) <= a(2n-1) and a(2n) < a(2n+1).
Idea: make 2n-1 and 2n+1 divisible by many small primes (CRT), so phi(2n-1) + phi(2n+1) is
small, while n and n+1 are then automatically coprime to those primes. Among n in the
residue class, look for one where n and n+1 have no other prime factor <= B; then
phi(2n) + phi(2n+2) is close to 2n.

Everything is checked with exact integer arithmetic:
 * upper bound: phi(m) <= m * prod_{p in S} (p-1)/p for any set S of primes dividing m;
 * lower bound: if c > 1 has no prime factor <= B and c < (B+1)^t, then c has at most t-1
   distinct prime factors, each >= B+1, so phi(c) >= c * (1 - 1/(B+1))^(t-1);
   phi is computed exactly on the B-smooth part (found by trial division).
Standard library only.
"""
import math
import sys
import time
from fractions import Fraction

B = 10**4          # trial-division bound for the lower bounds
PMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 113


def primes_upto(n):
    s = bytearray([1]) * (n + 1)
    s[0] = s[1] = 0
    for i in range(2, math.isqrt(n) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(n + 1) if s[i]]


PR = primes_upto(B)


def split_smooth(m):
    """m = smooth * cofactor, smooth = product of prime powers p^e with p <= B."""
    fac = {}
    for p in PR:
        if m % p == 0:
            e = 0
            while m % p == 0:
                m //= p
                e += 1
            fac[p] = e
    return fac, m


def phi_from(fac):
    r = 1
    for p, e in fac.items():
        r *= (p - 1) * p ** (e - 1)
    return r


def phi_lower(m):
    fac, c = split_smooth(m)
    lo = Fraction(phi_from(fac))
    if c > 1:
        t = 1
        while (B + 1) ** t <= c:
            t += 1
        lo *= c * Fraction(B, B + 1) ** (t - 1)
    return lo


def phi_upper(m):
    fac, c = split_smooth(m)
    return phi_from(fac) * c     # phi(c) <= c


small = [p for p in primes_upto(PMAX) if p >= 3]
# split the primes between 2n-1 (S1) and 2n+1 (S2) so the two ratios prod(1-1/p) balance;
# 3 must go to 2n+1 so that 3 divides neither 2n nor 2n+2.
S1, S2, r1, r2 = [], [3], Fraction(1), Fraction(2, 3)
for p in sorted(small[1:], reverse=False):
    if r1 >= r2:
        S1.append(p); r1 *= Fraction(p - 1, p)
    else:
        S2.append(p); r2 *= Fraction(p - 1, p)
print(f"PMAX = {PMAX}: ratio(2n-1) <= {float(r1):.4f}, ratio(2n+1) <= {float(r2):.4f}, sum {float(r1 + r2):.4f}")
# CRT: 2n == 1 mod p for p in S1, 2n == -1 mod p for p in S2
P = math.prod(small)
n0 = 0
for p in small:
    target = (pow(2, -1, p) * (1 if p in S1 else -1)) % p
    q = P // p
    n0 = (n0 + target * q * pow(q, -1, p)) % P
t0 = time.time()
for j in range(1, 200000):
    n = n0 + j * P
    A_odd = phi_upper(2 * n - 1) + phi_upper(2 * n + 1)     # >= a(2n-1)
    if A_odd >= 2 * n:
        continue
    A_even = phi_lower(2 * n) + phi_lower(2 * n + 2)        # <= a(2n)
    if A_even > A_odd:
        print(f"found: j = {j}, n = {n} ({len(str(n))} digits)")
        print(f"  2n = {2 * n}")
        print(f"  a(2n) >= {float(A_even / (2 * n)):.6f} * 2n,  a(2n-1) <= {float(A_odd / (2 * n)):.6f} * 2n")
        for m in (2 * n - 1, 2 * n, 2 * n + 1, 2 * n + 2):
            fac, c = split_smooth(m)
            print(f"  {m} = {fac} * {c}")
        break
print(f"time {time.time() - t0:.1f}s")
