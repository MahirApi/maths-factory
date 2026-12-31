"""Odd m = 2h+1 (MO 510810).  Coordinates on Y: L-points (a,i) with 1 <= a <= h,
H-points written as (u,i) with u = (m - a) mod m in [0,h].
(1) Check the u-form of R(a,i) = Rbase(a-1,i) against oddRcheck.conj:
    H(u,i), u >= 1:  u >= i+1 or u = i-1 -> (i-1, u)  [an L-point, or H(0,u) if i = 1]
                     u = i or u <= i-2   -> L(i, u+1)  if i < h,  L(h, u) if i = h
    H(0,i):          i = 1 -> H(1,1);  i = h -> H(1,h);  else -> L(i,1)
    L(1,i):          i = 1 -> H(0,1);  i = 2 -> H(3,1);  i >= 3 -> H(1,i-1)
    L(a,i), a >= 2:  a <= i-2 or a = i -> H(i, a-1);  else -> H(i+1, a), read as
                     L(h, a) when i+1 = h+1.
(2) Print the first-return map of R to the L-points (with the H-path in between).
Usage: python experiments/mo-510810/claude/oddL.py MMIN MMAX [show_m]
"""
import sys
sys.path.insert(0, __file__.rsplit("oddL.py", 1)[0])
from oddRcheck import conj  # noqa: E402


def R(m, x):
    return conj(m, (x[0] - 1) % m, x[1])


def enc(m, x):
    """state (a,i) -> ('L',a,i) or ('H',u,i)"""
    h = m // 2
    a, i = x
    if 1 <= a <= h:
        return ("L", a, i)
    return ("H", (m - a) % m, i)


def uform(m, p):
    h = m // 2
    kind, a, i = p
    if kind == "H":
        u = a
        if u == 0:
            if i == 1:
                return ("H", 1, 1)
            if i == h:
                return ("H", 1, h)
            return ("L", i, 1)
        if u >= i + 1 or u == i - 1:
            return ("H", 0, u) if i == 1 else ("L", i - 1, u)
        if i == h:
            return ("L", h, u)          # u <= h-2 or u = h
        return ("L", i, u + 1)
    if a == 1:
        if i == 1:
            return ("H", 0, 1)
        if i == 2:
            return ("H", 3, 1)
        return ("H", 1, i - 1)
    if a <= i - 2 or a == i:
        return ("H", i, a - 1)
    if i + 1 == h + 1:
        return ("L", h, a)
    return ("H", i + 1, a)


def main():
    lo, hi = int(sys.argv[1]), int(sys.argv[2])
    show = int(sys.argv[3]) if len(sys.argv) > 3 else None
    ok = True
    for m in range(lo | 1, hi + 1, 2):
        h = m // 2
        for a in range(m):
            for i in range(1, h + 1):
                if enc(m, R(m, (a, i))) != uform(m, enc(m, (a, i))):
                    ok = False
                    print("m=%d mismatch at %s: R=%s uform=%s" %
                          (m, enc(m, (a, i)), enc(m, R(m, (a, i))), uform(m, enc(m, (a, i)))))
    print("u-form check m=%d..%d: %s" % (lo, hi, "OK" if ok else "FAIL"))
    if show:
        m, h = show, show // 2
        for a in range(1, h + 1):
            for i in range(1, h + 1):
                x = (a, i)
                path = []
                y = R(m, x)
                while not (1 <= y[0] <= h):
                    path.append(enc(m, y))
                    y = R(m, y)
                print("L(%d,%d) -> L(%d,%d) via %s" % (a, i, y[0], y[1],
                      " ".join("H(%d,%d)" % (p[1], p[2]) for p in path)))


if __name__ == "__main__":
    main()
