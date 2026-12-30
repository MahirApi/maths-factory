"""Probe for OEIS A403965: a(n) = n# * Sum_{k=0..n-1} k# * B_k (B_1 = -1/2).

Conjecture (Luschny, OEIS): a(n) is squarefree for n >= 1.
The sister sequence A403966 uses B_k(1) (B_1 = +1/2); its conjecture was refuted
(Kapre, Zenodo 10.5281/zenodo.25661838: 1709^2 | A403966(1589)). We reproduce that
as a sanity check, then search A403965 for a square factor p^2 with p <= PMAX.

Usage: python experiments/oeis-A403965/claude/probe.py [NMAX] [PMAX]
Standard library only; deterministic.
"""
import sys
import time
from fractions import Fraction


def primes_upto(m):
    s = bytearray([1]) * (m + 1)
    s[0:2] = b"\x00\x00"
    for i in range(2, int(m ** 0.5) + 1):
        if s[i]:
            s[i * i :: i] = bytearray(len(s[i * i :: i]))
    return [i for i in range(m + 1) if s[i]]


def bernoulli_list(n):
    """B_0..B_{n-1} with B_1 = -1/2, via tangent numbers (Brent-Harvey)."""
    m = n // 2 + 1
    T = [0] * (m + 1)
    if m >= 1:
        T[1] = 1
    for k in range(2, m + 1):
        T[k] = (k - 1) * T[k - 1]
    for k in range(2, m + 1):
        for j in range(k, m + 1):
            T[j] = (j - k) * T[j - 1] + (j - k + 2) * T[j]
    B = [Fraction(0)] * max(n, 2)
    B[0] = Fraction(1)
    B[1] = Fraction(-1, 2)
    for k in range(1, m + 1):
        if 2 * k < n:
            B[2 * k] = Fraction((-1) ** (k - 1) * 2 * k * T[k], 4 ** k * (4 ** k - 1))
    return B[:n]


def sequences(nmax):
    """Return lists a965[0..nmax], a966[0..nmax] as exact integers."""
    B = bernoulli_list(nmax + 1)
    isp = set(primes_upto(nmax + 1))
    prim = [1] * (nmax + 1)
    for k in range(1, nmax + 1):
        prim[k] = prim[k - 1] * (k if k in isp else 1)
    a965, a966 = [], []
    S = Fraction(0)
    for n in range(nmax + 1):
        # S = Sum_{k<n} k# B_k ; A403966 sum is S + 1 for n >= 2 (B_1(1) = +1/2, 1# = 1)
        v = prim[n] * S
        assert v.denominator == 1, n
        a965.append(v.numerator)
        S966 = S + (1 if n >= 2 else 0)
        w = prim[n] * S966
        assert w.denominator == 1, n
        a966.append(w.numerator)
        if n < nmax + 1 and n < len(B):
            S += prim[n] * B[n]
    return a965, a966


def main():
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 600
    pmax = int(sys.argv[2]) if len(sys.argv) > 2 else 20000
    t0 = time.time()
    a965, a966 = sequences(nmax)
    print("built terms up to n=%d in %.1fs" % (nmax, time.time() - t0))
    exp965 = [0, 1, 1, 5, 5, 19, 19, 283, 283, -1187, -1187, 23693, 23693, -17250301]
    exp966 = [0, 1, 3, 11, 11, 49, 49, 493, 493, -977, -977, 26003, 26003, -17220271]
    assert a965[: len(exp965)] == exp965, a965[:14]
    assert a966[: len(exp966)] == exp966, a966[:14]
    print("first terms match OEIS data for A403965 and A403966")
    if nmax >= 1589:
        print("A403966(1589) mod 1709^2 =", a966[1589] % (1709 * 1709))
    P = primes_upto(pmax)
    sq = [p * p for p in P]
    hits965, hits966 = [], []
    t1 = time.time()
    for n in range(1, nmax + 1):
        x, y = a965[n], a966[n]
        for p, q in zip(P, sq):
            if x % q == 0:
                hits965.append((n, p))
            if n >= 7 and y % q == 0:
                hits966.append((n, p))
    print("square-factor search p<=%d, 1<=n<=%d done in %.1fs" % (pmax, nmax, time.time() - t1))
    print("A403965 hits (n, p):", hits965)
    print("A403966 hits (n, p) for n>=7:", hits966)


if __name__ == "__main__":
    main()
