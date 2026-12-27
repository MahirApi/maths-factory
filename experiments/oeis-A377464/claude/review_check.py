# Statement review checks for oeis-A377464 (claude-opus-5-5, 2026-12-24).
# Usage: python experiments/oeis-A377464/claude/review_check.py <path to b075930.txt>
# (download https://oeis.org/A075930/b075930.txt first). Runtime < 1 min.
import sys
from math import comb
from itertools import combinations
bfile = sys.argv[1]
# 1. b-file of A075930 vs {m : popcount odd, >= 3}
vals = []
for line in open(bfile):
    line=line.strip()
    if not line or line.startswith('#'): continue
    n,v = line.split(); vals.append((int(n),int(v)))
assert [n for n,_ in vals] == list(range(len(vals)))
bv = [v for _,v in vals]
mx = bv[-1]
char = [m for m in range(mx+1) if bin(m).count('1')>=3 and bin(m).count('1')%2==1]
print("bfile terms", len(bv), "max", mx, "match characterization:", bv==char)
# 2. formula as in source (PARI) vs draft order vs data
data=[0,0,2,12,62,290,1292,5579,23606,98490,406862,1668689,6807704,27663441,112076057,453031502,1828018406,7366128866,29650536878,119249689265,479277846962,1925216817095,7729973578307,31025341749680,124486445913728,499362094315865]
def src(n): return sum(comb(n,i)*sum(comb(n,j)-comb(i,n-j) for j in range(i+1,n)) for i in range(0,n-1))
def draft(m):
    t=0
    for j in range(m):
        for i in range(j):
            d = comb(m,j)-comb(i,m-j)
            assert d>=0  # no truncated subtraction
            assert m-j>=1
            t += comb(m,i)*d
    return t
print("source formula == data:", [src(n) for n in range(len(data))]==data)
print("draft == source for n<200:", all(src(n)==draft(n) for n in range(200)))
# 3. brute force of name: unordered pairs of subsets with nonempty intersection, different sizes
def brute(n):
    subs=list(range(1<<n)); c=0
    for a,b in combinations(subs,2):
        if a&b and bin(a).count('1')!=bin(b).count('1'): c+=1
    return c
print("brute(name) == data n<=9:", [brute(n) for n in range(10)]==data[:10])
# 4. empirical parity on characterization range

