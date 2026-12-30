"""Probe for MathOverflow 519638.

Question: can {1/n : n >= s} (s = 4) be partitioned into triples {x, y, z} with x + y = z?

Processing denominators in increasing order, the smallest uncovered 1/n can only be
the sum in its triple: 1/n = 1/a + 1/b with n < a < b (a < 2n, a = n + d, d | n^2, d < n,
b = n + n^2/d).  So "every finite prefix {s..N} can be covered by disjoint triples" is
decided by a depth-first search over these choices.  By a compactness (Koenig) argument,
the infinite partition exists iff every finite prefix can be covered.

Usage: python experiments/mo-519638/claude/probe.py
Deterministic; standard library only.
"""
import sys
import time


def divisors_sq_below(n):
    """divisors d of n^2 with d < n, in decreasing order (small partner b first)."""
    # factor n
    f = {}
    m = n
    p = 2
    while p * p <= m:
        while m % p == 0:
            f[p] = f.get(p, 0) + 1
            m //= p
        p += 1
    if m > 1:
        f[m] = f.get(m, 0) + 1
    ds = [1]
    for p, e in f.items():
        ds = [d * p ** k for d in ds for k in range(2 * e + 1)]
    return sorted((d for d in ds if d < n), reverse=True)


def prime_ok(q, used, s):
    """An uncovered prime q >= s still has one of its only two triples available:
    {q-1, q, q(q-1)} (needs q-1 >= s uncovered, it is then the sum) or {q, q+1, q(q+1)}."""
    if q - 1 >= s and (q - 1) not in used and q * (q - 1) not in used:
        return True
    return (q + 1) not in used and q * (q + 1) not in used


def cover(s, N, node_limit=10**7, forward=False):
    """Try to cover all denominators s..N.  Returns (status, nodes, deepest).
    forward=True prunes choices that leave a nearby uncovered prime with no triple."""
    used = set()
    sieve = bytearray([1]) * (2 * N + 10)
    sieve[0] = sieve[1] = 0
    for i in range(2, int(len(sieve) ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
    stack = []  # entries: (n, list of options, index)
    n = s
    nodes = 0
    deepest = s
    while True:
        while n <= N and n in used:
            n += 1
        if n > N:
            return "covered", nodes, N
        deepest = max(deepest, n)
        opts = []
        for d in divisors_sq_below(n):
            a = n + d
            b = n + n * n // d
            if a not in used and b not in used and a != b:
                if forward:
                    used.add(n); used.add(a); used.add(b)
                    bad = any(sieve[q] and q not in used and not prime_ok(q, used, s)
                              for q in (a - 1, a + 1, n + 1, n + 2) if n < q <= N)
                    used.discard(n); used.discard(a); used.discard(b)
                    if bad:
                        continue
                opts.append((a, b))
        stack.append([n, opts, 0])
        # advance / backtrack
        while True:
            if not stack:
                return "impossible", nodes, deepest
            top = stack[-1]
            if top[2] > 0:
                a, b = top[1][top[2] - 1]
                used.discard(top[0]); used.discard(a); used.discard(b)
            if top[2] < len(top[1]):
                a, b = top[1][top[2]]
                top[2] += 1
                used.add(top[0]); used.add(a); used.add(b)
                nodes += 1
                if nodes > node_limit:
                    return "limit", nodes, deepest
                n = top[0] + 1
                break
            stack.pop()


if __name__ == "__main__":
    t = time.time()
    for s, N, fw, lim in [(2, 120, False, 10**7), (3, 40, False, 10**7),
                          (4, 2000, False, 10**6), (4, 20000, True, 10**6)]:
        st, nodes, deep = cover(s, N, lim, fw)
        print(f"start={s} N={N} forward={fw}: {st} (search nodes {nodes}, "
              f"deepest uncovered reached {deep})")
        sys.stdout.flush()
    print(f"runtime {time.time() - t:.1f}s")
