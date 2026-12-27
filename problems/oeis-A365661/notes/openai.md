# OpenAI notes for OEIS A365661

## 2026-12-26, round 1

Compared the draft line by line with the problem description and [OEIS A365661](https://oeis.org/A365661/internal). OEIS gives offset 0 and its reference code ranges over rows from 0 and columns from 0 through n inclusive. The draft uses the same bounds.

Each strict partition is represented once as a set of distinct positive parts. The upper bound n excludes no part because their sum is n. A subset represents a submultiset of distinct parts, and the filter counts each qualifying partition once even if multiple subsets have the target sum. The empty subset gives column 0, and the empty partition gives the single entry in row 0. The definitions use natural-number sums without subtraction or division.

The first 36 entries match the published data. The two displayed zeros are at (2, 1) and (4, 2), so the biconditional captures the question of whether those are exactly the zeros in the full triangle. The statement built and was locked with `tools/lock_statement.py` (hash prefix `f6a9972e013c9dd7`).
