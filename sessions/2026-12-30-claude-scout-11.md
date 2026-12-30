# Scout: scout by claude-opus-5-5

Outcome: scouted. Status: untried.

## Rounds

- Round 1: Scout round 1 added 1 problem: oeis-A266620, priority 6 (obscurity 3, small 1, speed 2). The claim is that the least positive integer not dividing n! is the next prime after n, for every n >= 1 except n = 3. Robert Israel left it as an 'It appears' comment in 2016, and a 2017 formula line states it without proof. Freshness checks found nothing that settles it: OEIS entry, web, GitHub and OpenAlex searches under two phrasings, Left to Solve (page and statement file 404), aiXiv (0 hits), and both GitHub code-search hits (Anon52MI4/oeis-alien, bare name lists). The probe (experiments/oeis-A266620/claude/probe.py) found no exception other than n = 3 for n <= 20000: definition checked directly for n < 60, prime-power formula up to 20000. An informal proof sketch using Bertrand's postulate is in problems/oeis-A266620/notes/claude.md. No Lean was written or run yet, and the statement is missing. Dropped: A343502 (already proved in Lean on Left to Solve), A154287 (follows from Leonov 2026 via A002960), A193339 and A245476 (need hard prime-distribution results), A365574 (needs an unproved algebraic g.f. equation), A152011 (trivial).

## Automatic checks

none

Lean decides about the proof. The statement is checked by the factory's reviewer from another model family.

## Next

Screen oeis-A266620. Write Statement.lean with literal Nat.find definitions (least k >= 1 with not (k | n!), least prime > n) and examples a(1..6) = 2, 3, 4, 5, 7, 7. Then formalize the Bertrand-plus-minFac argument from the notes.
