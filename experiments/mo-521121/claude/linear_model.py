"""Test a 'window model' for rowmotion orbits.
Model(c): binary words w of length n with b ones, rotated cyclically; the 'size' at time t is
sum_{i in c} w[(t+i) mod n], for a fixed subset c of Z_n.  For R = [a]x[b] the Stanley-Thomas
word gives c = {0,...,a-1}.  We check this for R, and search all c (with 0 in c) for which the
multiset of orbit size-necklaces equals the one of the trapezoid T.
Usage: python experiments/mo-521121/claude/linear_model.py NMAX
Reuses convex_order.py (same directory). Standard library only.
"""
import os
import sys
from collections import Counter
from itertools import combinations

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from convex_order import build, ideals_rect, ideals_trap, orbit_sizes  # noqa: E402


def canon(o):
    o = tuple(o)
    return min(o[i:] + o[:i] for i in range(len(o)))


def model(n, c, ones_count):
    cnt = Counter()
    seen = set()
    for ones in combinations(range(n), ones_count):
        w = [0] * n
        for p in ones:
            w[p] = 1
        w = tuple(w)
        if w in seen:
            continue
        orb = []
        x = w
        while True:
            seen.add(x)
            orb.append(sum(x[i] for i in c))
            x = x[1:] + x[:1]
            if x == w:
                break
        cnt[canon(orb)] += 1
    return cnt


nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 9
for n in range(4, nmax + 1):
    for a in range(2, n // 2 + 1):
        b = n - a
        R = [(i, j) for i in range(1, a + 1) for j in range(1, b + 1)]
        T = [(i, j) for i in range(1, a + 1) for j in range(i, n - i + 1)]
        iR, dR_, sdR, suR = build(R)
        iT, dT_, sdT, suT = build(T)
        cR = Counter(canon(o) for o in orbit_sizes(ideals_rect(a, b, iR), len(R), dR_, sdR, suR))
        cT = Counter(canon(o) for o in orbit_sizes(ideals_trap(a, b, iT), len(T), dT_, sdT, suT))
        okR = model(n, list(range(a)), b) == cR
        hits = []
        for rest in combinations(range(1, n), a - 1):
            c = (0,) + rest
            if model(n, c, b) == cT:
                hits.append(c)
        print("a=%d b=%d  R matches interval window: %s  T-matching windows c: %s" % (a, b, okR, hits))
        sys.stdout.flush()
