"""Odd m = 2h+1 (MO 510810): the cycle-joined return map R(a,i) = Rbase(a-1,i) on
Y = Z_m x [1,h], using the closed form conj() of oddRcheck.py (itself checked
against the true dynamics for m <= 101 in timecheck.py).
Prints the R-orbit of (1,1) in rows, and tests candidate slices for a simple
first-return map.
Usage: python experiments/mo-510810/claude/oddG.py m
"""
import sys
sys.path.insert(0, __file__.rsplit("oddG.py", 1)[0])
from oddRcheck import conj  # noqa: E402


def R(m, x):
    return conj(m, (x[0] - 1) % m, x[1])


def main():
    m = int(sys.argv[1])
    h = m // 2
    x = (1, 1)
    orb = []
    while True:
        orb.append(x)
        x = R(m, x)
        if x == (1, 1):
            break
    print("m=%d h=%d |orbit|=%d |Y|=%d" % (m, h, len(orb), m * h))
    line = []
    for p in orb:
        line.append("%d,%d" % p)
        if len(line) == 16:
            print(" ".join(line))
            line = []
    if line:
        print(" ".join(line))
    pos = {p: k for k, p in enumerate(orb)}
    for name, S in (("a in {0,1}", lambda p: p[0] in (0, 1)),
                    ("a in {1,2}", lambda p: p[0] in (1, 2)),
                    ("a in {0,m-1}", lambda p: p[0] in (0, m - 1)),
                    ("i == 1", lambda p: p[1] == 1),
                    ("i == h", lambda p: p[1] == h)):
        pts = [p for p in orb if S(p)]
        print("slice %s: order along R-orbit: %s" % (name, " ".join("%d,%d" % p for p in pts)))
        gaps = [(pos[pts[(k + 1) % len(pts)]] - pos[pts[k]]) % len(orb) for k in range(len(pts))]
        print("   gaps: %s" % gaps)


if __name__ == "__main__":
    main()
