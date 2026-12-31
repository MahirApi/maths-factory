---
id: mo-516263
title: Hodge-isospectral simplicial complexes with different integral torsion
kind: open
status: already-solved
priority: 6
score_obscurity: 3
score_small: 2
score_speed: 1
score_penalty: 0
source: MathOverflow 516263
source_url: https://mathoverflow.net/questions/516263/can-two-simplicial-complexes-have-identical-hodge-spectra-but-different-integral
upstream:
upstream_theorem:
lean_module: MathsFactory.Mo516263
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
# Hodge-isospectral simplicial complexes with different integral torsion

## The problem in plain English

Question (quoted exactly): "Do there exist two finite simplicial complexes K and K' such that Spec(L_i(K)) = Spec(L_i(K')) for every i, with eigenvalues counted with multiplicity, but T_j(K) not isomorphic to T_j(K') for some degree j?" Here L_i(K) = d_{i+1} d_{i+1}^T + d_i^T d_i is the standard unweighted combinatorial Hodge Laplacian on real simplicial chains (oriented simplices orthonormal), and T_j(K) is the torsion subgroup of the integral simplicial homology H_j(K; Z). In plain words: can two finite simplicial complexes have exactly the same Hodge Laplacian eigenvalues (with multiplicity) in every degree but different torsion in integral homology? One explicit pair answers yes; a no needs a proof that the spectra determine torsion.

## Context

Asked by Taeyi park on MathOverflow, 2026-10-22 (138 views, no answers or comments when fetched on 2026-12-31). The asker cites Bartel-Page (isospectral Riemannian manifolds with different torsion) and the simplicial matrix-tree theorems of Duval-Klivans-Martin, and asks about the unweighted combinatorial case. Scout probe (experiments/mo-516263/claude/probe_k6.py): for 2-complexes with complete 1-skeleton K6, the Hodge spectra in all degrees agree iff the characteristic polynomials of d2^T d2 agree; all 2^20 triangle sets on K6 (up to relabelling) were checked and no two isospectral ones differ in H1 torsion (the 6-vertex RP^2 is the only one with torsion, and its spectrum is unique). Larger vertex counts and 3-dimensional complexes are unchecked.

## Provenance

- Source: MathOverflow 516263 https://mathoverflow.net/questions/516263/can-two-simplicial-complexes-have-identical-hodge-spectra-but-different-integral
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Unanswered MO existence question; one explicit pair of small complexes would settle it, and a computer search over small complexes is the natural probe

## Status history

- 2026-12-31: added, status `untried`.
- 2026-12-31: screen (blind) by MahirApi / claude-opus-5-5: already-solved, status `untried` -> `already-solved`. The answer is yes and already known. Bartel-Page (J. Topology 2016, arXiv 1601.06821) give Sunada-isospectral 3-manifolds whose homology torsion differs. Sunada's method carries over to simplicial coverings (informal argument checked in notes), so triangulating and lifting gives Hodge-isospectral finite simplicial complexes with different torsion. Example: (Z/3)^3 vs Heisenberg mod 3 inside S_27, giving H_1 (Z/3)^3 vs (Z/3)^2. The Chen Zenodo preprint (25619162, Dec 2026) claims explicit pairs on 31 and 57 vertices for this MO question. No computation or Lean work this round; no Statement.lean
