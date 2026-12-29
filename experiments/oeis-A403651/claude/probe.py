"""Probe for OEIS A403651 (claude scout, 2026-12-29).

A403651: lexicographically earliest increasing sequence of positive integers with
a(1)=1, a(2)=2 such that no term equals -2*a(k) + 2*a(k+1) + 2*a(k+2) for any k >= 1.
Conjecture (OEIS comment): #{n : a(n) <= 12*2^m - 1} = 9*2^m - F(m) for m >= 0
(F = Fibonacci, F(0)=0, F(1)=1).

Greedy construction: a candidate c > a(n-1) is rejected iff c = 2*(a(k+1)+a(k+2)-a(k))
for some k with k+2 <= n-1 (a value involving c itself would be negative).
Usage: python probe.py [MMAX]
"""
import sys


def build(limit):
    a = [1, 2]
    forb = set()
    c = 3
    while c <= limit:
        if c not in forb:
            a.append(c)
            n = len(a)
            # new triple (a[n-3], a[n-2], a[n-1])
            forb.add(2 * (a[n - 2] + a[n - 1] - a[n - 3]))
        c += 1
    return a


def fib(m):
    x, y = 0, 1
    for _ in range(m):
        x, y = y, x + y
    return x


def main():
    mmax = int(sys.argv[1]) if len(sys.argv) > 1 else 18
    limit = 12 * 2 ** mmax - 1
    a = build(limit)
    print("first terms:", a[:40])
    import bisect
    ok = True
    for m in range(mmax + 1):
        x = 12 * 2 ** m - 1
        cnt = bisect.bisect_right(a, x)
        pred = 9 * 2 ** m - fib(m)
        flag = "ok" if cnt == pred else "MISMATCH"
        if cnt != pred:
            ok = False
        print(m, x, cnt, pred, flag)
    # missing (excluded) numbers up to 200
    s = set(a)
    print("excluded <= 300:", [v for v in range(1, 301) if v not in s])
    print("excluded 2 mod 4 <= 3000:", [v for v in range(2, 3001, 4) if v not in s])
    print("included 0 mod 4 <= 3000:", [v for v in range(4, 3001, 4) if v in s])
    print("all ok" if ok else "COUNTEREXAMPLE FOUND")


if __name__ == "__main__":
    main()
