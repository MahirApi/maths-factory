"""Print H_k for a = 2 (and a = 3) and small b, to look for a closed form.
Usage: python experiments/mo-521121/claude/a2_pattern.py
Reuses the enumeration in convex_order.py (same directory). Standard library only.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from convex_order import build, ideals_rect, ideals_trap, orbit_sizes, dist, H_of  # noqa: E402


def run(a, b):
    n = a + b
    R = [(i, j) for i in range(1, a + 1) for j in range(1, b + 1)]
    T = [(i, j) for i in range(1, a + 1) for j in range(i, n - i + 1)]
    iR, dR_, sdR, suR = build(R)
    iT, dT_, sdT, suT = build(T)
    oR = orbit_sizes(ideals_rect(a, b, iR), len(R), dR_, sdR, suR)
    oT = orbit_sizes(ideals_trap(a, b, iT), len(T), dT_, sdT, suT)
    print("a=%d b=%d" % (a, b))
    for k in range(2, n - 1):
        H = H_of(dist(oR, k), dist(oT, k))
        nz = {e: c for e, c in enumerate(H) if c}
        print("   k=%d H(1)=%d H=%s" % (k, sum(H), nz))


for b in range(2, 9):
    run(2, b)
for b in range(3, 6):
    run(3, b)
