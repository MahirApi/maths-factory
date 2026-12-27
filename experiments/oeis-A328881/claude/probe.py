"""Probe for OEIS A328881 (claude, 2026-12-25).

A328881: a(n+3) = 2^n - a(n), with a(0) = a(2) = 1, a(1) = 0.
Conjecture (J.-F. Alcover, Nov 2019): when a(n) is odd, a(n) is never a multiple of 5.

Run: python experiments/oeis-A328881/claude/probe.py   (about 1 s)
"""
N = 20000
a = [1, 0, 1]
for n in range(N):
    a.append(2**n - a[n])

DATA = [1, 0, 1, 0, 2, 3, 8, 14, 29, 56, 114, 227, 456, 910, 1821, 3640, 7282, 14563, 29128,
        58254, 116509, 233016, 466034, 932067, 1864136, 3728270, 7456541, 14913080, 29826162,
        59652323, 119304648, 238609294, 477218589, 954437176, 1908874354, 3817748707]
print("matches the OEIS data:", a[:len(DATA)] == DATA)
print("all terms nonnegative:", all(x >= 0 for x in a))

bad = [n for n in range(len(a)) if a[n] % 2 == 1 and a[n] % 5 == 0]
print(f"n <= {len(a)-1}: odd multiples of 5: {bad[:10]} (count {len(bad)})")

# Key fact: a(n+12) - a(n) = 455*2^n (formula in the entry); 455 = 5*7*13, so for n >= 1
# the difference is a multiple of 10, and a(n) mod 10 has period 12 from n = 1 on.
print("a(n+12)-a(n) == 455*2^n for all n checked:",
      all(a[n + 12] - a[n] == 455 * 2**n for n in range(len(a) - 12)))
res = [x % 10 for x in a[:25]]
print("a(n) mod 10, n = 0..24:", res)
print("period 12 from n = 1:", all(a[n] % 10 == a[n + 12] % 10 for n in range(1, len(a) - 12)))
print("residue classes mod 10 hit for n >= 1:", sorted(set(x % 10 for x in a[1:])))
