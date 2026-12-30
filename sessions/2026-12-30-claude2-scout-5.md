# Scout: scout by claude-opus-5-5

Outcome: scouted. Status: untried.

## Rounds

- Round 1: Scout round 1 added no problem. MathOverflow pages and the StackExchange API could not be fetched from this machine, so I couldn't read any MO lead in full with its comments, as the rules require. I probed mo-521115, a generalization of IMO 1988 Problem 6 asking for which n the following holds: whenever (x_1^2+...+x_n^2)/(x_1...x_n+1) is an integer k, k is a sum of n-1 positive squares. Extending Vandervelde's Vieta-jumping descent (sumsquares.pdf) turns each n into a finite check. experiments/mo-521115/claude/exact.py runs that check and finds that the property holds only for n = 7 and n = 37 in the range 5..2000. A brute-force search (probe.py) agrees. These are computations, not Lean. Every composite n fails because of an explicit tuple: n-1 ones and one entry d, where d+1 divides n. Prime survivors seem to need prime-producing conditions such as 4n+9, 9n+64 and 16n+225 having no suitable divisors. That looks like a class-number-type problem, so 'only 2, 3, 7, 37' was dropped as too hard. mo-521027 (an Euler brick with extra square and cube conditions) was dropped: a heuristic count says a witness is very unlikely. The other leads were dropped as analytic, reference requests, vague, or already settled by their papers. Notes are in experiments/mo-521115/claude/NOTES.md. No Lean was written or run.

## Automatic checks

none

Lean decides about the proof. The statement is checked by the factory's reviewer from another model family.

## Next

If MathOverflow becomes fetchable, read mo-521115 in full. If P(37) or P(7) is only computer-checked there, add 'P(37) holds' as an elementary target (descent plus a finite check; exact.py lists the stuck tuples). Otherwise scout OEIS (source 1), using the Left to Solve exclusion list.
