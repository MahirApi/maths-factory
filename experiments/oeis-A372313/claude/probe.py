"""Probe for OEIS A372313 (claude, 2026-12-25).

A372313: table A(n,1) = 2n-1, A(n,k) = A372289(A(n,k-1) + A(n,1)) for k > 1, where
A372289(m) = m*2^e + (4^e - 1)/3 and e = v_2(m).
Conjecture: if A(n,1) == 33 (mod 100), every term of row n is == 33 (mod 100).

Run: python experiments/oeis-A372313/claude/probe.py   (about 1 s)
"""

def v2(m):
    return (m & -m).bit_length() - 1

def f(m):  # A372289
    e = v2(m)
    return m * 2**e + (4**e - 1) // 3

def A(n, k):
    c = 2 * n - 1
    x = c
    for _ in range(k - 1):
        x = f(x + c)
    return x

# 1. Check against the OEIS data (antidiagonals read A(1,1), A(1,2), A(2,1), A(1,3), ...).
DATA = [1, 5, 3, 13, 13, 5, 29, 341, 21, 7, 61, 2773, 53, 29, 9, 125, 22229, 117, 149, 37, 11,
        253, 177877, 245, 629, 93, 45, 13, 509, 1423061, 501, 2549, 205, 469, 53, 15, 1021,
        11384533, 1013, 10229, 429, 15701, 133, 61, 17, 2045, 91076309, 2037, 40949, 877,
        503125, 293, 309, 69, 19]
got = []
d = 1
while len(got) < len(DATA):
    for n in range(1, d + 1):  # antidiagonal d: A(1,d), A(2,d-1), ..., A(d,1)
        got.append(A(n, d + 1 - n))
    d += 1
print("matches the OEIS data:", got[:len(DATA)] == DATA)

# 2. Rows with A(n,1) == 33 (mod 100), i.e. n == 17 (mod 50).
bad = 0
rows = 0
for n in range(17, 50001, 50):
    rows += 1
    c = 2 * n - 1
    x = c
    for k in range(2, 201):
        s = x + c
        assert s % 4 == 2  # so e = 1 and f(s) = 2*s + 1
        x = f(s)
        if x % 100 != 33:
            bad += 1
            print("counterexample", n, k, x)
            break
print(f"rows checked: {rows} (n <= 50000), columns k <= 200, violations: {bad}")

# 3. Which residues r (mod 100) are preserved? Need x == c == r: x + c == 2r (mod 100);
# f(x+c) = 2(x+c)+1 when 2r == 2 (mod 4), and then 4r + 1 == r (mod 100) iff 3r == 99.
print("residues r mod 100 with r odd and 4r+1 == r (mod 100):",
      [r for r in range(100) if r % 2 == 1 and (4 * r + 1) % 100 == r])
