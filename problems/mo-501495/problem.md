---
id: mo-501495
title: Largest eigenvalue of the lambda-weighted Johnson graph is maximal at constant lambda
kind: open
status: untried
priority: 5
score_obscurity: 2
score_small: 1
score_speed: 2
score_penalty: 0
source: MathOverflow 501495
source_url: https://mathoverflow.net/questions/501495/on-the-largest-eigenvalue-of-a-certain-graph-laplacian
upstream:
upstream_theorem:
lean_module: MathsFactory.Mo501495
answer:
statement: missing
statement_sha256:
statement_author:
statement_author_person:
statement_reviewer:
claimed_by:
claimed_at:
verified_at:
updated: 2027-01-01
---
# Largest eigenvalue of the lambda-weighted Johnson graph is maximal at constant lambda

## The problem in plain English

Quoted from the question (Question 2 and its Conjecture): 'Let i<n and consider the graph G whose vertices are i-element subsets I of {1,...,n}, with an edge I -> I' whenever I and I' differ by exactly one element. For lambda = (lambda_1,...,lambda_n) >= 0, we put a weighing on this graph by assigning weight lambda_i lambda_j to edges that exchange i and j between their endpoints. Call this weighted graph G_lambda. [L is the operator L(u)(p) = sum of mu(e) u(p_e) over edges e at p, i.e. the weighted adjacency matrix.] Question 2: Normalizing say to sum lambda_i^2 = 1, for which lambda is the largest Eigenvalue of L on G_lambda maximal? Conjecture: The global optimizer (for any i,n) should be lambda_i = const with eigenfunction u = const.' In plain words: for all 1 <= i < n and all lambda >= 0 with sum lambda_a^2 = 1, the largest eigenvalue of the weighted adjacency matrix of G_lambda is at most i(n-i)/n, the value at constant lambda (where every vertex has degree i(n-i) and every edge weight 1/n). Equivalently, for every real function u on i-subsets, sum over I, a in I, b not in I of lambda_a lambda_b u(I) u(I - a + b) <= (i(n-i)/n) * sum_I u(I)^2.

## Context

Asked 2025-10-11 by Jan Nienhaus; it came up in a paper on estimating Betti numbers of Kaehler manifolds (likely Broder-Nienhaus-Petersen-Stanfield-Wink, arXiv 2503.06870), where the authors could not solve it. The asker says the bound is proved for i=1 and for i=n/2 (n even); i and n-i give the same graph. Only Question 2 (the specific conjecture) is taken; Question 1 is vague. The conjecture as stated also says the optimizer is constant; the bound is the core claim. Physics phrasing: largest eigenvalue of the spin-1/2 XX (hopping) Hamiltonian with rank-one couplings lambda_a lambda_b in the sector with i up spins. Note: the max-degree bound gives only sqrt(i(n-i))/2, which equals i(n-i)/n exactly when i=n/2. Probe (claude, 2027-01-01): alternating maximisation over (lambda,u), 6 random restarts per case, all 3<=n<=9, 1<=i<=n/2: maximum always equals i(n-i)/n, reached at constant lambda; no counterexample.

## Provenance

- Source: MathOverflow 501495 https://mathoverflow.net/questions/501495/on-the-largest-eigenvalue-of-a-certain-graph-laplacian
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Precise unanswered MO conjecture (no answer, 212 views) about an explicit finite weighted graph; numerics support it; a proof is a finite-dimensional quadratic-form inequality stateable with Finset.powersetCard.

## Status history

- 2027-01-01: added, status `untried`.
