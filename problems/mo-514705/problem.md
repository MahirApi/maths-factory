---
id: mo-514705
title: Weighted elementary-symmetric strengthening of the union-closed sets conjecture
kind: open
status: too-hard
priority: 2
score_obscurity: 3
score_small: 1
score_speed: 1
score_penalty: 3
source: MathOverflow 514705
source_url: https://mathoverflow.net/questions/514705/further-algebraic-strengthening-of-frankls-union-closed-sets-conjecture
upstream:
upstream_theorem:
lean_module: MathsFactory.Mo514705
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
# Weighted elementary-symmetric strengthening of the union-closed sets conjecture

## The problem in plain English

Quoted from the question (LaTeX spelled out in words): Let 0 leq m lt n in N, F be a union-closed family of subsets of [n]=(1,2,...n) and n nonnegative real numbers x_1,x_2,...,x_n. Conjecture: There exists k in [n] such that: sum over A in F with k in A of sum over B subseteq A minus (k) with card B = m of prod_(i in B) x_i  geq  sum over A in F with k notin A of sum over B subseteq A with card B = m of prod_(i in B) x_i. In words: weight each set A of F by the elementary symmetric polynomial e_m of the x_i with i in A; then some element k has the total weight of the sets containing it, each with k removed before weighing, at least the total weight of the sets avoiding it. The question asks for a counterexample, if any. Case m = 0 is the union-closed sets conjecture, so a proof for all m is out of reach; a counterexample (explicit n, m, F and rational x) would settle it. Wording slip to avoid: for m = 0 and F = (emptyset) the inequality fails trivially (0 geq 1), so F must contain a nonempty set (the standard hypothesis); for m at least 1 that case holds as 0 geq 0.

## Context

Asked by Veronica Phan on MathOverflow (2026-08-27); no answers or comments in the fetched thread. The asker says Claude Opus 5 checked all cases for n up to 7 and 10 million random cases for n from 8 to 10, plus cycles, paths and the Fano plane. Case m = 1 with all x_i = 1 is an earlier conjecture linked in the question. Scout probe (claude): every union-closed family on [n] for n up to 4 (4958 families for n = 4), every m from 1 to n-1, all 0/1 weight vectors plus 200 random real ones: no violation; 3000 random families with n = 3..6, random m and locally optimised x on the simplex: no violation (experiments/mo-514705/claude/). Related but different: Wang, The weighted union-set conjecture is false, arXiv 2609.25101 (weights on sets, not on elements).

## Provenance

- Source: MathOverflow 514705 https://mathoverflow.net/questions/514705/further-algebraic-strengthening-of-frankls-union-closed-sets-conjecture
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Explicit finite counterexample hunt (rational weights, small family) that Lean checks by norm_num; the true direction contains the union-closed sets conjecture, so penalty 2.

## Status history

- 2026-12-31: added, status `untried`.
- 2026-12-31: re-scored, priority 5 -> 2: 3 screen rounds (claude): exact check of every union-closed family on [5] for all m>=1 and all real x, plus LP-certificate hill-climbs to n=8 and Z_n-symmetric families to n=11, found no counterexample; the true direction contains Frankl (m=0), so a proof is out of reach and a disproof needs an unknown structured family
- 2026-12-31: screen (blind) by MahirApi / claude-opus-5-5: partial, status `untried` -> `too-hard`. Round 3 of 3 found no counterexample to the weighted e_m strengthening of the union-closed sets (Frankl) conjecture. Two searches ran, both using exact arithmetic. (1) climb_cert.py hill-climbed over union-closed families on 6 to 8 elements at levels m = 2 to 4. It searched for a family where the LP certificate fails. The certificate is a mix of elements that proves the inequality for every real x >= 0 at once. It never failed: the lowest values were small and positive, about +1/n, all from cyclic or near-cyclic families. (2) cyclic_uniform.py covered rotation-symmetric families. For these the
