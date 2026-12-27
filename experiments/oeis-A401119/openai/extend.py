"""Exhaustive A401119 counts for even n through 24, after trace.py."""

from time import perf_counter

from count import field, normalized, prediction
from trace import survivors


def finish(n, keep):
    """Use ordinary step-one pairs in the full field on every survivor."""
    exp, log = field(n)
    size = len(exp)
    good = []
    for d in keep:
        counts = bytearray(size + 1)
        counts[1] = 1
        for x in range(2, size, 2):
            b = exp[d * log[x] % size] ^ exp[d * log[x + 1] % size]
            if counts[b] == 2:
                break
            counts[b] += 1
        else:
            if 2 in counts:
                good.append(d)
    return good


if __name__ == "__main__":
    start = perf_counter()
    for n in range(4, 25, 2):
        checked, keep = survivors(n // 2)
        good = finish(n, keep)
        print(n, "trace tested", checked, "survived", len(keep), "count", len(good),
              "leaders", good, f"{perf_counter() - start:.2f}s elapsed", flush=True)
        if n <= 16:
            assert good == normalized(n)
        if n >= 12:
            assert len(good) == prediction(n)
