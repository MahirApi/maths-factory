"""Probe 2 for OEIS A400369: a three-vertex "nested" construction.

Goal (equivalent form of the conjecture): for every N >= 4, every t with
0 <= t <= C(N-1,3) is the triangle count of a graph on N vertices.

Construction F1 on N = j + 3 vertices: the clique K_j on {0..j-1}, plus
vertices x, y, z.  x is joined to the initial segment [0,p), y to [0,q),
z to [0,u), and each of the edges xy, xz, yz is optional.  Triangle count:
  C(j,3) + C(p,2) + C(q,2) + C(u,2)
         + e_xy*min(p,q) + e_xz*min(p,u) + e_yz*min(q,u) + e_xy*e_xz*e_yz.
With induction (t <= C(N-2,3) is in T_{N-1}, add an isolated vertex) the
conjecture follows if F1 covers every r = t - C(j,3) in (C(j,2), j^2].
(C(N-1,3) - C(j,3) = C(j+2,3) - C(j,3) = j^2.)

Special case "all three edges, sorted p >= q >= u": count
  C(j,3) + C(p,2) + C(q+1,2) + C(u+2,2).

Run: python experiments/oeis-A400369/claude/probe2.py [JMAX]
"""
from math import comb
import sys


def f1_values(j):
    vals = set()
    for p in range(j + 1):
        for q in range(j + 1):
            for u in range(j + 1):
                base = comb(p, 2) + comb(q, 2) + comb(u, 2)
                for exy in (0, 1):
                    for exz in (0, 1):
                        for eyz in (0, 1):
                            vals.add(base + exy * min(p, q) + exz * min(p, u)
                                     + eyz * min(q, u) + exy * exz * eyz)
    return vals


def nested_values(j):
    """only the fully nested special case: C(p,2)+C(q+1,2)+C(u+2,2) with
    j >= p >= q >= u >= 0, plus the variants with z or y,z isolated."""
    vals = set()
    for p in range(j + 1):
        vals.add(comb(p, 2))
        for q in range(p + 1):
            vals.add(comb(p, 2) + comb(q + 1, 2))
            for u in range(q + 1):
                vals.add(comb(p, 2) + comb(q + 1, 2) + comb(u + 2, 2))
    return vals


def two_vertex_values(j):
    """the scout's family: K_j plus v ~ A, w ~ B, optional vw."""
    vals = set()
    for a in range(j + 1):
        for b in range(j + 1):
            base = comb(a, 2) + comb(b, 2)
            vals.add(base)
            for c in range(max(0, a + b - j), min(a, b) + 1):
                vals.add(base + c)
    return vals


def combined(jmax):
    """Graphs on N = j + 2 vertices; need every t in (C(j,3), C(j+1,3)].
    Union of: two-vertex family on K_j, and F1 on K_{j-1}."""
    bad = []
    for j in range(2, jmax + 1):
        t2 = {comb(j, 3) + r for r in two_vertex_values(j)}
        t3 = {comb(j - 1, 3) + r for r in f1_values(j - 1)}
        miss = [t for t in range(comb(j, 3) + 1, comb(j + 1, 3) + 1)
                if t not in t2 and t not in t3]
        if miss:
            bad.append((j + 2, miss))
    print("combined failures (N, missing t):", bad)
    print("combined checked N = 4..%d" % (jmax + 2))


def main():
    jmax = int(sys.argv[1]) if len(sys.argv) > 1 else 60
    combined(jmax)
    for name, fn in (("F1", f1_values), ("nested", nested_values)):
        bad = []
        for j in range(1, jmax + 1):
            v = fn(j)
            miss = [r for r in range(comb(j, 2) + 1, j * j + 1) if r not in v]
            if miss:
                bad.append((j, miss[:8], len(miss)))
        print(name, "failures (j, first missing r, count):")
        for b in bad:
            print("   ", b)
        print(name, "checked j = 1..%d" % jmax)


if __name__ == "__main__":
    main()
