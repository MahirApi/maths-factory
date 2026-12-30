"""For a = 2: print each rowmotion orbit of R = [2]x[b] and T as its cyclic sequence of
antichain sizes c_t = #rho^t(A), starting from the orbit's first ideal in enumeration order.
Usage: python experiments/mo-521121/claude/a2_orbits.py [BMAX]
Reuses convex_order.py (same directory). Standard library only.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from convex_order import build, ideals_rect, ideals_trap, orbit_sizes  # noqa: E402

bmax = int(sys.argv[1]) if len(sys.argv) > 1 else 6
for b in range(2, bmax + 1):
    a = 2
    n = a + b
    R = [(i, j) for i in range(1, a + 1) for j in range(1, b + 1)]
    T = [(i, j) for i in range(1, a + 1) for j in range(i, n - i + 1)]
    iR, dR_, sdR, suR = build(R)
    iT, dT_, sdT, suT = build(T)
    oR = orbit_sizes(ideals_rect(a, b, iR), len(R), dR_, sdR, suR)
    oT = orbit_sizes(ideals_trap(a, b, iT), len(T), dT_, sdT, suT)
    print("b=%d n=%d" % (b, n))
    print("  R:", sorted("".join(map(str, o)) for o in oR))
    print("  T:", sorted("".join(map(str, o)) for o in oT))
