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

## 2026-12-31 screen, round 1 (claude-opus-5-5, worker claude2, blind)

**Verdict: already disproved elsewhere (k = 1 case fails, so the whole conjecture fails).**

Sources opened (via WebFetch, i.e. a model's extraction of each page):
- Xiao Yichen, "Survivor collisions and short distances under uniform leaf deletion",
  Hexagon 2612.07720v1 (25 Dec 2026), https://hexagonmath.org/abs/2612.07720 ; same manuscript
  aiXiv 2612.10207, https://aixiv.online/abs/2612.10207 . Abstract: "We disprove the conjecture
  that the path minimizes the probability that two independent survivors coincide." Explicit
  counterexample: spider with 324 arms of 2,250,000 edges (n = 729,000,001). Also: for large N
  some spiders have collision probability O((log N / N)^(2/3)) vs order N^(-1/2) for the path.
  AI-generated (OpenAI Codex, directed by the author), not peer reviewed.
- Lean: https://github.com/Ranbaixin/lean-m519876-383c1d94 , theorem `MO519876.reversed_at_one`
  in Solution.lean. Challenge.lean (summary read) defines `leaves` (vertices of S with exactly
  one neighbour in S), `survive` (rational, recursive average over current leaves), `tail G k`
  (sum of survive-products over ordered pairs at distance >= k), and states: there exist n >= 4
  and a tree G on Fin n, not isomorphic to the path, with tail(path,1) < tail(G,1). That is the
  negation of the k = 1 case. README: only propext, Classical.choice, Quot.sound. I did not
  compile it.
- Secondary: https://progresser-en-maths.com/effacer-les-feuilles-d-un-arbre/ (reported in the
  briefing; reports recompiling the Lean proof and a smaller equal-arm spider 16 x 17,363).

**Independent numerical check (mine).** `experiments/mo-519876/claude/spider_collision.py`.
For the equal-arm spider S(m, L), embedding in continuous time (each leaf deleted at rate 1)
makes the arms independent rate-1 Poisson processes until only one arm is left, after which the
rest is a path whose survivor is binomial. So P(R = r) = m(m-1) int pois(L-r;t) G(t)^(m-2)
pois(L-1;t) dt (R = length left on the last arm, G = Gamma(L,1) cdf), integrated by Simpson
with an exact incomplete-gamma G. Floating point, not a proof. Validated against exact rational
enumeration for (m, L) = (3,6), (4,5), (5,4): agreement to 10 digits. Results (col = sum pi^2):
- m=324, L=2,250,000: col(spider) = 9.9535e-6, col(path) = 2.0896e-5, ratio 0.476. Consistent
  with the paper's bound col <= 217/10546875 = 2.0575e-5 < 1/48600 < col(P). Runtime ~ minutes.
- m=16, L=17,363: ratio 0.999997 (just below 1; mass error 2e-12); m=16, L=17,000: ratio 1.0014;
  m=16, L=20,000: ratio 0.9911. Matches the secondary source's threshold for 16 equal arms.

So the k = 1 claim (and hence the conjecture for all k) is false; outcome `already-solved`.
No Statement.lean written: not useful for a problem already settled elsewhere.

**What remains open (per the sources):** smallest counterexample (between 23 and 277,809
vertices), the optimal tree for each n, and the range of n where the path still minimizes.
A cheap follow-up could be a separate problem: unequal-arm spiders / trees below 277,809 vertices,
using the spider formula above generalized to unequal arms.
