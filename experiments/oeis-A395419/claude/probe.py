"""OEIS A395419 vs A383268.

A395419: numbers k = x + y (x, y >= 1) such that sigma(x) + sigma(y) = 2*(x+y).
A383268: numbers k for which sigma(k - x) + sigma(k + x) = 4*k has a solution 0 <= x <= k-1.
Comment in A395419 (Michel Marcus): "It appears that the even terms are twice A383268."

The script lists both sets up to a bound and compares {even terms of A395419} with
{2m : m in A383268}.  It also checks the data shown in the entries.
Run: python experiments/oeis-A395419/claude/probe.py [K]   (default K = 4000, ~10 s)
"""
import sys

K = int(sys.argv[1]) if len(sys.argv) > 1 else 4000
L = 2 * K + 2
sigma = [0] * (L + 1)
for d in range(1, L + 1):
    for m in range(d, L + 1, d):
        sigma[m] += d

A395419 = [k for k in range(2, 2 * K + 1)
           if any(sigma[x] + sigma[k - x] == 2 * k for x in range(1, k // 2 + 1))]
A383268 = [k for k in range(1, K + 1)
           if any(sigma[k - x] + sigma[k + x] == 4 * k for x in range(0, k))]
data395419 = [12,17,23,26,30,34,37,43,51,55,56,61,66,67,69,75,77,78,79,84,87,91,93,99,100,102,106,107,108,110,111,114,115,118,122,123,127,130,132,138,142,147,151,154,155,156,157,159,164,177,178,180,183,186,187,190,198,199,202,205]
data383268 = [6,13,15,17,28,33,39,42,50,51,53,54,55,57,59,61,65,66,69,71,77,78,82,89,90,93,95,99,101,107,111,115,118,120,121,123,125,129,131,139,141,149,153,161,165,167,171,177,179,182,183,190,195,196,197,201,204,213,215]
print("A395419 data reproduced:", A395419[:len(data395419)] == data395419)
print("A383268 data reproduced:", A383268[:len(data383268)] == data383268)
even = [k for k in A395419 if k % 2 == 0]
print(f"even terms of A395419 <= {2*K} equal 2*A383268:", even == [2 * m for m in A383268],
      f"({len(even)} terms)")
