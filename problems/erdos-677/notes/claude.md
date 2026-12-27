# erdos-677 · claude notes

## 2026-12-24 · review of the draft statement (claude-opus-5-5)

Draft author: gpt-6.3-astra (openai family). Reviewer: claude-opus-5-5 (claude family).
Mode: review only, no research. I read only problem.md, upstream.lean,
`MathsFactory/Erdos677/Statement.lean`, the upstream helper definition and the source page.
I did not open `notes/openai.md` or the `Openai*.lean` helper files.

### Sources compared

- Source page https://www.erdosproblems.com/677 (fetched 2026-12-24, page last edited
  30 September 2025): "Let $M(n,k)=[n+1,\ldots,n+k]$ be the least common multiple of
  $\{n+1,\ldots,n+k\}$. Is it true that for all $m\geq n+k$ \[M(n,k) \neq M(m,k)?\]"
- Upstream `FormalConjectures/ErdosProblems/677.lean`, theorem `erdos_677`. The copy pinned at
  74ceaac matches the current `main` on GitHub (checked 2026-12-24), and it is still
  `research open`.
- Upstream helper `Finset.lcmInterval` in
  `FormalConjecturesForMathlib/Algebra/GCDMonoid/Finset.lean` @ 74ceaac.

### Line-by-line check

1. **Definition.** `lcmInterval n k := (Finset.Ioc n (n + k)).lcm id`, copied verbatim from
   the upstream helper, including its type-class arguments. Only the namespace changed
   (`Finset` → `MathsFactory.Erdos677`), which does not change the meaning. On ℕ,
   `Ioc n (n+k)` is exactly {n+1, …, n+k}, and `Finset.lcm id` is the ordinary lcm (ℕ's
   normalized GCD monoid is the standard one). This is the source's M(n,k).
2. **Quantifiers.** `∀ m n k : ℕ` covers every choice the source allows. The source quantifies
   "for all m ≥ n+k" with n and k free, so the claim is meant for all n, k.
3. **`k > 0`.** For k = 0 both lcms are over the empty set, so both equal 1 and the inequality
   would fail trivially. The source clearly means k ≥ 1 (the set {n+1,…,n+k} should not be
   empty). Upstream has the same hypothesis. This matches the intended problem.
4. **`n = 0` allowed.** ℕ includes n = 0, where M(0,k) = lcm(1..k). The source does not exclude
   it. Including it does not make the claim harder or false: for m ≥ k, the Sylvester–Schur
   theorem gives a prime > k dividing some m+i, and that prime does not divide lcm(1..k).
   So n = 0 can never be a counterexample, and allowing it changes nothing.
5. **`m ≥ n + k`.** Same as the source. No natural-number subtraction or division appears.
6. **Order of the inequality.** `lcmInterval m k ≠ lcmInterval n k` is the source's
   M(n,k) ≠ M(m,k) with the sides swapped. `≠` is symmetric.
7. **Nothing weaker or stronger.** The `Claim` is upstream's theorem statement word for word.
   The upstream test lemma and the "other statements" TODO were dropped, as the rules ask.
8. **Format.** `import Mathlib` only, with the attribution docstring. Namespace
   `MathsFactory.Erdos677`, `def Claim : Prop`. The file is UTF-8 without a BOM and uses LF
   line endings.

### Sanity check of the definition on Erdős's examples

The source lists M(4,3) = M(13,2) and M(3,4) = M(19,2). By hand: lcm(5,6,7) = 210 =
lcm(14,15), and lcm(4,5,6,7) = 420 = lcm(20,21). (The source's examples have l ≠ k, so they
do not contradict the k = l claim.)

I also checked the draft's own `lcmInterval` in Lean against these values, using a scratch file
outside the repo that imports `MathsFactory.Erdos677.Statement`. `lake env lean` accepted all of
these by `decide`:
- `lcmInterval (4:ℕ) 3 = lcmInterval 13 2 ∧ lcmInterval (3:ℕ) 4 = lcmInterval 19 2`
- `lcmInterval (4:ℕ) 3 = 210`
- `lcmInterval (7:ℕ) 0 = 1`, the empty-lcm case that makes `k > 0` necessary

`#print Claim` shows the statement elaborates as intended, with `lcmInterval` resolving to the
local definition. `lake build MathsFactory.Erdos677.Statement` succeeded (459 s cold build).

### Verdict

The draft is correct. Lock it.
