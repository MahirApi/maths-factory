"""Deep round 1 probe for OEIS A400369 (claude).

Family B (with the edge vw only, eps = 1): K_J plus v ~ A, w ~ B + v, |A|=a, |B|=b,
|A cap B| = c.  Triangles C(J,3) + C(a,2) + C(b,2) + c, feasible iff
c <= a, c <= b, a <= J, b <= J, a + b <= J + c.  R_J = set of such r = C(a,2)+C(b,2)+c.

R_J is contained in R_{J+1} (the constraints only relax).  So "[1, C(J,2)] in R_J for all
J >= J0" follows from "[1, C(J0,2)] in R_J0" and the top windows
(C(J-1,2), C(J,2)] in R_J for J > J0.

Prints:
 1. J <= JMAX where [1, C(J,2)] is not inside R_J (eps = 1 only), with the missing r.
 2. For the exceptional (J, r): a representation on J+2 vertices as K_{J-1} plus three
    vertices x ~ X, y ~ Y (+x), z ~ Z (+x, +y), with X, Y, Z initial-or-general sets;
    we search over Venn region sizes.
 3. Largest J <= JMAX whose top window needs a pair (a,b) outside the analytic "same s"
    chain, i.e. the analytic threshold estimate.

Run: python experiments/oeis-A400369/claude/deep1.py [JMAX]   (JMAX=150: about 1 min)
"""
from math import comb
import sys


def RJ(J):
    vals = set()
    for a in range(J + 1):
        ca = comb(a, 2)
        for b in range(a + 1):
            base = ca + comb(b, 2)
            for c in range(max(0, a + b - J), b + 1):
                vals.add(base + c)
    return vals


def three_vertex(J, t):
    """t on J+2 vertices: K_m (m = J-1) + x,y,z.  Venn regions of X,Y,Z inside K_m.
    Return a witness or None."""
    m = J - 1
    base = comb(m, 3)
    need = t - base
    if need < 0:
        return None
    # region sizes: only X: p1, only Y: p2, only Z: p3, XY: q12, XZ: q13, YZ: q23, XYZ: s
    for s in range(m + 1):
        for q12 in range(m + 1 - s):
            for q13 in range(m + 1 - s - q12):
                for q23 in range(m + 1 - s - q12 - q13):
                    rest = m - s - q12 - q13 - q23
                    for p1 in range(rest + 1):
                        for p2 in range(rest + 1 - p1):
                            for p3 in range(rest + 1 - p1 - p2):
                                X = p1 + q12 + q13 + s
                                Y = p2 + q12 + q23 + s
                                Z = p3 + q13 + q23 + s
                                XY = q12 + s
                                XZ = q13 + s
                                YZ = q23 + s
                                for e1 in (0, 1):
                                    for e2 in (0, 1):
                                        for e3 in (0, 1):
                                            v = (comb(X, 2) + comb(Y, 2) + e1 * XY
                                                 + comb(Z, 2) + e2 * XZ + e3 * YZ
                                                 + e1 * e2 * e3)
                                            if v == need:
                                                return dict(X=X, Y=Y, Z=Z, XY=XY, XZ=XZ,
                                                            YZ=YZ, XYZ=s, e=(e1, e2, e3))
    return None


def main():
    JMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 150
    exc = []
    for J in range(1, JMAX + 1):
        R = RJ(J)
        miss = [r for r in range(1, comb(J, 2) + 1) if r not in R]
        if miss:
            exc.append((J, miss))
    print("eps=1 failures:", exc)
    for J, miss in exc:
        for r in miss:
            w = three_vertex(J, comb(J, 3) + r)
            print("J=%d r=%d t=%d three-vertex witness: %s" % (J, r, comb(J, 3) + r, w))


if __name__ == "__main__":
    main()
