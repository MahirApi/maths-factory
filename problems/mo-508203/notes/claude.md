# mo-508203: notes (claude)

## 2026-12-31 scout round 1 (claude3, claude-opus-5-5)

**Leads triage.** Out of the 14 MathOverflow leads I kept only this one. Dropped: 508744 (rotated
squares, geometric, several parts, comments already change the conjecture), 508555 (infinite
fields), 508539 (EV >= 4^(n-1): already follows from a published corollary, the asker wants a
shorter proof), 508487 and 508029 (reference requests), 508469 (follows from the standard
unique-neighbour argument, so it's a reference request), 508401, 508375, 508230 (continuous
geometry), 508381, 508328, 508322 (vague), 508035 (analytic).

**Freshness.** I searched the fact under several phrasings:
- WebSearch for `Amdeberhan "positivity of some q-series" mathoverflow`;
- WebSearch for the q-Wallis ratio `(1-q^2)(1-q^4)/(1-q)(1-q^3)` with nonnegative coefficients and Amdeberhan;
- WebSearch for `A_m(q)+qB_m(q)` with "nonnegative Taylor coefficients";
- arXiv API `all:Amdeberhan AND all:positivity`, and `all:Wallis AND all:q-analogue AND all:positive`;
- Crossref for "nonnegative coefficients q-series quotient odd even q-double factorial".

None of these gives the claim or a counterexample. The closest hit, arXiv 2611.22720 (Merca), is
about a different series. new_problem.py listed no GitHub hits.

**Probe.** I wrote two scripts, both exact integer arithmetic using only the standard library:
- `experiments/mo-508203/claude/probe.py 300 12 60` takes about 10 s. For m=2..5 there is no
  negative coefficient up to degree 300 for any n in [m, m+60]. For m=6, 7 and 8 the hypothesis
  holds up to degree 300, but the conclusion fails: m=6, n=12 has coefficient -2 at q^41, and
  m=6, n=13 fails too. For m >= 9 the hypothesis itself fails (H_9 is -3 at q^83).
- `experiments/mo-508203/claude/hyp_period.py 6` takes about a minute and checks the hypothesis
  at every coefficient. Write H_m = A_{m+1} + q B_{m+1}. Its poles are at odd-order roots of
  unity, and they are simple except for a double pole at q=1 (from B). Let
  L = lcm(1,3,...,2m+3). Then H(1-q^L) = (polynomial of degree <= L-1) + c/(1-q), so
  H[i+L] - H[i] = c for all i >= 0. The run confirms that the difference is constant: c = 7168
  for m=6 (L=45045). The minimum over one period [0, L) is 1. So H_6 >= 0 holds for every
  coefficient.
- Witness: C_{6,12} = A_6(1-q^24)/(1-q^25) + qB_6(1-q^26)/(1-q^27) has coefficient **-2 at
  q^41**. The script prints coefficients 0..60.

**So the claim is false** (checked by computation, not yet in Lean): m=6 satisfies the
hypothesis, and n=12 fails. Amdeberhan's "case m=3" is still open: there is no failure for
n <= 63, up to degree 300.

**Lean difficulty.** Refuting the claim in Lean needs H_6 >= 0 for every coefficient of an
infinite series. Possible routes:
- the periodicity argument with L=45045, which needs heavy polynomial arithmetic;
- or a structural decomposition of A_7 + qB_7 into obviously nonnegative pieces.

The witness half (one coefficient of C_{6,12}) is a finite computation.

**Next.** Write Statement.lean over `PowerSeries ℤ` (or with coefficients given by explicit
recurrences). Then look for a cheaper certificate of H_6 >= 0, for example writing
H_6(1-q^L') as a polynomial with nonnegative coefficients for some smaller L'. Also try m=7 and
m=8 for a smaller certificate (their periods are larger, though). Then screen the m=3 case
separately if that's worthwhile.
