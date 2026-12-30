"""For a = 3, print the rowmotion orbits (as cyclic words of antichain sizes, canonical =
lexicographically least rotation) occurring more often in R = [3]x[b] than in T, and vice versa,
together with H_k computed from those differing orbits only.
Usage: python experiments/mo-521121/claude/a3_orbits.py BMAX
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


bmax = int(sys.argv[1]) if len(sys.argv) > 1 else 8
a = 3
for b in range(3, bmax + 1):
    n = a + b
    R = [(i, j) for i in range(1, a + 1) for j in range(1, b + 1)]
    T = [(i, j) for i in range(1, a + 1) for j in range(i, n - i + 1)]
    iR, dR_, sdR, suR = build(R)
    iT, dT_, sdT, suT = build(T)
    cR = Counter(canon(o) for o in orbit_sizes(ideals_rect(a, b, iR), len(R), dR_, sdR, suR))
    cT = Counter(canon(o) for o in orbit_sizes(ideals_trap(a, b, iT), len(T), dT_, sdT, suT))
    onlyR = cR - cT
    onlyT = cT - cR
    print("b=%d n=%d" % (b, n))
    print("   R-only:", sorted(onlyR.items()))
    print("   T-only:", sorted(onlyT.items()))
