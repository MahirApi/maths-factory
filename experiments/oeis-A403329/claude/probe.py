"""Probe for OEIS A403329: minimum permanent of an n x n Hessenberg-Toeplitz matrix using the
integers 1..n+1. Conjecture (Fatih Sik): a(n) = 4*a(n-1) - 2*a(n-2) for n >= 4.

Matrix: entry (i, j) = t_{j-i} if j >= i - 1, else 0, where (t_{-1}, t_0, ..., t_{n-1}) is a
permutation of 1..n+1 (this matches the examples in the entry, e.g. a(3) = 24 for
[[2,3,4],[1,2,3],[0,1,2]]).

Checks:
 (1) the composition formula per = P_n, P_0 = 1, P_m = sum_{j=1..m} t_{j-1} s^{j-1} P_{m-j}
     (s = t_{-1}) agrees with the permanent computed from the definition, n <= 6;
 (2) brute-force minimum over all (n+1)! assignments equals A_n = [x^n] (1-x)^2/(1-4x+2x^2)
     for 2 <= n <= NMAX, and lists the minimizers;
 (3) base cases of the "t_0 = 1" step of the informal proof in the claude notes: for all
     distinct s, t_1, ..., t_{m-1} in {2, ..., m+1} with t_0 = 1, P_m >= A_m, for 2 <= m <= 6.

Usage: python experiments/oeis-A403329/claude/probe.py [NMAX]   (default 8, about 6 s)
Recorded run: NMAX = 9 agrees (a few minutes); the minimizer is unique for 3 <= n <= 9:
t_{-1} = 1, t_k = k + 2.
"""

import itertools
import sys

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 8


def perm_direct(M):
    n = len(M)
    tot = 0
    for s in itertools.permutations(range(n)):
        p = 1
        for i in range(n):
            p *= M[i][s[i]]
            if p == 0:
                break
        tot += p
    return tot


def matrix(t, n):
    return [[t[j - i] if j >= i - 1 else 0 for j in range(n)] for i in range(n)]


def P(t, n):
    s = t[-1]
    out = [1]
    for m in range(1, n + 1):
        out.append(sum(t[j - 1] * s ** (j - 1) * out[m - j] for j in range(1, m + 1)))
    return out


A = [1]
for m in range(1, 40):
    A.append(sum((j + 1) * A[m - j] for j in range(1, m + 1)))
assert all(A[m] == 4 * A[m - 1] - 2 * A[m - 2] for m in range(3, 40))

for n in range(1, 7):
    for vals in itertools.permutations(range(1, n + 2)):
        t = {k - 1: vals[k] for k in range(n + 1)}
        assert perm_direct(matrix(t, n)) == P(t, n)[n]
print("(1) composition formula = permanent for n <= 6")

for n in range(1, NMAX + 1):
    best, arg = None, []
    for vals in itertools.permutations(range(1, n + 2)):
        t = {k - 1: vals[k] for k in range(n + 1)}
        v = P(t, n)[n]
        if best is None or v < best:
            best, arg = v, [vals]
        elif v == best:
            arg.append(vals)
    print(f"(2) n={n}: min {best}, A_n {A[n]}, minimizers (t_-1, t_0, ...) {arg[:4]}", flush=True)

for m in range(2, 7):
    worst = None
    for vals in itertools.permutations(range(2, m + 2), m):  # s, t_1, ..., t_{m-1}
        t = {-1: vals[0], 0: 1}
        for k in range(1, m):
            t[k] = vals[k]
        v = P(t, m)[m]
        worst = v if worst is None else min(worst, v)
    print(f"(3) t_0 = 1 case, m={m}: min P_m {worst} >= A_m {A[m]}: {worst >= A[m]}")
