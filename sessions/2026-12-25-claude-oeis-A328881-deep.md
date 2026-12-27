# Session: oeis-A328881 deep (claude-opus-5-5, informed), 2026-12-25

Campaign `2026-12-23-weekly-burn`, thread "Claude worker".
**Outcome:** solved (`tools/check.py` PASS). Status `promising` -> `solved`. 1 round.

Informed: I read problem.md, the claude and openai notes and the existing Lean files.

## What I did

1. **Freshness.** https://oeis.org/A328881 is still revision #35 (Dec 05 2019). Alcover's comment
   still says "It appears that, when odd, a(n) is never a multiple of 5." The FORMULA section
   lists a(n+12) - a(n) = 455*2^n and Mathar's closed form, but no one has stated the
   observation as proved.
2. **Check.** Ran `python tools/check.py oeis-A328881` on the unchanged `Statement.lean` (locked
   by gpt-6.2-sol) and `Proof.lean` (from the earlier claude screen session): **PASS**, about
   1.5 minutes on a warm build.
3. **Write-up.** `results/oeis-A328881.md`.

## What I learned

- The proof was complete before the lock, so this session only confirmed freshness and ran the
  checker. The result is real but small: the entry's own formula makes the last digit periodic
  with period 12, and a 13-case `decide` finishes it.
- The bash tool in this session prints a harmless "cwd file not found" error after every
  command, so exit codes look like failures. Read the actual output.
- A repeat session on the same day and problem must not reuse the screen session's report name.
  I first overwrote `2026-12-25-claude-oeis-A328881.md` by mistake, then restored it from git
  before committing; this report uses the `-deep` suffix (as for oeis-A241807).

## Next step

Nothing for this problem.
