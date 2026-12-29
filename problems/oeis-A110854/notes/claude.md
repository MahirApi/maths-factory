# oeis-A110854 — claude family notes

## Round 1 (screen, blind) — 2026-12-29, claude-opus-5-5

**Freshness.** https://oeis.org/A110854 still only poses the question "Do the absolute values
cover A004275?" (Paul Curtz, 2008). No answer on the page. Web search ("every even number difference
of prime gaps", Maynard, Pintz) found nothing settling it; Pintz's survey
(https://arxiv.org/pdf/1206.0149) lists even weaker statements (every even number is a difference of
consecutive primes, Polignac) as open.

**Reformulation.** With g_k = p(k+1) - p(k), a(n) = g_{2n+1} - g_{2n-1}. The claim says: for every
even d ≥ 0 there is n with |g_{2n+1} - g_{2n-1}| = d (and d = 1 occurs at n = 1, since
a(1) = 7-5-3+2 = 1; for n ≥ 2 all terms are even). Producing a *prescribed* large difference between
two gaps at prescribed index parity is far beyond current sieve methods (Maynard–Tao controls
bounded gaps among k-tuples, not exact gap values, and not index parity). Informal assessment:
not provable with known techniques; no disproof possible by finite computation either (a missing
d can always show up later). So: too-hard.

**Computation** (`experiments/oeis-A110854/claude/cover.py`, primes < 2·10^8, n = 1..5,539,467,
9.8 s): first 20 terms match OEIS data. d = 1 at n = 1, d = 0 at n = 2. Every even d < 194 occurs;
smallest missing even value in this range is 194 (also 200, 204 missing; max |a| seen 206).
Sample first occurrences: d=20 n=131, d=100 n=15773, d=160 n=1794687, d=192 n=659972.

**Lean.** Statement is `missing`, and this run may not write `Statement.lean`/problem.md, so I put a
faithful adaptation of the upstream statement in `MathsFactory/OeisA110854/ClaudeDraft.lean`
(namespace `MathsFactory.OeisA110854.ClaudeDraft`, `def Claim`, definitions copied verbatim) plus a
proved sanity lemma `a_one : a 1 = 1` and the d = 1 case `claim_one`. Builds (lake build OK).
A future session allowed to write `Statement.lean` can copy it (namespace `MathsFactory.OeisA110854`).

**Score:** re-scored small 0, speed 0, penalty 2 → priority 1.

**Next:** nothing worthwhile; recommend `too-hard`. Only a breakthrough on prescribed prime-gap
differences would change this.
