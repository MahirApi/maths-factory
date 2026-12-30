"""Check the conjectured a = 3 orbit-pair pattern for mo-521121 against direct computation.
Conjecture (b >= 3, n = b+3): as multisets of cyclic size-words, orbits(R) - orbits(T) consists of
  R-side: 0 1 2 3^(b-2) 2 1 ;  1 1 1 2 3^(b-3) 2 2 ;  2 1 1 2 3^i 2 2 2 3^m  (i+m = b-4, i,m >= 0)
  T-side: 0 1 1 2 2 3^(b-2) ;  1 1 2 1 2 2 3^(b-3) ;  1 1 2 2 3^i 2 2 2 3^m
(for b = 4 the third family's only member i=m=0 gives the same necklace on both sides and cancels).
Also checks the window model for R (Stanley-Thomas: words with b ones, size = ones in a window of
length a) is not needed here.  Prints H_k computed from the pairs only and compares it to the full
computation.
Usage: python experiments/mo-521121/claude/a3_pairs.py BMAX
"""
import os
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from convex_order import build, ideals_rect, ideals_trap, orbit_sizes, dist, H_of  # noqa: E402


def canon(o):
    o = tuple(o)
    return min(o[i:] + o[:i] for i in range(len(o)))


def pairs(b):
    R = [[0, 1, 2] + [3] * (b - 2) + [2, 1], [1, 1, 1, 2] + [3] * (b - 3) + [2, 2]]
    T = [[0, 1, 1, 2, 2] + [3] * (b - 2), [1, 1, 2, 1, 2, 2] + [3] * (b - 3)]
    for i in range(0, b - 3):
        m = b - 4 - i
        R.append([2, 1, 1, 2] + [3] * i + [2, 2, 2] + [3] * m)
        T.append([1, 1, 2, 2] + [3] * i + [2, 2, 2] + [3] * m)
    return R, T


bmax = int(sys.argv[1]) if len(sys.argv) > 1 else 12
a = 3
allok = True
for b in range(3, bmax + 1):
    n = a + b
    Rp = [(i, j) for i in range(1, a + 1) for j in range(1, b + 1)]
    Tp = [(i, j) for i in range(1, a + 1) for j in range(i, n - i + 1)]
    iR, dR_, sdR, suR = build(Rp)
    iT, dT_, sdT, suT = build(Tp)
    oR = orbit_sizes(ideals_rect(a, b, iR), len(Rp), dR_, sdR, suR)
    oT = orbit_sizes(ideals_trap(a, b, iT), len(Tp), dT_, sdT, suT)
    cR = Counter(canon(o) for o in oR)
    cT = Counter(canon(o) for o in oT)
    pR, pT = pairs(b)
    qR = Counter(canon(o) for o in pR)
    qT = Counter(canon(o) for o in pT)
    common = qR & qT
    qR, qT = qR - common, qT - common
    ok_orbits = (cR - cT == qR) and (cT - cR == qT)
    ok_H = True
    for k in range(1, n + 1):
        Hfull = H_of(dist(oR, k), dist(oT, k))
        Hpair = H_of(dist(pR, k), dist(pT, k))
        strip = lambda h: tuple(h[:max([e + 1 for e, c in enumerate(h) if c] + [0])]) if h is not None else None
        if strip(Hfull) != strip(Hpair):
            ok_H = False
        if b <= 6 or b == bmax:
            print("  b=%d k=%d H=%s" % (b, k, strip(Hfull)))
    print("b=%d orbit-pair pattern %s, H from pairs %s" % (b, ok_orbits, ok_H))
    allok = allok and ok_orbits and ok_H
print("all ok:", allok)
