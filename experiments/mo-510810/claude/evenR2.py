"""Even m: first-return maps of R(a,i) = R_block(a-1,i) (see evenR.py) to
candidate slices of Y = Z_m x [1,h-1]. Prints map and return times.
Usage: python experiments/mo-510810/claude/evenR2.py m
"""
import sys
sys.path.insert(0, __file__.rsplit("evenR2.py", 1)[0])
from evenR import conj  # noqa: E402


def R(m, x):
    return conj(m, (x[0] - 1) % m, x[1])


def main():
    m = int(sys.argv[1])
    h = m // 2
    slices = {
        "a=0": lambda x: x[0] == 0,
        "a=1": lambda x: x[0] == 1,
        "a=m-1": lambda x: x[0] == m - 1,
        "i=h-1": lambda x: x[1] == h - 1,
        "i=1": lambda x: x[1] == 1,
    }
    for name, pred in slices.items():
        pts = [(a, i) for a in range(m) for i in range(1, h) if pred((a, i))]
        out = []
        tot = 0
        for p in pts:
            x = R(m, p)
            t = 1
            while not pred(x):
                x = R(m, x)
                t += 1
            tot += t
            out.append("%s->%s %d" % (p, x, t))
        print(name, "total", tot, "of", m * (h - 1))
        print("   ", "; ".join(out))


if __name__ == "__main__":
    main()
