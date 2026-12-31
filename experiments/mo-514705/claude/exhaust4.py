"""Exhaustive check for mo-514705 with n <= 4: every union-closed family F of subsets of [n]
(with a nonempty member), every 1 <= m < n, every 0/1 weight vector x, plus 200 random
real x per (F, m) (seeded).  Prints any violation.  Standard library only."""
import random
from math import comb


def esym(vals, m):
    e = [1.0] + [0.0] * m
    for v in vals:
        for j in range(m, 0, -1):
            e[j] += e[j - 1] * v
    return e[m]


def holds(F, n, m, x):
    for k in range(n):
        bit = 1 << k
        g = 0.0
        for A in F:
            if A & bit:
                g += esym([x[i] for i in range(n) if (A >> i) & 1 and i != k], m)
            else:
                g -= esym([x[i] for i in range(n) if (A >> i) & 1], m)
        if g >= -1e-12:
            return True
    return False


def main():
    rng = random.Random(4)
    for n in range(2, 5):
        N = 1 << n
        fams = 0
        bad = 0
        for mask in range(1, 1 << N):
            F = [A for A in range(N) if (mask >> A) & 1]
            if F == [0]:
                continue
            S = set(F)
            if any((a | b) not in S for a in F for b in F):
                continue
            fams += 1
            for m in range(1, n):
                xs = [[(v >> i) & 1 for i in range(n)] for v in range(N)]
                xs += [[rng.random() ** 2 for _ in range(n)] for _ in range(200)]
                for x in xs:
                    if not holds(F, n, m, x):
                        bad += 1
                        print("VIOLATION", n, m, F, x)
                        break
        print("n=%d: %d union-closed families checked, violations %d" % (n, fams, bad))


if __name__ == "__main__":
    main()
