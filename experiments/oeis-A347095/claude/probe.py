"""Probe for OEIS A347095 (claude scout, 2026-12-26).

A347095(n) = A018804(n) + A101035(n): Pillai's function P(n) = Sum_{k=1..n} gcd(k, n) plus its
Dirichlet inverse g (g(1) = 1, g(n) = -Sum_{d|n, d<n} P(n/d) g(d), as in the page's PARI
DirInverseCorrect). Comments (Antti Karttunen, Aug 2021): "No negative terms in range
1 .. 2^20." and "Apparently, A030059 gives the positions of all zeros." (A030059: products of an
odd number of distinct primes, i.e. mu(n) = -1.)

Checks for 1 <= n <= N: the data; zeros exactly where mu(n) = -1; no negative terms; and the
prime-power values used in the proof: g(p) = 1 - 2p, g(p^e) = (p-1)^2 for e >= 2,
P(p^e) = p^(e-1)((e+1)p - e).
Runtime: about 15 s. Standard library only.
"""
from math import gcd

N = 30000

DATA = [2, 0, 0, 9, 0, 30, 0, 21, 25, 54, 0, 35, 0, 78, 90, 49, 0, 51, 0, 63, 130, 126, 0, 95, 81,
        150, 85, 91, 0, 0, 0, 113, 210, 198, 234, 172, 0, 222, 250, 171, 0, 0, 0, 147, 153, 270, 0,
        235, 169, 147, 330, 175, 0, 231, 378, 247, 370, 342, 0, 405, 0, 366, 221, 257, 450, 0, 0,
        231, 450, 0, 0, 424, 0, 438, 245, 259, 546]


def main():
    divs = [[] for _ in range(N + 1)]
    for d in range(1, N + 1):
        for m in range(d, N + 1, d):
            divs[m].append(d)
    phi = list(range(N + 1))
    for p in range(2, N + 1):
        if phi[p] == p:
            for m in range(p, N + 1, p):
                phi[m] -= phi[m] // p
    # P(n) = sum_{d|n} d*phi(n/d) (equal to sum_k gcd(k, n); checked directly for n <= 2000)
    P = [0] + [sum(d * phi[n // d] for d in divs[n]) for n in range(1, N + 1)]
    assert all(P[n] == sum(gcd(k, n) for k in range(1, n + 1)) for n in range(1, 2001))
    g = [0] * (N + 1)
    g[1] = 1
    for n in range(2, N + 1):
        g[n] = -sum(P[n // d] * g[d] for d in divs[n] if d < n)
    a = [None] + [P[n] + g[n] for n in range(1, N + 1)]
    print("data match:", a[1:len(DATA) + 1] == DATA)
    # mu
    mu = [1] * (N + 1)
    is_p = [True] * (N + 1)
    for p in range(2, N + 1):
        if is_p[p]:
            for m in range(2 * p, N + 1, p):
                is_p[m] = False
            for m in range(p, N + 1, p):
                mu[m] = -mu[m]
            for m in range(p * p, N + 1, p * p):
                mu[m] = 0
    zeros_ok = all((a[n] == 0) == (mu[n] == -1) for n in range(1, N + 1))
    print(f"n <= {N}: zeros exactly at mu(n) = -1: {zeros_ok}; min term = {min(a[1:])}")
    pp_ok = True
    for p in range(2, N + 1):
        if not is_p[p]:
            continue
        q, e = p, 1
        while q <= N:
            want_g = 1 - 2 * p if e == 1 else (p - 1) ** 2
            want_P = p ** (e - 1) * ((e + 1) * p - e)
            if g[q] != want_g or P[q] != want_P:
                pp_ok = False
            q *= p
            e += 1
    print("prime-power formulas hold:", pp_ok)


if __name__ == "__main__":
    main()
