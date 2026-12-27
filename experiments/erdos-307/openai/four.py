"""Erdos 307, four primes on one side. Run with python -O disabled.

All decisions use integers or exact fractions. See the notes for the reductions
and the modular certificate. No prime search up to the largest possible g.
"""
from fractions import Fraction as F
from math import isqrt, prod
from time import perf_counter

PRIMES = [n for n in range(2, 4000) if all(n % i for i in range(2, isqrt(n)+1))]
EPS = F(1, 10**12)


def mass(ps):
    return sum((F(1, p) for p in ps), F())


def reduce_four(k):
    """If |Q|<=k, list the possible small triples of P = {2,p,r,g}."""
    assert k <= 64
    assert mass(PRIMES[:58]) < 2
    assert prod(PRIMES[:59]) > 2 * 10**96  # A^2 >= AB/2, hence g > 10^12
    assert mass(PRIMES[:4]) < 2
    # If P is odd, x=s(P)<7/10, and x+y<21/10. Then xy < .7*1.4.
    assert mass(PRIMES[1:4]) + EPS < F(7, 10)
    assert mass(PRIMES[:k+4]) < F(21, 10)
    assert (F(1, 2) + F(2, 61) + EPS) * mass(PRIMES[1:k+1]) < 1
    possible = []
    for p in PRIMES[1:]:
        if p >= 61:
            break
        allowed = [q for q in PRIMES[1:k+10] if q != p]
        assert (F(1, 2) + F(1, p) + F(1, 3000) + EPS) * mass(allowed[:k]) < 1
        for r in PRIMES:
            if r > 3000:
                break
            if r <= p:
                continue
            d, a = 2*p*r, 2*p+2*r+p*r
            qs = [q for q in allowed if q != r and a % q]
            assert len(qs) >= k
            if (F(a, d) + EPS) * mass(qs[:k]) > 1:
                possible.append((p, r, d, a))
    return possible


def reference(d, a, k):
    """First n allowed primes suffice in the mass relaxation."""
    qs = [q for q in PRIMES if d % q and a % q]
    lower = 1 / (F(a, d) + EPS)
    sums = [F()]
    for q in qs[:2*k]:
        sums.append(sums[-1] + F(1, q))
    n = next(i for i in range(k+1) if sums[i] > lower)
    return qs, lower, sums, n


def positive_residues(J, M):
    """Return small m with small positive b = J*m mod M by Euclid."""
    x, y, u, v = M, J % M, 0, 1
    while y:
        if v > 0:
            assert (J*v) % M == y
            yield v, y
        t, z = divmod(x, y)
        x, y, u, v = y, z, v, u-t*v


def exclude(d, a, R, Hmax, Xmax):
    """Check a positive-residue certificate for the full set Q."""
    M = prod(R)
    J = sum(M//p for p in R)
    for m, b in positive_residues(J, M):
        if b*a*Hmax*Xmax + m*d*d*Hmax**2 < M:
            return m, b
    return None


def check_minimal(p, r, d, a, k):
    qs, lower, sums, n = reference(d, a, k)
    assert n == k
    h = next(i for i in range(1, n+1)
             if sums[n-i] + sums[n+i] - sums[n] <= lower) - 1
    bound = int(1 / (lower - sums[n-1]))
    cert = exclude(d, a, qs[:n], qs[n-1]**h, bound**h)
    assert cert is not None
    print(f"p={p} r={r} k={k} h<={h} maxQ<={bound} m={cert[0]}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    start = perf_counter()
    cases = reduce_four(62)
    for case in cases:
        check_minimal(*case, 62)
    print(f"{len(cases)} cases excluded in {perf_counter()-start:.3f}s")
