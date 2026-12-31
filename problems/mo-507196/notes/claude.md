# mo-507196: claude notes

## 2026-12-31 scout (claude-opus-5-5, worker claude3), round 1

**Lead.** MathOverflow 507196 (Marcel K. Goh, 2026-01-19), "Which (if any) of these sumset
inequalities hold?". Statements 3, 3', 3'' were refuted by Fedor Petrov in comments. Statements 1
and 2 got no comment and no answer at fetch time. This problem takes Statement 2 by itself:
for all finite A, B ⊂ ℝ, |(A+B)·A| ≥ |B·A|. (It implies Statement 1 via B = hA.)

**Freshness (searched the fact, not the question id):**
- WebSearch: `"(A+B)A" sumset product set inequality |(A+B)·A| ≥ |A·B| finite sets reals`.
  Hits were the Balog-type bound |A(A+A)| ≫ |A|^{3/2+c}, Chang's "Sum and product of different sets"
  and Hart–Niziolek. None of them compares |A(A+B)| with |AB|.
- WebSearch: the question title plus "mathoverflow". Only general sumset papers came back.
- arXiv API: `all:sumset AND all:product AND all:"A(A+A)"`, and also `all:"A(A+B)"`. Nothing relevant.
- Crossref: `product set of sumset A(A+A) lower bound monotone`. Nothing relevant.
- `tools/new_problem.py` reported no GitHub hits.

**Probe (scripts in experiments/mo-507196/claude/, all ran in seconds):**
- `probe.py 6`: tested Statement 2 on all integer sets A, B ⊂ [-6,6] with |A|, |B| ≤ 3, and
  Statement 1 on all A ⊂ [-6,6] with |A| ≤ 4 and h ≤ 3. 0 failures.
- `probe2.py 4 3 200000`: used the rational grid {p/q : |p| ≤ 4, q ≤ 3} (19 points). It checked
  every |A| = 2, |B| ≤ 3 case, plus 200000 random pairs (|A| ≤ 4, |B| ≤ 6, seed 507196). 0 failures.
- `probe3.py`: tried A = {1,t} and {1,t,t²} (t = p/q, |p| ≤ 6, q ≤ 4), with B an AP (various
  differences, including t−1) or a GP with ratio t, length ≤ 7. 0 failures. The smallest margin
  is 0, e.g. A = {1, 1/4}, B = AP from −3/2 with difference −3/4 and length 6, so equality happens.

**Thoughts.** For A = {1,t}, (A+B)A = U ∪ tU with U = B + {1,t}, and BA = B ∪ tB. Since
|U| ≥ |B| + 1, a counterexample needs U to overlap tU much more than B overlaps tB. That
suggests looking at sets that are nearly geometric in one place and nearly arithmetic in
another. A = {−1, 1} cannot give a counterexample: there (A+B)A = S ∪ −S with S = B ± 1.

**Next.** In a screen: run a hill-climbing search over larger sets (|B| up to 10, A = {1,t}),
scored by the margin. Also try A containing 0, or of mixed sign. Look for an injection proof
when A ⊂ (0,∞), for example by ordering both sets by the largest element of A. If a
counterexample turns up, it is easy to check in Lean with `decide` over ℚ-valued Finsets.
