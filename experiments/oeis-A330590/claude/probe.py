"""OEIS A330590: T(n,k) = number of positive m dividing x^n - x^k for all integers x.

Conjecture (Peter Kagey): T(n,1) = 2^A067513(n-1), where A067513(m) = number of divisors d
of m such that d+1 is prime.

The positive m dividing every value of an integer polynomial P of degree n are the divisors
of g = gcd(P(0), ..., P(n)) (by Newton's forward-difference formula every value P(x) is an
integer combination of P(0..n)).  So T(n,1) = tau(gcd_{0<=x<=n} (x^n - x)).
Checks for 2 <= n <= N: (1) T(n,1) = 2^A067513(n-1); (2) the gcd equals the product of the
primes p with (p-1) | (n-1) (the classical characterization behind a proof).
Run: python experiments/oeis-A330590/claude/probe.py [N]   (default N = 400, about 70 s)
"""
import sys
from math import gcd

N = int(sys.argv[1]) if len(sys.argv) > 1 else 400


def is_prime(p):
    if p < 2:
        return False
    i = 2
    while i * i <= p:
        if p % i == 0:
            return False
        i += 1
    return True


def tau(g):
    c, d = 0, 1
    while d * d <= g:
        if g % d == 0:
            c += 1 if d * d == g else 2
        d += 1
    return c


def A067513(m):
    return sum(1 for d in range(1, m + 1) if m % d == 0 and is_prime(d + 1))


data_col1 = [2, 4, 2, 8, 2, 8, 2, 8, 2, 8, 2]  # T(n,1), n = 2..12 (from the entry's table)
ok_formula = ok_char = True
vals = []
for n in range(2, N + 1):
    g = 0
    for x in range(0, n + 1):
        g = gcd(g, x ** n - x)
    prod = 1
    for d in range(1, n):
        if (n - 1) % d == 0 and is_prime(d + 1):
            prod *= d + 1
    t = tau(g)
    vals.append(t)
    ok_formula &= (t == 2 ** A067513(n - 1))
    ok_char &= (g == prod)
print("matches the entry's column k=1 for n=2..12:", vals[:11] == data_col1)
print(f"T(n,1) = 2^A067513(n-1) for 2 <= n <= {N}:", ok_formula)
print(f"gcd = product of primes p with (p-1)|(n-1) for 2 <= n <= {N}:", ok_char)
