"""Print the base-rule excursion from each antidiagonal-fibre point (a, b, m-1-b)
(MO 510810) as the appended symbol sequence; '*' marks a save step.
The first step is a bump (base rule), the walk stops on reaching a Y state.
Usage: python experiments/mo-510810/claude/excursion.py m [i]
"""
import sys
sys.path.insert(0, __file__.rsplit("excursion.py", 1)[0])
from cycle import marked_set  # noqa: E402


def main():
    m = int(sys.argv[1])
    h = m // 2
    full = marked_set(m)
    anti = {(b, m - 1 - b) for b in range(h + 1, m)}
    base = full - anti
    rows = [int(sys.argv[2])] if len(sys.argv) > 2 else range(1, m - h if m % 2 else h)
    for i in rows:
        b = h + i
        c = m - 1 - b
        for a in range(m):
            x = (b, c, (a + 1) % m)
            s = ["%d %d %d |" % (a, b, c), str(x[2])]
            while (x[1], x[2]) not in anti:
                a1, b1, c1 = x
                if (b1, c1) in base:
                    x = (b1, c1, a1)
                    s.append("%d*" % x[2])
                else:
                    x = (b1, c1, (a1 + 1) % m)
                    s.append(str(x[2]))
            print(" ".join(s), "  (t=%d)" % (len(s) - 1))


if __name__ == "__main__":
    main()
