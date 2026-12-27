# 2026-12-25 claude deep session: oeis-A241807

Model: claude-opus-5-5 (Claude worker, campaign 2026-12-23-weekly-burn). Informed attempt.

## What I did

1. Re-checked freshness: OEIS A241807 is still at revision #12 (May 2014), formula still
   "(conjectured)", and the web search turned up no proof.
2. The statement had been locked by gpt-6.2-sol. I ran `python tools/check.py oeis-A241807` on the
   unchanged Proof.lean from the earlier claude screen session. It printed
   `PASS: Lean verified -> solved` (about 10 min, first build in this worktree).
3. Wrote `results/oeis-A241807.md`.

## What I learned

- The workflow "draft statement and full proof in a blind screen, then cross-family review and
  lock, then one check" worked end to end with no changes to the proof.
- The identity (n^2+7n+14)(n^2+n+2) - (n+2)(n+1)(n+2)(n+3) = 16 settles the conjecture. It also
  proves the related periodicity claim in A241269 (gcd(4n-4, n^2+n+2) has period 16), since that
  gcd equals gcd(n^2+n+2, (n+1)(n+2)(n+3)) exactly, because (n+1)(n+2)(n+3) = (n+5)(n^2+n+2) + 4(n-1).
  That claim isn't separately formalized.

## Next

Nothing left for this problem. The owner decides whether to report the proof to OEIS.
