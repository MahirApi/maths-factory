---
id: erdos-366
title: Erdős Problem 366
kind: open
status: too-hard
priority: 0
score_obscurity: 1
score_small: 1
score_speed: 0
score_penalty: 2
source: Erdős problem #366
source_url: https://www.erdosproblems.com/366
upstream: formal-conjectures FormalConjectures/ErdosProblems/366.lean @ 74ceaac
upstream_theorem: erdos_366
lean_module: MathsFactory.Erdos366
answer:
statement: draft
statement_sha256:
statement_author: claude-opus-5-5
statement_author_person: MahirApi
statement_reviewer:
claimed_by:
claimed_at:
verified_at:
updated: 2026-12-30
---
# Erdős Problem 366

## The problem in plain English

Are there any $2$-full $n$ such that $n+1$ is $3$-full?

## Context from the upstream file

# Erdős Problem 366

*Reference:* [erdosproblems.com/366](https://www.erdosproblems.com/366)

## Provenance

- Upstream statement: `ErdosProblems/366.lean`, theorem `erdos_366` (upstream category: research open).
  Reference copy: [upstream.lean](upstream.lean) (Apache-2.0, The Formal Conjectures Authors).
- Erdős database status: `verifiable` (updated 2025-08-31), prize: no, forum posts: 3, tags: number theory, powerful
- Imported 2026-12-23: Erdos db: verifiable; 2-full n with n+1 3-full

## Status history

- 2026-12-23: imported as `open`, status `untried`.
- 2026-12-23: re-scored, priority 2 -> 4: one example settles it, but powerful-number searches are well trodden
- 2026-12-30: re-scored, priority 4 -> 0: No witness up to 10^31 (Jain); expected answer is no; disproof needs deep effective Diophantine bounds (unconditional ~2^456) far beyond search; heavily worked on Dec 2026
- 2026-12-30: screen (blind) by MahirApi / claude-opus-5-5: statement-drafted, status `untried` -> `too-hard`. Drafted Statement.lean for erdos-366 (∃ n>0, 2-full n with n+1 3-full); it builds, statement: draft, needs another family's review. Search: no example with n+1 ≤ 10^15, and the reverse-order pairs 8 and 12167 were found as a code check. The 10^18 run hit its time limit and gave no result. Published search: none up to 10^31. The claimed 'no' answers all depend on one unreviewed OpenAI preprint; best Lean-checked bound is about 2^456. Recommend too-hard; priority re-scored 4 -> 0. M-001 needs the person: the edit is in their own repo MahirApi/lean-verified-results, not done here, no reply sent.
