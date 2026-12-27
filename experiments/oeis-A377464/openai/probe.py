"""Parity of intersecting pairs of subsets of unequal size."""

from math import comb
from time import perf_counter


def source_sum(n):
    return sum(comb(n, i) * sum(comb(n, j) - comb(i, n - j)
                                 for j in range(i + 1, n))
               for i in range(n - 1))


def direct(n):
    return sum(1 for s in range(1 << n) for t in range(s)
               if s & t and s.bit_count() != t.bit_count())


def step(row, neutral):
    # Track |S|-|T|. Each new element in just S or just T shifts by 1.
    # Choosing neither leaves it unchanged, as does choosing both if allowed.
    padded = [0, 0] + row + [0, 0]
    return [(a + neutral * b + c) % 4
            for a, b, c in zip(padded, padded[1:], padded[2:])]


def check(limit):
    all_pairs = disjoint = [1]
    targets = []
    for n in range(limit + 1):
        # Discard equal sizes. Each unordered pair occurs twice.
        twice = (sum(all_pairs) - all_pairs[n] - sum(disjoint) + disjoint[n]) % 4
        assert twice in (0, 2)
        if n <= 80:
            exact = source_sum(n)
            assert twice == (2 * exact) % 4, n
            if n <= 10:
                assert exact == direct(n), n
        if n.bit_count() >= 3 and n.bit_count() % 2:
            targets.append(n)
            if twice != 2:
                raise AssertionError(n)
        all_pairs = step(all_pairs, 2)
        disjoint = step(disjoint, 1)
    print(len(targets), "target sizes checked, first ten:", targets[:10],
          "last:", targets[-1])


if __name__ == "__main__":
    start = perf_counter()
    check(1023)
    print(f"{perf_counter() - start:.3f} seconds")
