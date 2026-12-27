"""Probe for OEIS A343752 (scout, claude-opus-5-5, 2026-12-26).

a(1) = 1; for n > 1, a(n) = n if n divides a(n-1), otherwise a(n) = a(n-1) + n.
Claim (Remy Sigrist, May 2021, "Apparently"): a(n) = n iff n is a triangular number.

Checks: the first 58 terms against the OEIS data, the claim for n <= N, and the closed form
used in the informal proof: for T(k) < n = T(k) + j <= T(k+1), a(n-1) = j*T(k) + j*(j-1)/2.
Run: python experiments/oeis-A343752/claude/probe.py [N]   (default N = 10^7, about 10 s)
"""
import sys
import time

DATA = [1, 3, 3, 7, 12, 6, 13, 21, 30, 10, 21, 33, 46, 60, 15, 31, 48, 66, 85, 105, 21, 43, 66,
        90, 115, 141, 168, 28, 57, 87, 118, 150, 183, 217, 252, 36, 73, 111, 150, 190, 231, 273,
        316, 360, 45, 91, 138, 186, 235, 285, 336, 388, 441, 495, 55, 111, 168, 226]


def main(N: int) -> None:
    t0 = time.time()
    a = 1                # a = a(n-1) at the top of the loop
    terms = [1]
    k, T = 1, 1          # T = T(k) = k(k+1)/2, the largest triangular number < n
    bad = []
    for n in range(2, N + 1):
        while T + k + 1 < n:
            T, k = T + k + 1, k + 1
        j = n - T        # 1 <= j <= k + 1
        assert a == j * T + j * (j - 1) // 2, (n, a)
        a = n if a % n == 0 else a + n
        if (a == n) != (n == T + k + 1):
            bad.append(n)
        if n <= len(DATA):
            terms.append(a)
    assert terms == DATA, "data mismatch"
    print(f"N = {N}: data a(1..{len(DATA)}) match; counterexamples: {bad[:10]}; "
          f"closed form a(T(k)+j-1) = j*T(k) + j(j-1)/2 holds; {time.time() - t0:.1f} s")


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 10**7)
