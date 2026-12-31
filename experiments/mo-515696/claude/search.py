"""Probe for MathOverflow 515696 (Krawtchouk / 2F1 zeros).

C_k(A,B) = sum_j (-1)^j C(A,j) C(B,k-j) = coefficient of x^k in (1-x)^A (1+x)^B.
Conjecture: if A <= k <= (A+B)/2 and min(A, A+B-2k) >= 9 then C_k(A,B) != 0.

For each N = A+B we run the three-term recurrence in k
  (k+1) K_{k+1}(x) = (N-2x) K_k(x) - (N-k+1) K_{k-1}(x),   K_0 = 1, K_1 = N-2x,
for all x = A at once, modulo two large primes, and verify every modular zero exactly.
Usage: python experiments/mo-515696/claude/search.py NMIN NMAX [MINPAR]
"""
import sys
from math import comb

P1 = (1 << 61) - 1
P2 = (1 << 31) - 1


def exact(A, B, k):
    return sum((-1) ** j * comb(A, j) * comb(B, k - j) for j in range(0, min(A, k) + 1))


def run(nmin, nmax, m):
    found = []
    for N in range(nmin, nmax + 1):
        xs = list(range(m, N // 2 + 1))  # A values
        if not xs:
            continue
        kmax = (N - m) // 2
        if kmax < m:
            continue
        res = []
        for P in (P1, P2):
            prev = [1] * len(xs)
            cur = [(N - 2 * x) % P for x in xs]
            zeros = set()
            for k in range(1, kmax + 1):
                # cur = K_k
                if k >= m:
                    for i, x in enumerate(xs):
                        if x <= k and cur[i] == 0:
                            zeros.add((x, k))
                if k == kmax:
                    break
                inv = pow(k + 1, P - 2, P)
                c2 = N - k + 1
                nxt = [((N - 2 * x) * c - c2 * p) * inv % P for x, c, p in zip(xs, cur, prev)]
                prev, cur = cur, nxt
            res.append(zeros)
        for (A, k) in sorted(res[0] & res[1]):
            B = N - A
            if exact(A, B, k) == 0:
                found.append((A, B, k))
                print("ZERO", "A=", A, "B=", B, "k=", k, "N=", N, flush=True)
    return found


if __name__ == "__main__":
    nmin, nmax = int(sys.argv[1]), int(sys.argv[2])
    m = int(sys.argv[3]) if len(sys.argv) > 3 else 9
    f = run(nmin, nmax, m)
    print("done N in [%d,%d], min param %d, zeros found: %d" % (nmin, nmax, m, len(f)))
