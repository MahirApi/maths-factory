"""Exclude every gap d <= 4096 for arbitrary starts, using the blocks.py scan.

For later endpoints e > B, k*choose(e,k) divides the gap LCM G by
gap_choose_dvd. Enumerate its possible complementary divisors in G.
All comparisons, bounds and inverse binomial searches are exact.
"""
from math import comb, lcm
from time import perf_counter

from blocks import search


def inverse_binom(target, k, bound):
    """Find e > bound with choose(e,k) == target, or return None."""
    low, high = bound, 2 * bound
    while comb(high, k) < target:
        low, high = high, high * 2
    while low + 1 < high:
        mid = (low + high) // 2
        if comb(mid, k) < target:
            low = mid
        else:
            high = mid
    if comb(high, k) == target:
        return high
    return None


def tail(limit, bound):
    # Every G divides this universal LCM. For all k > cutoff the first
    # possible binomial divisor is already larger than this LCM.
    universal = lcm(*range(1, 2 * limit))
    floor = [0] + [k * comb(bound + 1, k) for k in range(1, limit + 1)]
    cutoff = max(k for k in range(limit + 1) if floor[k] <= universal)
    print("largest k needing a separate gap LCM", cutoff, flush=True)
    passed = tried = divisors = hits = 0
    for d in range(1, limit + 1):
        g = 1
        for k in range(1, min(d, cutoff) + 1):
            g = lcm(g, d - k + 1, d + k - 1)
            if g < floor[k]:
                continue
            passed += 1
            # k divides G since its interval has at least k terms.
            quotient, rem = divmod(g, k)
            assert not rem
            top = g // floor[k]
            tried += top
            for q in range(1, top + 1):
                if quotient % q:
                    continue
                divisors += 1
                e = inverse_binom(quotient // q, k, bound)
                if e is None:
                    continue
                hits += 1
                m = e - k
                n = m - d
                if n >= 0 and lcm(*range(n + 1, n + k + 1)) == lcm(*range(m + 1, e + 1)):
                    return n, m, k
    print("surviving (d,k)", passed, "quotients", tried, "divisors", divisors,
          "binomial hits", hits)
    return None


if __name__ == "__main__":
    start = perf_counter()
    limit, bound = 4096, 1_000_000
    result = search(bound)
    print("direct part", result, f"{perf_counter() - start:.2f} seconds", flush=True)
    if result is None:
        second = perf_counter()
        print("unbounded tail", tail(limit, bound), f"{perf_counter() - second:.2f} seconds")
