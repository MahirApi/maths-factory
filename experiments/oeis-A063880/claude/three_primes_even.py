"""The open omega = 3 family: powerful m = 2^a * q^b * s^c (3 <= q < s primes) with r(m) = 2.

For fixed a the remaining ratio is t = 2/r(2^a) = 1 + 3/(2^{a+1} - 1).  Because
r(q^b) < q/(q-1) and the next prime s >= q + 2 has r(s^c) < (q+2)/(q+1), we need
q/(q-1) * (q+2)/(q+1) > t, which bounds q.  For each q and b the last prime power s^c is solved
exactly (powerful_search.solve_last).

The exponent b is handled completely too.  N(b) := t / r(q^b) decreases strictly to
L := t (q-1)/q as b -> oo, and a solution needs N(b) = r(s^c) with s > q.
  * L < 1: N(b) < 1 from some b on, and the b-loop stops there.
  * L = 1 is impossible: it would need q = 2(2^a + 1)/3, an even number > 2.
  * L > 1: after b = B, every remaining solution has r(s^c) in (L, N(B)].  Only s with
    1/(N(B)-1) - 1 < s < 1/(L-1) + 1 can have such values.  If such an s has
    L < s/(s-1) <= N(B), raise B (N(B) -> L) and retry; otherwise only finitely many c give
    r(s^c) in (L, N(B)], and each such value fixes q^b = (a'(q-1) + b')/(b'q - a'(q-1)) with
    a'/b' = t / r(s^c), which we check exactly.
So for each a <= A the search covers all q, b, s, c.

Usage: python experiments/oeis-A063880/claude/three_primes_even.py [A] [B0]
"""

from __future__ import annotations

import math
import sys
import time
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from powerful_search import Primes, is_prime, r, solve_last, solve_last_ab  # noqa: E402


def tail(t: Fraction, q: int, B: int) -> tuple[list, int]:
    """Solutions (b, s, c) with b > B for r(q^b) r(s^c) = t, s > q prime, c >= 2, when L > 1.
    Returns (solutions, B') where B' >= B is the exponent up to which the caller must have
    searched directly (the caller re-runs b in (B, B'] itself)."""
    L = t * Fraction(q - 1, q)
    assert L > 1
    while True:
        NB = t / r(q, B)
        s_lo = math.floor(1 / (NB - 1)) - 1  # s > 1/(NB-1) - 1
        s_hi = math.ceil(1 / (L - 1)) + 1    # s < 1/(L-1) + 1
        cands = [s for s in range(max(s_lo, q + 1), s_hi + 1) if is_prime(s)]
        if any(L < Fraction(s, s - 1) <= NB for s in cands):
            B += 5
            continue
        sols = []
        for s in cands:
            if Fraction(s, s - 1) <= L:
                continue
            c = 2
            while True:
                v = r(s, c)
                if v > NB:
                    break
                if v > L:
                    w = t / v
                    for qq, bb in solve_last_ab(w.numerator, w.denominator, 1):
                        if qq == q and bb > B:
                            sols.append((bb, s, c))
                c += 1
        return sols, B


def solve_tq(t: Fraction, q: int, B0: int = 12) -> tuple[list, bool]:
    """All (b, s, c) with b >= 2, s > q prime, c >= 2 and r(q^b) r(s^c) = t.
    Returns (solutions, whether the tail analysis was used)."""
    L = t * Fraction(q - 1, q)
    assert L != 1
    out = []
    b, B = 2, B0
    while True:
        nt = t / r(q, b)
        if nt <= 1:
            return out, False
        out.extend((b, s, c) for s, c in solve_last(nt, q))
        if b >= B and L > 1:
            sols, B2 = tail(t, q, B)
            if B2 > B:  # the tail asked for more exponents to be searched directly first
                B = B2
                b += 1
                continue
            return out + sols, True
        b += 1


def main() -> None:
    A = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    B0 = int(sys.argv[2]) if len(sys.argv) > 2 else 12
    P = Primes()
    t0 = time.time()
    found = []
    total_q = tails = 0
    for a in range(2, A + 1):
        t = Fraction(2) / r(2, a)
        assert t == 1 + Fraction(3, 2 ** (a + 1) - 1)
        i = 1  # P.get(1) = 3
        while True:
            q = P.get(i)
            if Fraction(q, q - 1) * Fraction(q + 2, q + 1) <= t:
                break
            total_q += 1
            sols, used_tail = solve_tq(t, q, B0)
            tails += used_tail
            found.extend(((2, a), (q, b), (s, c)) for b, s, c in sols)
            i += 1
        if a % 4 == 0 or a == A:
            print(f"a <= {a}: {total_q} (a, q) pairs, {tails} tails, {time.time() - t0:.1f}s, "
                  f"solutions so far {found}", flush=True)
    print(f"done: a in [2, {A}]; q, b, s, c unbounded; solutions: {found}")


if __name__ == "__main__":
    main()
