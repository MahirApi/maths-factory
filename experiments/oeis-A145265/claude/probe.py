"""Probe for OEIS A145265 / A145266 (scout, claude-opus-5-5, 2026-12-26).

n is in A145265 iff some m >= 1 has Sum_{k>=0} floor(n/(m+k)) = n (the sum stops at k = n-m).
Question (Leroy Quet, Oct 31 2008): is A145265 exactly the n == 0, 1, 4, 5, 8, 15 (mod 18)?
(A145266, the complement, asks the matching question for the other twelve classes.)

T(m) = Sum_{j=m..n} floor(n/j) strictly decreases in m, so walk the blocks of constant
floor(n/j) = v from j = n downwards and test whether n is hit. Also checks the key step of
the informal proof: for n >= 15 the hit (if any) lies in the block floor(n/j) = 3, and
n - T(floor(n/3) + 1) = q + 2*floor(r/3) - floor(r/2) with n = 6q + r.
Run: python experiments/oeis-A145265/claude/probe.py [N]   (default N = 2*10^6, about 10 s)
"""
import sys
import time

DATA = [1, 4, 5, 8, 15, 18, 19, 22, 23, 26, 33, 36, 37, 40, 41, 44, 51, 54, 55, 58, 59, 62, 69,
        72, 73, 76, 77, 80, 87, 90, 91, 94, 95, 98, 105, 108, 109, 112, 113, 116, 123, 126, 127,
        130, 131, 134, 141, 144, 145, 148, 149, 152, 159, 162, 163, 166, 167, 170, 177, 180, 181,
        184]
GOOD = {0, 1, 4, 5, 8, 15}


def member(n: int):
    """Return (in_sequence, value v of floor(n/j) on the block where n is hit or crossed)."""
    T, j = 0, n
    while j >= 1:
        v = n // j
        lo = n // (v + 1) + 1          # block: lo <= j' <= j, floor(n/j') = v
        need = n - T
        if need >= 0 and need % v == 0 and need // v <= j - lo + 1 and need > 0:
            return True, v
        T += v * (j - lo + 1)
        if T > n:
            return False, v
        if T == n:
            return True, v
        j = lo - 1
    return False, 0


def main(N: int) -> None:
    t0 = time.time()
    seq = [n for n in range(1, 185) if member(n)[0]]
    assert seq == DATA, seq
    bad, block_bad = [], []
    for n in range(1, N + 1):
        ok, v = member(n)
        if ok != ((n % 18) in GOOD):
            bad.append(n)
        if n >= 15:
            q, r = divmod(n, 6)
            T3 = (n - n // 2) + 2 * (n // 2 - n // 3)          # T(floor(n/3) + 1)
            if n - T3 != q + 2 * (r // 3) - r // 2 or v != 3:
                block_bad.append(n)
    print(f"N = {N}: data match; mod-18 mismatches: {bad[:10]}; "
          f"block-3 / formula failures for n >= 15: {block_bad[:10]}; {time.time() - t0:.1f} s")


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 2 * 10**6)
