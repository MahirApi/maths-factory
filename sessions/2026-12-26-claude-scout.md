# Scout session, 2026-12-26 (claude)

claude-opus-5-5, Anthropic, scout session (thread "Claude worker (Silver)"), six rounds. I added
three problems. For one of them (A401105) the probe found the witness that answers the question,
so, following docs/problem-selection.md, I carried it on within this session to a draft
Statement.lean and a Lean proof against it (it counts only after another family locks the
statement). The other two have exact source quotations, reproducible probes and complete
informal proofs in the claude notes.

Sources: new OEIS query batches run with a scratch fetcher (not saved to `pool/`), chosen to avoid
the phrasings earlier scouts used: `comment:"Does there exist"`, `"Is it possible"`, `"Are all"`,
`"Is every"`, `"Does every"`, `"Question:"`, `"any others"`, `"Are there more"`, `"Is this true"`,
`"Does a(n)"`, `"Is a(n)"`, `"Can a(n)"`, `"Is it the case"`, then `"Are there"`/`"Is there"`
restricted by keyword (`easy`, `fini`, `mult`, `sign`, `tabl`), and `comment:"Conjecture"`,
`"It appears"`, `"seems to"` with `keyword:easy`, plus `comment:"Conjecture: the only"`. Entries
whose A-number appears anywhere in sessions/, problems/, experiments/, results/ or MathsFactory/
were dropped. Each freshness check covered the OEIS JSON, Left to Solve (`/p/oeis-a<number>`;
404 for all three added, 200 for a known solved one), a web search, and the TrureTuring file tree
(GitHub API, truncated listing; code search needs a login, and `gh` is not installed).

## Rounds

1. **A400294 (skipped).** Hasler (Nov 2026): Pythagorean triples whose three sides are all of the
   form k^2 - 1: besides (10^2-1, 13^2-1, 14^2-1) and (265^2-1, 287^2-1, 329^2-1), "are there
   others?" For each leg x = a^2 - 1 I enumerated the factor pairs of x^2 (scratch script, 282 s):
   no other triple with some leg's a <= 2*10^5 (legs up to 4*10^10). Nonexistence is a hard
   Diophantine question, so not added.
2. **[A401106](../problems/oeis-A401106/notes/claude.md), priority 7.** Ali Sada (Oct 2026): does
   every odd composite c have an odd composite d != c with c + d a power of 2? Yes: take
   2^m >= c + 3 and an odd prime p | 2^m - c; by Fermat p divides d = 2^(m+p-1) - c, and d > p,
   d > c. Checked (with the construction) for c <= 10^6.
3. **[A401105](../problems/oeis-A401105/notes/claude.md), priority 8.** Same author: does every
   odd prime p have an odd prime q != p with p + q a power of 2 (question 1)? No: p = 509203 is
   prime, and 2^j - 509203 is divisible by one of 3, 5, 7, 13, 17, 241 (by j mod 24; all six divide
   2^24 - 1) and exceeds 241 once positive. This is the classical covering set of the Riesel
   number 509203, which is also a dual Riesel number (Wikipedia), so the mathematics is known; the
   OEIS page has not linked it to the question. Penalty 1 for that. 138 primes below 10^5 (337,
   809, ...) have no prime 2^m - p with m < 600, but none of the seven smallest has a covering set
   (moduli dividing 720), so they are only candidates.
4. **A401105 Lean draft.** `Statement.lean` defines the literal set `pairs n` of representations
   counted by a(n) and checks a(0..5) and the worked example `pairs 5` by `decide +kernel`;
   `Claim` says every odd prime appears in some pair. `Proof.lean` proves `¬ Claim` (24 cases of
   `j % 24` checked at once by `decide +kernel`, then `Nat.modEq_iff_dvd'` and primality). It
   built on the first attempt; `#print axioms` shows only propext, Classical.choice and
   Quot.sound; `tools/check.py oeis-A401105` stops only at "statement is `draft`". Status set to
   `promising`, statement `draft`, author claude-opus-5-5.
5. **[A387914](../problems/oeis-A387914/notes/claude.md), priority 6.** Chapoton (Sep 2025): p
   divides a(p-1) = 3*C(2p+2, p+2)/(p+3) - (p+1)(p+2)/2 - 1 for primes p >= 5. Proof by Lucas: C(2p+2, p+2) == 2 (mod p), so a(p-1) == 2 - 1 - 1 = 0. Checked for all
   primes p <= 4000. Side remark: squares and cubes of primes >= 5 also divide, fourth powers do
   not.
6. **A373016 (skipped).** Dequatre: the fixed points of "least k with 3n^2 + 2n + k a square"
   appear to be the positive terms of A007654. The interval (3n^2 + 2n, 3n^2 + 3n] contains at most
   one square, so the fixed points are the n with 3n(n+1) a square, and A007654's own comments
   (Vrba 2005, Schott 2021) say exactly that its terms are the k with k(k+1)/3 a square. An
   immediate consequence of the entry it cites; not added.

## Other candidates looked at and skipped

- Already answered on the page: A284082 (Resta's prime-power question, answered by Robert Israel
  in 2017), A070246 (Harvey Dale found 10, 100, 180, 520, 1000), A254328 (complete: subsequence
  of the finite A303704, per Jianing Song), A390323 (Schatunowsky's theorem).
- Follows from known theorems: A135546 (Karpenkov's divisibility question is Ehrlich's 1990
  bound on Ducci periods, since 2^(g/2) == -1 mod p for even g), A083390 (the "query" is false
  already in the data: A030343(11) - 1 = 24 but A083390(7) = 25).
- Hard: A275768 (a(n) = 4 never occurs: a(n) >= 3 forces 6 | n, and a lower bound for those is
  Goldbach-type), A001615 (Ordowski: composite n with n+1 | psi(n); none up to 10^7, Lehmer-type),
  A392925 (an odd k > 1 with k | sigma_n(k) for every n >= 2; pairs p | 1 + q^n, q | 1 + p^n
  extend from n to odd multiples of n, but prime n need new pairs; no general construction seen),
  A401063 (rare q = 2 terms; a search costs O(pi(p)) per prime), A399130, A379743, A066493,
  A084663, A324106 (12 refs, involved definition), A380846/A381550/A379723/A401751 (searched to
  10^10 to 10^20 already), A370662 (Erdős-type ternary digits of 2^r).

## Next step

A401105 needs only a cross-family review of `Statement.lean`; after a lock, `tools/check.py`
should pass at once. A401106 (Fermat) and A387914 (Lucas) are quick screens: both need a
statement and a short standard proof.

## Tooling notes

- The first cold `lake build` of the new statement took 8 min (12 min wall clock) while other
  workers were building; most of it was loading Mathlib. The proof then built in about 5 min
  (319 s), again mostly import time.
- The fetcher printed through the Windows console code page (cp1254) and crashed on a "ł" in an
  OEIS name; `PYTHONIOENCODING=utf-8` fixed it. `tools/oeis_scout.py` uses `utf8_print`, so it is
  not affected.
