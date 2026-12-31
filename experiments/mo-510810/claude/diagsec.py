"""First-return map of T_m (MO 510810) to the section {(a,d,d)} (last two entries equal).
Prints R(a,d) = (a',d') and the return time, as a table (rows a, cols d), and checks
that R is a single m^2-cycle (equivalent to T_m being a single m^3-cycle, since every
T-orbit meets the section: see notes).
Usage: python experiments/mo-510810/claude/diagsec.py m [quiet]
"""
import sys
sys.path.insert(0, __file__.rsplit("diagsec.py", 1)[0])
from cycle import marked_set  # noqa: E402


def retmap(m):
    mk = marked_set(m)
    R = {}
    for a in range(m):
        for d in range(m):
            s = (a, d, d)
            n = 0
            while True:
                x, y, z = s
                s = (y, z, x if (y, z) in mk else (x + 1) % m)
                n += 1
                if s[1] == s[2]:
                    break
            R[(a, d)] = (s[0], s[1], n)
    return R


def main():
    m = int(sys.argv[1])
    R = retmap(m)
    if len(sys.argv) <= 2:
        print("m=%d: entry at (a,d) = a' d' (time)" % m)
        for a in range(m):
            print(" ".join("%2d,%2d(%2d)" % R[(a, d)] for d in range(m)))
    p = (0, 0)
    k = 0
    while True:
        p = R[p][:2]
        k += 1
        if p == (0, 0):
            break
    print("orbit of (0,0) under R has length %d (m^2 = %d)" % (k, m * m))


if __name__ == "__main__":
    main()
