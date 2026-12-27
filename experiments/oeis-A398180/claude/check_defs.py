"""Check that the reference definitions used in Statement.lean agree with the e.g.f./data
definitions used by probe.py, and that the subdiagonal matches Meya's A125062 formula.

A125062 in Statement.lean: a(0) = 1, a(n) = (n-1)(n-1)! + |s(n+1, 2)| (unsigned Stirling 1st kind).
probe.py uses n! [x^n] (1 + x log(1/(1-x)))/(1-x).  Range: n <= 300.  Runtime about 1 s.
Run: python experiments/oeis-A398180/claude/check_defs.py
"""
from fractions import Fraction
from math import factorial

N = 300
# unsigned Stirling numbers of the first kind, c(n, k), Mathlib's recursion
c = [[0] * (N + 3) for _ in range(N + 3)]
c[0][0] = 1
for n in range(N + 2):
    for k in range(1, N + 3):
        c[n + 1][k] = n * c[n][k] + c[n][k - 1]
meya = [1] + [(n - 1) * factorial(n - 1) + c[n + 1][2] for n in range(1, N + 1)]
egf = [int((1 + sum(Fraction(1, j - 1) for j in range(2, n + 1))) * factorial(n)) for n in range(N + 1)]
assert meya == egf, "Meya formula differs from the e.g.f."

T = [[0] * (N + 2) for _ in range(N + 2)]
for n in range(1, N + 1):
    T[n][1] = 1
    for k in range(2, n + 1):
        T[n][k] = (n - 1) * sum(T[n - i][k - 1] for i in range(1, n))
assert all(T[n + 1][n] == meya[n] for n in range(1, N))
print("Meya formula = e.g.f. coefficients for n <=", N, "; subdiagonal T(n+1,n) = A125062(n) for 1 <= n <", N)
