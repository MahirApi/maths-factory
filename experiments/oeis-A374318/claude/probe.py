"""Probe for OEIS A374318: b_n(n+1) = 0; for k = n..1, b_n(k) = b_n(k+1) - k if
b_n(k+1) >= k, else b_n(k+1) + k; a(n) = b_n(1).
Entry: "Apparently, the sequence only contains 0's, 1's and 2's."
       "Empirically, a(n) = 1 iff n belongs to A042963" (n == 1 or 2 mod 4).

Checks for 0 <= n <= NMAX: the data, both claims, and the invariant used in the claude
notes: b_n(k) <= 2k - 1 for 2 <= k <= n.  Runtime: about 3 s.
"""
NMAX = 4000
OEIS = [0, 1, 1, 0, 2, 1, 1, 2, 0, 1, 1, 2, 0, 1, 1, 2, 2, 1, 1, 0, 2, 1, 1, 0, 2, 1, 1, 0, 2,
        1, 1, 0, 2, 1, 1, 0, 2, 1, 1, 0, 2, 1, 1, 2, 2, 1, 1, 2, 2, 1, 1, 2, 0, 1, 1, 2, 0, 1,
        1, 2, 0, 1, 1, 2, 0, 1, 1, 2, 0, 1, 1, 2, 0, 1, 1, 2, 0, 1, 1, 2, 0, 1, 1, 2, 0, 1, 1]

vals = []
for n in range(NMAX + 1):
    b = 0
    for k in range(n, 0, -1):
        b = b - k if b >= k else b + k
        if k >= 2:
            assert b <= 2 * k - 1, (n, k, b)
    vals.append(b)
assert vals[:len(OEIS)] == OEIS
assert all(v in (0, 1, 2) for v in vals)
assert all((v == 1) == (n % 4 in (1, 2)) for n, v in enumerate(vals))
print("checked 0 <= n <= %d: data, values in {0,1,2}, a(n)=1 iff n%%4 in {1,2}, invariant" % NMAX)
print("counts:", {v: vals.count(v) for v in (0, 1, 2)})
