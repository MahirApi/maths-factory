"""Family-B witnesses at J+1 for the six exceptional (J, r) (claude, deep round 2).

Run: python experiments/oeis-A400369/claude/excwit.py   (instant)
"""
from math import comb

EXC = [(9, 32), (10, 44), (11, 52), (15, 103), (19, 161), (21, 203)]


def witness(J, r):
    for A in range(J, -1, -1):
        for B in range(A, -1, -1):
            c = r - comb(A, 2) - comb(B, 2)
            if 0 <= c <= B and c <= A and A + B <= J + c:
                return (A, B, c)
    return None


for J, r in EXC:
    print(J + 1, r, witness(J + 1, r), "check top-window D:", comb(J, 2) - r)
