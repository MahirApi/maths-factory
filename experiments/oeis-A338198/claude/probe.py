"""OEIS A338198: T(n,k) = ((k+1)*2^(n-k) - (k-2)*(-1)^(n-k))/3, 0 <= k <= n.

Conjecture (Werner Schulte): the matrix inverse M of T has M(n,n) = 1, M(n,n-1) = 1-n and
M(n,k) = (-1)^(n-k) * (k^2-2) * (n-2)!/k! for 0 <= k <= n-2 (and 0 above the diagonal).

Checks: (1) the inverse of the N x N truncation, computed by back-substitution, equals the
formula; (2) the two telescoping identities behind a direct proof of M*T = I, with
F(j) = (-1)^j j (2-j) 2^j / j! and G(j) = -(j+1) j / j!:
    F(j+1) - F(j) = (-1)^j (j^2-2) 2^j / j!,    G(j+1) - G(j) = (j^2-2) / j!.
Run: python experiments/oeis-A338198/claude/probe.py [N]   (default N = 80, about 1 s)
"""
import sys
from fractions import Fraction as Fr
from math import factorial

N = int(sys.argv[1]) if len(sys.argv) > 1 else 80


def T(n, k):
    if k < 0 or k > n:
        return 0
    v = (k + 1) * 2 ** (n - k) - (k - 2) * (-1) ** (n - k)
    assert v % 3 == 0
    return v // 3


def Mf(n, k):
    if k < 0 or k > n:
        return 0
    if k == n:
        return 1
    if k == n - 1:
        return 1 - n
    num = (-1) ** (n - k) * (k * k - 2) * factorial(n - 2)
    assert num % factorial(k) == 0
    return num // factorial(k)


# inverse by back-substitution: sum_{j=k..n} M(n,j) T(j,k) = delta(n,k), T(k,k) = 1
M = [[0] * N for _ in range(N)]
for n in range(N):
    M[n][n] = 1
    for k in range(n - 1, -1, -1):
        M[n][k] = -sum(M[n][j] * T(j, k) for j in range(k + 1, n + 1))
bad = [(n, k) for n in range(N) for k in range(n + 1) if M[n][k] != Mf(n, k)]
print(f"inverse equals the formula for all 0 <= k <= n < {N}:", not bad, bad[:5])
# also T*M = I with the formula
ok2 = all(sum(T(n, j) * Mf(j, k) for j in range(k, n + 1)) == (1 if n == k else 0)
          for n in range(N) for k in range(n + 1))
print(f"T * M = I as well for n < {N}:", ok2)

F = lambda j: Fr((-1) ** j * j * (2 - j) * 2 ** j, factorial(j))
G = lambda j: Fr(-(j + 1) * j, factorial(j))
print("telescoping F, G for j < 200:",
      all(F(j + 1) - F(j) == Fr((-1) ** j * (j * j - 2) * 2 ** j, factorial(j)) for j in range(200)),
      all(G(j + 1) - G(j) == Fr(j * j - 2, factorial(j)) for j in range(200)))
