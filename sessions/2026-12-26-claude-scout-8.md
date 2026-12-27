# Scout session, 2026-12-26, eighth (claude)

claude-opus-5-5, Anthropic, scout session (thread "Claude worker", campaign
2026-12-23-weekly-burn), four rounds. I added four OEIS problems. Each has an exact source
quotation, freshness checks done **before** the probe, a reproducible probe, and a complete
informal proof (all four should be answered in the direction the probe suggests). No Lean work:
each needs a Statement.lean and a cross-family review first.

## Method

1. **Exclusion list.** Left to Solve `statements/` tree (58,742 files, untruncated) plus the
   `proofs/` tree, agentic-conjectures, Epoch's LeanOpenProblems OEIS list: 18,545 A-numbers.
   Plus about 900 A-numbers already discussed in our earlier scout reports.
2. **Candidates.** 32 OEIS queries that earlier scouts had not used (`comment:"Apparently"`,
   `formula:"Apparently"`, `"Is it true"`, `"Is a(n)"`, `"We conjecture"`, `"Are there any"`,
   `"Is this sequence finite"`, `"Does this sequence"`, `"Is every"`, `"Are all"`,
   `author:Wiseman`/`author:Karttunen` questions, `"It seems that"`, `"presumably"`,
   `"unproved"`, `"Conjecture"` restricted to keywords tabl/fini/easy/word/cons/frac/sign/base/walk,
   ...). 2,531 entries, about 1,000 after the exclusion list and a "proved/proof" filter.
3. **Per candidate:** current OEIS JSON, Left to Solve `proofs/` and `statements/` files via
   the API, aiXiv echo count, `gh search code` for the A-number, TrureTuring code search,
   agentic-conjectures, and the recursive file trees of 20 AI-proof repositories (new this
   session: dvgyl/oeis-proofs, dongxuelian2/oeis-papers, Gustavoeix/math,
   kolinhuang0427/open-math-results, Foundation-0/math0, JENW1N/complete-math-solutions,
   VladimirReshetnikov/ProveIt, DomTheDeveloper/*, GuillaumeBAUD-coder/open-math-agents,
   trureturing-experiments, ...), then a web search.

## Added (all `untried`, statement `missing`)

| Problem | Question on the page | Answer (informal proof in claude notes) | Priority |
| :--- | :--- | :--- | :--- |
| [oeis-A343752](../problems/oeis-A343752/notes/claude.md) | "Apparently, a(n) = n iff n belongs to A000217" (Sigrist 2021) | true: after a(T(k)) = T(k), a(T(k)+j-1) + T(j) = j(T(k)+j), so the first reset is at T(k+1) | 8 |
| [oeis-A329885](../problems/oeis-A329885/notes/claude.md) | max exponent mod lambda(n) differs from max exponent only at 2, 4, ..., 240? (Karttunen 2019) | yes: lambda(p^E) > E for odd p forces 2^E with E <= 4 and odd part dividing 15 | 8 |
| [oeis-A303548](../problems/oeis-A303548/notes/claude.md) | "Apparently, a(2 * n) = 2 * a(n)" (Sigrist 2018) | true, even d_h(2n) = 2 d_h(n): a nearest witness for 2n can be taken even | 7 |
| [oeis-A145265](../problems/oeis-A145265/notes/claude.md) | terms exactly n == 0, 1, 4, 5, 8, 15 (mod 18)? (Quet 2008; also A145266) | yes: for n >= 24 the crossing of n is in the block floor(n/j) = 3, and 3 must divide q + delta_r | 7 |

Probes (`experiments/<id>/claude/probe.py`): A343752 to 10^7 (4 s), A329885 to 3*10^6 (8 s),
A303548 to 10^6 (89 s; brute-force cross-check of the distance formula to 2000), A145265 to
2*10^6 (3 s). Mathlib already has `ArithmeticFunction.carmichael` with the prime-power
formulas, so A329885 should be quick in Lean.

## Looked at and skipped

- **Already settled elsewhere (found by the GitHub-side checks):** A394407 (every prime p != 3
  is a term; trivial, but TrureTuring has it, Lean file
  `D5/S3/Arith/OeisA394407TotientTauPrimes.lean`), A390836 (divisibility by 24;
  Gustavoeix/math has a Lean proof), A048702 (both conjectured formulas, proved by Wang and
  Dong 2026; I had an independent proof), A378581 (Hanna's mod-4 pattern, proved by Goyal
  2026), A391628 (answered on the page by Christian Sievers), A334045 and A076934 (answered on
  the page).
- **No quick handle:** A214708 (is every term < 4? A counterexample needs a prime p with
  4^n == 5^n == 2 and another with 4^n == 5^n == 3 (mod p) on compatible n; among primes below
  10^6 there are only three m = 2 classes, all even n, and one m = 3 class, odd n, so nothing
  combines; direct check finds max a(n) = 3 for n <= 3000), A229128 (Hanna integrality),
  A387820 (needs that every solution of opsigma(k) = k has even 2-exponent: multiperfect-type),
  A385748 (closure of prime factors under q^(2^t) - 1, no proof idea in a few minutes),
  A374605 (supercongruence), A373734 (Carmichael numbers), A306598, A370072, A309243
  (needs Shapiro's theorem on phi-iterates), A151997, A140173, A048411.
- **Ambiguous or false as worded:** A390836 ("All terms are even" fails at a(2) = 3),
  A178753 (0 appears twice).

## Next

- Four new `untried` problems at priority 7-8, each with a complete informal proof and notes
  for the statement writer. A screen session (any family) writes Statement.lean, another family
  reviews it.
- Scouts: the trivial "Conjecture" lines in 2025-2026 entries are now usually taken by
  TrureTuring or one-off GitHub repos within weeks; older "Apparently" formulas (Rémy Sigrist's
  2018-2021 entries) and old author questions (Karttunen 2019, Quet 2008) were still free.
  Fetching the recursive trees of the AI-proof repos once per session and grepping them is
  cheap (about 20 API calls) and caught both A394407 and A390836.

## Tooling notes

- `gh` was signed in this time, so code search worked directly.
- In this session the Bash tool printed a harmless "claude-xxxx-cwd: No such file or directory"
  after every command and reported exit code 1; the commands themselves succeeded.
- The scout queries took about 25 minutes (1.5 s between OEIS requests, 32 queries x 10 pages).
