"""Sanity checks for powerful_search.py.

1. Brute force: sigma(n) == 2*usigma(n) for all n <= N0 directly from the definitions, and every
   such n is 108 (mod 216) and equals 108 * (squarefree s coprime to 6).
2. Brute force over powerful m <= N1 using the multiplicative ratio r: only m = 108 has r(m) = 2.
3. solve_last recovers (P, E) for random prime-power sets.
4. The DFS, run with other targets t = r(m0) for random powerful m0, finds m0 again.

Runtime: about a minute.  Usage: python experiments/oeis-A063880/claude/validate.py
"""

from __future__ import annotations

import math
import random
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from powerful_search import is_prime, r, sieve, solve_last  # noqa: E402


def factor(n: int) -> dict[int, int]:
    f: dict[int, int] = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def check_direct(N0: int) -> None:
    # sigma and usigma by sieving divisors
    sig = [0] * (N0 + 1)
    usig = [0] * (N0 + 1)
    for d in range(1, N0 + 1):
        for k in range(d, N0 + 1, d):
            sig[k] += d
            if math.gcd(d, k // d) == 1:
                usig[k] += d
    terms = [n for n in range(1, N0 + 1) if sig[n] == 2 * usig[n]]
    assert terms[:5] == [108, 540, 756, 1188, 1404], terms[:5]
    for n in terms:
        assert n % 216 == 108
        s = n // 108
        assert n % 108 == 0 and math.gcd(s, 6) == 1 and all(e == 1 for e in factor(s).values())
    print(f"1. direct check n <= {N0}: {len(terms)} terms, all 108 (mod 216) and 108*squarefree")


def check_powerful(N1: int) -> None:
    primes = sieve(int(math.isqrt(N1)) + 1)
    found = []

    def rec(i: int, m: int, rat: Fraction) -> None:
        if rat == 2:
            found.append(m)
        for j in range(i, len(primes)):
            p = primes[j]
            if m * p * p > N1:
                break
            pe, e = p * p, 2
            while m * pe <= N1:
                rec(j + 1, m * pe, rat * r(p, e))
                pe *= p
                e += 1

    rec(0, 1, Fraction(1))
    assert found == [108], found
    print(f"2. all powerful m <= {N1:.0e}: r(m) = 2 only for m = 108")


def check_solver(trials: int) -> None:
    rng = random.Random(1)
    primes = sieve(10 ** 5)
    for _ in range(trials):
        k = rng.randint(1, 4)
        ps = sorted(rng.sample(primes[:60], k))
        es = [rng.randint(2, 6) for _ in ps]
        P = rng.choice([q for q in primes if q > ps[-1]][:2000])
        E = rng.randint(2, 7)
        t = r(P, E)
        assert (P, E) in solve_last(t, ps[-1]), (ps, es, P, E)
    # a large prime and a large exponent
    big = 10 ** 12 + 39
    assert is_prime(big)
    assert (big, 3) in solve_last(r(big, 3), 7)
    assert (2, 40) in solve_last(r(2, 40), 1)
    print(f"3. solve_last recovered the last prime power in {trials} random trials (+2 big cases)")


def check_dfs_targets(trials: int) -> None:
    """Run powerful_search.search with target r(m0) for random powerful m0 and check m0 is found."""
    from powerful_search import search
    rng = random.Random(2)
    primes = sieve(200)
    for _ in range(trials):
        k = rng.randint(2, 4)
        chosen = sorted(rng.sample(primes[:12], k))
        m0 = [(p, rng.randint(2, 4)) for p in chosen]
        target = math.prod((r(p, e) for p, e in m0), start=Fraction(1))
        mprime = math.prod(p ** e for p, e in m0[:-1])
        sols, _ = search(max(mprime, 10 ** 6), target.numerator, target.denominator)
        assert tuple(m0) in sols, (m0, sols)
    print(f"4. search() with target r(m0) re-found m0 in {trials} random trials")


if __name__ == "__main__":
    check_direct(30000)
    check_powerful(10 ** 12)
    check_solver(3000)
    check_dfs_targets(40)
    print("all checks passed")
