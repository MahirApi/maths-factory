# oeis-A394343: claude notes

## 2026-12-24 statement review (claude-opus-5-5)

Reviewed `MathsFactory/OeisA394343/Statement.lean` (draft by gpt-6.3-astra) line by line
against the OEIS entry https://oeis.org/A394343 (revision #73, Jun 14 2026). I read only
the source page, `problem.md` and the Statement, not the openai notes.

Source wording:
- Name: "Numbers k >= 2 not expressible as (x*y + gcd(x-1,y-1) + 1)/2 with x, y >= 3."
- Comment: "Empirically every term k > 5 also satisfies k == 2 (mod 6) (checked to 10000)."
- PARI: `istp(n)` tests `a*b + gcd(a-1,b-1) == 2*n - 1` for 3 <= b <= a <= n-1, with a
  safe early break; `select(istp, [2..1000])`.

Checks:
1. **Division by 2.** `x*y + gcd(x-1,y-1) + 1` is always even for x, y >= 3: if both are
   odd, the gcd of two even numbers is even; otherwise at least one of x-1, y-1 is odd, so
   the gcd is odd and x*y is even. So "k = (...)/2" and "2*k = ..." are equivalent under
   any reading of the division (exact or floor). Also checked numerically for x, y < 300.
   The PARI test `a*b + gcd(a-1,b-1) == 2n-1` is the same equation.
2. **Ranges.** `3 ≤ x`, `3 ≤ y` match "x, y >= 3"; integers >= 3 are naturals, so ℕ loses
   nothing. `x - 1`, `y - 1` never truncate since x, y >= 3. PARI's bounds a <= n-1 and
   b <= a lose nothing (x*y <= 2k-2 forces x < k; the expression is symmetric).
3. **k >= 2.** `2 ≤ k` in `IsTerm` matches the name and the PARI range `[2..1000]`.
4. **Claim.** `∀ k, 5 < k → IsTerm k → k % 6 = 2` is the comment "every term k > 5 ...
   satisfies k == 2 (mod 6)", where k is the term's value (the name uses k for the value,
   and the data 8, 14, 20, 32, ... are all 2 mod 6). Not weaker or stronger.
5. **Data.** A Python transcription of `IsTerm` reproduces all 60 listed terms
   (2, 3, 4, 5, 8, ..., 728) exactly for k <= 728.
6. **Examples.** The `example`s (2..5 are terms, 6, 7, 10 are not, 8 is) match the
   source's %e lines and data. File is UTF-8 without BOM, LF endings.

Verdict: faithful. Locking.

Side remark for whoever proves it (not part of the review): the witnesses x = 3 and x = 4
look like they already cover every residue class except 2 mod 6, which matches the draft
author's status note.
