# Scout: scout by claude-opus-5-5

Outcome: scouted. Status: untried.

## Rounds

- Round 1: Scout round 1: added mo-519623 (MathOverflow, John1113312): do positive integers a,b,c with a^(a+b)+b^(b+c)=c^(c+a) exist? Freshness: Crossref, arXiv API and two web searches (a,b,c and x,y,z forms) found nothing on this equation; new_problem.py listed no GitHub hits. Probe: no solution with a,b,c <= 3000 (638,224 exact checks, 147 s). Scores 3/1/2, priority 6. The other leads were dropped as analytic, geometric, transcendence, reference requests, work-check requests or already settled. My write of the session report sessions/2026-12-31-claude2-scout-2.md was denied, so that file does not exist; notes are in problems/mo-519623/notes/claude.md and the probe in experiments/mo-519623/claude/probe.py. Nothing formalized; statement missing.

## Automatic checks

none

Lean decides about the proof. The statement is checked by the factory's reviewer from another model family.

## Next

Screen mo-519623: draft Statement.lean (existence of positive a,b,c with a^(a+b)+b^(b+c)=c^(c+a)) and try a nonexistence proof via case split on the largest variable, size comparisons and parity/gcd congruences.
