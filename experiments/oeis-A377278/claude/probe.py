"""Probe OEIS A377278 (claude-opus-5-5, scout): 'Conjecture: Row sums of the harmonic
triangle are A204243(n) / A005329(n).'  Entries 1/T(n,k), T(n,k) = (2^k-1)(2^(k+1)-1) for
1 <= k < n, T(n,n) = 2^n - 1.  A005329(n) = Prod_{k=1..n} (2^k - 1).  A204243(n) = determinant
of the n-th principal submatrix of A204242 (PARI in A204243: entry 1 in row 1 and column 1,
2^i - 1 on the diagonal for i >= 2, 0 elsewhere), computed here by exact Gaussian elimination.
Run: python experiments/oeis-A377278/claude/probe.py [N]
"""
import sys
from fractions import Fraction as Q

N = int(sys.argv[1]) if len(sys.argv) > 1 else 60

def det(M):
    M = [row[:] for row in M]; n = len(M); d = Q(1)
    for c in range(n):
        p = next((r for r in range(c, n) if M[r][c] != 0), None)
        if p is None: return Q(0)
        if p != c: M[c], M[p] = M[p], M[c]; d = -d
        d *= M[c][c]
        for r in range(c + 1, n):
            f = M[r][c] / M[c][c]
            if f:
                for j in range(c, n): M[r][j] -= f * M[c][j]
    return d

def A204243(n):
    M = [[Q(1) if i == 1 or j == 1 else (Q(2 ** i - 1) if i == j else Q(0))
          for j in range(1, n + 1)] for i in range(1, n + 1)]
    return det(M)

assert [int(A204243(n)) for n in range(1, 8)] == [1, 2, 11, 144, 4149, 251622, 31340799]
T = lambda n, k: (2 ** k - 1) * (2 ** (k + 1) - 1) if k < n else 2 ** n - 1
assert [T(n, k) for n in range(1, 5) for k in range(1, n + 1)] == [1, 3, 3, 3, 21, 7, 3, 21, 105, 15]
bad = []
P = 1
for n in range(1, N + 1):
    P *= 2 ** n - 1
    if sum(Q(1, T(n, k)) for k in range(1, n + 1)) != A204243(n) / P:
        bad.append(n)
print(f"n = 1..{N}: failures {bad}")
