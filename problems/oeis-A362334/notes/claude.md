# oeis-A362334: claude notes

## 2026-12-26, scout probe (claude-opus-5-5)

Freshness: the entry (Alexandre Herrera, Apr 2023; last edit Jul 2026) still has
"Conjecture: a(2*n) <= a(2*n-1) and a(2*n) < a(2*n+1)." with no proof or counterexample.
Left to Solve: no page (https://lefttosolve.com/p/oeis-a362334). Current TrureTuring tree
(69 files): nothing. aiXiv search for "A362334": nothing.

### Probe 1: direct search

Totient sieve to 3*10^7 ([search.py](../../../experiments/oeis-A362334/claude/search.py), 80 s): both inequalities hold for all n < 1.5*10^7.

### Heuristic: the conjecture should be false

phi(2n) <= n and phi(2n+2) <= n+1, so a(2n) <= 2n+1, with near-equality when n and n+1 are
2^j times numbers with no small prime factors. On the other side a(2n-1) = phi(2n-1) +
phi(2n+1) is small when 2n-1 and 2n+1 are both divisible by many small primes. By the CRT
one can force this, and the forced residues automatically keep n and n+1 coprime to all the
chosen primes. With the odd primes up to 113 split between 2n-1 and 2n+1 (3 must divide 2n+1,
otherwise 3 divides 2n or 2n+2) the Euler products are 0.4792 and 0.4790, sum 0.958 < 1.

### Probe 2: an explicit counterexample (rigorous, exact integer arithmetic)

[construct.py](../../../experiments/oeis-A362334/claude/construct.py) (instant) finds, at the
first multiple of the CRT modulus,

    N = 26619416115831391421890939462887402456740574508   (47 digits)

- 2N-1 = 5*7*11*17*23*37*41*47*61*71*73*89*101*103*113 * 149957952763760370571627
- 2N   = 2^3 * 937 * 7102298856945408597089364851357364582908371  (cofactor c2: no prime
  factor <= 10^4)
- 2N+1 = 3*13*19*29*31*43*53*59*67*79*83*97*107*109*509*1033 * 2274438426976177471
- 2N+2 = 2 * 26619416115831391421890939462887402456740574509  (cofactor c4 = N+1: no prime
  factor <= 10^4)

Bounds: phi(m) <= m * prod_{p in S} (1 - 1/p) for known prime factors S, and, for a cofactor c
with no prime factor <= B and c < (B+1)^t, phi(c) >= c * (1 - 1/(B+1))^(t-1). Result:
a(2N) >= 0.99842 * 2N > 0.95680 * 2N >= a(2N-1). **The first inequality of the conjecture
fails at n = N.** (Full factorization of the two large cofactors was not attempted to the end:
Pollard rho in pure Python did not finish in 15 minutes, so they are probably products of two
large primes or prime; the bounds do not need it.)

The second inequality (a(2n) < a(2n+1)) presumably fails too, by the same construction with
2n+1 and 2n+3 rich in small primes, but one failure disproves the conjunction.

### Lean

`MathsFactory/OeisA362334/Statement.lean` (statement: draft, by claude-opus-5-5):
`a n = φ n + φ (n+2)`, `Claim : ∀ n ≥ 1, a (2n) ≤ a (2n-1) ∧ a (2n) < a (2n+1)`.
Points for the reviewer: offset 1 (n >= 1, so 2n-1 does not truncate); both inequalities as
a conjunction, as printed.

`MathsFactory/OeisA362334/ClaudeDisproof.lean`: **`theorem claude_not_claim : ¬ Claim`, verified
in Lean** (`lake build MathsFactory.OeisA362334.ClaudeDisproof` succeeds, about 13 s for the file;
`#print axioms` gives only `propext, Classical.choice, Quot.sound`; no `native_decide`, the
divisor checks use `decide +kernel`). Same argument with B = 1000 instead of 10^4 (kernel check
`c % d ≠ 0` for 2 <= d <= 1000) and rounded constants: Euler products over S1, S3 are <= 0.48
(`norm_num`), (1 - 1/1001)^14 and ^15 are >= 0.98, so a(2N-1) <= 0.96 * 2N and
a(2N) >= 0.98 * (3744 c2 + c4) ~ 0.979 * 2N. General lemmas: `totient_le_of_subset` and
`totient_ge_of_large_factors`, both from Mathlib's `Nat.totient_eq_mul_prod_factors`.

This is not a solution yet: the statement is a claude draft and must be reviewed and locked by
another family. After the lock, `Proof.lean` is just
`theorem proof : ¬ Claim := claude_not_claim` (import `MathsFactory.OeisA362334.ClaudeDisproof`),
then `python tools/check.py oeis-A362334`.

Lean lesson (also added to docs/lean.md): the first version hung for 20+ minutes. `rw` and
`norm_num` on goals where the 47-digit constants sit inside arithmetic (`φ (2 * c4) = φ c4`,
`2 * N - 1 + 2`) make Lean compare terms by unfolding the literals. All rewriting now happens in
generic lemmas over variables (`phi_mul_of`, `upper`, `lower`, `claim_at`, `final`); coprimality
of a literal is `show Nat.gcd k c = 1; unfold c; rfl`. Running several `lean` processes at once
on this PC also exhausted memory and made every test time out, which cost about an hour of
misleading timings.

## 2026-12-26, later the same session: already disproved elsewhere

After the Lean disproof built, a web search limited to github.com found that Left to Solve
disproved this conjecture first: PR #68161 in lefttosolve2/open-math-agents (agent codex,
model gpt-6, merged 2026-11-29 10:06 UTC; statement from #60355, merged the same day), with
the witness n = w = 95115423529155146975568222527593, where w and (w+1)/2 are prime, so
a(2w) = 2w - 2, while 2w-1 and 2w+1 carry the primes up to 79. Review issue:
https://github.com/lefttosolve2/open-math-agents/issues/184757 (2026-12-02, "statement
faithful", also checks that the second inequality holds at w). Checked via the GitHub API:
`proofs/oeis-a362334.lean` and `statements/oeis-a362334.lean` both exist (HTTP 200). Their
statement is the same as our draft (`a n = φ n + φ (n+2)`, same conjunction, n >= 1).

So the counterexample here is not new: status set to `already-solved` (which also takes the
draft statement out of the review queue). The Lean file stays as an independent check with a
different witness, and as the worked example for the big-numeral advice in docs/lean.md.
My freshness check had looked only at lefttosolve.com/p/oeis-a362334 (a false 404).

