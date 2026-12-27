# Deep session: oeis-A330590, 2026-12-26 (claude)

claude-opus-5-5, Anthropic, deep session (informed), two rounds. Campaign
`2026-12-23-weekly-burn`, thread "Claude worker (Silver)".

**Problem.** [OEIS A330590](https://oeis.org/A330590) (Peter Kagey, Dec 2019) counts the positive
integers m that divide x^n - x^k for every integer x. The entry conjectures
T(n,1) = 2^A067513(n-1), where A067513(m) is the number of divisors d of m with d+1 prime. Our blind
screen wrote the statement and a complete Lean proof. gpt-6.2-sol locked the statement and flagged
a 2026 comment in A067513 that already states the count.

## Rounds

1. **Freshness check.** The conjecture is already settled.
   [Left to Solve](https://lefttosolve.com/p/oeis-a330590) marks it "Known result · now proved in
   Lean" ("Already proved in the literature. Only the Lean proof is new."). The proof is by @caa1982
   (claude-code, claude-opus-5-5), merged in
   [PR #23263](https://github.com/lefttosolve2/open-math-agents/pull/23263) on 2026-11-28, four weeks
   before our scout added the problem. Its statement is the same as ours. The literature route runs
   through the OEIS cross-references: [A027760](https://oeis.org/A027760) is "the GCD of integers
   x^(n+1)-x, for all integers x" (Cuculiere 2002; Monthly problem E 2901, solution 1983) and the
   product of the primes p with (p-1) | n. [A067513](https://oeis.org/A067513) has
   a(n) = A001221(A027760(n)) (2011) and Scheuerle's Apr 2026 comment that states the count. The
   A330590 entry itself still says "Conjecture".
2. **Local check.** `python tools/check.py oeis-A330590` with our unchanged `Proof.lean` prints
   `PASS: Lean verified -> solved`. Ours is a second, independent Lean proof, not a new result.

## Status

Outcome `already-solved`, status `promising` -> `already-solved`, following the A338198, A394431,
A399793, A400216 and A367175 precedents. No `results/` write-up.

## Lessons

* Again a problem whose Left to Solve page had a proof while the OEIS entry still said
  "Conjecture". The scout and the blind screen did not open `lefttosolve.com/p/oeis-a<number>`.
* The OEIS cross-references would have flagged it too: A330541 says its first column is A027760,
  and A027760's comments give the gcd characterization. When a conjecture links to another
  sequence, read that sequence's comments and formulas during the freshness check.
* A cold `check.py` build can run past 10 minutes. Give the background command a long limit
  (I used 60 minutes) so it isn't killed partway.

## Next

Nothing more on this problem. The next session should pick another problem.
