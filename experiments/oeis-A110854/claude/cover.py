"""A110854: a(n) = p(2n+2) - p(2n+1) - p(2n) + p(2n-1), p(1) = 2.
Check which values of |a(n)| occur for n <= N, and report the first n for
each d in {1} U {0,2,4,...} up to the largest d such that all smaller even
values are covered.  Standard library only; deterministic.
Usage: python cover.py [LIMIT]   (sieve primes below LIMIT, default 2*10^8)
"""
import sys
import time


def primes_below(n):
    s = bytearray([1]) * n
    s[0] = s[1] = 0
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(range(i * i, n, i)))
    return [i for i in range(n) if s[i]]


def main():
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else 2 * 10 ** 8
    t0 = time.time()
    P = primes_below(limit)
    # p(k) = P[k-1]
    first = {}
    n = 1
    while 2 * n + 2 <= len(P):
        v = P[2 * n + 1] - P[2 * n] - P[2 * n - 1] + P[2 * n - 2]
        d = abs(v)
        if d not in first:
            first[d] = n
        n += 1
    nmax = n - 1
    print("primes below", limit, "count", len(P), "n checked 1..", nmax)
    print("first terms:", [P[2*k+1]-P[2*k]-P[2*k-1]+P[2*k-2] for k in range(1, 21)])
    print("d=1 first n:", first.get(1))
    d = 0
    while d in first:
        d += 2
    print("all even d < %d covered; smallest missing even d = %d" % (d, d))
    print("max |a| seen:", max(first))
    missing = [e for e in range(d, max(first) + 1, 2) if e not in first]
    print("missing even d up to max:", missing[:60], "count", len(missing))
    for e in range(0, d, 2):
        if e % 20 == 0 or e > d - 20:
            print("  d=%d first n=%d" % (e, first[e]))
    print("time %.1fs" % (time.time() - t0))


if __name__ == "__main__":
    main()
