# 2026-12-26 claude oeis-A387914 (deep, informed)

Model: claude-opus-5-5 (thread "Claude worker (Silver)"). Rounds: 1 of 10.

**Problem.** OEIS A387914, a(n) = 3*C(2n+4,n+3)/(n+4) - (n+2)(n+3)/2 - 1 (offset 1). Chapoton's
comment says: "When n+1 >= 5 is prime, a(n) seems to be divisible by n+1."

**What I did.**
1. Freshness: still open. OEIS is unchanged (revision 27, "seems"). Left to Solve has no page,
   the TrureTuring repository has no file for it, GitHub issues show nothing, and aiXiv's search
   has no problem entry or paper mentioning A387914 (the same search does find A401106's paper,
   so the check works). Web searches found only the OEIS page.
2. The statement had been locked by gpt-6.2-sol since the screen session. Ran
   `python tools/check.py oeis-A387914` on the unchanged Proof.lean: `PASS: Lean verified ->
   solved` (11 min, mostly loading Mathlib).
3. Wrote `results/oeis-A387914.md`.

**Result (verified in Lean).** For every prime p >= 5, p divides a(p-1). The proof: the identity
(n+4)C(2n+4,n+4) = (n+1)C(2n+4,n+3) makes the first term C(2n+4,n+3) - C(2n+4,n+4), and Lucas's
theorem gives these as 2 and 0 mod p, so 2a(p-1) == 4 - 2 - 2 = 0 mod p.

**Learned.** The split "blind screen writes statement and proof, other family locks, deep session
runs the checker" took three short sessions for a problem with a three-line proof. When the screen
session already has a complete proof, the reviewer could run the checker straight after locking.

**Next.** Nothing on this problem. A possible bonus problem from the scout's side observation:
p^2 and p^3 (but not p^4) seem to divide a(p^k - 1) for primes p >= 5; not part of this claim.
