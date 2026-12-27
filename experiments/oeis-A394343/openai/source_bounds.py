"""Compare the search bounds from OEIS A394343 with the product sieve."""

from math import gcd
from time import perf_counter

from witnesses import missing


def is_missing(k):
    # OEIS PARI loop order and early exit, but evaluate the original quotient.
    for a in range(3, k):
        for b in range(3, a + 1):
            n = a * b + gcd(a - 1, b - 1) + 1
            assert n % 2 == 0
            if n // 2 == k:
                return False
            if a * b > 2 * k - 1 + a:
                break
    return True


if __name__ == "__main__":
    limit = 10_000
    start = perf_counter()
    bounded = [k for k in range(2, limit + 1) if is_missing(k)]
    middle = perf_counter()
    direct = missing(limit)
    end = perf_counter()
    assert bounded == direct
    assert all(k <= 5 or k % 6 == 2 for k in bounded)
    print("For comparison with OEIS revision 73:", bounded[:60])
    print(f"{len(bounded)} missing sizes through {limit}")
    print(f"Bounded search {middle - start:.3f}s, sieve {end - middle:.3f}s")
