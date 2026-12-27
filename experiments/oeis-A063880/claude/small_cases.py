"""Exact-arithmetic checks of the hand arguments in notes/claude.md (round 2).

(A) Two distinct primes: r(p^a) r(q^b) = 2 with p < q only for 2^2 * 3^3.
    Hand proof: p = 2 by size; mod q gives q | 3; then (2^{a+1} - 7)(3^b - 3) = 24.
    Check: the identity behind (A-7)(B-3) = 24, and a brute force over small cases.
(B) Odd powerful part with three distinct primes: impossible.
    Hand proof: primes are 3 < 5 < s with s in {7, 11, 13}; size bounds leave finitely many
    (a, b) except s = 13, b = 3, a >= 6, where the required r(13^c) lies strictly between
    r(13^2) and r(13^3).  Check every step with Fractions.

Runtime: a few seconds.  Usage: python experiments/oeis-A063880/claude/small_cases.py
"""

from __future__ import annotations

import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from powerful_search import r, sieve, solve_last  # noqa: E402

TWO = Fraction(2)


def lim(p: int) -> Fraction:
    return Fraction(p, p - 1)


def check_two_primes() -> None:
    # identity: (A-1)(3B-1) - 2(A+2)(B+1) = (A-7)(B-3) - 24, with A = 2^{a+1}, B = 3^b
    for A in range(-5, 40):
        for B in range(-5, 40):
            assert (A - 1) * (3 * B - 1) - 2 * (A + 2) * (B + 1) == (A - 7) * (B - 3) - 24
    # brute force: p < q < 2000, exponents up to 40, last prime power solved exactly
    primes = sieve(2000)
    found = set()
    for p in primes:
        for a in range(2, 41):
            t = TWO / r(p, a)
            if t <= 1:
                break
            for P, E in solve_last(t, p):
                found.add(((p, a), (P, E)))
    assert found == {((2, 2), (3, 3))}, found
    print("(A) two primes: identity (A-7)(B-3)=24 checked; brute force (any p^a, a<=40, last prime "
          "power unbounded) finds only 2^2*3^3")


def check_odd_three_primes() -> None:
    odd = [p for p in sieve(100) if p > 2]
    # which odd triples p<q<s can reach 2 at all (ratios < p/(p-1))
    triples = [(p, q, s) for i, p in enumerate(odd) for j, q in enumerate(odd[i + 1:], i + 1)
               for s in odd[j + 1:] if lim(p) * lim(q) * lim(s) > 2]
    assert triples == [(3, 5, 7), (3, 5, 11), (3, 5, 13)], triples
    # any triple with p >= 5 or q >= 7 fails, and products only shrink for larger primes:
    assert lim(5) * lim(7) * lim(11) < 2 and lim(3) * lim(7) * lim(11) < 2 and lim(3) * lim(5) * lim(17) < 2
    for s in (7, 11, 13):
        lo_s, hi_s = r(s, 2), lim(s)  # r(s^c) in [lo_s, hi_s)
        # need r(3^a) r(5^b) in (2/hi_s, 2/lo_s]
        lo, hi = TWO / hi_s, TWO / lo_s
        feasible = []
        for a in range(2, 80):
            for b in range(2, 80):
                x = r(3, a) * r(5, b)
                if lo < x <= hi:
                    feasible.append((a, b))
        if s in (7, 11):
            assert all(a <= 5 and b <= 5 for a, b in feasible), (s, feasible)
        for a, b in feasible:
            assert not solve_last(TWO / (r(3, a) * r(5, b)), 5), (s, a, b)
        print(f"(B) s = {s}: feasible (a, b) with a, b < 80: {feasible[:6]}{' ...' if len(feasible) > 6 else ''}"
              f"; none gives r(3^a) r(5^b) r({s}^c) = 2")
    # s = 7 and 11: the feasible sets are finite (checked above by monotonicity).
    # s = 7: a = 2 too small, (3,2) too small, (3,3) and (4,2) already too big.
    assert r(3, 2) * lim(5) <= TWO / lim(7)
    assert r(3, 3) * r(5, 2) <= TWO / lim(7) and r(3, 3) * r(5, 3) > TWO / r(7, 2) and r(3, 4) * r(5, 2) > TWO / r(7, 2)
    # s = 11: need b >= 3 and a >= 4; (4,3) is the only one in range and it fails; (4,4), (5,3) too big
    assert lim(3) * r(5, 2) <= TWO / lim(11) and r(3, 3) * lim(5) <= TWO / lim(11)
    assert r(3, 4) * r(5, 4) > TWO / r(11, 2) and r(3, 5) * r(5, 3) > TWO / r(11, 2)
    # s = 13: b = 3 (b = 2 too small even with a -> oo; b >= 4 too big already for a = 5),
    # a >= 5 (a = 4 too small even with b -> oo).
    assert lim(3) * r(5, 2) <= TWO / lim(13) and r(3, 4) * lim(5) <= TWO / lim(13)
    assert r(3, 5) * r(5, 4) > TWO / r(13, 2) and r(3, 6) * r(5, 4) > TWO / r(13, 2)
    # with b = 3: need r(13^c) = 2 / (r(3^a) r(5^3)) =: need(a), decreasing in a with limit 2/(3/2 * r(5^3)).
    need = lambda a: TWO / (r(3, a) * r(5, 3))  # noqa: E731
    limit = TWO / (lim(3) * r(5, 3))
    assert r(13, 3) < need(5) < r(13, 4)  # a = 5: between c = 3 and c = 4
    assert r(13, 2) < limit < need(6) < r(13, 3)  # a >= 6: strictly between c = 2 and c = 3
    print("(B) s = 7, 11, 13: every step of the size argument verified; odd 3-prime case impossible")


def check_even_three_q3() -> None:
    """(C) m = 2^a 3^b s^c (s >= 5): impossible.  r(3^b) >= 13/10 and r(s^c) > 1 need
    2/r(2^a) = 1 + 3/(2^{a+1}-1) > 13/10, so a = 2; then b = 2 needs r(s^c) = 100/91 (only s = 11
    is in range, and 100/91 lies strictly between r(11^2) and r(11^3)); b = 3 leaves exactly 1;
    b >= 4 overshoots."""
    assert TWO / r(2, 2) == Fraction(10, 7) and TWO / r(2, 3) <= Fraction(13, 10)
    assert all(TWO / r(2, a) == 1 + Fraction(3, 2 ** (a + 1) - 1) for a in range(2, 60))
    need = Fraction(10, 7) / r(3, 2)
    assert need == Fraction(100, 91)
    # r(s^c) - 1 = 9/91 must lie in (1/(s+1), 1/(s-1)): s in {10, 11}, so s = 11
    assert [s for s in range(2, 200) if Fraction(1, s + 1) < need - 1 < Fraction(1, s - 1)] == [10, 11]
    assert r(11, 2) < need < r(11, 3)
    assert Fraction(10, 7) / r(3, 3) == 1 and r(3, 4) > Fraction(10, 7)
    print("(C) m = 2^a 3^b s^c: a = 2 forced; b = 2 needs r(11^c) = 100/91 (between c = 2, 3); "
          "b = 3 leaves 1; b >= 4 too big. Impossible")


if __name__ == "__main__":
    check_two_primes()
    check_odd_three_primes()
    check_even_three_q3()
    print("all small-case checks passed")
