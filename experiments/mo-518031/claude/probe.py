"""Probe for mo-518031 (MathOverflow 518031, Dattier).

Claim: for P, Q in Z[x], if P(n) | Q(n) for every integer n in
[0, (deg P + 1)*||P|| + (deg Q + 1)*||Q||]  (||.|| = sum of |coefficients|,
convention 0 | m iff m = 0), then P | Q in Q[x].

Search: P of degree 1..2 with coefficients in [-C, C]; Q of degree <= DQ with
||Q|| <= SQ. For each pair with P not dividing Q in Q[x] we compute the run
length r = number of consecutive n = 0, 1, ... with P(n) | Q(n), and compare it
with the bound B. A counterexample needs r > B. We also report the largest
ratio r / B seen (the "closest call").

Standard library only, deterministic.
"""
import itertools
import sys
import time
from fractions import Fraction


def ev(coeffs, n):
    v = 0
    for c in reversed(coeffs):
        v = v * n + c
    return v


def divides_Q(P, Q):
    """P | Q in Q[x]; coefficient lists, lowest degree first, P nonzero."""
    R = [Fraction(c) for c in Q]
    dp = len(P) - 1
    lc = Fraction(P[-1])
    while len(R) - 1 >= dp and any(R):
        while R and R[-1] == 0:
            R.pop()
        if len(R) - 1 < dp:
            break
        f = R[-1] / lc
        sh = len(R) - 1 - dp
        for i, c in enumerate(P):
            R[sh + i] -= f * c
        R.pop()
    return not any(R)


def norm(c):
    return sum(abs(x) for x in c)


def deg(c):
    d = len(c) - 1
    while d > 0 and c[d] == 0:
        d -= 1
    return d


def gen_Q(DQ, SQ):
    """All nonzero Q with deg <= DQ and ||Q|| <= SQ (lowest degree first)."""
    n = DQ + 1
    out = []

    def rec(i, left, cur):
        if i == n:
            if any(cur):
                out.append(tuple(cur))
            return
        for c in range(-left, left + 1):
            cur.append(c)
            rec(i + 1, left - abs(c), cur)
            cur.pop()

    rec(0, SQ, [])
    return out


def main():
    C = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    DQ = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    SQ = int(sys.argv[3]) if len(sys.argv) > 3 else 4
    t0 = time.time()
    Qs = gen_Q(DQ, SQ)
    Ps = []
    for dp in (1, 2):
        for cs in itertools.product(range(-C, C + 1), repeat=dp + 1):
            if cs[-1] != 0:
                Ps.append(tuple(cs))
    best = (0.0, None)
    longest = (0, None)
    pairs = 0
    counter = []
    for P in Ps:
        nP = norm(P)
        dP = len(P) - 1
        # precompute P(n) for n up to a cap
        cap = (dP + 1) * nP + (DQ + 1) * SQ + 5
        Pv = [ev(P, n) for n in range(cap + 1)]
        for Q in Qs:
            pairs += 1
            r = 0
            for n in range(cap + 1):
                p = Pv[n]
                q = ev(Q, n)
                if p == 0:
                    if q != 0:
                        break
                elif q % p != 0:
                    break
                r += 1
            if r < 3:
                continue
            if divides_Q(P, Q):
                continue
            B = (dP + 1) * nP + (deg(Q) + 1) * norm(Q)
            ratio = r / (B + 1)
            if r > longest[0]:
                longest = (r, (P, Q, B))
            if ratio > best[0]:
                best = (ratio, (P, Q, r, B))
            if r >= B + 1:
                counter.append((P, Q, r, B))
    print(f"C={C} DQ={DQ} SQ={SQ}: {len(Ps)} P x {len(Qs)} Q = {pairs} pairs")
    print("longest run with P not dividing Q:", longest)
    print("largest run/(B+1):", best)
    print("counterexamples:", counter[:10], "count", len(counter))
    print(f"time {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()
