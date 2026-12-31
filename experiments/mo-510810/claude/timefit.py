"""Fit the base-rule return times t(a,i) to Y (MO 510810) by an affine function
c0 + ca*a + ci*i on each branch of the closed-form return map, for each m.
Branch labels follow evenR.py / oddRcheck.py. Prints the fitted coefficients
per branch and m, or 'NOT AFFINE'.
Usage: python experiments/mo-510810/claude/timefit.py MMIN MMAX
"""
import sys
from fractions import Fraction
sys.path.insert(0, __file__.rsplit("timefit.py", 1)[0])
from evenR import block_return  # noqa: E402
from oddR import base_return  # noqa: E402


def branch_even(m, a, i):
    h = m // 2
    if a == 0:
        return "1a" if i == 1 else "1b"
    if a < i:
        return "2"
    if a <= h - 2:
        return "3"
    if a <= m - 2 - i:
        return "4"
    if a <= m - 2:
        return "5"
    return "6a" if i < h - 1 else "6b"


def branch_odd(m, a, i):
    h = m // 2
    if a == 0:
        return "1a" if i == 1 else ("1b" if i == 2 else "1c")
    if a <= h - 1:
        if a <= i - 3:
            return "2a"
        if a == i - 1:
            return "2b"
        if a == i - 2:
            return "2c"
        return "2d"
    if (a, i) == (h, h):
        return "3hh"
    if (a, i) == (m - 1, 1):
        return "3e1"
    if (a, i) == (m - 1, h):
        return "3eh"
    if i == h and a >= h + 2:
        return "3row"
    if a <= m - 2 - i:
        return "3a"
    if a == m - i:
        return "3b"
    if a == m - 1 - i:
        return "3c"
    return "3d"


def solve(rows):
    """Exact affine fit t = c0 + ca*a + ci*i through all rows, or None."""
    pts = [(Fraction(1), Fraction(a), Fraction(i), Fraction(t)) for a, i, t in rows]
    # pick 3 independent points greedily, solve, verify
    import itertools
    for trio in itertools.combinations(pts, 3):
        M = [list(p[:3]) for p in trio]
        v = [p[3] for p in trio]
        det = (M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
               - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
               + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]))
        if det == 0:
            continue
        sol = []
        for col in range(3):
            Mc = [r[:] for r in M]
            for r in range(3):
                Mc[r][col] = v[r]
            d = (Mc[0][0] * (Mc[1][1] * Mc[2][2] - Mc[1][2] * Mc[2][1])
                 - Mc[0][1] * (Mc[1][0] * Mc[2][2] - Mc[1][2] * Mc[2][0])
                 + Mc[0][2] * (Mc[1][0] * Mc[2][1] - Mc[1][1] * Mc[2][0]))
            sol.append(d / det)
        break
    else:
        # degenerate: try constant + one variable
        ts = set(p[3] for p in pts)
        if len(ts) == 1:
            return (ts.pop(), 0, 0)
        for var in (1, 2):
            p0, p1 = pts[0], next((p for p in pts if p[var] != pts[0][var]), None)
            if p1 is None:
                continue
            k = (p1[3] - p0[3]) / (p1[var] - p0[var])
            c = p0[3] - k * p0[var]
            if all(c + k * p[var] == p[3] for p in pts):
                return (c, k, 0) if var == 1 else (c, 0, k)
        return None
    if all(sol[0] + sol[1] * p[1] + sol[2] * p[2] == p[3] for p in pts):
        return tuple(sol)
    return None


def main():
    lo, hi = int(sys.argv[1]), int(sys.argv[2])
    for m in range(lo, hi + 1):
        if m % 2 == 0:
            res, times = block_return(m)
            br = branch_even
        else:
            res, times = base_return(m)
            br = branch_odd
        groups = {}
        for (a, i), t in times.items():
            groups.setdefault(br(m, a, i), []).append((a, i, t))
        out = []
        for k in sorted(groups):
            s = solve(groups[k])
            out.append("%s:%s" % (k, "NOT AFFINE" if s is None else
                                  "%s%+sa%+si" % tuple(str(x) for x in s)))
        print("m=%d h=%d" % (m, m // 2), "  ".join(out))


if __name__ == "__main__":
    main()
