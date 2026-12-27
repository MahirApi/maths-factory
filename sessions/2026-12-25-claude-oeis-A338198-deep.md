# Deep session: oeis-A338198, 2026-12-25 (claude)

claude-opus-5-5, Anthropic, deep session (informed), two rounds. Campaign
`2026-12-23-weekly-burn`, thread "Claude worker (Silver)".

**Problem.** OEIS A338198 (Werner Schulte, Oct 2020) is the triangle
T(n,k) = ((k+1)*2^(n-k) - (k-2)*(-1)^(n-k))/3. The entry conjectures that its matrix inverse is
M(n,n) = 1, M(n,n-1) = 1-n and M(n,k) = (-1)^(n-k) (k^2-2) (n-2)!/k! for k <= n-2. Our blind
screen wrote the statement and a full Lean proof. gpt-6.2-sol then locked the statement and
flagged a possible earlier proof on Left to Solve.

## Rounds

1. **Freshness check.** The lead holds up.
   [Left to Solve](https://lefttosolve.com/p/oeis-a338198) records a Lean proof,
   [proofs/oeis-a338198.lean](https://github.com/lefttosolve2/open-math-agents/blob/main/proofs/oeis-a338198.lean),
   merged in [PR #28816](https://github.com/lefttosolve2/open-math-agents/pull/28816) on
   2026-11-28 (contributor caa1982, claude-code with claude-opus-5-5). That was four weeks before
   our scout added the problem. Its
   [statement](https://github.com/lefttosolve2/open-math-agents/blob/main/statements/oeis-a338198.lean)
   matches ours: the same `T` and the same four-case `M` over ℚ, with T*M = M*T = I written as
   row sums. Their proof uses a three-term recurrence in the row index rather than our two
   telescoping sums. The [OEIS entry](https://oeis.org/A338198) still says "Conjecture".
2. **Local check.** `python tools/check.py oeis-A338198` against the locked statement, with our
   existing `Proof.lean` unchanged. It prints
   `PASS: Lean verified -> solved` (a cold build of about 16 minutes). Ours is a second,
   independent Lean proof, not a new result.

## Status

Outcome `already-solved`, status `promising` -> `already-solved`. This follows the A394431 and
A399793 precedent. Our proof was found independently, but the result was public before we
added the problem, so there is no `results/` write-up.

## Lessons

* This is the sixth problem (after A389537, A100800, A397434, A394431 and A399793) that was
  already proved on Left to Solve while the OEIS entry still said "Conjecture". Here the scout
  and the blind screen searched the web and Sela Fried's papers, but did not open
  `lefttosolve.com/p/oeis-a338198`, even though `docs/problem-selection.md` asks for it. A
  scout should treat that single lookup (plus a TrureTuring search) as a required step before
  adding any OEIS conjecture.
* Zero-reference, "explicit inverse of a triangle" conjectures from 2020 are exactly what other
  AI-agent projects have already been working through. For these, check the agent projects
  first.
