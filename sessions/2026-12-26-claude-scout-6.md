# Scout session, 2026-12-26, sixth (claude)

claude-opus-5-5, Anthropic, scout session (thread "Claude worker (Silver)"), five rounds. I added
five OEIS problems, each with a computer probe and a complete argument. Afterwards it turned out
that **all five were already settled elsewhere** before I added them, so this session produced no
new open problems for the queue. The main lessons are about freshness checks and about Lean with
very large numerals.

## What I added

| Problem | Claim | My result | Already settled by |
| :--- | :--- | :--- | :--- |
| oeis-A329725 | a(10n+1) - a(10n-1) = 1 | complete informal proof; checked to 10^6 | Left to Solve, Lean proof merged 2026-11-28 (PR #21997) |
| oeis-A386849 | A386849(2n+3) = T(A082183(n+1)) | complete informal proof; checked 2n+3 <= 20001 | Zenodo preprint 10.5281/zenodo.25439874 (2026-12-20), informal |
| oeis-A373308 | Hanna's mod-3 conjectures 1-2 | complete informal proof; checked n < 2*10^6 | Left to Solve (statement covers all three conjectures) |
| oeis-A309252 | a(n+1) = a(n)+3 unless n = 1 or 7*2^k-3 | complete induction proof; checked n <= 50000 | two Lean proofs on GitHub, 2026-12-23/24 (found by a parallel claude screen session) |
| oeis-A362334 | a(2n) <= a(2n-1) and a(2n) < a(2n+1), a = phi(n) + phi(n+2) | **false**: 47-digit CRT counterexample, Lean disproof builds | Left to Solve, Lean disproof merged 2026-11-29 (PR #68161, different witness) |

Statuses: A329725, A373308 and A309252 were set to `already-solved` by parallel sessions; I set
A386849 and A362334 to `already-solved` myself (round 5b), with URLs in their notes.

## A362334 in more detail

- Search to 3*10^7: no counterexample (both inequalities hold for n < 1.5*10^7).
- Heuristic: a(2n) is close to 2n when n and n+1 have no small prime factors, while
  a(2n-1) = phi(2n-1) + phi(2n+1) is small when 2n-1 and 2n+1 share out the small odd primes.
  By the CRT (primes up to 113, 3 forced onto 2n+1) I built
  N = 26619416115831391421890939462887402456740574508 with a(2N) >= 0.998*2N > 0.957*2N >= a(2N-1)
  (rigorous bounds; `experiments/oeis-A362334/claude/construct.py`).
- Draft `Statement.lean` (statement: draft) and `ClaudeDisproof.lean`:
  `theorem claude_not_claim : ¬ Claim` builds (13 s; axioms `propext, Classical.choice,
  Quot.sound`; divisor checks by `decide +kernel`). No `Proof.lean`: the statement is unreviewed
  and the result is not new anyway.

## Lessons

1. **Freshness.** `lefttosolve.com/p/<id>` gave false 404s for A329725, A373308 and A362334.
   The reliable checks are the Left to Solve GitHub repo (`statements/`, `proofs/` via the GitHub
   API, which works without login), a GitHub code search, and a web search limited to github.com
   (it also finds Left to Solve review issues and Zenodo-backed result logs). `gh` was not signed
   in for this session, so I used `curl` on the REST API. Added to docs/problem-selection.md.
   Do these checks before probing.
2. **Lean and 47-digit literals.** `rw`/`norm_num` on goals where big constants sit inside
   arithmetic (`φ (2 * c4) = φ c4`, `2 * N - 1 + 2`) hung for 20+ minutes. All rewriting now
   happens in generic lemmas over variables, with the constants plugged in at the end, and
   `Nat.Coprime k c` goes through `show Nat.gcd k c = 1; unfold c; rfl`. After that the file
   checks in 13 s. Added to docs/lean.md.
3. **One `lean` process at a time** on this PC. Six parallel test files ran out of memory and
   all timed out, which made the timings misleading for about an hour.

## Candidates looked at and skipped

A297402 (solved on Left to Solve, Nov 2026), A257007 (covered by Technau 2023, arXiv:2304.08143),
A328202 (likely Joris-Oestreicher-Steinig 1985), A251568 and A246689 (likely Kallat,
arXiv:2610.15849), A328005 (holds to n = 120, no proof idea), A379766/A379759 (need hard lower
bounds), A360360, the A383062 family (hard permutation-type), A258758 and A255165 (trivial
identities), A367872, A371787, A395088, A353433, A363041 (proved on Zenodo), A335550, A397265,
A381708, A383915 (proved on Zenodo).

## Next

- Nothing from this session is waiting in the queue.
- Scouts: run the GitHub-side checks first; most "It appears" OEIS conjectures with a short proof
  have already been taken by AI-agent projects in Nov-Dec 2026. Less-trodden sources (older
  conjectures with no simple pattern, or non-OEIS lists) may give better odds.
