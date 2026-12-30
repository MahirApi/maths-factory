"""Check of the 'round a real inscribed square to a lattice square' step.

Square with centre (x,y) and half-diagonal (p,q):
  V1=(x+p,y+q), V2=(x-q,y+p), V3=(x-p,y-q), V4=(x+q,y-p).
A point on a unit grid edge has an integer x- or y-coordinate. For each of the
16 choices of which coordinate is integral, we sample residues of x,y,p,q in
(1/N)Z mod 1 and check that every solution is of one of these forms:
  (A) x,y,p,q all congruent to a common r in {0,1/2}  (all vertices lattice)
  (B) three of x,y,p,q congruent to a common r in {0,1/2}, and sliding the
      fourth moves every vertex along the coordinate that is NOT forced to be
      integral (so each vertex stays on its own edge); all four moving
      coordinates then have the same residue, so they become integers together.
Runtime: about 10 s for N = 24.
"""
from fractions import Fraction as F
from itertools import product
import sys

N = int(sys.argv[1]) if len(sys.argv) > 1 else 24
R = [F(k, N) for k in range(N)]
half = {F(0), F(1, 2)}


def verts(x, y, p, q):
    return [(x + p, y + q), (x - q, y + p), (x - p, y - q), (x + q, y - p)]


def frac(t):
    return t - (t.numerator // t.denominator)


bad = 0
counts = {}
for case in product((0, 1), repeat=4):  # 0: x-coord integral, 1: y-coord integral
    kinds = set()
    for x, y, p, q in product(R, repeat=4):
        vs = verts(x, y, p, q)
        if not all(frac(v[c]) == 0 for v, c in zip(vs, case)):
            continue
        if frac(x) in half and frac(x) == frac(y) == frac(p) == frac(q):
            kinds.add("A")
            continue
        # form (B): slide one free parameter t among x,y,p,q
        ok = False
        for free in range(4):
            others = [v for i, v in enumerate((x, y, p, q)) if i != free]
            if not (frac(others[0]) in half and all(frac(o) == frac(others[0]) for o in others)):
                continue
            # derivative of each vertex coordinate w.r.t. free parameter
            e = [0, 0, 0, 0]
            e[free] = 1
            dv = verts(*map(F, e))
            # forced-integral coords must not move; moving coords must share residue
            fine = True
            res = set()
            for v, d, c in zip(vs, dv, case):
                if d[c] != 0:
                    fine = False
                if d[1 - c] == 0 and frac(v[1 - c]) != 0:
                    fine = False  # a non-moving, non-integral coordinate
                if d[1 - c] != 0:
                    res.add(frac(d[1 - c] * v[1 - c]) if False else frac(v[1 - c] * d[1 - c]))
            # moving coords are v = c0 + d*t with d = +-1, so residues of d*v must agree
            if fine and len(res) <= 1:
                ok = True
                break
        if ok:
            kinds.add("B")
        else:
            bad += 1
    counts[case] = kinds
for case, kinds in sorted(counts.items()):
    print(case, sorted(kinds))
print("N =", N, "failures:", bad)
