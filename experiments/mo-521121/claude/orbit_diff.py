"""Compare the rowmotion orbits of R = [a]x[b] and T as cyclic words of antichain sizes:
print the orbits (as necklaces, canonical = lexicographically least rotation) that occur in one
poset more often than in the other.
Usage: python experiments/mo-521121/claude/orbit_diff.py NMAX   (all 2<=a<=b, a+b<=NMAX)
Reuses convex_order.py (same directory). Standard library only.
"""
import os
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from convex_order import build, ideals_rect, ideals_trap, orbit_sizes  # noqa: E402


def canon(o):
    s = "".join(map(str, o))
    return min(s[i:] + s[:i] for i in range(len(s)))


nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 10
for n in range(4, nmax + 1):
    for a in range(2, n // 2 + 1):
        b = n - a
        R = [(i, j) for i in range(1, a + 1) for j in range(1, b + 1)]
        T = [(i, j) for i in range(1, a + 1) for j in range(i, n - i + 1)]
        iR, dR_, sdR, suR = build(R)
        iT, dT_, sdT, suT = build(T)
        cR = Counter(canon(o) for o in orbit_sizes(ideals_rect(a, b, iR), len(R), dR_, sdR, suR))
        cT = Counter(canon(o) for o in orbit_sizes(ideals_trap(a, b, iT), len(T), dT_, sdT, suT))
        onlyR = cR - cT
        onlyT = cT - cR
        print("a=%d b=%d orbits=%d  differing: R-only %d, T-only %d" % (
            a, b, sum(cR.values()), sum(onlyR.values()), sum(onlyT.values())))
        if a == 3 and b <= 5:
            print("   R-only:", dict(onlyR))
            print("   T-only:", dict(onlyT))
