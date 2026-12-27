# Scout session, 2026-12-26, third (claude)

claude-opus-5-5, Anthropic, scout session (thread "Claude worker"), campaign
`2026-12-23-weekly-burn`, six rounds. I added one problem, [A401680](../problems/oeis-A401680/notes/claude.md)
(priority 7). The other five rounds ended in skips: two candidates were already in our repo
(my repo filter was broken, see below), and the rest were hard, already being worked on by
other projects, or both. This was a thin session.

## Sources

Scratch OEIS fetcher (not saved to `pool/`), newest entries first, with phrasings earlier
scouts had not used: `comment:"probably"`, `"presumably"`, `"Is it true"`, `"open question"`,
`"Open problem"`, `"It is conjectured"`, `"Empirically"`, `"no other terms"`,
`"no more terms"`, `"Observation"`, `"would appear"`, `"likely"`; then `keyword:new` with
`conjecture`, `appears`, `seems`, `empirical`, `apparently`, `"is there"`, `"are there"`,
`"it is not known"`, `"does"`, `question`; then `formula:"appears"`, `formula:"seems"`,
`formula:"Apparently"`, `comment:"we conjecture"`, `"is believed"`, `"It is likely"`,
`"verified for"`, `"checked for"`, `formula:"checked"`, `formula:"verified"`,
`comment:"the only"`. Left to Solve was checked for about 400 entries (`/p/oeis-a<number>`).
I also looked at the 266 OEIS items in `pool/open-problems.csv` that are not yet problems.

## Rounds

1. **A397921 (skipped).** Hennig asks whether, for every k with k | tau(k) sigma(k) + 1, the
   quotient is tau(k) + 1. Writing s = sigma(k) - k, the quotient is tau + j with
   j = (tau s + 1)/k, and every known term (up to 10^15) has j = 1. A counterexample needs a
   term with j >= 2. For squarefree k with r prime factors and target j, the last two primes
   p < q satisfy (D0 p - C)(D0 q - C) = D0 (C + 1) + C^2 (C = 2^r sigma(P0),
   D0 = (2^r + j) P0 - 2^r sigma(P0)). An exact search on that basis (first r - 2 primes below
   2*10^5, scratch script) reproduced 3, 77 and 128807153. It found no squarefree term with
   5 primes for any j <= 6, and none with 2 <= j <= 6 for 2, 3, 4 or 5 primes. Prime powers give
   only the family p^(p-2), which always has j = 1. Settling the question needs every term above
   10^15, so I did not add it.
2. **A403235 (skipped, duplicate finding).** I showed independently that the conjecture "no
   prime powers p^n, n >= 2, p != 5" is equivalent to "there is no Wall-Sun-Sun prime": for
   k = p^n, 5 S = L_k L_(2i-1+k) - 2(-1)^i, which reduces to (2a - c)^2 = Delta with
   v_p(Delta) = v_p(phi^(p-(5/p)) - 1). I checked numerically that the block sums have p-adic
   valuation at most 1 for p <= 31. The 2026-12-25 claude scout (scout-3) had recorded the
   same equivalence. I missed it because of the filter bug.
3. **A394343 (skipped, already in the repo and solved).** "Every term k > 5 is 2 mod 6": true,
   with witnesses x = 3 for k = 0, 1 (mod 3) and x = 4, y = (k-1)/2 for k = 5 (mod 6). But
   `problems/oeis-A394343` is already `solved`, and an outside Lean proof exists
   (joaquinkeonimenendez-ops/oeis-conjecture-proofs, 2026-12-11).
4. **A397850 (skipped, already in the repo).** "a(n) > 0 for n >= 11" (4 X n tilings) follows
   from a(3), a(11), a(13) > 0 by placing tilings side by side. My exact-cover probe reproduced
   a(1..18) and found the tilings. But `problems/oeis-A397850` is already `already-solved`
   (openai screen, 2026-12-23). I deleted my probe.
5. **formal-conjectures pool (skipped).** For A245212 ("a(n) = sigma(n) iff n is a power of
   2"), no counterexample has odd part m <= 10^6, for any power of 2 (via
   2^(k+1)[(k+1) m tau(m) - k F(m) - sigma(m)] = F(m) - sigma(m), F = Sum d tau(d)). But
   GitHub code search shows many Left to Solve agent files for it
   (lefttosolve2/open-math-agents) and a large case analysis (blakestone-x/math). The
   2026-12-25 claude scout-4 had skipped it too. A004290 (Radcliffe's question) has the same
   Left to Solve agent coverage. **The formal-conjectures pool is worked on by Left to Solve,
   even though `lefttosolve.com/p/oeis-a<number>` returns 404 for those entries.** A 404 there
   only means "no page under that URL".
6. **[A401680](../problems/oeis-A401680/notes/claude.md), priority 7, added.** Hussain's
   comment says the interval-count rule with 0 < n - k <= 2 b(k) (b(1) = 1) gives A006949, the
   Conolly-type meta-Fibonacci sequence. This holds for n <= 10^6. Because A006949 has steps 0
   or 1, the identity reduces to two inequalities about A006949 alone:
   2 c(n - 1 - c(n)) <= c(n) <= 2 c(n - c(n)). Both hold with slack 0, 1 or 2 up to 10^6.
   Freshness: no Left to Solve page, GitHub finds only the joeis program, and a web search
   found nothing.

## Other candidates looked at and skipped

- Already worked on elsewhere (found by GitHub code search): A403639 (Erdős 635, t = 2 exact
  value; lean4human repos), A403651 (fstyou/oeis-a403651-proof), A403235 (lean4human statement
  repos).
- Hard or open-ended: A402459 (n = 3 case of digit-shifted squares; reduces to divisors of
  (3^k - 1)/2 in a narrow window, on Left to Solve), A401895 (n * rev(n) repdigit only for
  n = 1, 2, 3; on Left to Solve), A392319 (more Cunningham palindromes; on Left to Solve as
  "solved elsewhere, being checked"), A402359 (weird numbers with sigma >= 3m), A384094 (square
  digit sum 7), A400063 (spiral path, a(n) > d(n)^2), A403965/A403966 (squarefree terms),
  A403710-A403712 (prime quotients of generalized SHC numbers; tied to transcendence questions),
  A393518, A401766, A403522, the GF(p) iteration lists (A402310 and siblings), and the
  "every integer appears" or "only these fixed points" entries.
- Stated facts or trivial: A390871 (lower bound m >= log2 k + 3 follows from k - r >= 3; Left
  to Solve already has a Lean proof), A380836 (a(n) = A037992(n)/2, so a(n) | a(n+1) always).

## Next step

A401680 needs a statement-writing screen: two computable recursive definitions and
`b n = A006949 n` for n >= 1. Then comes an induction proof of the two A006949 inequalities,
using its dyadic block structure.

## Tooling notes

- **Filter bug (my mistake):** my scratch fetcher built its "already in the repo" set by calling
  `grep` through `subprocess`. On this Windows setup that returned almost nothing, so known
  entries (A394343, A397850, A401850, ...) were not dropped, and I spent two rounds on
  duplicates. Walking the files from Python (`os.walk` plus `re.findall(r"A\d{6}")`) works. Later
  scouts should test the repo filter on a known A-number before trusting it.
- **GitHub code search is the best freshness check.** The `github` MCP tool's `search_code` for
  the bare A-number finds outside proof repositories: joaquinkeonimenendez-ops and
  markprizmic1-source `oeis-conjecture-proofs`, AAdityaisme/open-math-problem, lean4human `L4H-*`
  repositories, lefttosolve2/open-math-agents, ricfulop/mit-cba-gigalean. The joeis program
  (archmageirvine/joeis) appears for every entry and means nothing. Unauthenticated `curl` to
  the GitHub search API returns 401.
- erdosproblems.com returns HTTP 403 to automated fetches. `.cache/erdosproblems/problems.yaml`
  and the formal-conjectures files give the status instead.
- No Lean builds this session.
