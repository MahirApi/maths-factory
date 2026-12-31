"""Print the cyclic sequence x_0 x_1 ... of T_m (MO 510810) from (0,0,0),
marking save steps, in lines broken at returns to the slice (0,0,c).
Usage: python experiments/mo-510810/claude/seqprint.py m
"""
import sys
sys.path.insert(0, __file__.rsplit("seqprint.py", 1)[0])
from cycle import marked_set  # noqa: E402


def main():
    m = int(sys.argv[1])
    mk = marked_set(m)
    a, b, c = 0, 0, 0
    line = ["0", "0", "0"]
    n = 0
    while True:
        if (b, c) in mk:
            a, b, c = b, c, a
            line.append("%d*" % c)
        else:
            a, b, c = b, c, (a + 1) % m
            line.append("%d" % c)
        n += 1
        if a == 0 and b == 0:
            print(" ".join(line))
            line = ["0", "0", "%d" % c]
        if (a, b, c) == (0, 0, 0):
            break
    print("length", n)


if __name__ == "__main__":
    main()
