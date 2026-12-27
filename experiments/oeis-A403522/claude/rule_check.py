"""Test the rule "a mirror-symmetric position has Grundy value 1 if the central move
(adding the diagonal cell (d+1,d+1), d = Durfee size) is legal, else 0".

Usage: python rule_check.py n      (n odd)
"""
import sys, time
from grundy import g
from symmetric import partitions_in_staircase, conj, r_of


def central(lam, n):
    d = sum(1 for i, x in enumerate(lam) if x >= i + 1)
    if 2 * (d + 1) > n + 1:
        return 0
    lam_d1 = lam[d] if d < len(lam) else 0   # lambda_{d+1}
    lam_d = lam[d - 1] if d >= 1 else n + 1  # lambda_d (row 0 = infinite)
    return 1 if (lam_d1 == d and lam_d >= d + 1) else 0


if __name__ == "__main__":
    n = int(sys.argv[1])
    t = time.time()
    tot = bad = 0
    for lam in partitions_in_staircase(n):
        if conj(lam) == lam:
            tot += 1
            v = g(r_of(lam))
            if v != central(lam, n):
                bad += 1
                print("FAIL", [x for x in lam if x], "value", v, "rule", central(lam, n))
    print(f"n={n}: {tot} symmetric positions, {bad} failures, {time.time()-t:.1f}s")
