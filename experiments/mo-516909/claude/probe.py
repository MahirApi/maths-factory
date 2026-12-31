"""Probe for mo-516909.

Question (Marco Ripa, MathOverflow 516909): is there a prime p >= 5 with
    3^(p-1) == 1 (mod p^3) ?
A prime with 3^(p-1) == 1 (mod p^2) is a base-3 Wieferich (Mirimanoff) prime;
the only known ones are 11 and 1006003, both satisfying v_p(3^(p-1)-1) = 2.
The question asks whether any prime reaches the stronger congruence mod p^3.

This probe (standard library only, deterministic) searches all primes p with
5 <= p <= LIMIT, computing e = v_p(3^(p-1) - 1) via modular exponentiation, and
reports every p with e >= 2 (Mirimanoff primes) and any with e >= 3 (a witness).
"""
import sys


def primes_upto(n):
    sieve = bytearray([1]) * (n + 1)
    sieve[0:2] = b"\x00\x00"
    i = 2
    while i * i <= n:
        if sieve[i]:
            sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
        i += 1
    return [i for i in range(n + 1) if sieve[i]]


def main():
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else 2_000_000
    mirimanoff = []
    witnesses = []
    for p in primes_upto(limit):
        if p < 5:
            continue
        # does p^2 | 3^(p-1) - 1 ?
        if pow(3, p - 1, p * p) != 1:
            continue
        mirimanoff.append(p)
        if pow(3, p - 1, p * p * p) == 1:
            witnesses.append(p)
    print(f"searched primes 5 <= p <= {limit}")
    print("Mirimanoff primes (p^2 | 3^(p-1)-1):", mirimanoff)
    print("witnesses (p^3 | 3^(p-1)-1):", witnesses)
    # record v_p exactly for each Mirimanoff prime found
    for p in mirimanoff:
        e = 0
        mod = p
        val = (pow(3, p - 1, p * p * p * p) - 1)
        # compute v_p of 3^(p-1)-1 up to 4 using successive moduli
        for k in range(1, 5):
            if pow(3, p - 1, p ** k) == 1:
                e = k
        print(f"  p={p}: v_p(3^(p-1)-1) >= {e} (checked k<=4)")


if __name__ == "__main__":
    main()
