# Erdős 677 · OpenAI

## 2026-12-24 · blind screen · gpt-6.3-astra

### Round 1 — check the source and search for a collision

The [source](https://www.erdosproblems.com/677) refused direct access (HTTP 403).
The [Erdős database](https://raw.githubusercontent.com/teorth/erdosproblems/main/data/problems.yaml)
lists #677 as falsifiable, last update 2026-10-26, with no formal solution.
The [upstream theorem](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/677.lean)
remains research open. Searches for a solution, proof or counterexample found
[partial results](https://aixiv.online/problems/erdos-677), including
[claims for lengths five and six](https://aixiv.online/abs/2612.03214)
and [Kapre's separation estimates](https://hexagonmath.org/pdf/2612.05245).
I found no resolution for arbitrary k. I did not verify those preprints.
Drafted the upstream quantifiers and the [exact interval definition](https://github.com/google-deepmind/formal-conjectures/blob/74ceaac/FormalConjecturesForMathlib/Algebra/GCDMonoid/Finset.lean)
in Statement.lean. It builds, pending independent review.

Ran `python experiments/erdos-677/openai/blocks.py` (162.46 s).
No equal LCMs for **all** 0 ≤ n, 1 ≤ k, n+k ≤ m, m+k ≤ 1,000,000.
A later prime would exceed every earlier term, so it cannot divide their LCM.
The longest prime-free run was 113. For each length the code retained the
latest start for each LCM among 10,019,243 eligible later blocks in total,
then compared every possible earlier block. The latest start maximizes separation,
so an overlapping match cannot mask a disjoint one. This is a bounded computation.
Lean verified the prime exclusion in `ne_of_later_prime` (file OpenaiGap.lean,
namespace MathsFactory.Erdos677).

### Round 2 — a criterion using the gap alone

Write d = m−n ≥ k. For 0 ≤ t < k, pair x = n+k−t with y = m+1+t.
Let G(t) = M(d−k+t,k), the LCM of the k positive differences between y
and the earlier block. These are also the differences between x and the
later block. Equality holds iff **both x and y divide G(t), for every t**.

Lean checked this equivalence as `gap_iff` in OpenaiGap.lean.
Indeed a divisor a of an interval LCM L divides any common multiple B of
the gcds gcd(a,z) as z runs through the interval. If L = ca, then z divides
gcd(ca,cz) = c gcd(a,z), so L divides cB and one cancels c. Apply this in
both directions, since subtracting z from a (or a from z) preserves the gcd.
As a consequence xy divides (d−k+1+2t) G(t) by subtracting xG(t) from
yG(t). For fixed d,k even one pair therefore bounds both starts.

The independent cross-check `python experiments/erdos-677/openai/pairs.py`
took 30.44 s for all 18,044,950 disjoint triples with m+k ≤ 600. The pair
test agreed throughout with direct LCM comparison. Checking just a few pairs
is insufficient. With (n,m,k) = (100,293,59), the first 13 pairs pass before
the test fails. The next idea is to combine the divisibilities for a consecutive
group of pairs so that a large gap can be checked without iterating over starts.

### Round 3 — all starts for a fixed gap

The union of the first s difference intervals (1 ≤ s ≤ k) is the block
d−k+1 through d+s−1. Its LCM is a common multiple of m+1 through m+s.
For any common multiple L of s consecutive positive integers, their product
divides (s−1)! L. Induct on s. For the step, multiply the two shorter
divisibilities by the missing endpoints, then subtract. Their difference
introduces the required next factorial factor. After cancelling (s−1)!,

    s * binom(m+s,s) divides M(d−k,k+s−1).

In particular put s=k and G=M(d−k,2k−1). The left side grows strictly
with the endpoint e=m+k, whereas G is fixed. This gives a finite search
for each gap, with k running from 1 to d. The round 2 sync accidentally
omitted the criterion when appending its corollary. Restored it in this round
and corrected the corollary. `lake build MathsFactory.Erdos677.OpenaiChoose`
succeeded including OpenaiGap. Lean checked `gap_iff`, `gap_pair_dvd`,
`gap_choose_dvd` (s=r+1), `full_gap_dvd` and `gap_cutoff`.

For d ≤ 4096, each G divides lcm(1,...,8191). For each k the least possible
divisor beyond B = 1,000,000 is k binom(B+1,k). Comparing with the universal
LCM eliminates all k > 1038. For the rest the code grows the interval
symmetrically around d and recomputes G incrementally. Whenever G is large
enough, enumerate every possible positive integer q = G / (k binom(e,k))
up to floor(G / (k binom(B+1,k))). Keep only q dividing G/k. Find e by
integer binary search on binom(e,k), checking actual LCMs if a hit occurs.

Ran `python -B experiments/erdos-677/openai/gaps.py`. The direct scan
repeated round 1 in 194.65 s. The tail took 203.06 s. There were 14,598
surviving (d,k) pairs, 59,666,607 possible q values and 4,729,759 divisors,
with **no** binomial hit. Thus the computation excludes **all d ≤ 4096,
without a bound on n or m**, as well as all m+k ≤ 1,000,000 without a gap
restriction. Only the reduction is Lean-verified. No novelty claim for
these ranges. `python tools/check.py erdos-677` reports that the statement
is a draft and Proof.lean is missing. There is no general solution here.

Status recommendation: stuck, priority 3. The bound depends on d with no
upper limit on d. After independent statement review, try relating the
complementary quotients for consecutive s. For G_s=M(d−k,k+s−1) and
q_s=G_s/(s binom(m+s,s)), integrality forces
(m+s+1) q_{s+1} = s (G_{s+1}/G_s) q_s.
The extra factor G_{s+1}/G_s divides d+s. A uniform contradiction would
need to exploit the constraints for many s together.
