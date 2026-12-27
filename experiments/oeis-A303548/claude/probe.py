"""Probe for OEIS A303548 (scout, claude-opus-5-5, 2026-12-26).

d_h(n) = distance from n to the nearest m >= 0 with popcount(m) <= h; a(n) = Sum_{h>=1} d_h(n).
Claim (Remy Sigrist, Apr 2018, "Apparently"): a(2n) = 2 a(n) for n >= 1.

d_h(n) = min(n - lo_h(n), hi_h(n) - n), where lo_h(n) keeps the top h one-bits of n (the
largest m <= n with popcount <= h) and hi_h(n) is reached from n by repeatedly adding the
lowest set bit (the smallest m >= n with popcount <= h). Both are checked against a brute
force search for n <= 2000. Then a(n) is checked against the OEIS data, and a(2n) = 2a(n)
and the stronger d_h(2n) = 2 d_h(n) (every h) are checked for n <= N.
Run: python experiments/oeis-A303548/claude/probe.py [N]   (default N = 10^6, about 25 s)
"""
import sys
import time

DATA = [0, 0, 1, 0, 1, 2, 2, 0, 1, 2, 4, 4, 4, 4, 3, 0, 1, 2, 4, 4, 6, 8, 9, 8, 8, 8, 9, 8, 7, 6,
        4, 0, 1, 2, 4, 4, 6, 8, 9, 8, 10, 12, 15, 16, 17, 18, 18, 16, 16, 16, 17, 16, 17, 18, 18,
        16, 15, 14, 14, 12, 10, 8, 5, 0, 1, 2, 4, 4, 6, 8, 9, 8, 10, 12, 15, 16, 17, 18]


def pc(x: int) -> int:
    return bin(x).count("1")


def lo(n: int, h: int) -> int:
    bits = [i for i in range(n.bit_length()) if n >> i & 1]
    return sum(1 << i for i in bits[-h:]) if h > 0 else 0


def hi(n: int, h: int) -> int:
    while pc(n) > h:
        n += n & -n
    return n


def d(n: int, h: int) -> int:
    return min(n - lo(n, h), hi(n, h) - n)


def d_brute(n: int, h: int) -> int:
    k = 0
    while True:
        if (n - k >= 0 and pc(n - k) <= h) or pc(n + k) <= h:
            return k
        k += 1


def a(n: int) -> int:
    return sum(d(n, h) for h in range(1, pc(n)))


def main(N: int) -> None:
    t0 = time.time()
    for n in range(1, 2001):
        for h in range(1, pc(n) + 1):
            assert d(n, h) == d_brute(n, h), (n, h)
    assert [a(n) for n in range(1, len(DATA) + 1)] == DATA
    bad = []
    for n in range(1, N + 1):
        for h in range(1, pc(n)):
            if d(2 * n, h) != 2 * d(n, h):
                bad.append((n, h))
        if len(bad) > 5:
            break
    print(f"lo/hi formula = brute force for n <= 2000; data a(1..{len(DATA)}) match; "
          f"d_h(2n) = 2 d_h(n) for all h, n <= {N}: failures {bad[:5]}; {time.time() - t0:.1f} s")


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 10**6)
