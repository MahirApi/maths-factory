# A397434 screening, 2026-12-24

## Round 1 — Check whether the published result covers the OEIS sequence

The [OEIS entry](https://oeis.org/A397434) starts at n = 1. Its program
uses t = (n + 1) // 2 and counts all C(n,d) monomials of positive degree d
when the sum of C(d,j) over 0 ≤ j < t is odd. The indexed entry labels the
adjacent equality a conjecture and reports tests through n = 998.

[Left to Solve](https://lefttosolve.com/p/oeis-a397434) records a checked
Lean proof dated 2026-11-28 for every n ≥ 1, with both directions of the
modulo-four condition. It links to [the proof submission](https://github.com/lefttosolve2/open-math-agents/pull/35805).

I also compared the OEIS program with the
[trureturing Lean source at c651e7a](https://github.com/the-omega-institute/trureturing/blob/c651e7a5a352bdb585a6a5ee1706da69b95038f7/D5/S3/ArithSums/A397434ThresholdAnf.lean).
Its main theorem `a_eq_succ_iff_mod_four` uses a reduced coefficient.
For positive t and d, `lower_choose_sum_mod_two` identifies the OEIS
parity test with C(d−1,t−1) modulo 2, precisely the bit used in the count.
The threshold is positive for n ≥ 1, so degree zero contributes nothing.
The binomial weights, threshold, index range and equivalence all agree.
The source itself distinguishes this count from a full formal derivation
of the coefficients from a Boolean function.

This is an OEIS problem with no linked Erdős number or formal-conjectures
upstream. The Erdős site blocked the search. The two external records
settle the freshness check. Stop as `already-solved` with no local proof
or checker run.
