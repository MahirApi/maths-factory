"""Probe for OEIS A400369 (min vertices of a graph with exactly n triangles).

Conjecture (Pontus von Brömssen): a(n) >= a(k) - 1 for all k < n.
Equivalent form: for every m >= 3, every t with 1 <= t <= C(m,3) is the
triangle count of some graph on m+1 vertices.

Part 1: exact check from the definition for small graphs (brute force over all
labelled graphs on <= 7 vertices, by adding one vertex at a time), compared
with the OEIS data.

Part 2: a construction.  Take K_j (j = m-1), a vertex v joined to a set A of
a clique vertices, a vertex w joined to a set B of b clique vertices, and
optionally the edge vw.  Triangle count:
    C(j,3) + C(a,2) + C(b,2) + eps*|A cap B|,
with |A cap B| anywhere in [max(0, a+b-j), min(a,b)] when eps = 1.
Together with induction (t <= C(m-1,3) is realisable on m vertices, add an
isolated vertex), the conjecture follows if every r in [1, C(j,2)] has the form
C(a,2) + C(b,2) + eps*c.  We test that for j up to JMAX.

Run: python experiments/oeis-A400369/claude/probe.py
"""
from itertools import combinations
from math import comb
import sys

OEIS = [3, 4, 5, 4, 5, 6, 5, 6, 6, 5, 6, 6, 6, 7, 7, 6, 7, 7, 7, 6, 7, 7, 7, 8,
        7, 7, 8, 8, 8, 7, 8, 8, 8, 8, 7]


def exact_T(nmax):
    """T[n] = set of triangle counts of graphs on n vertices, by brute force:
    a graph on n+1 vertices is a graph G on n vertices plus a vertex joined to
    S; it adds e(G[S]) triangles.  We keep all labelled graphs (as adjacency
    bitmasks) up to n = nmax."""
    graphs = {(): 0}  # adjacency tuple -> triangles
    T = {0: {0}}
    for n in range(0, nmax):
        new = {}
        for adj, tri in graphs.items():
            for S in range(1 << n):
                add = 0
                for x in range(n):
                    if S >> x & 1:
                        add += bin(adj[x] & S & ((1 << x) - 1)).count("1")
                nadj = tuple(adj[x] | ((S >> x & 1) << n) for x in range(n)) + (S,)
                new[nadj] = tri + add
        graphs = new
        T[n + 1] = set(graphs.values())
    return T


def construction_values(j):
    vals = set()
    for a in range(j + 1):
        for b in range(j + 1):
            base = comb(a, 2) + comb(b, 2)
            vals.add(base)  # eps = 0
            for c in range(max(0, a + b - j), min(a, b) + 1):
                vals.add(base + c)
    return vals


def main():
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    JMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 300
    T = exact_T(nmax)
    for n in range(nmax + 1):
        print("T_%d: max %d, missing in [0,max]: %s" % (
            n, max(T[n]), sorted(set(range(max(T[n]) + 1)) - T[n])))
    # compare with OEIS data
    for k, ak in enumerate(OEIS, start=1):
        best = min((n for n in T if k in T[n]), default=None)
        if best is not None and best != ak:
            print("MISMATCH at", k, best, ak)
    print("OEIS check done for k with a(k) <= %d" % nmax)
    # construction
    bad = []
    for j in range(2, JMAX + 1):
        vals = construction_values(j)
        miss = [r for r in range(1, comb(j, 2) + 1) if r not in vals]
        if miss:
            bad.append((j, miss[:10], len(miss)))
    print("construction failures (j, first missing r, count):")
    for x in bad:
        print("  ", x)
    print("checked j = 2..%d" % JMAX)


if __name__ == "__main__":
    main()
