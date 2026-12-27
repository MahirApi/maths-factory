"""Check the lattice-point count using exact sums for each coordinate prefix."""

from itertools import accumulate
from math import comb
from time import perf_counter


def check(limit):
    # counts[s] counts prefixes with total exactly s. Initially only x1,x2.
    counts = [1, 2, 3] + [0] * (limit - 2)
    for n in range(2, limit + 1):
        total = sum(counts[:n + 1])
        m = n - 2
        catalan = comb(2 * m, m) // (m + 1)
        if n * total != (n * (11 * m + 3) + 6) * catalan:
            raise AssertionError((n, total))
        if n <= 8 or n == limit:
            print(n, total)
        # Each possible previous sum gives one choice of the next coordinate.
        counts = list(accumulate(counts))


if __name__ == "__main__":
    start = perf_counter()
    check(1000)
    print(f"{perf_counter() - start:.3f} seconds")
