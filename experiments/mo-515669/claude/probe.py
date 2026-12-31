"""Probe for MathOverflow 515669 (A124056: does every positive integer occur?).

a_1 = 1, a_{n+1} = #{i <= n : a_i | a_n}.
Prints, at powers of 10, the least positive integer not yet seen, the number of 3s,
the max term, and the number of primes seen.
Usage: python experiments/mo-515669/claude/probe.py NTERMS
"""
import sys


def main():
    N = int(sys.argv[1])
    LIM = 1 << 22
    spf = list(range(LIM))
    i = 2
    while i * i < LIM:
        if spf[i] == i:
            for j in range(i * i, LIM, i):
                if spf[j] == j:
                    spf[j] = i
        i += 1
    cnt = [0] * LIM
    a = 1
    cnt[1] = 1
    seen_min = 2
    threes = 0
    mx = 1
    checkpoints = {10 ** e for e in range(1, 10)}
    for n in range(1, N):
        # divisors of a
        divs = [1]
        x = a
        while x > 1:
            p = spf[x]
            e = 0
            while x % p == 0:
                x //= p
                e += 1
            divs = [d * p ** k for d in divs for k in range(e + 1)]
        nxt = 0
        for d in divs:
            nxt += cnt[d]
        a = nxt
        cnt[a] += 1
        if a == 3:
            threes += 1
        if a > mx:
            mx = a
        while cnt[seen_min]:
            seen_min += 1
        if n + 1 in checkpoints:
            print("N=%d least_missing=%d threes=%d max=%d" % (n + 1, seen_min, threes, mx), flush=True)


if __name__ == "__main__":
    main()
