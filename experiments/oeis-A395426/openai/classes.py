"""Compare actual in-board translations, rooted codes and edge representatives."""

from itertools import product
from time import perf_counter


def rooted(dots):
    return frozenset(
        frozenset((x - i, y - j) for x, y in dots) for i, j in dots
    )


def translations(dots, n, k):
    if not dots:
        yield ()
        return
    # The first dot must end up somewhere on the board. Try every destination.
    i, j = dots[0]
    for a, b in product(range(n), range(k)):
        moved = tuple((x + a - i, y + b - j) for x, y in dots)
        if all(0 <= x < n and 0 <= y < k for x, y in moved):
            yield moved


def check(n, k):
    board = tuple(product(range(n), range(k)))
    covered = set()
    codes = set()
    for mask in range(1 << (n * k)):
        if mask in covered:
            continue
        dots = tuple(p for i, p in enumerate(board) if mask >> i & 1)
        code = rooted(dots)
        assert code not in codes
        codes.add(code)
        representatives = 0
        for moved in translations(dots, n, k):
            idx = sum(1 << (k * x + y) for x, y in moved)
            assert idx not in covered
            covered.add(idx)
            assert rooted(moved) == code
            if not moved or (any(x == 0 for x, _ in moved) and
                             any(y == 0 for _, y in moved)):
                representatives += 1
        assert representatives == 1
    assert len(covered) == 2 ** (n * k)
    assert len(codes) == (2 ** (n * k) - 2 ** (n * (k - 1))
                          - 2 ** ((n - 1) * k) + 2 ** ((n - 1) * (k - 1)) + 1)
    return len(covered), len(codes)


if __name__ == "__main__":
    start = perf_counter()
    boxes = patterns = classes = 0
    for n in range(1, 13):
        for k in range(1, n + 1):
            if n * k <= 12:
                count, distinct = check(n, k)
                print(f"{n} x {k}: {distinct}")
                boxes += 1
                patterns += count
                classes += distinct
    print(f"{boxes} boxes, {patterns} patterns, {classes} classes, "
          f"{perf_counter() - start:.3f} s")
