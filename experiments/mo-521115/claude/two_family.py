"""mo-521115: how far does the family x = (1^(p-2), a, b) go towards killing all primes p > 37?

For n = p, x = (1, ..., 1, a, b) (p-2 ones) gives
    k = (p - 2 + a^2 + b^2) / (ab + 1).
k is "bad" (not a sum of p-1 positive squares) whenever k < p - 1, or k = p - 1 + r with r in
the finite set R of numbers that are not sums of values t^2 - 1 (t >= 2), i.e. of 3, 8, 15, ...
(that set is {1, 2, 4, 5, 7, 10, 13} - checked below; with p - 1 >= 5 terms the count limit
does not bite for r <= 13).

For each pair 1 <= a <= b <= B we mark the primes p <= N with p = 2 - a^2 - b^2 mod (ab + 1)
and bad k. Prints the primes 41 <= p <= N that no pair covers.
Usage: python two_family.py [N] [B]   (default N = 200000, B = 600). Standard library only.
"""
import math
import sys


def main():
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 200000
    B = int(sys.argv[2]) if len(sys.argv) > 2 else 600
    # numbers <= 30 not sums of values t^2-1
    vals = [t * t - 1 for t in range(2, 7)]
    rep = [False] * 31
    rep[0] = True
    for s in range(1, 31):
        rep[s] = any(v <= s and rep[s - v] for v in vals)
    R = {r for r in range(1, 31) if not rep[r]}
    print("non-representable r <= 30:", sorted(R))
    sieve = bytearray([1]) * (N + 1)
    sieve[0] = sieve[1] = 0
    for i in range(2, math.isqrt(N) + 1):
        if sieve[i]:
            sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
    covered = bytearray(N + 1)
    for a in range(1, B + 1):
        for b in range(a, B + 1):
            D = a * b + 1
            s = a * a + b * b
            r = (2 - s) % D
            p = r
            while p <= N:
                if p >= 41 and sieve[p] and not covered[p]:
                    k = (p - 2 + s) // D
                    if k < p - 1 or (k - (p - 1)) in R:
                        covered[p] = 1
                p += D
    left = [p for p in range(41, N + 1) if sieve[p] and not covered[p]]
    print("N =", N, "B =", B, "primes 41..N not covered by (1^(p-2),a,b):", len(left))
    print(left[:200])


if __name__ == "__main__":
    main()
