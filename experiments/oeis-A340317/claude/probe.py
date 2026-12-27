"""Probe for OEIS A340317: a(n) = (product of primes <= n) mod n.

Claim (comment): "It looks like the n's, where a(n) is nonzero, are in A013929 and the n's,
where a(n) = 0, are squarefree numbers (A005117)", i.e. a(n) = 0 iff n is squarefree.
Proof: if n is squarefree, n is the product of its prime factors, all <= n, so n divides the
primorial. If n divides the primorial (a product of distinct primes, hence squarefree), n is
squarefree.

Checks the data and the claim for n <= 5000.
Run: python experiments/oeis-A340317/claude/probe.py   (a few seconds)
"""

from __future__ import annotations


def main() -> None:
    limit = 5000
    primes = [p for p in range(2, limit + 1) if all(p % q for q in range(2, int(p ** 0.5) + 1))]
    data = [0, 0, 0, 2, 0, 0, 0, 2, 3, 0, 0, 6, 0, 0, 0, 14, 0, 12, 0, 10, 0, 0, 0, 6, 20]
    prim = 1
    pi = 0
    a = []
    for n in range(1, limit + 1):
        while pi < len(primes) and primes[pi] <= n:
            prim *= primes[pi]
            pi += 1
        a.append(prim % n)
    assert a[:len(data)] == data
    for n in range(1, limit + 1):
        squarefree = all(n % (p * p) for p in primes if p * p <= n)
        assert (a[n - 1] == 0) == squarefree, n
    print(f"a(n) = 0 iff n squarefree, for all n <= {limit}.")


if __name__ == "__main__":
    main()
