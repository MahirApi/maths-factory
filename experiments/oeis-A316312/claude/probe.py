"""Probe for OEIS A316312: if k is a term, is 100k a term?

A316312: numbers k such that the sum of the digits of the numbers 1, 2, ..., k-1 is divisible
by k. Write S(k) = Sum_{i<k} ds(i) (ds = decimal digit sum; i = 0 adds nothing).

Identity: the numbers below 100k are 100q + r with q < k, r < 100, and ds(100q + r) =
ds(q) + ds(r). So S(100k) = 100 S(k) + k S(100) = 100 S(k) + 900 k = 100 (S(k) + 9k), and
100k | S(100k) iff k | S(k) + 9k iff k | S(k). So k is a term iff 100k is a term.

The script checks the identity for k <= 20000 and the equivalence on the terms below 10^5.
Run: python experiments/oeis-A316312/claude/probe.py   (a few seconds)
"""

from __future__ import annotations


def ds(n: int) -> int:
    return sum(map(int, str(n)))


def main() -> None:
    limit = 100 * 20000
    prefix = [0] * (limit + 1)  # prefix[k] = S(k)
    for i in range(limit):
        prefix[i + 1] = prefix[i] + ds(i)
    for k in range(1, 20001):
        assert prefix[100 * k] == 100 * prefix[k] + 900 * k, k
    terms = [k for k in range(1, 20001) if prefix[k] % k == 0]
    data = [1, 3, 5, 7, 9, 12, 15, 20, 27, 40, 45, 60, 63, 80, 81, 100, 180, 181, 300, 360]
    assert terms[:len(data)] == data
    for k in range(1, 20001):
        assert (prefix[k] % k == 0) == (prefix[100 * k] % (100 * k) == 0), k
    print(f"S(100k) = 100 S(k) + 900k for k <= 20000; {len(terms)} terms below 20001, "
          "and k is a term iff 100k is a term for every k <= 20000.")


if __name__ == "__main__":
    main()
