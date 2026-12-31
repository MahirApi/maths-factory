"""MO 507196 Statement 2: verify and shrink a counterexample.
Starts from the anneal.py hit A = {-1, 1, 2}, |B| = 37 (margin -1), then
(1) greedily removes elements of B while margin stays < 0, and
(2) runs a seeded annealing search with a size penalty to find small B
for several A, keeping the smallest counterexample per A.
Usage: python experiments/mo-507196/claude/minimize.py L ITERS"""
import sys
import math
import random
from fractions import Fraction


def margin(A, B):
    big = {a * (c + b) for a in A for c in A for b in B}
    small = {a * b for a in A for b in B}
    return len(big) - len(small)


B0 = [-27, -25, -24, -23, -21, -20, -19, -18, -17, -16, -15, -14, -9, -7, -6, -5, -4,
      0, 1, 2, 3, 4, 5, 6, 11, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24]
A0 = [-1, 1, 2]


def greedy(A, B):
    B = list(B)
    changed = True
    while changed:
        changed = False
        for x in sorted(B, key=abs, reverse=True):
            B2 = [y for y in B if y != x]
            if B2 and margin(A, B2) < 0:
                B = B2
                changed = True
    return B


if __name__ == "__main__":
    L = int(sys.argv[1]) if len(sys.argv) > 1 else 30
    iters = int(sys.argv[2]) if len(sys.argv) > 2 else 20000
    # independent recheck with Fractions (exact reals)
    FA = [Fraction(a) for a in A0]
    FB = [Fraction(b) for b in B0]
    big = {a * (c + b) for a in FA for c in FA for b in FB}
    small = {a * b for a in FA for b in FB}
    print("recheck: |(A+B)A| =", len(big), "|BA| =", len(small))
    g = greedy(A0, B0)
    print("greedy:", len(g), g, "margin", margin(A0, g))
    rng = random.Random(1)
    universe = list(range(-L, L + 1))
    for A in [(-1, 1, 2), (-1, 1, 3), (-2, 1, 2), (-1, 1, -2), (-1, 2, 3), (-2, -1, 1, 2)]:
        best = None
        for r in range(4):
            B = set(rng.sample(universe, rng.randint(5, L)))
            score = lambda S: margin(A, S) + 0.02 * len(S)
            s = score(B)
            for it in range(iters):
                T = 1.5 * (1 - it / iters) + 0.05
                x = rng.choice(universe)
                B2 = set(B)
                if x in B2:
                    if len(B2) <= 1:
                        continue
                    B2.remove(x)
                else:
                    B2.add(x)
                s2 = score(B2)
                if s2 <= s or rng.random() < math.exp(-(s2 - s) / T):
                    B, s = B2, s2
                    if margin(A, B) < 0:
                        gb = greedy(A, B)
                        if best is None or len(gb) < len(best):
                            best = gb
        if best:
            print("A", A, "smallest |B|", len(best), sorted(best), "margin", margin(A, best))
        else:
            print("A", A, "none found")
        sys.stdout.flush()
