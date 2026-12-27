"""Probe for OEIS A401680 (claude, scout 2026-12-26).

Claim on the entry (Sajid Khan Hussain, Nov 2026), quoted exactly:
  "Replacing the condition a(k) < n-k <= 3*a(k) by 0 < n-k <= 2*a(k) gives A006949(n) for
   n >= 1 (checked for n <= 10^6; A006949 has offset 0 with a(0) = 1)."
So b(1) = 1 and, for n > 1, b(n) = #{k < n : 0 < n - k <= 2*b(k)}; the claim is
b(n) = A006949(n) for n >= 1, where A006949(0) = A006949(1) = A006949(2) = 1 and
A006949(n) = A006949(n-1-A006949(n-1)) + A006949(n-2-A006949(n-2)) for n > 2.

Also recomputes A401680 itself (multiplier 3, lower bound a(k) < n - k) against the OEIS data,
and checks the structural facts a proof would use: b is nondecreasing with steps 0 or 1, so
k + 2 b(k) is strictly increasing and the counted k form a final segment [s(n), n-1].
Runtime: a few seconds for N = 10^6 on the owner's PC.
"""
import sys

N = int(sys.argv[1]) if len(sys.argv) > 1 else 10**6

def interval_count(N, lo_mult, hi_mult, strict_lo):
    # c(1) = 1; c(n) = #{k < n : L(k) < n - k <= hi_mult*c(k)}, L = lo_mult*c(k) (or 0)
    c = [0] * (N + 2)
    diff = [0] * (N + 2 + 3 * N)
    run = 0
    for n in range(1, N + 1):
        run += diff[n]
        c[n] = 1 if n == 1 else run
        lo = n + (lo_mult * c[n] if strict_lo else 0) + 1
        hi = n + hi_mult * c[n]
        if lo <= hi:
            diff[lo] += 1
            diff[min(hi, N + 1) + 1] -= 1
    return c

A401680 = [1,0,1,1,1,2,2,1,1,3,4,3,1,1,2,5,4,4,4,3,3,3,4,5,6,7,7,8,8,7,5,3,3,4,5,5,8,10,11,10,11,
           11,10,9,9,10,8,7,7,7,8,6,6,8,9,11,13,14,15,17,17,16,17,17,18,18,18,19,18,17,15,11,10,9,9,7,6,7,8]
a = interval_count(len(A401680), 1, 3, True)
print("A401680 recomputed matches OEIS data:", a[1:len(A401680) + 1] == A401680)

b = interval_count(N, 0, 2, False)
c = [1, 1, 1] + [0] * (N - 2)
for n in range(3, N + 1):
    c[n] = c[n - 1 - c[n - 1]] + c[n - 2 - c[n - 2]]
bad = [n for n in range(1, N + 1) if b[n] != c[n]]
print(f"b(n) = A006949(n) for 1 <= n <= {N}:", not bad, bad[:10])
steps = {b[n + 1] - b[n] for n in range(1, N)}
print("steps of b:", sorted(steps))
print("first terms of b:", b[1:30])
