"""Probe for A401106's question: does every odd composite c have an odd composite d != c with c + d a power of 2?
Also checks the proof's explicit construction: d = 2^(m+p-1) - c, where 2^m >= c + 3 and p is the least prime factor of 2^m - c."""
import time
t0 = time.time()
N = 10**6
L = 1 << 22
spf = list(range(L + 1))
for i in range(2, int(L ** .5) + 1):
    if spf[i] == i:
        for j in range(i * i, L + 1, i):
            if spf[j] == j: spf[j] = i
def composite(n):
    if n < 4: return False
    if n <= L: return spf[n] != n
    for q in range(2, int(n ** .5) + 1):
        if n % q == 0: return True
        if q > 10**4: break
    return None  # unknown (not needed here)
worst = (0, 0)
for c in range(9, N + 1, 2):
    if spf[c] == c: continue
    m = c.bit_length()
    while True:
        d = (1 << m) - c
        if d != c and composite(d): break
        m += 1
    if m - c.bit_length() > worst[0]: worst = (m - c.bit_length(), c)
    # the proof's construction
    m0 = (c + 3).bit_length() - (1 if (c + 3) & (c + 2) == 0 else 0)
    m0 = max(m0, 1)
    while (1 << m0) < c + 3: m0 += 1
    r = (1 << m0) - c
    p = spf[r] if r <= L else None
    D = (1 << (m0 + p - 1)) - c
    assert D % p == 0 and D > p and D % 2 == 1 and D != c, c
print("all odd composites c <=", N, "have a partner; max extra exponent", worst)
print("construction verified for all c <=", N, "time", round(time.time() - t0, 1), "s")
