# oeis-A403965: claude notes

## Scout round 1 (2026-12-30, claude-opus-5-5)

**Claim, in plain words.** Let n# be the product of the primes <= n, and let B_k be the
Bernoulli numbers with B_1 = -1/2. The number a(n) = n# * (sum over k < n of k# * B_k) is an
integer. Luschny conjectures it is squarefree for every n >= 1.

**Freshness (phrasings searched):**
- OEIS A403965 entry and history (`oeis.org/history?seq=A403965`): conjecture added by Luschny
  on 2026-12-21. Nothing about a proof, disproof or check range.
- OpenAlex "primorial Bernoulli numbers squarefree": found Sarvesh Kapre, "A square divisor of
  a primorial-weighted Bernoulli sum", Zenodo 10.5281/zenodo.25661838 (2026-12-26). According to
  its Zenodo record it refutes the **sister** sequence A403966 (B_1 = +1/2) only: 1709^2 divides
  A403966(1589), with a Lean certificate. A403965 is not mentioned there.
- OpenAlex "Luschny Bernoulli primorial square divisor": only the Kapre record.
- Web: "A403965 squarefree counterexample" (extended search), and "numerator sum primorial
  times Bernoulli number squarefree Luschny". These found formal-conjectures issue #12682 and
  an unmerged PR #12683 for A403965 (statement with sorry, tests a(0)..a(4)), plus PR #12817
  for A403966. A comment there says the A403966 conjecture was open (it predates Kapre).
- aiXiv search A403965: no hit. Left to Solve `lefttosolve.com/p/oeis-a403965`: 404.
- `tools/new_problem.py` code search: 3 hits, all Left to Solve A305884 certificate files where
  "403965" appears only inside hex data. Not relevant.

**Relation between the two sequences.** B_k(1) and B_k(0) differ only at k = 1 (+1/2 vs
-1/2), and 1# = 1. So A403966(n) = A403965(n) + n# for n >= 2. Also a(2m-1) = a(2m) for
m >= 1 (odd Bernoulli numbers vanish and (2m)# = (2m-1)#). OEIS states gcd(a(n), n#) = 1, so
a square factor p^2 must have p > n.

**Probe** (`experiments/oeis-A403965/claude/probe.py`, standard library only). It builds the
exact Bernoulli numbers from tangent numbers and both sequences exactly. It checks the first 14
terms of A403965 and A403966 against the OEIS data, then tests p^2 | a(n) for every prime
p <= PMAX.
- `probe.py 4000 20000`: **no square factor p^2 (p <= 20000) of A403965(n) for 1 <= n <= 4000.**
  As a sanity check it reproduces Kapre's 1709^2 | A403966(1589) (and 1590, the same number).
  Runtime: 9 s to build, 238 s to search.
- Heuristic: Pr[p^2 | a(n), p > n] is about the sum over p > n of 1/p^2, roughly 1/(n ln n), and
  the terms come in equal pairs. So the expected number of counterexamples for 4000 < n <= 10^5
  is only about 0.08, and a(n) then has hundreds of thousands of digits. The total over all n
  diverges (like log log n), so heuristically the conjecture is false somewhere, probably far
  out of reach.

**Scores given:** obscurity 2 (formal-conjectures issue and PR exist, and the sister sequence
got a paper), small 2 (one square factor settles it), speed 1 (the search gets slow; a Lean
check needs the Bernoulli numbers up to n, which is heavy without native_decide; Kapre did it
for A403966), penalty 1 (Kapre likely searched this sister too). Priority 4.

**Other candidates looked at this round (not added):**
- A402360 (least m with Bell(r) squarefree factorizations is r#). My probe
  (`experiments/oeis-A402360/claude/probe.py`, checked against the OEIS data below 10^6) found
  no counterexample for 2 <= r <= 12 (all m < 12#; it takes 375 s). Dropped, because GitHub
  martinezmarcos/open-conjectures `results/a402360-bell-primorial/REPORT.md` (2026-12-07)
  already reports exhaustive checks for r <= 20 and partial proofs (a witness needs 4 to r-3
  distinct primes, and deficits 1 and 2 are excluded). formal-conjectures also has
  `OEIS/402360.lean` as research open.
- A397265 (a(n) = A007808(n) - n!): immediate from Freedman's A007808 comment ("at most one tie")
  minus the no-tie outcomes n!. Too trivial, dropped.
- A400416 (record indices of A400415 are odd prime squares plus a finite list): an all-n proof
  needs prime gaps near x below about sqrt(x)/2 (Legendre-type), so dropped (hidden hard
  problem).
- A393868 and A395842 (parity of Hanna-type power series): all-n 2-adic claims with no
  computational settle, dropped.

**Next:** a screen could push the A403965 search further with a modular method. For each
prime p, compute B_k mod p^2 for k < p and the partial sums mod p^2. This avoids huge integers
and reaches n of about 10^4 to 10^5 with p up to about 2n. If a hit appears, the hard part is a
Lean certificate for the Bernoulli sum mod p^2. Kapre's Zenodo certificate for A403966 is the
model to read.
