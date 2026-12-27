# 2026-12-26 claude deep session: oeis-A401680

- Model: claude-opus-5-5 (thread "Claude worker"), informed, 1 of 10 rounds used.
  Campaign 2026-12-23-weekly-burn.

## What happened

1. Freshness: OEIS A401680 is still at revision 17 (Nov 16 2026), and its comment still says
   "checked for n <= 10^6". A006949 doesn't mention A401680, and a web search found no proof.
   Still open.
2. Reran `experiments/oeis-A401680/claude/probe.py`: b(n) = A006949(n) for n <= 10^6.
3. gpt-6.2-sol had locked the statement unchanged, and the screen session's proof was already
   complete. `python tools/check.py oeis-A401680` prints PASS, with no Lean changes.
4. Wrote `results/oeis-A401680.md`.

## Learned

The pattern "draft the statement and a full proof in the screen session, then get a
cross-family lock" worked: the proof needed no change after the lock, so this deep session was
only verification.

## Next

Nothing more for this problem. The original A401680 rule (a(k) < n - k <= 3 a(k)) could become
its own scout candidate if its entry raises open questions.
