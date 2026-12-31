---
id: mo-519876
title: Does the path minimize the collision probability of the survivor of random leaf removal?
kind: open
status: already-solved
priority: 4
score_obscurity: 3
score_small: 1
score_speed: 1
score_penalty: 1
source: MathOverflow 519876
source_url: https://mathoverflow.net/questions/519876/does-the-path-minimize-the-collision-probability-of-the-survivor-under-random-le
upstream:
upstream_theorem:
lean_module: MathsFactory.Mo519876
answer:
statement: missing
statement_sha256:
statement_author:
statement_author_person:
statement_reviewer:
claimed_by:
claimed_at:
verified_at:
updated: 2026-12-31
---
# Does the path minimize the collision probability of the survivor of random leaf removal?

## The problem in plain English

Quoted from the question: "Let $T$ be a tree on $n$ vertices. Repeatedly delete a uniformly random leaf until one vertex remains, and let $\pi_T(v)$ be the probability that $v$ survives. ... Let $X, Y$ be independent samples from $\pi_T$ and let $d_T$ denote distance in $T$. Conjecture. For every $n \ge 4$, every tree $T \not\cong P_n$ on $n$ vertices, and every $1 \le k \le n-1$, $$\Pr[d_T(X,Y) \ge k] < \Pr[d_{P_n}(X,Y) \ge k].$$ The case $k=1$ says the path uniquely minimizes the collision probability. Since $\pi_{P_n}(i) = \binom{n-1}{i-1}/2^{n-1}$, this reads $$\sum_v \pi_T(v)^2 > \binom{2n-2}{n-1}\Big/4^{\,n-1}.$$" In plain words: remove uniformly random leaves of a tree one at a time; the last vertex left is random. Draw two independent survivors. The claim is that, among all trees with n vertices, the path is the unique tree that makes the two survivors farthest apart in the strong sense that P[distance >= k] is strictly largest for the path, for every k. The k = 1 case alone (the sum of squared survival probabilities is smallest for the path) can be taken as a stand-alone part.

## Context

Asked on MathOverflow on 2026-12-20 by Evan Drake; the conjecture was proposed by an AI model (GPT-6.3 Astra) and both verification programs were AI-written, as the asker discloses. No answer when fetched. The process is the election algorithm of Metivier and Saheb (CAAP 1994); see also Marckert, Saheb-Djahromi, Zemmari, Election algorithms with random delays in trees (DMTCS 2009, arXiv 1507.04909), which gives election probabilities but nothing on paths being extremal. Asker reports no counterexample for 4 <= n <= 22 (exact rational arithmetic for n <= 13); the trees closest to the path for k = 1 have one vertex of degree 3 and the gap shrinks with n.

## Provenance

- Source: MathOverflow 519876 https://mathoverflow.net/questions/519876/does-the-path-minimize-the-collision-probability-of-the-survivor-under-random-le
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Fresh unanswered MO extremal question on finite trees with an exact finite recursion; our exact probe (all trees n<=11) agrees, a proof of the k=1 case is the natural target

## Status history

- 2026-12-30: added, status `untried`.
- 2026-12-31: screen (blind) by MahirApi / claude-opus-5-5: already-solved, status `untried` -> `already-solved`. The MO conjecture is false, and this was shown elsewhere before we got to it. Hexagon preprint 2612.07720 (Xiao Yichen, 25 Dec 2026, AI-generated and not peer reviewed) disproves its k=1 case with a spider of 324 arms of 2.25M edges. A Lean proof of the reversal, MO519876.reversed_at_one in github.com/Ranbaixin/lean-m519876-383c1d94, states exactly the negation of the k=1 case. I read summaries of its README and Challenge.lean but did not read or compile the proof in Solution.lean. I also ran my own floating-point check, which is not a proof: a continuous-time formula for spiders, matching exa
