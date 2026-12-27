"""Mark all representable values in a bounded range and check the residue claim."""

from math import gcd, isqrt
from time import perf_counter


def check(limit):
    represented = bytearray(limit + 1)
    # By symmetry x <= y. A value <= limit requires xy <= 2*limit-2.
    bound = 2 * limit - 2
    for x in range(3, isqrt(bound) + 1):
        for y in range(x, bound // x + 1):
            twice = x * y + gcd(x - 1, y - 1) + 1
            assert twice % 2 == 0
            if twice <= 2 * limit:
                represented[twice // 2] = 1
        if x == 4:
            gaps = [k for k in range(6, limit + 1)
                    if not represented[k] and k % 6 != 2]
            print("Targets outside 2 mod 6 missed by x in {3,4}:", len(gaps))
    omitted = [k for k in range(2, limit + 1) if not represented[k]]
    print("Omissions:", len(omitted), "first 15:", omitted[:15])
    for k in omitted:
        if k > 5 and k % 6 != 2:
            raise AssertionError(k)


if __name__ == "__main__":
    start = perf_counter()
    check(200_000)
    print(f"{perf_counter() - start:.3f} seconds")
