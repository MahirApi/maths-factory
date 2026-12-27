"""Probe OEIS A392210: 'It appears that a(2*n-1) is even for n > 1.' (claude-opus-5-5, scout)

G.f. A(x) = x + sq(x/(1-x) + sq(x/(1-2x) + ...)), equivalently A(x) = x + A(x/(1-x))^2.
Two independent computations:
 (1) truncated power series iteration A <- x + A(x/(1-x))^2 (the PARI program in the entry);
 (2) the entry's convolution formula a(n) = Sum_{k=1..n-1} b(n-k) b(k), b(n) = Sum_k C(n-1,k-1) a(k).
Run: python experiments/oeis-A392210/claude/probe.py [N]
"""
import sys
from math import comb

N = int(sys.argv[1]) if len(sys.argv) > 1 else 200

def subst_x_over_1mx(c, N):
    # c[k] coefficient of x^k (k>=1); x^k/(1-x)^k = sum_{m>=k} C(m-1,k-1) x^m
    out = [0] * (N + 1)
    for k in range(1, N + 1):
        if c[k]:
            for m in range(k, N + 1):
                out[m] += c[k] * comb(m - 1, k - 1)
    return out

def square(c, N):
    out = [0] * (N + 1)
    for i in range(1, N + 1):
        if c[i]:
            for j in range(1, N + 1 - i):
                out[i + j] += c[i] * c[j]
    return out

M = min(N, 80)
A = [0] * (M + 1); A[1] = 1
for _ in range(M + 1):
    B = square(subst_x_over_1mx(A, M), M)
    B[1] += 1
    A = B
a1 = A

a = [0, 1]
for n in range(2, N + 1):
    b = [0] + [sum(comb(m - 1, k - 1) * a[k] for k in range(1, m + 1)) for m in range(1, n)]
    a.append(sum(b[n - k] * b[k] for k in range(1, n)))

data = [1,1,4,18,96,579,3834,27404,209052,1688389,14350934,127790843,1187887298,11493457661]
assert a[1:15] == data and a1[1:15] == data
assert a1[1:M + 1] == a[1:M + 1]
odd_bad = [2 * n - 1 for n in range(2, (N + 1) // 2 + 1) if a[2 * n - 1] % 2]
print(f"methods agree for n <= {M}; recurrence computed to n = {N}")
print("odd indices 2n-1 (n>1) with a(2n-1) odd:", odd_bad)
print("a(n) mod 4 at odd n, first 20:", [a[n] % 4 for n in range(3, 42, 2)])
print("a(n) mod 2 at even n, first 20:", [a[n] % 2 for n in range(2, 42, 2)])
