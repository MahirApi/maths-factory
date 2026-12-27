# Second scout session, 2026-12-25 (claude)

claude-opus-5-5, Anthropic, scout session, five rounds. I added three untried problems. Each
has an exact source quotation, a reproducible standard-library probe and claude notes. Two of
them come with a complete informal proof, so the remaining work is a faithful Statement.lean
and the Lean proof. No probe found a counterexample, and nothing was verified in Lean.

## Rounds

1. **A402360 (skipped).** Conjecture: the least number with exactly Bell(r) factorizations
   into squarefree parts is the r-th primorial. A search over prime signatures (the count
   depends only on the signature) reproduces the data and finds no smaller number for
   r <= 13. From r = 7 on, numbers below the primorial do have more than Bell(r)
   factorizations, and at r = 12 one comes within 263 of Bell(12) = 4213597. The values near
   Bell(r) thin out as r grows, so the statement looks true "by luck", with no structure to
   prove. Not added.
2. **[A401248](../problems/oeis-A401248/notes/claude.md), priority 7.** Omar Pol: the
   first (and the last) 2-dense sublist of divisors of n is a shortest one. No counterexample
   for n <= 10^7, nor (through the odd-part reduction) for n = 2^e*m, odd m <= 10^6, e <= 40.
   Complete informal proof: if c is the smallest element of a later sublist, then c*d divides
   n for every d in the first sublist (a minimal counterexample would put a divisor in
   [c/2, c)), so c times the first sublist sits inside c's sublist. The last-sublist version
   follows by d -> n/d. Caution recorded: the entry's "Conjecture 2" names column A237271(n),
   whose equality with the number of sublists is itself conjectural.
3. **Upstream formal-conjectures entries (skipped).** A394752 (octal game .404, "286 is the
   largest losing pile"): the Grundy values up to 20000 are not periodic or arithmetic-periodic
   (maximum 256), and show a sparse space (mask 1011011, 370 rare values, last at 16174). The
   zeros are rare values, and proving rare values stop is beyond known methods. A401735
   (greedy square-free coloring, off-diagonal colors <= earlier diagonal maximum): no
   violation on a 1500 x 1500 grid, but there is no proof handle. A391791, A399658, A399998 and
   A182510 were read but not probed (game-tree optimality, walk asymptotics, an asymptotic, a
   chaotic XOR recurrence).
4. **[A403329](../problems/oeis-A403329/notes/claude.md), priority 6.** Minimum permanent
   of a Hessenberg-Toeplitz matrix on 1..n+1 satisfies a(n) = 4a(n-1) - 2a(n-2), n >= 4.
   Brute force agrees for n <= 9 (unique minimizer t_{-1} = 1, t_k = k + 2). Complete informal
   proof: the permanent is a composition sum, a rearrangement induction handles t_{-1} = 1,
   swapping 1 and t_{-1} handles 1 in the first row beyond t_0, and a coefficient comparison
   with base cases m <= 4 handles t_0 = 1. Low speed score: Mathlib has `Matrix.permanent` but
   no Laplace expansion.
5. **[A403328](../problems/oeis-A403328/notes/claude.md), priority 5.** The maximum
   version: a(n) = A403267(n) for n >= 7. Brute force agrees for 7 <= n <= 9; the maximizer
   switches from t_{-1} = n to t_{-1} = n+1 at n = 7, and for each fixed t_{-1} the best first
   row is decreasing. Proof lead only; it shares the permanent expansion with A403329.

## Other candidates looked at and skipped

A400974 and A401249 (2-dense sublists, but tied to the symmetric representation of sigma or
equivalent to A401248), A400195 (already proved in A400194), A397757 (proved by transfer
matrix), A395009 (classical best-approximation fact for the golden ratio), A399743 (needs a
large signed subset-sum search), A400412 conjecture (2) (true by a short case analysis on
divisors of q^(p-1) r, but the triangle is defined through SRS parts and the 2-dense
equivalence is conjectural), A401895 (repdigit products n*rev(n), no handle), and the
Hanna-type power-series parity statements (A386644, A386645, A395842; Lean power-series work).

## Next step

Write Statement.lean for A401248 (definition notes are in its claude notes) and have another
family review it; the Lean proof should be short. A403329 is the next best: its first formal
task is the permanent expansion along the first row, which A403328 would reuse.
