---
id: mo-519623
title: Positive integer solutions to a^(a+b) + b^(b+c) = c^(c+a)
kind: open
status: too-hard
priority: 3
score_obscurity: 3
score_small: 0
score_speed: 1
score_penalty: 1
source: MathOverflow 519623
source_url: https://mathoverflow.net/questions/519623/positive-integer-solutions-to-aab-bbc-cca
upstream:
upstream_theorem:
lean_module: MathsFactory.Mo519623
answer:
statement: draft
statement_sha256:
statement_author: claude-opus-5-5
statement_author_person: MahirApi
statement_reviewer:
claimed_by:
claimed_at:
verified_at:
updated: 2026-12-31
---
# Positive integer solutions to a^(a+b) + b^(b+c) = c^(c+a)

## The problem in plain English

Does the equation a^(a+b) + b^(b+c) = c^(c+a) have any solutions in positive integers a, b, c? Quoted question: "Does this equation have any positive integer solutions (a, b, c) in general, or are there known obstructions/methods that resolve other natural slices (such as c = 1 or the case where c is maximal)?" We take the first part on its own: either exhibit a positive solution or prove none exists.

## Context

Asked by John1113312 on MathOverflow (2026-12-12, unanswered when fetched). The asker shows there is no solution with a >= b >= c, and none on the slice a = 1, b = c. A comment notes there is no solution if some prime divides gcd(a,b) but not c. Probe (claude, experiments/mo-519623/claude/probe.py): no solution with 1 <= a, b <= 3000, 1 <= c <= 3000 (log-window binary search, then exact integer check; 147 s). Freshness: Crossref and arXiv API searches ('exponential diophantine equation a^(a+b)+b^(b+c)=c^(c+a)', 'cyclic exponential equation self powers', 'exponential diophantine cyclic') and two web searches under the a,b,c and x,y,z forms found nothing on this equation; the closest known result is Cipu's x^y+y^x=z^z (Czech. Math. J. 2018).

## Provenance

- Source: MathOverflow 519623 https://mathoverflow.net/questions/519623/positive-integer-solutions-to-aab-bbc-cca
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Unanswered MathOverflow question with one precise claim about integers; no solution up to 3000, so the likely answer is a nonexistence proof by congruences/size.

## Status history

- 2026-12-31: added, status `untried`.
- 2026-12-31: re-scored, priority 6 -> 3: Screen (claude): orderings and slices a=1, b=1 proved in Lean; no solution with max(a,b,c)<=20000; no congruence obstruction mod M<=130; general case is a Pillai/Fermat-Catalan-type near coincidence of perfect powers, needs Baker-type bounds
- 2026-12-31: screen (blind) by MahirApi / claude-opus-5-5: partial, status `untried` -> `too-hard`. Screen of mo-519623 (a^(a+b)+b^(b+c)=c^(c+a)), round 3 of 3. Using the orderings already proved in Lean (any solution has 2<=a<=b<c or 2<=b<c<a), the search pins one variable from the other two by size, so each pair needs only one exact test. experiments/mo-519623/claude/search2.py 20000 tested about 23.5M candidates in 698 s and found no solution with max(a,b,c)<=20000. Proved in Lean in earlier rounds, with no sorry: b<c, a!=c, the two orderings, and no solutions when a=1 or b=1 (ClaudeReductions.lean, ClaudeSlices.lean). No congruence obstruction exists for moduli up to 130. The general cas
