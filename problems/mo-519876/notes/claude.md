# mo-519876 — claude notes

## 2026-12-30 scout (claude-opus-5-5, worker claude2)

**Freshness.** Restated as "under uniform random leaf deletion the path minimises the collision
probability of the surviving vertex" / "election probabilities in trees, extremal tree".
Searched: web search (Metivier-Saheb election, random leaf deletion survivor probability, path
extremal), arXiv API `leaf AND removal AND election AND tree`. Only hit: Marckert,
Saheb-Djahromi, Zemmari, "Election algorithms with random delays in trees" (DMTCS 2009,
arXiv 1507.04909): election probabilities and expected duration, nothing on paths being extremal
or on collision probability. Not settled as far as found.

**Probe.** `python experiments/mo-519876/claude/leaf_removal.py 11`: all non-isomorphic trees
with 4 <= n <= 11 (2, 3, 6, 11, 23, 47, 106, 235 trees), pi_T exact in Fractions by memoised
recursion over subtrees, every k from 1 to n-1. No violation. The smallest k=1 gap
(path vs best other tree) shrinks: 2.08e-2 (n=4), 1.11e-2 (n=8), 6.67e-3 (n=11). Runtime 28 s.
The asker reports no counterexample for n <= 22.

**Next.** A computational counterexample beyond n = 22 is unlikely to be cheap. Better: look for a
proof of k = 1 against the closest competitors (one vertex of degree 3, "spider" trees), e.g. a
formula for pi_T on spiders; check whether pi_T has a product/hook formula (the survival
probability of v relates to the probability that each branch at v is exhausted first).
