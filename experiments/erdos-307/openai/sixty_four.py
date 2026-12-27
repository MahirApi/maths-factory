"""Erdos 307: check a four-prime side against 64 primes. See openai.md."""
from bisect import bisect_left, bisect_right
from itertools import accumulate
from time import perf_counter

from four import F, check_minimal, exclude, isqrt, prod, reduce_four, reference

T = 40000
CAP = {0: 1, 1: 10**23, 2: 10**55}
SCALE = 10**70
PAD = 100
PRIMES = [p for p in range(2, T+1) if all(p % q for q in range(2, isqrt(p)+1))]


def floor_scaled(f):
    return f.numerator * SCALE // f.denominator


def subsums(values, size, limit):
    """Sums of size distinct entries from a sorted nonnegative list."""
    pref = [0, *accumulate(values)]

    def visit(i, left, total):
        if left == 0:
            if total <= limit:
                yield total
            return
        while i+left <= len(values) and total + pref[i+left]-pref[i] <= limit:
            yield from visit(i+1, left-1, total+values[i])
            i += 1
    yield from visit(0, size, 0)


def one_tail(base, A, E, h, e):
    """No 63-prime core has 0 < target - sum <= 2 / 10^23.

    For e>0 bucket the largest incoming prime. Pair it with the omissions
    and compare with a sorted list for the other e-1 incoming primes.
    The latter can include spurious tuples in a bucket, which is safe
    because we check that even the superset has no hit.
    """
    lo, hi = -PAD-base, 2*SCALE//CAP[1]+PAD-base
    if e == 0:
        assert all(v < lo for v in subsums(A, h, hi))
        return
    start = e-1
    for end in [18, 26, 36, 55, 90, 160, 400, 1000, len(E)]:
        assert start < end <= len(E)
        limit = hi - E[start]
        least = sum(E[:e-1])
        if sum(A[:h]) + least > limit:
            break
        others = sorted(subsums(E[:end], e-1, limit-sum(A[:h])))
        for v in subsums(A, h, limit-least):
            # Necessary interval for the largest extra cost.
            i = bisect_left(E, lo-v-others[-1], start, end)
            j = bisect_right(E, hi-v-least, i, end)
            for w in E[i:j]:
                k = bisect_left(others, lo-v-w)
                assert k == len(others) or others[k]+v+w > hi
        start = end


def two_tails(base, A, E, h, e):
    """For q<z above T, bound q*z by rounding up 1/(target - sum)."""
    lo = -PAD-base
    # Use 2/T + correction, where d^2/(aB)<1/T^2.
    hi = 2*SCALE//T + SCALE//(T*T) + PAD-base
    extra = sorted(subsums(E, e, hi-sum(A[:h])))
    count = 0
    for v in subsums(A, h, hi-sum(E[:e])):
        i = bisect_left(extra, lo-v)
        j = bisect_right(extra, hi-v, i)
        for w in extra[i:j]:
            count += 1
            low = base+v+w-PAD
            high = base+v+w+PAD
            assert low > 0
            q_min = SCALE//high + 1
            rem = low*q_min-SCALE
            assert rem > 0
            # q*delta < 3 and z*(delta - 1/q) < 2.
            assert 6*SCALE**2*q_min < CAP[2]*low*rem
    return count


def certify_case(p, r, d, a):
    qs, lower, sums, n = reference(d, a, 64)
    if n == 64:
        check_minimal(p, r, d, a, 64)
        return
    assert 62 <= n < 64
    assert sums[61] + F(3, T) < lower  # at most two large primes
    assert d*d*T*T < a*prod(PRIMES[:63])
    R = qs[:n]
    pivot = F(1, R[-1])
    A = [floor_scaled(F(1, u)-pivot) for u in reversed(R)]
    E = [floor_scaled(pivot-F(1, u)) for u in PRIMES
         if u > R[-1] and d % u and a % u]
    count = 0
    for j in range(3):
        k = 64-j
        if sums[k] + F(j, T) <= lower:
            continue
        assert k >= n
        hmax = next(i for i in range(1, n+1)
                    if sums[n-i]+sums[k+i]-sums[n]+F(j, T) <= lower)-1
        assert 2*hmax + k-n + 1 < PAD
        base = floor_scaled(F(d, a) - sums[n] - (k-n)*pivot)
        for h in range(hmax+1):
            H = prod(R[n-h:])
            e = k-n+h
            X = 1
            for v in range(1, e+1):
                # Bound the v-th largest incoming prime by mass.
                gap = lower - (sums[n-h]+sums[k+h-v]-sums[n]+F(j, T))
                X *= min(T, int(v/gap)) if gap > 0 else T
            assert exclude(d, a, R, H, X*CAP[j]), (r, j, h)
            if j == 1:
                one_tail(base, A, E, h, e)
            if j == 2:
                count += two_tails(base, A, E, h, e)
    print(f"p={p} r={r} n={n} checked {count} two-tail cores", flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    start = perf_counter()
    cases = reduce_four(64)
    for case in cases:
        certify_case(*case)
    print(f"{len(cases)} cases excluded in {perf_counter()-start:.3f}s")
