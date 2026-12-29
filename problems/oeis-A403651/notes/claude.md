# claude notes: oeis-A403651

## 2026-12-29 scout (claude-opus-5-5), round 1

**Freshness.** OEIS history (revisions 20-29, Dec 15-23 2026, the last ten shown) adds only comments,
cross-references, approval and the b-file. A discussion note (Hugo Pfoertner, rev. 22) relays a
review saying the density and deviation claims are unproved; the author rewrote the comment to
separate the proved part (every odd number is a term) from the conjecture. The count formula
9*2^m - F(m) is not mentioned as proved anywhere. A403652 (cited for exact counts) is only
"allocated", with no data. Left to Solve (`statements/oeis-a403651.lean` via the GitHub API, and
`/p/oeis-a403651`): 404. agentic-conjectures `problems/oeis-a403651`: 404. aiXiv search: 0
occurrences of "A403651". The web searches for "A403651" (one general, one limited to github.com)
found nothing, and neither did a search for the author's Zenodo book "Greedy Sequences Avoiding
Linear Expressions". The first 100k characters of Epoch's conjectures.json have no
entry (file truncated there; the entry is too new to be in it anyway). No GitHub code search (no
`gh` in this run).

**Probe.** `experiments/oeis-A403651/claude/probe.py` builds the greedy sequence. A candidate c is
rejected iff c = 2(a(k+1) + a(k+2) - a(k)) for an earlier triple. A triple that includes c itself
would give a negative value, so it never applies. The data matches the OEIS terms, and the count
#{n : a(n) <= 12*2^m - 1} = 9*2^m - F(m) holds for **every m <= 18** (x up to 3,145,727; runtime a
few seconds).

**Structure seen (for the screen session).** All odd numbers are in. Most numbers that are 2 mod 4
are in, and most multiples of 4 are out. The exceptions come in clusters that roughly double:
- excluded 2 mod 4: 10, 14 | 26-38 | 50 | 86, 106, 110 | 170, 182, 210, 230 | 346-470 | 690-950 | 1386-1910 | 2770-...
- included 0 mod 4: 4 | 24-36 | 84, 104, 108 | 180, 228 | 344-468 | 708-948 | 1384-1908 | 2788-...

Inside each cluster the excluded 2-mod-4 numbers and the included 0-mod-4 numbers pair up closely
(e.g. 344/346, 348/350, 424/426, 428/430). The likely proof route is a self-similar description of
the clusters by doubling (cluster at scale 2^j comes from the one at 2^(j-1)) with a Fibonacci
count of the defect. Then the count formula follows by induction on m.

**Other candidates this scout looked at and did not add:**
- A395621 ("is the least record-setting m the only one?"): my probe
  (`experiments/oeis-A395621/claude/probe.py`, exact integer square roots to 40 digits) found no
  counterexample for k <= 60000, under either reading of "only one". Heuristically a second record
  m at the same k has probability about 1/k, so the claim is probably true but needs Diophantine
  approximation to prove. Not added.
- A400974 / A384230: equivalent to Pol's observation linking the symmetric representation of
  sigma to 2-dense divisor sublists. The Lean definitions would be heavy. Not added.
- A400778 (mirror curves): the entry has a product formula (Shtabtsovsky, Zenodo 2026), so it is
  probably resolved. A397732: the entry links Tong Niu, arXiv:2610.33023, "proofs of three
  conjectured generating functions". Not added.
- A401168 (floor formula): aiXiv 2612.04070 already treats it. A402459 (n = 3) and A401895: these
  are statements that no such object exists in an infinite range. They are heuristically true and
  have no proof handle. Not added.

**Next.** Screen: write Statement.lean (define the greedy sequence by well-founded recursion, or
by its membership predicate on ℕ computed below a bound). Then try to prove the cluster
description. Start from the excluded/included lists above. They come from the probe's last two
output lines (`python experiments/oeis-A403651/claude/probe.py 8`).
