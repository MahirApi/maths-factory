"""Odd m = 2h+1 (MO 510810). Y = fibres of the antidiagonal cells (b, m-1-b),
h < b < m, written (a, i) with i = b - h in [1, h]. Base rule = full marked set
minus the antidiagonal cells (i.e. block minus (0,h), plus (m-1,h)).
Prints the first-return map of the BASE rule to Y as a table (rows i, columns a),
entries "a',i' t". The full rule's return map is R(a,i) = Rbase(a-1, i).
Also prints the return map of R to the slice a = 0, and checks totals.
Usage: python experiments/mo-510810/claude/oddR.py m
"""
import sys
sys.path.insert(0, __file__.rsplit("oddR.py", 1)[0])
from cycle import marked_set  # noqa: E402


def base_return(m):
    h = m // 2
    full = marked_set(m)
    anti = {(b, m - 1 - b) for b in range(h + 1, m)}
    base = full - anti
    res, times = {}, {}
    for i in range(1, m - h):
        b = h + i
        for a in range(m):
            x = (b, m - 1 - b, (a + 1) % m) if (b, m - 1 - b) not in base else None
            t = 1
            while (x[1], x[2]) not in anti:
                a1, b1, c1 = x
                x = (b1, c1, a1) if (b1, c1) in base else (b1, c1, (a1 + 1) % m)
                t += 1
            res[(a, i)] = (x[0], x[1] - h)
            times[(a, i)] = t
    return res, times


def main():
    m = int(sys.argv[1])
    h = m // 2
    res, times = base_return(m)
    print("total", sum(times.values()), "m^3", m ** 3)
    for i in range(1, h + 1):
        print("i=%2d:" % i, " | ".join("%2d,%d %2d" % (res[(a, i)] + (times[(a, i)],))
                                       for a in range(m)))

    def R(x):
        return res[((x[0] - 1) % m, x[1])]

    out = []
    for i in range(1, h + 1):
        x, t = R((0, i)), 1
        while x[0] != 0:
            x, t = R(x), t + 1
        out.append("(0,%d)->(0,%d) %d" % (i, x[1], t))
    print("a=0 slice:", "; ".join(out))


if __name__ == "__main__":
    main()
