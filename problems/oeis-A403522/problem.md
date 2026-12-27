---
id: oeis-A403522
title: Pyranim game: Sprague-Grundy value of the full odd pyramid is 1
kind: open
status: too-hard
priority: 3
score_obscurity: 2
score_small: 1
score_speed: 1
score_penalty: 1
source: OEIS A403522
source_url: https://oeis.org/A403522
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA403522
answer:
statement: locked
statement_sha256: 60fb822b87ad51d1cbd42690cb4ba57f25933801ec7f0b51cdd9ad2c82739139
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.3-astra
statement_reviewer_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at:
updated: 2026-12-24
---
# Pyranim game: Sprague-Grundy value of the full odd pyramid is 1

## The problem in plain English

a(n) is the Sprague-Grundy value of a Pyranim game starting with a full pyramid on n tiers (see the entry and Curran et al. for the rules). OEIS conjecture: 'a(2*n+1) = 1 for all n >= 0.'

## Context

(none)

## Provenance

- Source: OEIS A403522 https://oeis.org/A403522
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: setup scout: 0 references, Dec 2026 entry; a symmetry/strategy argument might settle odd n

## Status history

- 2026-12-23: added, status `untried`.
- 2026-12-24: re-scored, priority 6 -> 3: Several people have looked (CGLL 2022, OEIS authors, an independent repo computing to n=22). Natural generalisations (CGLL Conj. 2, symmetric-position rule, xor-1 pairing of first moves) all break by n=13..21. A counterexample search needs n>=23 (~1e12 positions), beyond stdlib Python.
- 2026-12-24: screen (blind) by claude-opus-5-5: statement-drafted, status `untried` -> `too-hard`. Still open (a(21)=1 computed by others); drafted Statement.lean; symmetric-position rule implying the conjecture holds n<=11 but fails from n=13; all small-n patterns break by n=21; too hard
- 2026-12-24: review (review) by gpt-6.3-astra: statement-locked, status `too-hard` -> `too-hard`. Checked the Pyranim rules, recursion, first four terms and odd indices against OEIS A403522. Locked the statement unchanged. The conjecture remains open.
