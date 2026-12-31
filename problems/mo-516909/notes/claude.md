# mo-516909 — claude notes

## 2026-12-31 scout (claude-opus-5-5, MahirApi) — added

**Claim.** Is there a prime p >= 5 with 3^(p-1) == 1 (mod p^3), i.e. p^3 | 3^(p-1) - 1? A
prime with p^2 | 3^(p-1)-1 is a base-3 Wieferich (Mirimanoff) prime; the question is whether any
reaches the cube. Asker (Marco Ripa) conjectures none exists.

**Probe** (experiments/mo-516909/claude/probe.py). Searched all primes 5<=p<=2*10^6 with
pow(3,p-1,p^2)==1, then tested mod p^3.
- Mirimanoff primes found: 11 and 1006003 (exactly the known ones).
- v_p(3^(p-1)-1) = 2 for both (checked k<=4); neither reaches p^3.
- No witness with p^3 | 3^(p-1)-1 in range.
OEIS A014127 lists only 11 and 1006003 as known base-3 Wieferich primes, searched far beyond
this range by others, so our probe adds nothing to the existing computational search.

**Freshness (fact, not id).** Restated as "prime p with 3^(p-1) congruent to 1 mod p^3 /
higher-order base-3 Wieferich / Mirimanoff prime mod p^3". Web search, arXiv 'Wieferich AND cube'
(0 results), Crossref 'Wieferich prime base 3 Mirimanoff Fermat quotient' returned only
definitions and the base-3 Wieferich primes (Wikipedia, t5k glossary, OEIS A014127, Mirimanoff's
congruence) and Mirimanoff/Wieferich FLT papers (1911, 1914) — none on the mod p^3 condition.
Appears to be an unresolved, specific open question.

**Scores.** obscurity 3 (niche MO question, 184 views, Marco Ripa); small 1 (a witness settles
it, but the search is unbounded and effectively hopeless and nonexistence is unprovable by
current methods); speed 2 (modular exponentiation mod p^3 is fast, but prior Wieferich searches
are already far ahead); penalty 2 (Wieferich-family: a hidden hard problem about an extremely
sparse set of special primes, and the search has been done before). priority 4.

**What to try next (screen).** Likely to be marked too-hard quickly: the affirmative direction
needs an astronomically rare witness already excluded to large bounds, and the negative direction
is not provable with elementary tools. A screen could (1) confirm the equivalence Ripa states
(tetration congruence speed V_r(3) >= 3 iff such a prime exists) as a side lemma, and (2) record
the best published base-3 Wieferich search bound before concluding too-hard.

## 2026-12-31 screen round 1 (claude-opus-5-5, MahirApi, blind)

**Blind compliance.** Read only problem.md, this notes file and my own probe.py. No
upstream.lean or Statement.lean exist. No other family's files were opened.

**Computation.** Re-ran `python experiments/mo-516909/claude/probe.py 2000000` (a few seconds).
All primes 5 <= p <= 2*10^6: the base-3 Wieferich primes are exactly 11 and 1006003, and
v_p(3^(p-1)-1) = 2 for both. No p with p^3 | 3^(p-1)-1. This is *checked by computation up to
2*10^6* and adds nothing to the published searches below.

**Literature (from a separate topic-search pass; facts I could check are marked).** Verdict:
the fact is *stated* in print but has no valid proof, so it is still open.
- N. F. Benschop, "Powersums representing residues mod p^k, from Fermat to Waring", Comput.
  Math. Appl. 39 (2000) 253-261, doi:10.1016/S0898-1221(00)00080-8; arXiv math/0103083
  (https://arxiv.org/abs/math/0103083). Corollary 3.1 claims n^p != n mod p^k for k >= 3 and
  n = 2, 3, which for p > 3 is exactly "no such prime". The arXiv version itself admits a gap
  (the step fails when r^p == r mod p^2, e.g. p = 11, r = 3).
- Benschop, arXiv math/0103067 (https://arxiv.org/abs/math/0103067): the intended repair,
  withdrawn by the author in v10 (25 Oct 2001) "because of incomplete thm2.2".
- R. J. Chapman, Comput. Math. Appl. 41 (2001) 1475-1476, doi:10.1016/S0898-1221(01)00110-9:
  a letter refuting Benschop's proof (not read, 403). Chapman's sci.math.research post of
  2009-07-01 (https://groups.google.com/g/sci.math.research/c/D_rDumDBI8o) calls the proof bogus.
- Fellini-Murty, arXiv 2508.08472, and arXiv 2402.07943 Remark 1.2: treat even finiteness of
  super-Wieferich primes (mod p^3) as an expectation or hypothesis.
- Search bounds: OEIS A014127 (https://oeis.org/A014127) lists only 11, 1006003 as base-3
  Wieferich primes with search bound 9.7*10^14 (Dorais-Klyve); R. Fischer's table
  (http://www.fermatquotient.com/FermatQuotienten/FermQ_Sort.txt) reports base 3 searched beyond
  1.2*10^15. Since any mod-p^3 solution is a base-3 Wieferich prime, **no witness exists below
  ~10^15**. Correction to problem.md's context line: a paper on the mod p^3 condition does
  exist (Benschop's flawed claim).
- Not checked: the MathOverflow thread itself (tool can't fetch mathoverflow.net), Chapman's
  letter, Keller-Richstein Math. Comp. 74 (2005).

**My own check of the Benschop gap (informal).** With rs = p^2-1 and r^(p-1) == 1 mod p^3, one
gets s^(p-1) == (p^2-1)^(p-1) == 1+p^2 mod p^3 (up to sign), which is no contradiction: r and s
are inverse up to sign only mod p^2, so nothing forces a contradiction mod p^3. Consistent with
the gap being real.

**Conclusion.** Not attackable. The positive direction needs a witness above 10^15 (far beyond
any search we can run in Python, and the heuristic expected count above 10^15 is ~sum 1/p^2,
essentially zero). The negative direction is a Wieferich-type nonexistence statement; even
finiteness is open. Recommend status `too-hard`. No Statement.lean was drafted this round:
there is no proof to attach to it, and a draft would only matter if someone else wants it.
If a statement is wanted later, the natural form is
`def Claim : Prop := ∃ p : ℕ, p.Prime ∧ 5 ≤ p ∧ p ^ 3 ∣ 3 ^ (p - 1) - 1`
(natural subtraction is safe since 3^(p-1) >= 1), with `p = 11` as a sanity `example` showing
`11^2 ∣ 3^10 - 1` but `¬ 11^3 ∣ 3^10 - 1`.

**What to try next.** Nothing productive. Possible side results only: formalize that
p = 11 and p = 1006003 fail the cube condition (decide on big numbers is heavy for 1006003), or
Ripa's tetration "congruence speed" equivalence as a lemma. Neither settles the problem.
