"""Return map of T_m (MO 510810) to small slices: {(0,0,c)} and the diagonal {(x,x,x)}.
Prints, for each slice point, the next slice point reached and the time taken.
Usage: python experiments/mo-510810/claude/slice.py m
"""
import sys
sys.path.insert(0, __file__.rsplit("slice.py", 1)[0])
from cycle import marked_set  # noqa: E402


def run(m, mk, s, insec):
    n = 0
    while True:
        x, y, z = s
        s = (y, z, x if (y, z) in mk else (x + 1) % m)
        n += 1
        if insec(s):
            return s, n


def main():
    m = int(sys.argv[1])
    mk = marked_set(m)
    for name, pts, insec in (
        ("00c", [(0, 0, c) for c in range(m)], lambda s: s[0] == 0 and s[1] == 0),
        ("xxx", [(x, x, x) for x in range(m)], lambda s: s[0] == s[1] == s[2]),
    ):
        print("slice", name)
        for p in pts:
            q, n = run(m, mk, p, insec)
            print("  %s -> %s  time %d" % (p, q, n))


if __name__ == "__main__":
    main()
