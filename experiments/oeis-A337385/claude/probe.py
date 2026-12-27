"""Probe for OEIS A337385 (claude scout, 2026-12-26).

A337385: odd numbers k with A003973(k) >= 2*A003961(k), i.e. sigma(S(k)) >= 2*S(k), where
S = A003961 is the prime shift (completely multiplicative, S(prime(i)) = prime(i+1)).
Comment on the page (Hugo Pfoertner, Sep 2020): "Apparently, all terms are divisible by
255255 = 3*5*7*11*13*17."

This script lists every term k <= LIM by an exhaustive branch-and-bound over the odd prime
factorisation of k, checks the first 26 against the OEIS data, re-checks each term directly
(trial-division factorisation, prime shift, sigma), and prints the terms not divisible by 255255.

Pruning (valid, so the list is complete): sigma(q^e)/q^e < q/(q-1), and q/(q-1) decreases in q.
For the primes still allowed (index >= i, increasing), a set T of them with k*prod(T) <= LIM has
at most t elements, where t is the largest count of *consecutive smallest* allowed primes whose
product stays <= LIM/k; the j-th element of T is >= the j-th of those primes. So the abundancy
of S(k * prod T^e) is < r * prod over those t primes of q/(q-1), q = nextprime(p).
Primes up to PMAX are used; a term k <= LIM with a prime factor p > PMAX would need
k/p < LIM/PMAX with abundancy of S(k/p) >= 2/(1 + 1/PMAX), and the search with LIM/PMAX shows
no such cofactor exists (checked below).

Runtime: a few seconds. Standard library only.
"""
from fractions import Fraction
import math

LIM = 9 * 10**9
PMAX = 200_000


def primes(n):
    s = bytearray([1]) * (n + 1)
    s[0] = s[1] = 0
    for i in range(2, math.isqrt(n) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(n + 1) if s[i]]


P = primes(PMAX + 1000)
NXT = {P[i]: P[i + 1] for i in range(len(P) - 1)}
ODD = [p for p in P if 2 < p <= PMAX]


def sig_pp(p, e):
    return (p ** (e + 1) - 1) // (p - 1)


def search(lim, target):
    """All odd k <= lim (factorised over ODD) with abundancy(S(k)) >= target."""
    out = []

    def dfs(i, k, r, f):
        if r >= target:
            out.append((k, list(f)))
            return
        if i >= len(ODD) or k * ODD[i] > lim:
            return
        b, kk = r, k
        for p in ODD[i:]:
            if kk * p > lim:
                break
            kk *= p
            q = NXT[p]
            b *= Fraction(q, q - 1)
        if b < target:
            return
        p, q = ODD[i], NXT[ODD[i]]
        dfs(i + 1, k, r, f)  # p does not divide k
        e, pe = 1, p
        while k * pe <= lim:
            f.append((p, e))
            dfs(i + 1, k * pe, r * Fraction(sig_pp(q, e), q ** e), f)
            f.pop()
            e += 1
            pe *= p

    dfs(0, 1, Fraction(1), [])
    return sorted(out)


def factor(n):
    f, d = [], 2
    while d * d <= n:
        if n % d == 0:
            e = 0
            while n % d == 0:
                n //= d
                e += 1
            f.append((d, e))
        d += 1 if d == 2 else 2
    if n > 1:
        f.append((n, 1))
    return f


def nextprime(p):
    q = p + 1
    while len(factor(q)) != 1 or factor(q)[0][1] != 1:
        q += 1
    return q


def is_term_direct(k):
    if k % 2 == 0:
        return False
    s = 1
    for p, e in factor(k):
        s *= nextprime(p) ** e
    sig = 1
    for q, e in factor(s):
        sig *= sig_pp(q, e)
    return sig >= 2 * s


DATA = [334639305, 1003917915, 1265809545, 1353106755, 1673196525, 2109682575, 2255177925,
        2342475135, 2553826275, 2691663975, 2729952225, 2953555605, 2982654675, 3011753745,
        3128150025, 3157249095, 3234846615, 3258330075, 3419140725, 3442113675, 3681032355,
        3797428635, 3855626775, 4059320265, 4292112825, 4350310965]

if __name__ == "__main__":
    # Large-prime check: no cofactor c <= LIM/PMAX has abundancy(S(c)) >= 2/(1+1/PMAX).
    small = search(LIM // PMAX, Fraction(2) / (1 + Fraction(1, PMAX)))
    print("cofactors <= LIM/PMAX with abundancy >= 2/(1+1/PMAX):", small)
    terms = search(LIM, Fraction(2))
    ks = [k for k, _ in terms]
    print(f"terms <= {LIM}: {len(ks)}")
    print("first 26 equal the OEIS data:", ks[:26] == DATA)
    print("all re-checked directly:", all(is_term_direct(k) for k in ks))
    bad = [(i + 1, k, f) for i, (k, f) in enumerate(terms) if k % 255255]
    for idx, k, f in bad:
        s = 1
        for p, e in f:
            s *= NXT[p] ** e
        sig = 1
        for q, e in factor(s):
            sig *= sig_pp(q, e)
        print(f"a({idx}) = {k} = " + " * ".join(f"{p}^{e}" if e > 1 else str(p) for p, e in f)
              + f"; S(k) = {s}, sigma(S(k)) = {sig}, sigma/S = {sig / s:.6f}; k mod 255255 = {k % 255255}"
              + f"; k mod 17 = {k % 17}")
