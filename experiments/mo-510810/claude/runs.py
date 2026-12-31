"""Compress each base-rule excursion between antidiagonal-fibre states (MO 510810)
into runs: maximal stretches on which T_base^3 acts as translation by a fixed
vector v in {0,1}^3 (mod m).  Greedy segmentation from the start of the excursion.
Usage: python experiments/mo-510810/claude/runs.py m [i]
Prints, per start (a,i): the list of runs as  start_state +v x k  and the tail.
"""
import sys
sys.path.insert(0, __file__.rsplit("runs.py", 1)[0])
from cycle import marked_set  # noqa: E402


def excursion(m, a, i, base, anti):
    h = m // 2
    b = h + i
    c = m - 1 - b
    x = (b, c, (a + 1) % m)          # first step: bump (as base rule from (a-1)+1 ... )
    # NB: we follow excursion.py: state (a,b,c) is a Y point, base step bumps it.
    path = [(a, b, c), x]
    while (x[1], x[2]) not in anti:
        a1, b1, c1 = x
        if (b1, c1) in base:
            x = (b1, c1, a1)
        else:
            x = (b1, c1, (a1 + 1) % m)
        path.append(x)
    return path


def diff(m, p, q):
    return tuple((q[k] - p[k]) % m for k in range(3))


def segment(m, path):
    n = 0
    out = []
    L = len(path) - 1
    while n + 3 <= L:
        v = diff(m, path[n], path[n + 3])
        k = 1
        while n + 3 * (k + 1) <= L and diff(m, path[n + 3 * k], path[n + 3 * k + 3]) == v:
            k += 1
        out.append((path[n], v, k))
        n += 3 * k
    return out, path[n:]


def main():
    m = int(sys.argv[1])
    h = m // 2
    full = marked_set(m)
    anti = {(b, m - 1 - b) for b in range(h + 1, m)}
    base = full - anti
    rows = [int(sys.argv[2])] if len(sys.argv) > 2 else range(1, m - h if m % 2 else h)
    for i in rows:
        for a in range(m):
            path = excursion(m, a, i, base, anti)
            segs, tail = segment(m, path)
            s = "  ".join("%s+%s x%d" % ("".join(map(lambda t: "%d," % t, st)).rstrip(","),
                                         "".join(map(str, v)), k) for st, v, k in segs)
            print("(a=%d,i=%d) t=%d: %s | tail %s" % (a, i, len(path) - 1, s, tail))


if __name__ == "__main__":
    main()
