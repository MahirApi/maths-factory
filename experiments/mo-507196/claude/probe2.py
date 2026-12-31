"""Probe MO 507196 Statement 2, |(A+B)*A| >= |B*A|, over small rational sets.
A ranges over 2- and 3-element subsets of the rational grid
{p/q : |p| <= P, 1 <= q <= Q}, B over subsets of size <= 3 of the same grid.
Also random larger sets with a fixed seed.
Usage: python experiments/mo-507196/claude/probe2.py [P] [Q] [trials]"""
import itertools
import random
import sys
from fractions import Fraction


def sumset(X, Y):
    return {x + y for x in X for y in Y}


def prodset(X, Y):
    return {x * y for x in X for y in Y}


P = int(sys.argv[1]) if len(sys.argv) > 1 else 4
Q = int(sys.argv[2]) if len(sys.argv) > 2 else 3
T = int(sys.argv[3]) if len(sys.argv) > 3 else 200000
grid = sorted({Fraction(p, q) for p in range(-P, P + 1) for q in range(1, Q + 1)})
print("grid size", len(grid))
fails = 0
for A in itertools.combinations(grid, 2):
    for b in range(1, 4):
        for B in itertools.combinations(grid, b):
            l = len(prodset(sumset(A, B), A))
            r = len(prodset(B, A))
            if l < r:
                fails += 1
                if fails <= 10:
                    print("fail", A, B, l, r)
print("exhaustive |A|=2,|B|<=3 failures", fails)

rng = random.Random(507196)
fails = 0
for _ in range(T):
    a = rng.randint(1, 4)
    b = rng.randint(1, 6)
    A = rng.sample(grid, a)
    B = rng.sample(grid, b)
    l = len(prodset(sumset(A, B), A))
    r = len(prodset(B, A))
    if l < r:
        fails += 1
        if fails <= 10:
            print("random fail", A, B, l, r)
print("random failures", fails, "of", T)
