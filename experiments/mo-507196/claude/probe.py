"""Probe MO 507196 (Marcel K. Goh): Statement 2 |(A+B)*A| >= |B*A| and
Statement 1 |((h+1)A)*A| >= |(hA)*A| for small integer sets.
Standard library only. Usage: python experiments/mo-507196/claude/probe.py [R]
searches all A, B subsets of [-R, R] with |A|, |B| <= 3 (Statement 2) and
|A| <= 4, h <= 3 (Statement 1)."""
import itertools
import sys


def sumset(X, Y):
    return {x + y for x in X for y in Y}


def prodset(X, Y):
    return {x * y for x in X for y in Y}


R = int(sys.argv[1]) if len(sys.argv) > 1 else 6
vals = list(range(-R, R + 1))
found2 = 0
for a in range(1, 4):
    for A in itertools.combinations(vals, a):
        for b in range(1, 4):
            for B in itertools.combinations(vals, b):
                lhs = len(prodset(sumset(A, B), A))
                rhs = len(prodset(B, A))
                if lhs < rhs:
                    found2 += 1
                    if found2 <= 10:
                        print("S2 fail", A, B, lhs, rhs)
print("S2 failures", found2)
found1 = 0
for a in range(1, 5):
    for A in itertools.combinations(vals, a):
        hA = set(A)
        prev = len(prodset(hA, A))
        for h in range(1, 4):
            hA = sumset(hA, A)
            cur = len(prodset(hA, A))
            if cur < prev:
                found1 += 1
                if found1 <= 10:
                    print("S1 fail", A, h, prev, cur)
            prev = cur
print("S1 failures", found1)
