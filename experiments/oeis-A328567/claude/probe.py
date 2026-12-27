"""Probe for OEIS A328567 (scout, claude-opus-5-5, 2026-12-26).

a(n) = smallest positive multiple x of n such that one binary digit of x, other than a trailing
zero, can be struck out leaving a nonzero multiple of n.
Claim (Remy Sigrist, Oct 2019, "Apparently"): a(n)/n = 2^(1 + A070940(n)) - 1, where A070940(n)
is the bit length of the odd part of n.

Striking digit i of x = A*2^(i+1) + b*2^i + B (0 <= B < 2^i, i < bitlength(x)) gives
y = A*2^i + B. Digit i is a trailing zero iff b = 0 and B = 0.

Brute force for n <= N (N = 1000, about 20 s): try the multiples of n in order.
Standard library only.
"""
import time

DATA = [3, 6, 21, 12, 75, 42, 105, 24, 279, 150, 341, 84, 403, 210, 465, 48, 1071, 558, 1197,
        300, 1323, 682, 1449, 168, 1575, 806, 1701, 420, 1827, 930, 1953, 96, 4191, 2142, 4445,
        1116, 4699, 2394, 4953, 600, 5207, 2646, 5461, 1364, 5715, 2898, 5969]


def good(x, n):
    for i in range(x.bit_length()):
        A, b, B = x >> (i + 1), (x >> i) & 1, x & ((1 << i) - 1)
        if b == 0 and B == 0:
            continue  # trailing zero
        y = (A << i) + B
        if y and y % n == 0:
            return True
    return False


def a(n):
    x = n
    while not good(x, n):
        x += n
    return x


def a070940(n):
    while n % 2 == 0:
        n //= 2
    return n.bit_length()


def main(N=1000):
    t0 = time.time()
    vals = [a(n) for n in range(1, N + 1)]
    assert vals[:len(DATA)] == DATA, "data mismatch"
    for n, v in enumerate(vals, 1):
        assert v == n * (2 ** (1 + a070940(n)) - 1), (n, v)
    print(f"A328567: a(n) = n*(2^(1+A070940(n)) - 1) for all n <= {N} ({time.time() - t0:.1f} s)")


if __name__ == "__main__":
    main()
