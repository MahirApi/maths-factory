"""Probe OEIS A384162 (claude-opus-5-5, scout): 'Conjecture: a(n) = n * A342168(n-1).'

a(n) = number of length-n words over an n-letter alphabet with exactly one marked letter in
every maximal run.  Computed two ways: brute force from that definition (n <= 6) and the
entry's g.f. a(n) = [x^n] n*x/(1 - x*(1 - x + n)).
A342168(m) = U(m, (m+3)/2) (Chebyshev U, 2nd kind); A342167(m) = U(m, (m+2)/2).
Run: python experiments/oeis-A384162/claude/probe.py [N]
"""
import sys
from fractions import Fraction as Q
from itertools import groupby, product

N = int(sys.argv[1]) if len(sys.argv) > 1 else 40

def brute(n):
    # each maximal run of length L allows L choices of the marked position
    tot = 0
    for w in product(range(n), repeat=n):
        p = 1
        for _, g in groupby(w):
            p *= len(list(g))
        tot += p
    return tot

def gf(n):
    # [x^n] n x / (1 - (n+1) x + x^2)
    c = [1, n + 1]          # coefficients of 1/(1 - (n+1)x + x^2)
    while len(c) < n:
        c.append((n + 1) * c[-1] - c[-2])
    return n * c[n - 1]

def U(m, x):
    u0, u1 = Q(1), 2 * x
    if m == 0: return u0
    for _ in range(m - 1):
        u0, u1 = u1, 2 * x * u1 - u0
    return u1

A342168 = lambda m: U(m, Q(m + 3, 2))
A342167 = lambda m: U(m, Q(m + 2, 2))
assert [A342168(m) for m in range(5)] == [1, 4, 24, 204, 2255]
assert [A342167(m) for m in range(5)] == [1, 3, 15, 115, 1189]
data = [1, 6, 45, 460, 5945, 92736, 1694329, 35487432]
assert [gf(n) for n in range(1, 9)] == data
assert [brute(n) for n in range(1, 7)] == data[:6]
print("brute force = g.f. = OEIS data for n <= 6; g.f. = data for n <= 8")
print("n where a(n) != n*A342168(n-1):", [n for n in range(1, N + 1) if gf(n) != n * A342168(n - 1)][:10])
print("witness: a(2) =", gf(2), " 2*A342168(1) =", 2 * A342168(1))
print("n <= %d where a(n) != n*A342167(n-1):" % N, [n for n in range(1, N + 1) if gf(n) != n * A342167(n - 1)])
