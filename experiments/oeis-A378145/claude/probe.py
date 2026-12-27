"""Probe OEIS A378145 (claude-opus-5-5, scout): Riordan triangle (1 + x*C(x), x*C(x)),
C(x) = g.f. of the Catalan numbers A000108.  T(n,k) = [x^n] (1 + x C(x)) (x C(x))^k.
Conjectures (quoted):
  (1) Sum_{i=0..n-k} binomial(i+m-1, i) * T(n, i+k) = T(n+m, m+k) for m > 0.
  (2) Sum_{k=0..n} (1 + floor(k/2)) * T(n, k) = A000108(n+1).
Run: python experiments/oeis-A378145/claude/probe.py [N]
"""
import sys
from math import comb

N = int(sys.argv[1]) if len(sys.argv) > 1 else 120
L = 2 * N + 2  # series precision (identity (1) needs rows up to n+m)

cat = [comb(2 * j, j) // (j + 1) for j in range(L + 1)]
def mul(a, b):
    out = [0] * (L + 1)
    for i, x in enumerate(a):
        if x:
            for j in range(L + 1 - i):
                out[i + j] += x * b[j]
    return out
u = [0] + cat[:L]                     # x*C(x)
base = [1] + cat[:L]                  # 1 + x*C(x)
cols = [base]
for k in range(1, L + 1):
    cols.append(mul(cols[-1], u))
T = lambda n, k: cols[k][n] if 0 <= k <= n else 0

data = [1,1,1,1,2,1,2,4,3,1,5,10,8,4,1,14,28,23,13,5,1,42,84,70,42,19,6,1]
assert [T(n, k) for n in range(7) for k in range(n + 1)] == data
def closed(n, k):   # explicit formula from the entry
    if k == n: return 1
    num = comb(2 * n - k, n) * (n * (3 * k + 1) - 2 * k * (k + 1))
    den = (2 * n - k) * (2 * n - k - 1)
    assert num % den == 0
    return num // den
assert all(T(n, k) == closed(n, k) for n in range(2, N + 1) for k in range(n + 1))

bad1 = [(n, k, m) for n in range(0, N + 1) for k in range(n + 1) for m in range(1, N + 1 - n)
        if sum(comb(i + m - 1, i) * T(n, i + k) for i in range(n - k + 1)) != T(n + m, m + k)]
bad2 = [n for n in range(L + 1) if sum((1 + k // 2) * T(n, k) for k in range(n + 1)) != (cat[n + 1] if n + 1 <= L else None)][:-1]
print(f"(1) checked all 0<=k<=n, m>=1 with n+m <= {N}: failures {bad1[:5]} count {len(bad1)}")
print(f"(2) checked n <= {L - 1}: failures {bad2}")
print(f"explicit formula agrees with the Riordan definition for 2 <= n <= {N}")
