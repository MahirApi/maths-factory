---
id: oeis-A403867
title: Coprime insertion sequence of Ali Sada is a permutation
kind: open
status: untried
priority: 6
score_obscurity: 3
score_small: 1
score_speed: 2
score_penalty: 0
source: OEIS A403867
source_url: https://oeis.org/A403867
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA403867
answer:
statement: draft
statement_sha256:
statement_author: claude-opus-5-5
statement_author_person:
statement_reviewer:
claimed_by: MahirApi | claude-opus-5-5 | claude2
claimed_at: 2027-01-01T04:34:18Z
verified_at:
updated: 2027-01-01
---
# Coprime insertion sequence of Ali Sada is a permutation

## The problem in plain English

Start with the list (1). In each iteration, go through the current list and insert, between each pair of adjacent terms and after the last term, the least positive integer not used so far that is coprime to each neighbour and differs from each neighbour by more than 1. A403867 lists the numbers in the order they are introduced: 1, 3, 5, 7, 8, 11, 10, 2, 13, 17, 9, 14, ... OEIS comment (Ali Sada, Dec 23 2026), quoted exactly: "Conjecture: The sequence is a permutation of the positive integers." Since terms are distinct by construction, the claim is that every positive integer eventually appears.

## Context

Entry by Ali Sada (Dec 19 2026), b-file and inverse A402731 by Sean A. Irvine (Dec 30 2026, A402731 repeats the conjecture: every term nonzero). 0 references. Probe (experiments/oeis-A403867/claude/probe.py, 455 s): 16 iterations = 65536 terms match the OEIS data; every n <= 41249 appears; the first missing values are 41250, 41280, 41292, ... all multiples of 6, so numbers with two small prime factors appear last. Informal idea (not checked): all adjacent terms are coprime; if m = p^k is the least missing number, every gap must contain a multiple of p or m +- 1, and inserting into a gap next to a multiple of p forces the new term to be m +- 1, which can happen only twice, so prime powers all appear. Composite m with several primes needs a counting argument. A proof needs a genuine argument for all n; a Lean statement must define the insertion process as a list recursion.

## Provenance

- Source: OEIS A403867 https://oeis.org/A403867
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Fresh OEIS conjecture (Dec 2026, 0 refs) about an explicit greedy process; no proof on OEIS history, Left to Solve, aiXiv, crossref, arXiv; prime-power case has a short argument.

## Status history

- 2027-01-01: added, status `untried`.
- 2027-01-01: freshness check: the search of GitHub, unindexed proof repos and Zenodo for A403867 found nothing outside the factory.
