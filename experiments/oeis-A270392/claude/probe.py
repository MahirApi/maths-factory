"""Probe for OEIS A270392 (scout, claude-opus-5-5, 2026-12-30).

a(n) = digit sum of the periodic part of the decimal expansion of 1/n (0 if it
terminates).  Claim: if a(n) != 0 and 9 does not divide n, then 3 | a(n).

Computes a(n) by literal long division (remainders r_0 = 1, r_i = 10 r_{i-1} mod n,
digits d_i = floor(10 r_{i-1} / n)), finding the preperiod s and minimal period L from
the first repeated remainder.  Checks the OEIS data and the claim for n <= N.
Standard library only; deterministic.
"""
import sys

OEIS = [0, 0, 3, 0, 0, 6, 27, 0, 1, 0, 9, 3, 27, 27, 6, 0, 72, 5, 81, 0, 27, 9, 99, 6, 0,
        27, 10, 27, 126, 3, 54, 0, 3, 72, 27, 7, 9, 81, 18, 0, 18, 27, 90, 9, 2, 99, 207, 3,
        189, 0, 69, 27, 63, 14, 9, 27, 81, 126, 261, 6, 270, 54, 24, 0, 27, 6, 144, 72, 96,
        27, 126, 8, 36, 9, 3, 81, 27, 18, 54, 0, 37, 18, 171, 27, 72, 99, 123, 9]


def a(n):
    seen = {}
    digits = []
    r = 1 % n
    i = 0
    while r not in seen:
        seen[r] = i
        digits.append(10 * r // n)
        r = 10 * r % n
        i += 1
    s = seen[r]
    if r == 0:
        return 0  # terminating (periodic part is 0)
    return sum(digits[s:])


if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
    assert [a(n) for n in range(1, len(OEIS) + 1)] == OEIS, "OEIS data mismatch"
    bad = [n for n in range(1, N + 1) if n % 9 and a(n) % 3]
    print(f"OEIS data n=1..{len(OEIS)} match; counterexamples for n <= {N}: {bad[:20]}")
    nine = [n for n in range(1, N + 1) if n % 9 == 0 and a(n) % 3]
    print(f"n <= {N} with 9 | n and 3 not dividing a(n): {len(nine)} (first {nine[:8]})")
