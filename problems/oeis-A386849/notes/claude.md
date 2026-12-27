# oeis-A386849: claude notes

## 2026-12-26, scout probe (claude-opus-5-5)

Freshness: the entry (Ctibor O. Zizka, Sep 2025; last edit Dec 2025) still has the formula
line "It appears that a(2*n+3) = A000217(A082183(n+1)). - Michel Marcus, Sep 22 2025", with no
proof. Left to Solve: no page (https://lefttosolve.com/p/oeis-a386849, 404). Current
TrureTuring tree (69 files): nothing. aiXiv search for "A386849" and "A082183": nothing.

Probe: [probe.py](../../../experiments/oeis-A386849/claude/probe.py), 14 s.
1. Brute force straight from both definitions: holds for 2n+3 <= 401 (n = 1..199).
2. Factorization method for both sides ((s-2k-1)(s+2k+1) = N^2-1 and
   (m-k)(m+k+1) = j(j+1)): holds for 2n+3 <= 20001; the factorization method agrees with the
   brute force for 4 <= N < 400.

### Complete informal proof

Let N = 2j+1 with j >= 2 (that is, N = 2n+3 with j = n+1, n >= 1), T(k) = k(k+1)/2.

1. For t = T(k): N^2 + 8T(k) = 4j^2 + 4j + 1 + 8T(k) = 8(T(j) + T(k)) + 1.
2. For any u >= 0, 8u+1 is a perfect square iff u is triangular: if 8u+1 = s^2 then s is odd,
   s = 2m+1, and u = (s^2-1)/8 = m(m+1)/2; conversely 8T(m)+1 = (2m+1)^2.
3. So {t >= 1 : t triangular, N^2 + 8t square} = {T(k) : k >= 1, T(j) + T(k) triangular}
   (t >= 1 triangular means t = T(k) with k >= 1).
4. This set is nonempty: k = T(j) - 1 >= 2 works, since T(j) + T(T(j)-1) = T(T(j))
   (Wechsler's bound quoted in A082183). So A386849(N) is not -1, and A082183(j) exists.
5. T is strictly increasing on k >= 1, so the least element of the set in 3 is T of the least
   such k, i.e. A386849(2n+3) = T(A082183(n+1)).

(For n = 0, N = 3, there is no t, and A082183(1) is outside A082183's domain; for j = 1,
T(1) + T(k) = T(m) would need m = k+1 = 1. That is why the claim starts at n = 1.)

### Notes for the Statement.lean writer

- Quote both definitions. A clean faithful encoding: `a386849 : ℕ → ℤ`,
  `a386849 n = if h : ∃ t, 1 ≤ t ∧ IsSquare (n^2 + 8*t) ∧ ∃ k, t = k*(k+1)/2
  then (Nat.find h : ℤ) else -1`. `a082183 : ℕ → ℕ` as `sInf {k | 0 < k ∧ ∃ m, T n + T k = T m}`
  (only used for n ≥ 2, where the set is nonempty).
- `def Claim : Prop := ∀ n : ℕ, 1 ≤ n → a386849 (2*n+3) = (T (a082183 (n+1)) : ℤ)`.
- `example`s: a(4) = 6, a(5) = 3, a(12) = 630, a(3) = -1 (the last needs an argument, or skip
  it); a082183 2 = 2, a082183 3 = 5.
- Proof: steps 1-2 are `Nat`/`Int` algebra (odd square root); step 5 is `Nat.find_min'` plus
  strict monotonicity of T.

## 2026-12-26, later the same session: already proved elsewhere

A web search limited to github.com found the conjecture proved (informally) in
"Elementary proofs of three 'It appears that' statements" (A383915, A386849, A383776),
Zenodo preprint https://doi.org/10.5281/zenodo.25439874, filed 2026-12-20, listed in
https://github.com/mmcbratney/codebreaking-results (MATHS.md): "A386849, a(2n+3) =
A000217(A082183(n+1)) for n >= 1", proofs by an AI worker, refereed by two AI models, not peer
reviewed, checked to n = 1500. That is the same statement as ours, and it predates the scout.
Not on Left to Solve (`proofs/oeis-a386849.lean`: 404) and no Lean proof is known, but a
Lean formalization of an already published elementary proof is not a new result. Status set
to `already-solved`.

