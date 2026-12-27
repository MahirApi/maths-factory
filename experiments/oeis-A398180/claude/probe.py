"""Probe the five conjectures in OEIS A398180 (scout session, claude-opus-5-5).

T(n,1) = 1, T(n,k) = (n-1) * Sum_{i=1..n-1} T(n-i, k-1), rows n >= 1, 1 <= k <= n
(T(m,k) = 0 for k > m).  Conjectures (OEIS comment, quoted):
  A000142 = diagonal, A125062 = one step below the diagonal, A000290 = second column,
  A193657(n) = row sums of row n, A000255(n) = Sum_{k=1..n+3} T(n+3,k)*(-1)^(n+k).
Run: python experiments/oeis-A398180/claude/probe.py [N]
"""
import sys
from math import factorial

N = int(sys.argv[1]) if len(sys.argv) > 1 else 300

T = [[0] * (N + 2) for _ in range(N + 2)]
for n in range(1, N + 1):
    T[n][1] = 1
    for k in range(2, n + 1):
        T[n][k] = (n - 1) * sum(T[n - i][k - 1] for i in range(1, n))

data = [1,1,1,1,4,2,1,9,15,6,1,16,56,68,24,1,25,150,365,370,120,1,36,330,1338,2634,2364,720]
flat = [T[n][k] for n in range(1, 8) for k in range(1, n + 1)]
assert flat == data, "definition does not reproduce OEIS data"

# reference sequences from their own definitions
# A000255: a(0)=a(1)=1, a(n) = n a(n-1) + (n-1) a(n-2)
A255 = [1, 1]
for n in range(2, N + 5):
    A255.append(n * A255[-1] + (n - 1) * A255[-2])
# A002627: a(0)=0, a(n) = n a(n-1) + 1 ; A193657 = first differences
A2627 = [0]
for n in range(1, N + 5):
    A2627.append(n * A2627[-1] + 1)
A193657 = [A2627[n + 1] - A2627[n] for n in range(N + 3)]
# A125062 via e.g.f. (1 + x log(1/(1-x)))/(1-x):  a(n) = n! [x^n]
# 1/(1-x) * x*log(1/(1-x)) = sum_n x^n * sum_{j=2..n} 1/(j-1)
from fractions import Fraction
A125062 = []
for n in range(N + 3):
    s = Fraction(1) + sum(Fraction(1, j - 1) for j in range(2, n + 1))
    A125062.append(int(s * factorial(n)))
assert A125062[:8] == [1, 1, 4, 15, 68, 370, 2364, 17388]

bad = []
for n in range(1, N + 1):
    if T[n][n] != factorial(n - 1): bad.append(("diag", n))
    if n >= 2 and T[n][2] != (n - 1) ** 2: bad.append(("col2", n))
    if n >= 2 and T[n][n - 1] != A125062[n - 1]: bad.append(("subdiag", n))
    if sum(T[n][1:n + 1]) != A193657[n - 1]: bad.append(("rowsum", n))
for n in range(0, N - 2):
    alt = sum(T[n + 3][k] * (-1) ** (n + k) for k in range(1, n + 4))
    if alt != A255[n]: bad.append(("alt", n))
print("rows checked: 1 ..", N)
print("offsets: diagonal T(n,n)=(n-1)!, column 2 T(n,2)=(n-1)^2, T(n,n-1)=A125062(n-1),"
      " row sum of row n = A193657(n-1), alternating sum as stated")
print("mismatches:", bad[:10], "count", len(bad))
# the literal offset of the row-sum claim, A193657(n) = rowsum(n):
lit = [n for n in range(1, 10) if sum(T[n][1:n + 1]) == A193657[n]]
print("rows n<10 where rowsum(n) == A193657(n) literally:", lit)
