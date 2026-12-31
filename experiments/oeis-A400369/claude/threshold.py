"""Triangle counts of threshold graphs.

A threshold graph is built from one vertex by repeatedly adding an isolated vertex or a
dominating vertex.  With state (v, e, t) = (vertices, edges, triangles):
  isolated:   (v+1, e,     t)
  dominating: (v+1, e + v, t + e)
For each n we test whether every t in [0, C(n-1,3)] is the triangle count of a threshold
graph on n vertices.

Usage: python threshold.py N   (default 40)
"""
import sys
from math import comb

N = int(sys.argv[1]) if len(sys.argv) > 1 else 40

# states[e] = bitset of triangle counts reachable with current v and e edges
states = {0: 1}
v = 1
while v < N:
    new = {}
    for e, bits in states.items():
        new[e] = new.get(e, 0) | bits
        e2 = e + v
        new[e2] = new.get(e2, 0) | (bits << e)
    states = new
    v += 1
    allbits = 0
    for bits in states.values():
        allbits |= bits
    top = comb(v - 1, 3)
    miss = [t for t in range(top + 1) if not (allbits >> t) & 1]
    print(v, "states", len(states), "misses in [0,C(n-1,3)]:", len(miss), miss[:12])
