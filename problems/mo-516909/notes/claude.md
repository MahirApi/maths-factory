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
