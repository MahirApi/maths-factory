# OEIS A401119 — OpenAI

## 2026-12-24, gpt-6.3-astra, blind screen

### Round 1 — reconstruct the sequence

The [OEIS entry](https://oeis.org/A401119) still calls the formula a
conjecture and gives terms at indices 3 through 21. Searches for a proof,
solution or counterexample found no resolution. [Left to Solve](https://lefttosolve.com/p/oeis-a401119)
also lists the problem as open. This is an OEIS problem with no upstream file
or Erdős number. The Erdős website search was blocked by robots.txt.
[Kölsch, Table 2](https://arxiv.org/pdf/2003.12794#page=2) lists known
families up to inversion and doubling. It does not assert exhaustiveness.

The draft uses the actual Galois field, counts the solution set for each
nonzero step and target, and requires an attained maximum of four. For each
unit d in [1, 2^n - 2], the orbit is the set of its n successive rotations
starting with d. This is the whole orbit since 2^n is 1 modulo 2^n - 1.
The outer finite-set image removes repeats. The example checks cover only
the counting stage, using the first four rows' qualifying exponents as input.

Ran `python experiments/oeis-A401119/openai/count.py` in 12.26 s. Exhaustive
counts at n = 3 through 16 were 0, 1, 0, 3, 2, 1, 2, 13, 8, 3, 2, 13, 0, 1.
All agree with OEIS, including the three in-range even indices 12, 14, 16.
For n = 3 through 7 a second calculation using all nonzero steps and all
units agreed on the entire qualifying exponent sets.

The fast calculation puts x = u y and divides the target by u^d, so step
one suffices. Doubling d squares each output, preserving multiplicities.
The pairs {x, x+1} partition the field and have equal outputs. Count pairs,
requiring a maximum of exactly two. Field arithmetic uses a polynomial
whose residue X has order 2^n - 1, checked using every prime factor of that
order. These are finite computations, not a proof of the conjecture.

### Round 2 — sieve in a quadratic extension and extend the even terms

Let n = 2m, q = 2^m. Work first with just the pairs {x,x+1} preserved
by raising to q. There are two disjoint kinds, x^q = x and x^q = x+1,
each with q/2 pairs. Both give outputs b in the subfield. Each b may occur
for at most two pairs. This only gives a necessary condition.

Write e = d mod (q-1), f = d mod (q+1). The two moduli are coprime.
Each e is a unit, so its doubling period is m (no smaller positive k
has 2^k - 1 divisible by q-1). Choose the least e in its orbit. The
remaining symmetry d ↦ qd fixes e and negates f, so 1 ≤ f ≤ q/2 suffices.
All subfield pairs depend only on e. Early rejection there must allow
maximum *less* than four, in particular when m is odd.

For the second kind choose z of order q+1. The ratio (x+1)/x has norm
one and is not 1. Conversely x = 1/(1+z^i), 1 ≤ i ≤ q, has x^q = x+1.
Changing the sign of i exchanges the pair. Write R_i = z^i + z^(-i).
Then x(x+1) = 1/R_i, and for b = x^d + (x+1)^d,

    b² = (x(x+1))^d ((x/(x+1))^d + ((x+1)/x)^d) = R_(if) / R_i^e.

Thus the entire sieve uses only GF(q). The recurrence for R in trace.py
checks the first positive zero is q+1. Squaring b is bijective, and
doubling i squares b. Each cycle of input pairs therefore visits all
members of one output cycle equally often. We subtract its length from
the total capacity of that output cycle, rejecting on a negative balance.
The initial implementation double-counted i and -i when starting a cycle.
The n = 6 test caught this. The corrected loop starts only in 1..q/2.

- `python experiments/oeis-A401119/openai/trace.py` (1.22 s) checked even
  n = 4..24. At n ≤ 16 a separate enumeration in the full field matched
  **every** surviving leader, before the final test.
- `python experiments/oeis-A401119/openai/extend.py` (90.14 s) checked all
  remaining candidates on the full field with step one. Even n = 4..24
  gave 1, 3, 1, 13, 3, 13, 1, 13, 3, 21, 1. This also matched the
  unsieved calculation at every even n ≤ 16. No counterexample through 24.

At 22, 21142 orbits passed the subfield part, 267 passed both parts, and
21 passed the full test. Their least representatives were
5, 13, 17, 65, 241, 257, 1025, 3277, 4033, 5119, 16639, 49981, 87019,
246739, 322639, 699733, 709813, 734419, 740173, 838861, 2097151.
At 24, 5760 passed the subfield part. Only 61423, 1044223 and 8388607
passed both parts, and only 8388607 passed the full test. These two
computed counts go beyond the [source table](https://oeis.org/A401119)
seen during the session. No claim of priority or Lean verification.

### Round 3 — the inversion orbit and a common lower bound

Lean built `MathsFactory.OeisA401119.Statement` and
`MathsFactory.OeisA401119.OpenaiInverse` successfully. The latter proves
the following partial results against the draft.

- `four_at_one` gives at least four solutions for step and target 1 whenever
  the binary field has size Q with 3 dividing Q-1 and d is a positive unit
  modulo Q-1. In the four-element subfield, 0 and 1 work, and a nontrivial
  cube root w and w+1 work since w^d is again a nontrivial cube root.
- `inverse_bound` shows that inversion, with 0 mapped to 0, gives at most
  four solutions at any nonzero step. Away from 0 and -u the equation
  becomes v*x*(x+u) = u. If there is one such root x, then v is nonzero
  and the only possible other root is -x-u.
- `inverse_four` and `one_le_a` combine these facts for d = 2^n - 2 and
  prove 1 ≤ a(n) for all positive even n. This is the lower bound required
  by the whole n = 0 mod 8 branch. The inversion family is already in
  [Table 2](https://arxiv.org/pdf/2003.12794#page=2).

The project checker failed as expected because the statement awaits
independent review and there is no final proof. Nothing here bounds the
number of *other* orbits uniformly in n. At n = 24 even the two-part sieve
left two extra orbits. Further computation alone cannot prove exhaustiveness.
I recommend too-hard for this short-session format, priority 3. A focused
next question is what additional constraint on pairs with x^q + x outside
{0,1} rules out both extra orbits at 24 and can generalize to multiples of 8.
