"""Check the initial terms independently, then test three explicit witnesses."""

from math import gcd, isqrt
from time import perf_counter


def twice_size(x, y):
    return x * y + gcd(x - 1, y - 1) + 1


def missing(limit):
    # By symmetry take x <= y. The gcd is positive, so xy <= 2k - 2.
    bound = 2 * limit - 2
    seen = bytearray(limit + 1)
    for x in range(3, isqrt(bound) + 1):
        for y in range(x, bound // x + 1):
            size, rem = divmod(twice_size(x, y), 2)
            assert rem == 0
            if size <= limit:
                seen[size] = 1
    return [k for k in range(2, limit + 1) if not seen[k]]


def check_witnesses(limit):
    counts = [0, 0, 0]
    for k in range(6, limit + 1):
        if k % 6 == 2:
            continue
        t, r = divmod(k, 3)
        if r == 0:
            x, y = 3, 2 * t - 1
        elif r == 1:
            x, y = 3, 2 * t
        else:
            x, y = 4, 3 * (k // 6) + 2
        assert 3 <= x and 3 <= y and twice_size(x, y) == 2 * k, (k, x, y)
        counts[r] += 1
    return counts


if __name__ == "__main__":
    start = perf_counter()
    terms = missing(1_000_000)
    assert terms[:8] == [2, 3, 4, 5, 8, 14, 20, 32]
    assert all(k % 6 == 2 for k in terms if k > 5)
    print("Through 1,000,000:", len(terms), "terms, first eight", terms[:8])
    middle = perf_counter()
    print("Witness counts through 10,000,000 by k mod 3:", check_witnesses(10_000_000))
    print(f"Enumeration {middle - start:.3f}s, witnesses {perf_counter() - middle:.3f}s")
