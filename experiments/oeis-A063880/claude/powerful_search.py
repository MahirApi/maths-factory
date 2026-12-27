"""Search for powerful m with sigma(m) = 2 * usigma(m)  (OEIS A063880, conjecture n = 108 mod 216).

Background (see problems/oeis-A063880/notes/claude.md):
  r(n) := sigma(n) / usigma(n) is multiplicative, r(p) = 1, and for e >= 2
      r(p^e) = sigma(p^e) / (1 + p^e),   1 + 1/(p+1) < r(p^e) < p/(p-1).
  Every term n of A063880 is n = m * s with m = powerful part (all exponents >= 2),
  s squarefree, gcd(m, s) = 1, and r(m) = 2.  Conversely every powerful m with r(m) = 2 is a term.
  n = 108 (mod 216)  <=>  v2(n) = 2 and v3(n) >= 3  <=>  v2(m) = 2 and v3(m) >= 3.
  So a counterexample to the conjecture is exactly a powerful m with r(m) = 2 and
  NOT (v2(m) = 2 and v3(m) >= 3).

Search: depth-first over primes in increasing order.  Let m = m' * P^E with P the largest prime
of m.  We enumerate m' (all prime powers except the largest) with m' <= X, and SOLVE for the last
prime power exactly: if the remaining ratio is t = a/b (> 1, lowest terms), d = a - b, then
r(P^E) = t forces  P - 1 < b/d < P + 1  (from 1/(P+1) < r(P^E) - 1 < 1/(P-1)), so P is
floor(b/d) or floor(b/d) + 1, and
      P^E = (a(P-1) + b) / (bP - a(P-1)).
Hence the largest prime power is unbounded: the search is complete for every powerful m whose
part without its largest prime power is <= X (in particular for every powerful m <= X).

Pruning: ratios are < p/(p-1), so if the best possible product of p/(p-1) over the allowed
remaining primes (budget X/m' for the middle primes, plus one unbounded last prime) is <= t,
the branch is dead.  Primes are generated on demand by a segmented sieve, so no branch is cut.

Usage: python experiments/oeis-A063880/claude/powerful_search.py [log10 X]
"""

from __future__ import annotations

import math
import sys
import time
from array import array
from fractions import Fraction


def sieve(n: int) -> list[int]:
    bs = bytearray([1]) * (n + 1)
    bs[0] = bs[1] = 0
    for i in range(2, int(n ** 0.5) + 1):
        if bs[i]:
            bs[i * i::i] = bytearray(len(range(i * i, n + 1, i)))
    return [i for i in range(n + 1) if bs[i]]


class Primes:
    """All primes in increasing order, extended on demand by a segmented sieve."""

    BLOCK = 1 << 21

    def __init__(self, first: int = 10 ** 6):
        self.p = array("q", sieve(first))
        self.hi = first  # all primes <= hi are present
        self.base = list(self.p)

    def __len__(self) -> int:  # never "runs out"
        return 1 << 62

    def get(self, i: int) -> int:
        while i >= len(self.p):
            self._extend()
        return self.p[i]

    def _extend(self) -> None:
        lo, hi = self.hi + 1, self.hi + self.BLOCK
        while self.base[-1] ** 2 < hi:  # need base primes up to sqrt(hi)
            nb = sieve(2 * self.base[-1] + 10)
            self.base = nb
        seg = bytearray([1]) * (hi - lo + 1)
        for q in self.base:
            if q * q > hi:
                break
            start = max(q * q, (lo + q - 1) // q * q)
            seg[start - lo::q] = bytearray(len(range(start - lo, hi - lo + 1, q)))
        self.p.extend(lo + k for k in range(hi - lo + 1) if seg[k])
        self.hi = hi


def is_prime(n: int) -> bool:
    """Miller-Rabin; deterministic below 3.3e24 with these bases (and never rejects a prime)."""
    if n < 2:
        return False
    small = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41)
    for p in small:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in small:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def r(p: int, e: int) -> Fraction:
    return Fraction(p ** (e + 1) - 1, (p - 1) * (p ** e + 1))


def solve_last_ab(a: int, b: int, q: int) -> list[tuple[int, int]]:
    """All (P, E) with P prime > q, E >= 2 and r(P^E) == a/b (a/b in lowest terms)."""
    d = a - b
    if d <= 0:
        return []
    out = []
    base = b // d
    for P in (base, base + 1):
        if P <= q or P < 2:
            continue
        den = b * P - a * (P - 1)
        if den <= 0:
            continue
        num = a * (P - 1) + b
        if num % den:
            continue
        v = num // den
        e = 0
        while v % P == 0:
            v //= P
            e += 1
        if v == 1 and e >= 2 and is_prime(P) and r(P, e) == Fraction(a, b):
            out.append((P, e))
    return out


def solve_last(t: Fraction, q: int) -> list[tuple[int, int]]:
    return solve_last_ab(t.numerator, t.denominator, q)


def search(X: int, a0: int = 2, b0: int = 1) -> tuple[set, int]:
    """All chains of prime powers (p_i, e_i), increasing primes, e_i >= 2, product of r = a0/b0,
    whose part without the largest prime power is <= X.  Returns (solutions, node count)."""
    P = Primes()
    sols: set[tuple] = set()
    nodes = 0

    def upper(i0: int, budget: int) -> float:
        """Upper bound for the product of ratios of distinct primes >= P.get(i0): middle primes
        with product of squares <= budget, plus one extra (unbounded) prime."""
        u, i, prod = 1.0, i0, 1
        while True:
            p = P.get(i)
            if prod * p * p > budget:
                return u * p / (p - 1)
            prod *= p * p
            u *= p / (p - 1)
            i += 1

    def dfs(i0: int, mprime: int, a: int, b: int, chosen: tuple) -> None:
        nonlocal nodes
        nodes += 1
        q = chosen[-1][0] if chosen else 1
        for PE in solve_last_ab(a, b, q):
            sols.add(chosen + (PE,))
        tf = a / b
        budget = X // mprime
        i = i0
        while True:
            p = P.get(i)
            if p * p > budget:
                break
            pp = p * p
            if (p / (p - 1)) * upper(i + 1, budget // pp) <= tf * (1 - 1e-12):
                break
            pe, e = pp, 2
            while pe <= budget:
                sig = (pe * p - 1) // (p - 1)
                u = pe + 1
                na, nb = a * u, b * sig
                g = math.gcd(na, nb)
                na //= g
                nb //= g
                if na < nb:
                    break  # r(p^e) grows with e: larger e only overshoot more
                if na == nb:
                    sols.add(chosen + ((p, e),))
                    break
                dfs(i + 1, mprime * pe, na, nb, chosen + ((p, e),))
                pe *= p
                e += 1
            i += 1

    dfs(0, 1, a0, b0, ())
    return sols, nodes


def main() -> None:
    logx = float(sys.argv[1]) if len(sys.argv) > 1 else 18
    X = round(10 ** logx) if logx <= 15 else 10 ** int(logx) if logx == int(logx) else int(10 ** logx)
    t0 = time.time()
    sols, nodes = search(X)
    dt = time.time() - t0
    print(f"X = 10^{logx:g}: nodes {nodes}, time {dt:.1f}s (complete: primes generated on demand)")
    for s in sorted(sols, key=lambda c: math.prod(p ** e for p, e in c)):
        m = math.prod(p ** e for p, e in s)
        v2 = dict(s).get(2, 0)
        v3 = dict(s).get(3, 0)
        ok = (v2 == 2 and v3 >= 3)
        print(f"solution m = {' * '.join(f'{p}^{e}' for p, e in s)}  (m mod 216 = {m % 216}, "
              f"{'consistent with conjecture' if ok else 'COUNTEREXAMPLE'})")


if __name__ == "__main__":
    main()
