"""Probe for OEIS A347091 (claude scout, 2026-12-26).

a(n) = A332844(n) + A347090(n), where A332844(n) = Sum_{d|n} [n/d is a square] sigma(d)
and A347090 is its Dirichlet inverse (computed by the recursion in the entry's PARI code).
Claim (Karttunen, 'Apparently'): a(n) = 0 exactly when n is in A030059 (squarefree with an
odd number of prime factors).

Checks, for n <= N:
  1. the data terms on the OEIS page;
  2. the zero set equals A030059;
  3. the closed form of the inverse used in the proof: A347090 is multiplicative with
     g(p) = -(p+1), g(p^2) = p-1, g(p^3) = p+1, g(p^4) = -p, g(p^e) = 0 for e >= 5;
  4. a(n) > 0 off A030059 (the page says 'No negative terms in range 1 .. 2^20').
Runtime: about 2 s for N = 100000.
"""
import math
import sys

N = int(sys.argv[1]) if len(sys.argv) > 1 else 100000

divs = [[] for _ in range(N + 1)]
for d in range(1, N + 1):
    for m in range(d, N + 1, d):
        divs[m].append(d)
sigma = [0] + [sum(divs[n]) for n in range(1, N + 1)]
isq = lambda m: math.isqrt(m) ** 2 == m
f = [0] + [sum(sigma[d] for d in divs[n] if isq(n // d)) for n in range(1, N + 1)]

# Dirichlet inverse, exactly as in the PARI program (f(1) = 1).
u = [0] * (N + 1)
u[1] = 1
for n in range(2, N + 1):
    u[n] = -sum(f[n // d] * u[d] for d in divs[n] if d < n)
a = [0] + [f[n] + u[n] for n in range(1, N + 1)]

data = [2,0,0,9,0,24,0,21,16,36,0,28,0,48,48,37,0,36,0,42,64,72,0,60,36,84,48,56,0,0,0,81,96,
        108,96,114,0,120,112,90,0,0,0,84,72,144,0,164,64,84,144,98,0,120,144,120,160,180,0,216,
        0,192,96,166,168,0,0,126,192]
assert a[1:len(data) + 1] == data, "data mismatch"

def factor(n):
    res, p = {}, 2
    while p * p <= n:
        while n % p == 0:
            res[p] = res.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        res[n] = res.get(n, 0) + 1
    return res

def g_pp(p, e):
    return {0: 1, 1: -(p + 1), 2: p - 1, 3: p + 1, 4: -p}.get(e, 0)

for n in range(1, N + 1):
    fa = factor(n)
    assert u[n] == math.prod(g_pp(p, e) for p, e in fa.items()), ("inverse formula", n)
    in_a030059 = all(e == 1 for e in fa.values()) and len(fa) % 2 == 1
    assert (a[n] == 0) == in_a030059, ("zero set", n)
    assert a[n] >= 0
print(f"OK: data, zero set = A030059, inverse closed form, a(n) >= 0, for n <= {N}")
