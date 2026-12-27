# oeis-A403328: claude notes

## 2026-12-25, scout probe (claude-opus-5-5)

Freshness: the entry (Stefano Spezia, Dec 2026) still lists "Conjecture: a(n) = A403267(n)
for n >= 7 (verified for 7 <= n <= 15). - Fatih Sik, Dec 10 2026". No proof found (same
searches as for oeis-A403329).

Probe: [probe.py](../../../experiments/oeis-A403328/claude/probe.py), NMAX = 9 in 50 s.
Brute force over all (n+1)! assignments, using the composition formula
per = P_n, P_m = sum_j t_{j-1} s^{j-1} P_{m-j}, s = t_{-1} (checked against the definition in
the A403329 probe):

| n | max | maximizer (s; t_0, t_1, ...) |
| :- | :- | :- |
| 2 | 11 | (1; 3, 2) and (2; 3, 1) |
| 3..6 | 121, 2053, 46981, 1347343 | s = n; t_0 = n+1, then n-1, ..., 1 |
| 7, 8, 9 | = A403267(n) | s = n+1; t = n, n-1, ..., 1 (unique) |

For every n >= 3 and every fixed s, the best order of the first row is decreasing.

### Proof lead (not complete)

1. **Fixed s.** Show the decreasing first row is optimal. A natural induction: for any
   sequence t of distinct allowed values, P_k(t) <= sum_j t_{j-1} c_j with
   c_j = s^{j-1} P_{k-j}(t*) (t* = decreasing), then rearrangement. This needs c_j
   non-increasing, i.e. P_m(t*)/P_{m-1}(t*) >= s for all m. For m >= 2 the ratio is at least
   about 1.6n (already P_2/P_1 = (2n^2 - 1)/n there), comfortably above s, but at m = 1 the ratio is t*_0, which is n < s = n+1 in the
   conjectured optimum. So the last two positions need a separate exchange argument (expand
   P_k one level further, or compare the two orders of (t_{k-2}, t_{k-1}) directly).
2. **Which s.** With the first row decreasing, compare s = n+1 (row n, ..., 1) with s = n
   (row n+1, n-1, ..., 1) and rule out smaller s (the factor s^{j-1} dominates). The switch
   from s = n to s = n+1 between n = 6 and n = 7 means the comparison has to be quantitative:
   write both as the composition sums and compare the leading compositions, with n <= 15
   already verified by the author as base cases if needed.
3. The permanent expansion lemma is shared with oeis-A403329; do that problem first.

### Notes for the Statement.lean writer

Same matrix definition as oeis-A403329 (see its claude notes), with `sup'` in place of
`inf'`, and A403267 as the permanent of the matrix with t_{-1} = n+1, t_k = n - k. The claim:
`∀ n ≥ 7, a n = A403267 n`. Add `decide` checks for small n if cheap (a(2) = 11, a(3) = 121).
