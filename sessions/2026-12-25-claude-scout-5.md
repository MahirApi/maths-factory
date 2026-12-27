# Fifth scout session, 2026-12-25 (claude)

claude-opus-5-5, Anthropic, scout session, six rounds. I added four problems. For one of them
(A386623) the quick probe found the witness that answers the question, so, following
docs/problem-selection.md, I carried it on within this session to a draft Statement.lean and a
Lean proof of the witness. That proof counts only after another model family locks the
statement. The other three have exact source quotations, reproducible probes and complete
informal proofs in the claude notes.

Sources: the saved scout lists (about 219 entries not mentioned anywhere in the repo, mostly
weak: theta-constant identities, asymptotics, prime-distribution questions), then two new
OEIS query batches run with a scratch fetcher (not saved to `pool/`): `comment:"Conjecture: the
only"`, `comment:"Is it true"`, `formula:"Conjecture" keyword:mult`, `comment:"Conjecture"
keyword:fini`, `comment:"conjecture" keyword:frac`, `formula:"Apparently" keyword:easy`, and
`comment:"Are there"`, `comment:"Is there"`, `comment:"not known whether"`,
`comment:"open question"`, `comment:"unknown whether"`, `comment:"open problem"`. The second
batch (open yes/no questions in comments) was much more productive than the conjecture
searches.

## Rounds

1. **[A386623](../problems/oeis-A386623/notes/claude.md), priority 9, witness found.**
   Gosnell and Israel (Aug 2025): "a(1) = 1 and a(7) = 1925 have k - A224787(k) = 1. Are there
   any others?" (A224787 = sum of cubes of prime factors with multiplicity). Writing k = m*P
   turns the equation into a cubic in P for each cofactor m; a search over m <= 2*10^7 (83 s)
   found **k = 8025266717 = 13*383*827*1949**, and 8025266717 - (13^3 + 383^3 + 827^3 + 1949^3)
   = 1. So the answer is yes. The number is already in A185960 (sums of cubes of the first
   divisors), but nobody had linked it to the question. Drafted Statement.lean and a Proof.lean
   (factorization by Mathlib's `Nat.primeFactorsList_ofNat` simproc, then `norm_num`).
   Status `promising`, statement `draft`.
2. **[A386776](../problems/oeis-A386776/notes/claude.md), priority 7.** Robert Israel
   (Mar 2026): "Are there any composite n with a(n) = 2?", a(n) = number of divisors d with
   d^d == d^n (mod n). Answer no: for a prime q | n, d = n/q works (if q | d then n | d^2;
   otherwise Fermat gives q | d^(n-d) - 1 and d | d^d). Checked n <= 10^5.
3. **[A391598](../problems/oeis-A391598/notes/claude.md), priority 7.** Gosnell and Israel
   (Jan 2026): can a prime (2x^2 + 2xy)^2 + (x^2 + y^2)^2 (0 < y < x) come from two pairs?
   Answer no: parity makes X = 2x(x+y) even and Y = x^2 + y^2 odd, a prime has one such
   representation X^2 + Y^2, and the legs (one odd, one even) recover x and y. Checked all
   values below 4*10^14 (x <= 3000).
4. **A386669 (skipped).** Hanna: for the g.f. Sum_n x^n (1 + x^n)^(n^3), "a(n) = 0 iff n is an
   odd prime". The coefficient is
   a(N) = Sum_{de = N} [C(d^3, e-1) + (-1)^(e - d^3 + 1) C(e, d^3 - 1)], which gives a(p) = 0 for
   odd primes at once, and I confirmed the conjecture for N <= 3000. But the terms have both
   signs (a(123) = -61057257236, as in Hanna's b-file; the "nonn" keyword is wrong), so
   nonvanishing for all composites needs a delicate dominant-term estimate. Not added
   (small 1, speed 1).
5. **[A391636](../problems/oeis-A391636/notes/claude.md), priority 7.** Martinez (Jan 2026):
   are the fixed points of A088116 (sum of digit times the number with that digit deleted)
   only 36*10^j and 1314*10^j? Alekseyev searched to 10^25. I rewrote the condition as
   Sum_j d_j 10^j (10 - P_j - 10 Q_j) = 0 (P, Q = digit sums below and above), showed the digit
   sum is at most 19, and for each digit sum the equation is a finite carry automaton read from
   the bottom digit. The automaton has no cycles and accepts only 36 and 1314: a complete
   computer proof (informal; the Lean side is the hard part, speed 1).
6. **A386304 / A386257 (skipped).** Gosnell and Israel: is there a k > 1 with both k - s(k) and
   k + s(k) squares (s = sum of squares of prime factors with multiplicity)? Equivalently
   (s, sqrt(k^2 - s^2), k) is a Pythagorean triple of a special shape. None for k <= 3*10^7
   (76 s), and no proof idea. Not added.

## Other candidates looked at and skipped

- Already resolved on the page (my fetcher had no resolution flag at first): A390815 (both
  conjectures proved, with a Lean proof, by Yufeng Liu, Nov 2026), A372430 (Wiseman's "4100 is
  the only number whose binary indices are a subset of its prime indices" was disproved on
  Dec 17 2026 by 2^87 + 2^49; my heuristic count had predicted counterexamples near 2^64-2^100),
  A345754, A296306 (all four conjectures follow from the formulas in the entry), A401383,
  A396380 (a(n) = 4 found), A111062 (the recurrence follows from Barry's production matrix,
  and is a three-line check from A000085's recurrence; possible quick filler).
- Classical consequences: A316584 / A316586 (T(p, p) = p^2 is the count of unipotent 2x2
  matrices over F_p, Fine-Herstein), A327123 (Cesaro's gcd-sum identity), A391105 (the
  converse is a Wolstenholme-type open problem), A363151 / A363152 (cubefree denominators follow
  from von Staudt-Clausen).
- Hard or no handle: A393526 (no collisions of a*b*c*r for x <= 1500, but nonexistence is a
  Diophantine problem), A380153 (even terms; searched far by Alekseyev), A401784 (none below
  10^20), A386669 (above), Goldbach/twin-prime-type entries, asymptotics, theta constants.

## Next step

A386623 needs only a cross-family review of Statement.lean: `lake build
MathsFactory.OeisA386623.Proof` succeeds (27 s once Mathlib is loaded), `#print axioms` shows
only propext, Classical.choice and Quot.sound, and `tools/check.py` currently stops only at
"statement is `draft`". A386776 is the quickest of the rest (Fermat plus divisibility), then
A391598 (uniqueness of p = X^2 + Y^2). A391636 needs a verified automaton in Lean.

## Tooling notes

- The first proof build failed after 13 minutes with `failed to allocate 2073704 bytes for file
  ...DeriveTraversable.olean.private` while another worker ran a full `lake build`; a plain
  rerun worked. A `session.py sync` during a build also aborts it ("module source file changed
  since build began"), because the rebase rewrites the files. Avoid syncing while a build runs.
- `oeis_scout.py` keeps only lines with "Conjecture/It appears/Empirical", so open questions
  phrased "Are there ...?" or "Is there ...?" never reach the saved lists, although they were
  this session's best source. Widening that filter would help later scouts.
