"""Count decimal words admitting a split with equal digital roots."""

from collections import Counter
from functools import cache
from time import perf_counter


def root(x):
    return 1 + (x - 1) % 9 if x else 0


def brute(n):
    cuts = [10**i for i in range(1, n)]
    return sum(any(root(x // p) == root(x % p) for p in cuts)
               for x in range(10**(n - 1), 10**n))


@cache
def extend(mask, d):
    new_mask = 1 << d  # new cut just before d
    for r in range(10):
        if mask & (1 << r):
            new_mask |= 1 << root(r + d)
    return new_mask


def by_length(limit):
    # State = root of the whole word, bit set of possible suffix roots
    # after a nonempty prefix. Keep suffix root zero distinct from nine.
    states = Counter((d, 0) for d in range(1, 10))
    for n in range(2, limit + 1):
        following = Counter()
        for (whole, mask), count in states.items():
            for d in range(10):
                following[root(whole + d), extend(mask, d)] += count
        states = following
        # A positive suffix matches iff twice its residue is the total.
        yield n, sum(count for (whole, mask), count in states.items()
                     if any(mask & (1 << r) and root(2 * r) == whole
                            for r in range(1, 10)))


if __name__ == "__main__":
    start = perf_counter()
    for n, count in by_length(50):
        if n <= 6:
            assert brute(n) == count, n
        if count != 9 * 10**(n - 1) - 9**n:
            raise AssertionError((n, count))
        if n <= 6 or n == 50:
            print(n, count)
    print(f"{perf_counter() - start:.3f} seconds")
