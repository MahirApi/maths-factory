"""Even m = 2h (MO 510810).  Check, from the closed form evenR.conj of the
block-rule return map (verified against the dynamics for m <= 101 by timecheck.py):
 (1) R(a,i) = conj(a-1,i) maps high points (a >= h) to low points (a < h) and back;
 (2) G = R^2 on high points, in coordinates u = m-1-a in [0,h-1], i in [1,h-1], is
       i <= u:  i >= 3 -> (u, i-2);  i = 2 -> (0, u-1);
                i = 1 -> (1, u+1) if u < h-1, (0, h-1) if u = h-1
       i >= u+2: (u+2, i)
       i = u+1:  (u+1, u) if u >= 1;  (0,1) -> (1,1)
 (3) the first return of G to {u <= 1} is
       (0,i) -> (0,i-1) for i >= 2,  (0,1) -> (1,1),
       (1,i) -> (1,i+1) for i <= h-2, (1,h-1) -> (0,h-1)
     (one cycle of length 2(h-1)).
Usage: python experiments/mo-510810/claude/evenG.py MMIN MMAX
"""
import sys
sys.path.insert(0, __file__.rsplit("evenG.py", 1)[0])
from evenR import conj  # noqa: E402


def g_closed(h, u, i):
    if i <= u:
        if i >= 3:
            return (u, i - 2)
        if i == 2:
            return (0, u - 1)
        return (1, u + 1) if u < h - 1 else (0, h - 1)
    if i >= u + 2:
        return (u + 2, i)
    return (u + 1, u) if u >= 1 else (1, 1)


def p_closed(h, u, i):
    if u == 0:
        return (0, i - 1) if i >= 2 else (1, 1)
    return (1, i + 1) if i <= h - 2 else (0, h - 1)


def main():
    lo, hi = int(sys.argv[1]), int(sys.argv[2])
    allok = True
    for m in range(lo + (lo % 2), hi + 1, 2):
        h = m // 2
        ok = True
        for a in range(m):
            for i in range(1, h):
                y = conj(m, (a - 1) % m, i)
                if (a >= h) == (y[0] >= h):
                    ok = False
        for u in range(h):
            for i in range(1, h):
                a = m - 1 - u
                y = conj(m, (a - 1) % m, i)
                z = conj(m, (y[0] - 1) % m, y[1])
                if (m - 1 - z[0], z[1]) != g_closed(h, u, i):
                    ok = False
        for u in (0, 1):
            for i in range(1, h):
                x = g_closed(h, u, i)
                while x[0] > 1:
                    x = g_closed(h, *x)
                if x != p_closed(h, u, i):
                    ok = False
        allok &= ok
        if not ok:
            print("m=%d FAIL" % m)
    print("even m=%d..%d: %s" % (lo, hi, "alternation, G and slice map OK" if allok else "FAILURES"))


if __name__ == "__main__":
    main()
