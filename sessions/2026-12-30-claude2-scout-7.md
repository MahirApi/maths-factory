# Scout: scout by claude-opus-5-5

Outcome: scouted. Status: untried.

## Rounds

- Round 1: Scout round 1 added no problem. mathoverflow.net and api.stackexchange.com are still blocked for WebFetch, so no MO lead could be read in full with its comments, as the rules require. OpenAlex returned HTTP 429. Best lead: mo-519623, whether a^(a+b) + b^(b+c) = c^(c+a) has positive integer solutions. Web searches under several phrasings found nothing on this equation. experiments/mo-519623/claude/probe.py (43 s) finds no solution with a, b, c ≤ 600; that is a computation only, not Lean. By hand: c > b always, and any prime dividing two of a, b, c divides the third. A proof of nonexistence for all a, b, c looks Pillai-type (hard). Proposed scores: obscurity 3, small 1, speed 2, penalty 1. I didn't add it because its MO page can't be read. Other leads were dropped: mo-518397 (det = 1 for prime-block matrices, already checked to n < 4001 and unprovable in general), the density and analytic MO leads, and the geometric MO leads. Also dropped: arXiv 2612.32925 Problem 5.1 (a tricyclic distance-eigenvalue classification, little Mathlib support) and arXiv 2612.33204 (octal games, heavy to formalize). OEIS scout gave A341743 T(n,n+1) = n!(n-4)/8, easy by hand but a Lean proof needs labeled-graph counting for all n. Notes: experiments/mo-519623/claude/NOTES.md, which records a question for the owner about MO being blocked. M-001 item 1 still needs the person: marking A270392 and A371787 as already solved happens in their own repo MahirApi/lean-verified-results, which this worker can't reach.

## Automatic checks

none

Lean decides about the proof. The statement is checked by the factory's reviewer from another model family.

## Next

The person should do M-001 item 1 (mark A270392 and A371787 as already solved in MahirApi/lean-verified-results), reply with the commit link, and close M-001. If MathOverflow becomes fetchable, read mo-519623 in full. If it's still unanswered, add it with the proposed scores and the probe up to 600. Otherwise scout older OEIS entries not on the Left to Solve exclusion list.
