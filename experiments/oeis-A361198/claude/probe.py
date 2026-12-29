"""Probe for OEIS A361198 (sibling in the A082850 binary tree).

Checks Remy Sigrist's empirical rule (Mar 02 2025): a(n) is obtained from n by replacing
the least significant nonzero digit d of the (canonical) skew-binary expansion of n by 3-d.

a(n) is computed straight from the definition: A082850 is built from S(0) = [],
S(m) = S(m-1) + S(m-1) + [m]; the nodes of level L are the n with A082850(n) = L in
increasing order, and siblings are the pairs (1st, 2nd), (3rd, 4th), ... of each level.

Standard library only. Deterministic.
"""
import sys
import time


def a082850(limit_exp):
    s = []
    for m in range(1, limit_exp + 1):
        s = s + s + [m]
    return [None] + s  # 1-indexed; length 2^limit_exp - 1


def skew_digits(n):
    """Canonical skew-binary digits of n, least significant first (weights 2^(i+1)-1)."""
    if n == 0:
        return []
    w = [1]
    while w[-1] <= n:
        w.append(2 * w[-1] + 1)
    digits = [0] * len(w)
    # greedy from the top gives the canonical form
    for i in range(len(w) - 1, -1, -1):
        while n >= w[i]:
            n -= w[i]
            digits[i] += 1
    while digits and digits[-1] == 0:
        digits.pop()
    return digits


def from_skew(digits):
    return sum(d * (2 ** (i + 1) - 1) for i, d in enumerate(digits))


def is_canonical(digits):
    nz = [i for i, d in enumerate(digits) if d]
    if not nz:
        return True
    low = nz[0]
    return all(d in (0, 1) for i, d in enumerate(digits) if i != low) and digits[low] in (1, 2)


def rule(n):
    d = skew_digits(n)
    assert is_canonical(d), (n, d)
    i = next(i for i, x in enumerate(d) if x)
    d[i] = 3 - d[i]
    return from_skew(d)


def main():
    exp = int(sys.argv[1]) if len(sys.argv) > 1 else 21
    t0 = time.time()
    lev = a082850(exp)
    N = len(lev) - 1
    levels = {}
    for n in range(1, N + 1):
        levels.setdefault(lev[n], []).append(n)
    sib = {}
    for L, nodes in levels.items():
        for j in range(0, len(nodes) - 1, 2):
            x, y = nodes[j], nodes[j + 1]
            sib[x], sib[y] = y, x
    data = [2, 1, 6, 5, 4, 3, 14, 9, 8, 13, 12, 11, 10, 7, 30, 17, 16, 21, 20, 19]
    assert [sib[n] for n in range(1, 21)] == data, "definition does not match OEIS data"
    checked = 0
    for n in range(1, N + 1):
        if n not in sib:
            continue  # last node of a level inside the finite prefix: sibling beyond range
        r = rule(n)
        if r != sib[n]:
            print("COUNTEREXAMPLE", n, sib[n], r)
            return
        # also check |a(n) - n| = 2^A082850(n) - 1 and that the level of n is the
        # position of the lowest nonzero skew digit plus 1
        assert abs(sib[n] - n) == 2 ** lev[n] - 1
        d = skew_digits(n)
        assert next(i for i, x in enumerate(d) if x) + 1 == lev[n]
        checked += 1
    print(f"rule holds for all {checked} n <= {N} whose sibling is inside the prefix;"
          f" {time.time() - t0:.1f} s")


if __name__ == "__main__":
    main()
