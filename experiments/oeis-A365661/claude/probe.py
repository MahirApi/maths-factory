"""Probe for OEIS A365661: T(n,k) = number of strict partitions of n with a
submultiset summing to k (0 <= k <= n).  Question: "Are there only two zeros in the
whole triangle?"

Brute force for n <= NMAX: compare with the data, list the zeros, and check the explicit
witnesses of the claude notes: {n} for k in {0, n}; {k, n-k} for 0 < k < n, 2k != n;
{k, k-1, 1} for n = 2k, k >= 3.  Runtime: about 10 s.
"""
NMAX = 45
OEIS = [1, 1, 1, 1, 0, 1, 2, 1, 1, 2, 2, 1, 0, 1, 2, 3, 1, 1, 1, 1, 3, 4, 2, 2, 1, 2, 2, 4, 5,
        2, 2, 2, 2, 2, 2, 5, 6, 3, 2, 3, 1, 3, 2, 3, 6, 8, 3, 3, 4, 3, 3, 4, 3, 3, 8, 10, 5, 4,
        5, 4, 3, 4, 5, 4, 5, 10, 12, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 12]


def strict(n, maxpart=None):
    if maxpart is None:
        maxpart = n
    if n == 0:
        yield ()
        return
    for p in range(min(n, maxpart), 0, -1):
        for rest in strict(n - p, p - 1):
            yield (p,) + rest


def sums(parts):
    s = {0}
    for p in parts:
        s |= {x + p for x in s}
    return s


flat, zeros = [], []
for n in range(NMAX + 1):
    row = [0] * (n + 1)
    for q in strict(n):
        for k in sums(q):
            row[k] += 1
    flat += row
    zeros += [(n, k) for k in range(n + 1) if row[k] == 0]
assert flat[:len(OEIS)] == OEIS
print("rows 0..%d match OEIS; zeros:" % NMAX, zeros)


def witness(n, k):
    if k in (0, n):
        return (n,) if n else ()
    if 2 * k != n:
        return (k, n - k)
    if k >= 3:
        return (k, k - 1, 1)
    return None


for n in range(0, 2001):
    for k in range(n + 1):
        w = witness(n, k)
        if (n, k) in ((2, 1), (4, 2)):
            assert w is None
            continue
        assert len(set(w)) == len(w) and sum(w) == n and all(x > 0 for x in w) and k in sums(w)
print("witnesses checked for n <= 2000")
