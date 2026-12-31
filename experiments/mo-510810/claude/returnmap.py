"""First-return maps of T_m (MO 510810) to simple sections, to look for closed forms.

Section S_a0 = {(0,b,c)}: return map R(b,c) and the return time.
Usage: python experiments/mo-510810/claude/returnmap.py m [section]
  section: a0 (first coordinate 0, default), c0 (last coordinate 0)
"""
import sys
sys.path.insert(0, __file__.rsplit("returnmap.py", 1)[0])
from cycle import marked_set  # noqa: E402


def step(m, mk, s):
    a, b, c = s
    return (b, c, a if (b, c) in mk else (a + 1) % m)


def ret(m, mk, s, insec):
    t = step(m, mk, s)
    n = 1
    while not insec(t):
        t = step(m, mk, t)
        n += 1
    return t, n


def main():
    m = int(sys.argv[1])
    sec = sys.argv[2] if len(sys.argv) > 2 else "a0"
    mk = marked_set(m)
    if sec == "a0":
        insec = lambda s: s[0] == 0
        pts = [(0, b, c) for b in range(m) for c in range(m)]
        key = lambda s: (s[1], s[2])
    else:
        insec = lambda s: s[2] == 0
        pts = [(a, b, 0) for a in range(m) for b in range(m)]
        key = lambda s: (s[0], s[1])
    print("m=%d section=%s; row = first free coord, col = second; entry = image (time)" % (m, sec))
    for i in range(m):
        row = []
        for j in range(m):
            p = [q for q in pts if key(q) == (i, j)][0]
            t, n = ret(m, mk, p, insec)
            row.append("%d%d(%d)" % (key(t)[0], key(t)[1], n))
        print(" ".join("%8s" % r for r in row))
    print("marked:", "".join(""))
    for b in range(m):
        print("".join("X" if (b, c) in mk else "." for c in range(m)))


if __name__ == "__main__":
    main()
