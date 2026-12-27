"""Equal-length disjoint LCM collisions, bounded by the last term."""
from math import isqrt, lcm
from time import perf_counter


def search(bound):
    prime = bytearray(b"\x01") * (bound + 1)
    prime[:2] = b"\x00\x00"
    for p in range(2, isqrt(bound) + 1):
        if prime[p]:
            prime[p * p::p] = bytes((bound - p * p) // p + 1)

    # A prime in the later block is too large to divide any earlier term.
    # For each length, store only prime-free later blocks, retaining the
    # largest start for each value to maximize the chance of disjointness.
    run = [0] * (bound + 1)
    for m in reversed(range(bound)):
        if not prime[m + 1]:
            run[m] = run[m + 1] + 1
    values = [1] * bound
    tested = 0
    for k in range(1, max(run) + 1):
        last = {}
        for m in range(bound - k + 1):
            values[m] = v = lcm(values[m], m + k)
            if m >= k and run[m] >= k:
                last[v] = m
                tested += 1
        if not last:
            break
        for n in range(bound - 2 * k + 1):
            m = last.get(values[n])
            if m is not None and m >= n + k:
                return n, m, k, values[n]
    print("max prime-free length", max(run), "later blocks tested", tested)
    return None


if __name__ == "__main__":
    start = perf_counter()
    bound = 1_000_000
    print("endpoint bound", bound, "collision", search(bound))
    print(f"{perf_counter() - start:.2f} seconds")
