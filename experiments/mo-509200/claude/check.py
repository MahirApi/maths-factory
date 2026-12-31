"""Probe for mo-509200: T(n,n) = A000311(n)?

T(n,k) for 1 <= k <= n:
  T(n,1) = 1,
  T(n,k) = T(n-1,k) + (n-k+1) T(n,k-1) + (n-k) T(n-1,k-1)  for 2 <= k <= n-1,
  T(n,n) = T(n,n-1).
(T(n-1,k) with k = n-1 is the diagonal entry of the previous row; this
matches the PARI program in the question, which updates v1 in place.)

A000311 (Schroeder's fourth problem) via a recurrence derived from the egf
equation exp(A) = 2A - x + 1 (see a000311_rec), and, independently, by series reversion of 1 + 2x - exp(x) (exact rationals).
Usage: python experiments/mo-509200/claude/check.py [N]
"""
import sys
from fractions import Fraction
from math import comb, factorial

N = int(sys.argv[1]) if len(sys.argv) > 1 else 300


def triangle_diag(N):
    rows = {1: [None, 1]}
    diag = [None, 1]
    for n in range(2, N + 1):
        prev = rows[n - 1]
        row = [None] * (n + 1)
        row[1] = 1
        for k in range(2, n):
            row[k] = prev[k] + (n - k + 1) * row[k - 1] + (n - k) * prev[k - 1]
        row[n] = row[n - 1]
        rows[n] = row
        del rows[n - 1]
        diag.append(row[n])
    return diag


def a000311_rec(N):
    # From exp(A) = 2A - x + 1: differentiate, A' e^A = 2A' - 1, so A' (1 + x - 2A) = 1,
    # i.e. A' = 1 + A' * C with C = 2A - x (egf coefficients c_1 = 1, c_m = 2 a_m for m >= 2).
    # Hence a(n+1) = sum_{j=0}^{n-1} C(n,j) a(j+1) c(n-j) for n >= 1.
    a = [0, 1]
    for n in range(1, N):
        c = lambda m: 1 if m == 1 else 2 * a[m]
        a.append(sum(comb(n, j) * a[j + 1] * c(n - j) for j in range(n)))
    return a


def a000311_reversion(N):
    # f(x) = 1 + 2x - exp(x) = x - x^2/2 - x^3/6 - ...; A = f^{-1}; a(n) = n! [x^n] A
    f = [Fraction(0)] * (N + 1)
    f[1] = Fraction(1)
    for j in range(2, N + 1):
        f[j] = Fraction(-1, factorial(j))
    # Newton-free: solve f(A(x)) = x coefficientwise.
    A = [Fraction(0)] * (N + 1)
    A[1] = Fraction(1)
    for m in range(2, N + 1):
        # compute coefficient of x^m in f(A) with A[m]=0, then set A[m] = -that
        # powers of A truncated
        coef = Fraction(0)
        P = A[:]  # A^1
        coef += f[1] * P[m]
        for j in range(2, m + 1):
            Q = [Fraction(0)] * (N + 1)
            for i in range(1, m + 1):
                if P[i] == 0:
                    continue
                for l in range(1, m + 1 - i):
                    if A[l]:
                        Q[i + l] += P[i] * A[l]
            P = Q
            coef += f[j] * P[m]
        A[m] = -coef
    return [0] + [A[n] * factorial(n) for n in range(1, N + 1)]


if __name__ == "__main__":
    d = triangle_diag(N)
    a = a000311_rec(N)
    ok = all(d[n] == a[n] for n in range(1, N + 1))
    print("first terms T(n,n):", d[1:12])
    print("first terms A000311:", a[1:12])
    print("T(n,n) == A000311(n) for all 1 <= n <=", N, ":", ok)
    M = min(N, 40)
    r = a000311_reversion(M)
    print("recurrence agrees with series reversion up to", M, ":",
          all(r[n] == a[n] for n in range(1, M + 1)))
