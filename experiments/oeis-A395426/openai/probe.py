"""Count actual translates of every pattern in each box with at most 18 cells."""

from time import perf_counter


def normalize(mask, k):
    if not mask:
        return 0
    # Row-major bit positions. Move up by whole rows, then left by columns.
    while mask & ((1 << k) - 1) == 0:
        mask >>= k
    first_col = sum(1 << i for i in range(0, mask.bit_length(), k))
    while mask & first_col == 0:
        mask >>= 1
    return mask


def check(limit):
    boxes = patterns = 0
    for n in range(1, limit + 1):
        for k in range(1, min(n, limit // n) + 1):
            total = 2 ** (n * k)
            count = len({normalize(i, k) for i in range(total)})
            predicted = (total - 2 ** (n * (k - 1)) - 2 ** ((n - 1) * k)
                         + 2 ** ((n - 1) * (k - 1)) + 1)
            if count != predicted:
                raise AssertionError((n, k, count, predicted))
            if n <= 4 or n * k == limit:
                print(n, k, count)
            boxes += 1
            patterns += total
    print(boxes, "boxes,", patterns, "patterns checked")


if __name__ == "__main__":
    start = perf_counter()
    check(18)
    print(f"{perf_counter() - start:.3f} seconds")
