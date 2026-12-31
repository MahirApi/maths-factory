---
id: mo-516491
title: Conjecture on 2-dense squarefree numbers (A380328)
kind: open
status: too-hard
priority: 2
score_obscurity: 2
score_small: 0
score_speed: 0
score_penalty: 0
source: MathOverflow 516491
source_url: https://mathoverflow.net/questions/516491/conjecture-on-2-dense-squarefree-numbers-a380328
upstream:
upstream_theorem:
lean_module: MathsFactory.Mo516491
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
# Conjecture on 2-dense squarefree numbers (A380328)

## The problem in plain English

Definitions (quoted from the question): a(n) is A380328, the 2-dense squarefree numbers: squarefree numbers whose divisors increase by factors of at most 2. "T(n,m) = k with smallest k such that gcd(n+(2m-1)binom(k,2),(2m-1)k)>1 with n,m,k in N." "b(n) = q with smallest q in N such that sum_{j=1}^{q} [T(j,n) = T(j+q,n)] = q" (Iverson bracket), i.e. T(j,n) = T(j+q,n) for all 1 <= j <= q. The asker's PARI code tests k = 1, 2, ... and q = 1, 2, ... (so k, q >= 1). Claim (UPD1, quoted exactly): "Is also seems that b(n) = d with largest d such that d | (4n-2), d in {a}." That is: for every n >= 1, b(n) is the largest divisor of 4n-2 that is a squarefree number whose consecutive divisors have ratio at most 2. (This part stands on its own and implies the question's first conjecture b(n) in A380328.)

## Context

Asked by user600777 on MathOverflow (2026-10-28), with PARI/GP code; no answers or comments in the fetched thread. Only UPD1 is taken here; the question's other parts (list2 generating the terms divisible by m) are left out. Scout probe (claude): UPD1 holds for all n <= 3000. Informal reduction (unverified): with M = 2n-1, T(j,n) = 1 if gcd(j,M) > 1, else 2 if j is odd, else 3 if 3 | j, else 4, so the claim looks like an elementary statement about the primes of 2M; see problems/mo-516491/notes/claude.md.

## Provenance

- Source: MathOverflow 516491 https://mathoverflow.net/questions/516491/conjecture-on-2-dense-squarefree-numbers-a380328
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Explicit identity about an explicitly defined function with an apparent short elementary proof; checked to n = 3000; no literature or AI-project page found.

## Status history

- 2026-12-31: added, status `untried`.
- 2026-12-31: re-scored, priority 7 -> 4: Easy parts are short, but minimality reduces to a covering / least-non-residue lemma for composite odd part w of q (proved here only for w = 1 or prime); an outside Lean project (kxu9423-droid) works on the same claim and calls the general case open.
- 2026-12-31: re-scored, priority 4 -> 2: Round 2: UPD1 implies a least-prime-character-nonresidue bound (primes <= 2 sqrt(w) generate (Z/w)^*) for every squarefree odd w with 2w 2-dense; a general proof needs Burgess/Norton-strength explicit analytic bounds plus the harder non-coset case, beyond an elementary or Lean proof.
- 2026-12-31: screen (blind) by MahirApi / claude-opus-5-5: partial, status `untried` -> `too-hard`. Round 2 (blind screen, no new Lean result; statement still a draft): informal argument that UPD1 implies C_w, a least-prime-character-nonresidue bound (primes <= 2*sqrt(w) not dividing w generate (Z/w)^*) for every odd squarefree w with 3|w and 2w 2-dense. A failure of C_w would give an explicit counterexample n. This is the coset case of Lemma L; no elementary bound of this kind is known for composite moduli. threshold.py confirms C_w for all 2755 such w <= 200000 (tightest case w=15, ratio 1.81 of the allowed 2). The run to w <= 2e6 was stopped at the 30-minute limit with no output. Re-score
