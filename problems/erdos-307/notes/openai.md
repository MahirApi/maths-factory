# Erdős 307 — OpenAI blind screen, 2026-12-24

## Freshness and statement

The [source](https://www.erdosproblems.com/307) denied direct access (403).
The [community database](https://raw.githubusercontent.com/teorth/erdosproblems/main/data/problems.yaml)
still says verifiable, with no proof, and the [live Lean file](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/307.lean)
labels the prime problem research open. A search for solved, proof and counterexample
found [partial claims](https://erdosproblems.ai/wiki/problems/unit_fractions/E0307)
and [recent bounds](https://aixiv.online/abs/2612.07673), no resolution.
The 1-free coprime example is a different problem. Drafted the exact upstream
existential statement, retaining all quantifiers and the rational equality.

## Round 1 — Four primes against at most 62

[Bonfioli's manuscript](https://github.com/ElVec1o/erdos307/blob/main/paper/erdos307.tex)
gives 66 total for a four-prime side (prop:four). Its account of Han Wang's
two-member comparison (prop:wangtwo) suggested the following short integer
certificate. This is informal with exact Python checks, not a Lean solution.

Write A and B for the two products, x and y for the reciprocal sums, and
J(V) for the sum of the products omitting one prime at a time. The numerator
J(V) is coprime to the product, as reduction at each prime leaves exactly one
nonzero term. Thus xy=1 forces J(P)=B, J(Q)=A and disjointness. We have
x+y >= 2, so at least 59 primes occur by summing the first 58. With |P|=4,
x<2 gives A²>AB/2>10^96. Hence g=max P exceeds 10^12.

Assume |Q|<=64. Odd P gives x<0.7 and x+y<2.1, so xy<0.98 by monotonicity
on [0,0.7]. Otherwise write P={2,p,r,g} in increasing order, d=2pr,
a=2p+2r+pr. Thus B=ag+d, y=dg/B=d/a-d²/(aB), Q avoids divisors of ad,
and |Q| is even since A is a sum of |Q| odd numbers. Bounding y by the first
allowed reciprocals excludes p>=61, and then r>3000 even if only 2,p
are excluded. For each smaller pair L=1/(a/d+10^-12) is strictly below y.

Let R be a reference set of allowed primes, M its product, J=J(R), H the
product of R minus Q, X the product of Q minus R. Then B=MX/H and
D=aHX clears d/a + s(R minus Q) - s(Q minus R), with s the reciprocal sum.
For some integer z we obtain zM - JD = d²H². Choose m>0 with b=mJ mod M
positive. The positive integer bD + m d²H² is divisible by M. Upper
bounds giving bD + m d²H² < M rule out a whole family at once. Euclid
just finds m, and checking the certificate requires no approximation theorem.

For |Q|<=62, only p=3 and r in {7,11,13,19} survive the mass test.
Each needs all 62 slots. Take R the first 62 allowed primes. If h elements
are omitted, the sum is at most S(62-h)+S(62+h)-S(62), with S the prefix
sum. Also max Q < 1/(L-S(61)). The respective h bounds are 3,6,6,4 and
max Q bounds 408,12496,2442,486. Thus H<=317^h and X<=(max Q)^h suffice.
Running `python experiments/erdos-307/openai/four.py` (0.842 s) found
certificates for all four, yielding |Q|>=64 by parity, at least 68 in total.
Next test the extra slots, where a raw bound on the largest prime fails.

## Round 2 — Four against 64

The exact computation now gives **at least 70 primes in total when one
side has four**, subject to the argument and code here. This is a special
case, not a resolution of the existence question or a claim of priority.

Run `python experiments/erdos-307/openai/sixty_four.py` with assertions on.
In 77.108 s this covered all 12 triples surviving the first reduction.
They have p=3 and r=7,11,13,19 (n=62), 29,37,41 (n=63), 47,53,61,79,83
(n=64), where n is the first index with S(n)>L and R is that initial
segment. The n=64 cases use round 1 directly. For the others set T=40000.
At most two primes exceed T, since S(61)+3/T<L. Call their count j and
let the other k=64-j primes form the core. The test S(k)+j/T>L always
forces k>=n here. For h omissions the core needs e=k-n+h extra primes.
As in round 1,
`L < S(n-h)+S(k+h)-S(n)+j/T`, decreasing in h.
H is bounded by the product of the last h primes of R. The v-th largest
extra core prime u satisfies
`L < S(n-h)+S(k+h-v)-S(n)+v/u+j/T`.
Multiply these bounds capped at T and the tail product bounds below to
bound X. For every feasible j,h, a positive-residue certificate works.

Here is the missing bound on the tail product. Write delta=d/a-s(core).
The correction d²/(aB) is less than 1/T² and less than the reciprocal
of any individual tail prime, since B divided by any one prime is at
least the product of the first 63 primes.

- One tail z. If z>10^23 then 0<delta<2/10^23. No such core passes the
  interval test described below.
- Two tails q<z. Then 0<delta<2/T+1/T². For any positive interval
  [l,u] containing delta, q>=q0=floor(1/u)+1 since delta>1/q.
  Thus q<3/l and z<2/(l-1/q0) when the denominator is positive.
  All 442,042 intervals examined had positive denominators and gave
  qz<10^55. By r in order, the counts were 49, 324129, 117549, 315.

The interval test uses w=1/max R. Start at d/a-S(n)-(k-n)w. Add costs
1/p-w for omitted primes and w-1/p for incoming primes. This is exactly
delta. Costs are nonnegative and sorted, so a branch can stop once even
the cheapest completion exceeds the budget. Round each piece down in
units 10^-70. Padding by 100 units in each direction covers every rounding
error (fewer than 100 pieces, with the endpoints of the tests exactly
representable). For two tails, pair all omission and incoming sums within
the interval by binary search. For one tail, bucket the largest incoming
index i in [start,end), using incoming primes indexed from 0. Compare the
omission sums plus cost i with sums of e-1 incoming costs at indices below
end. Permitting indices >= i in the latter only enlarges the list. The
test finds no hit even with this relaxation. No floating point comparisons,
probable-prime tests or assumed cutoff on the large primes are needed.

## Round 3 — Lean checks of the certificate argument

`lake build MathsFactory.Erdos307.OpenaiCertificate` succeeded, including
the draft statement. The helper proves that prime reciprocal sums have
the expected reduced denominator and that their product being one forces
each numerator to equal the other product. Its `solution_reference_bound`
then proves the round 1 residue inequality directly for any solution
P = S union {g}, with d the product of S and a its numerator.
`two_tail_bound` proves the round 2 interval-to-product step, using exactly
the scaled integer inequality checked in Python. These are general
necessary conditions, with no need to assume the 59- or 60-prime bounds.

Repeated the two scripts (3.418 s and 41.930 s), obtaining identical
exclusions and counts. The mass estimates, reduction to finitely many
cases, generation of intervals and their exhaustive coverage still rely
on the informal argument and Python. The full conditional bound of 70
has not been verified in Lean. `python tools/check.py erdos-307` failed as
expected because the statement is a draft and there is no full proof.
An independent reviewer should first check the draft and the coverage
argument. The certificate does not handle sets arbitrarily far from a
reference. With no route from these exclusions to a decision, I lowered
priority to 1 and recommend too-hard for the main problem.
