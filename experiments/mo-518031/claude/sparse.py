"""Sparse high-degree search for mo-518031 (MathOverflow 518031).

Claim: P, Q in Z[x], P(n) | Q(n) for all integers 0 <= n <= B with
B = (deg P + 1)||P|| + (deg Q + 1)||Q||  (||.|| = sum of |coeffs|, 0 | m iff m = 0)
implies P | Q in Q[x].

The dense probe (probe.py) only reached deg Q <= 14. The naive resultant/lcm
argument is weakest when deg Q is large and ||Q|| is small, so here Q runs over
sparse polynomials: s signed monomials (coefficients +-1, s = 1..SQ) of degree
<= DQ. P runs over a family chosen by MODE:

  lin   : P = b x + a, 1 <= b <= 3, -A <= a <= A
  quad  : P = x^2 + u x + v,   |u|, |v| <= A
  sparseP: P = x^k + e1 x^j + e0 (k <= KP, 0 < j < k, e's in {-2..2})

For each pair it computes the run r = number of consecutive n = 0, 1, ... with
P(n) | Q(n) (values computed exactly for P, modularly for Q), and records pairs
with P not dividing Q and the largest r/(B+1). A counterexample needs r >= B + 1.

Usage: python sparse.py MODE A DQ SQ [KP]
Standard library only, deterministic.
"""
import itertools
import sys
import time
from fractions import Fraction


def divides_Q(P, Q):
    """P | Q in Q[x]; dense coefficient lists, lowest degree first."""
    R = [Fraction(c) for c in Q]
    while R and R[-1] == 0:
        R.pop()
    P = list(P)
    while P and P[-1] == 0:
        P.pop()
    dp = len(P) - 1
    lc = Fraction(P[-1])
    while R and len(R) - 1 >= dp:
        f = R[-1] / lc
        sh = len(R) - 1 - dp
        for i, c in enumerate(P):
            R[sh + i] -= f * c
        R.pop()
        while R and R[-1] == 0:
            R.pop()
    return not R


def dense(terms, deg):
    out = [0] * (deg + 1)
    for e, c in terms:
        out[e] += c
    return out


def gen_Q(DQ, SQ):
    """Sparse Q: s distinct exponents, signs +-1, leading sign +1 (Q and -Q equivalent)."""
    for s in range(1, SQ + 1):
        for exps in itertools.combinations(range(DQ + 1), s):
            for signs in itertools.product((1, -1), repeat=s - 1):
                terms = [(exps[i], signs[i]) for i in range(s - 1)]
                terms.append((exps[-1], 1))
                yield terms


def gen_P(mode, A, KP):
    if mode == "lin":
        for b in range(1, 4):
            for a in range(-A, A + 1):
                yield [(0, a), (1, b)] if a else [(1, b)]
    elif mode == "quad":
        for u in range(-A, A + 1):
            for v in range(-A, A + 1):
                t = [(2, 1)]
                if u:
                    t.append((1, u))
                if v:
                    t.append((0, v))
                yield t
    elif mode == "sparseP":
        for k in range(2, KP + 1):
            for j in range(1, k):
                for e1 in range(-2, 3):
                    for e0 in range(-2, 3):
                        t = [(k, 1)]
                        if e1:
                            t.append((j, e1))
                        if e0:
                            t.append((0, e0))
                        yield t
    else:
        raise SystemExit("unknown mode")


def main():
    mode = sys.argv[1]
    A = int(sys.argv[2])
    DQ = int(sys.argv[3])
    SQ = int(sys.argv[4])
    KP = int(sys.argv[5]) if len(sys.argv) > 5 else 6
    t0 = time.time()
    Qs = list(gen_Q(DQ, SQ))
    pairs = 0
    best = (0.0, None)
    longest = (0, None)
    counter = []
    for Pt in gen_P(mode, A, KP):
        dP = max(e for e, _ in Pt)
        nP = sum(abs(c) for _, c in Pt)
        cap = (dP + 1) * nP + (DQ + 1) * SQ + 2
        Pv = [sum(c * n ** e for e, c in Pt) for n in range(cap + 1)]
        Pd = dense(Pt, dP)
        for Qt in Qs:
            pairs += 1
            dQ = Qt[-1][0]
            B = (dP + 1) * nP + (dQ + 1) * len(Qt)
            r = 0
            for n in range(B + 1):
                p = Pv[n]
                if p == 0:
                    q = sum(c * n ** e for e, c in Qt)
                    if q != 0:
                        break
                else:
                    m = abs(p)
                    if m != 1 and sum(c * pow(n, e, m) for e, c in Qt) % m:
                        break
                r += 1
            if r < 4:
                continue
            if divides_Q(Pd, dense(Qt, dQ)):
                continue
            ratio = r / (B + 1)
            if r > longest[0]:
                longest = (r, (Pt, Qt, B))
            if ratio > best[0]:
                best = (ratio, (Pt, Qt, r, B))
            if r >= B + 1:
                counter.append((Pt, Qt, r, B))
    print(f"mode={mode} A={A} DQ={DQ} SQ={SQ} KP={KP}: {pairs} pairs")
    print("longest run with P not dividing Q:", longest)
    print("largest run/(B+1):", best)
    print("counterexamples:", counter[:10], "count", len(counter))
    print(f"time {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()
