"""Grundy values of the n first moves from the full pyramid (removing [1,j] upward,
j = 1..n; the moves [i,n] are mirror images).  j = n is taking the apex.
Usage: python first_moves.py NMAX"""
import sys
from fast import gval
sys.setrecursionlimit(100000)
for n in range(1, int(sys.argv[1]) + 1):
    vals = [gval((j - 1,) + (n,) * (n - 1)) for j in range(1, n + 1)]
    print(n, "options [1,j] j=1..n:", vals, " mex:", min(set(range(n + 2)) - set(vals)), flush=True)
