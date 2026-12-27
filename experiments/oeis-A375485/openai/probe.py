"""Test the reflected block sums by counting prime XOR outputs directly."""

from math import isqrt
from time import perf_counter


def check(bits):
    limit = 1 << bits
    prime = bytearray([1]) * limit
    prime[0] = prime[1] = 0
    for p in range(2, isqrt(limit - 1) + 1):
        if prime[p]:
            for j in range(p * p, limit, p):
                prime[j] = 0
    for k in range(bits):
        base = 1 << k
        values = [sum(prime[n ^ j] for j in range(n + 1))
                  for n in range(base, 2 * base)]
        totals = {a + b for a, b in zip(values, reversed(values))}
        if len(totals) != 1:
            raise AssertionError((k, totals))
        print(k, totals.pop(), "vs prime counts", sum(prime[:base]),
              sum(prime[base:2 * base]))


if __name__ == "__main__":
    start = perf_counter()
    check(14)
    print(f"{perf_counter() - start:.3f} seconds")
