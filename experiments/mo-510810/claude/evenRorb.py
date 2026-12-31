"""Even m: print the R-orbit (see evenR.py) from (0,1), one segment per line,
breaking at returns to a = 0.
Usage: python experiments/mo-510810/claude/evenRorb.py m
"""
import sys
sys.path.insert(0, __file__.rsplit("evenRorb.py", 1)[0])
from evenR2 import R  # noqa: E402


def main():
    m = int(sys.argv[1])
    x = (0, 1)
    seg = [x]
    while True:
        x = R(m, x)
        seg.append(x)
        if x[0] == 0:
            print(" ".join("%d,%d" % p for p in seg))
            seg = [x]
            if x == (0, 1):
                break


if __name__ == "__main__":
    main()
