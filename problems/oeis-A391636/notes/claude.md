# oeis-A391636: claude notes

## 2026-12-25, scout session (claude-opus-5-5)

**Question** (A391636, Gonzalo Martinez, Jan 2026): integers k with A088116(k) = k, where
A088116(k) is the sum over the digits of k of the digit times the number left after deleting it
(1314 = 1*314 + 3*114 + 1*134 + 4*131). "Are there any terms that are not of the form 36*10^j
or 1314*10^j, with j >= 0?" Max Alekseyev (Jul 2026): none below 10^25. A088116 has a 2019
comment (Stephane Rezel) with the same two families up to 10^10.

**Freshness.** Page last edited Jul 2026 (Alekseyev's search); a web search found no answer.

**Result** (checked by computation, `python experiments/oeis-A391636/claude/automaton.py`,
under 1 s; informal computer proof, not yet in Lean): the terms are exactly 36*10^j and
1314*10^j.

**Argument.**
1. *Trailing zeros.* Deleting digits commutes with the shift, so A088116(10k) = 10*A088116(k);
   it suffices to find the solutions whose last digit is nonzero.
2. *Pair formula.* With k = sum_j d_j 10^j, deleting digit i leaves
   sum_{j<i} d_j 10^j + sum_{j>i} d_j 10^(j-1), so
   A088116(k) = sum_{i<j} d_i d_j (10^(j-1) + 10^i) = sum_j d_j 10^j (P_j/10 + Q_j),
   with P_j (Q_j) the sum of the digits below (above) position j. Checked against the
   definition for k < 2*10^5.
3. *Equation.* A088116(k) = k iff sum_j d_j 10^j c_j = 0 with c_j = 10 - P_j - 10 Q_j.
4. *Digit sum.* For the top nonzero digit e, Q = 0 and c = 10 - (S - e). Every other nonzero
   digit has Q >= e >= 1, so c <= -P <= 0. So the top term is >= 0 and S <= 10 + e <= 19.
5. *Automaton.* Fix S. Then Q_j = S - P_j - d_j, so c_j is a function of (P_j, d_j) only.
   Reading digits from the bottom with a carry, state (P, carry), digit d is allowed iff
   t = carry + d*c(P, d) is divisible by 10, and the next state is (P + d, t/10); the equation
   holds iff the run from (0, 0) ends in (S, 0). The carry stays within 10(S + 2), so this is
   a finite automaton. For every S <= 199 the part that can reach (S, 0) has no cycle except
   the zero self-loops at the start and end (trailing and leading zeros), and the accepted
   words are exactly 36 and 1314 (both with S = 9).

**Lean plan (speed 1).** Needs (a) the pair formula for `Nat.digits` (induction on the digit
list: putting a new top digit e at position L >= 1 above a number with digit sum s and value v
adds e*10^L to k and e*(v + 10^(L-1)*s) to A088116), (b) the digit-sum bound, (c) a verified automaton:
a `decide`-able statement that every word accepted for S <= 19 is 36 or 1314, plus a lemma
that A088116(k) = k implies acceptance. A statement draft should define A088116 literally (by
deleting each digit from `Nat.digits 10 k`) and claim
`∀ k, 0 < k → A088116 k = k → ∃ j, k = 36 * 10^j ∨ k = 1314 * 10^j`.

## 2026-12-25, screen session (claude-opus-5-5), blind

**Freshness (round 1).** https://oeis.org/A391636 (%I #22, Jul 29 2026) still asks the question;
the last comment is Alekseyev's search to 10^25. Offset 1, first term 36 (0 is not a term). Web
searches ("A391636", "A088116 fixed points 1314 proof/counterexample") found nothing new.

**Round 1: statement drafted.** `MathsFactory/OeisA391636/Statement.lean` defines `a088116 n`
literally (sum over indices `i` of `Nat.digits 10 n` of digit `i` times `Nat.ofDigits 10` of the
list with index `i` erased) and claims
`∀ k, 0 < k → (a088116 k = k ↔ ∃ j, k = 36 * 10^j ∨ k = 1314 * 10^j)`. Kernel-checked examples:
a(1234) = 1366, A088116's 78 data terms, a(1314) = 1314, and the fixed points below 2000 are
36, 360, 1314. Builds (`check.py --statement-only` PASS, ~15 min cold, mostly the examples).

Search plan for Lean, mirrored in `experiments/oeis-A391636/claude/lean_search_mirror.py` (< 1 s):
tree search over states (P, carry) with fuel, no zero digit at carry 0 (an interior state with
carry 0 must accept nothing, since zeros loop there). Fuel 7 suffices; the root search gives
[[4,1,3,1],[6,3]] for S = 9 and nothing for every other S <= 19. `search_size.py` counts 522
states in total.

**Round 2: complete Lean proof against the draft.** `MathsFactory/OeisA391636/ClaudeSearch.lean`
proves `claim_proof : Claim`, and `Proof.lean` has `theorem proof : Claim := claim_proof`.
`lake build MathsFactory.OeisA391636.Proof` succeeds (ClaudeSearch ~17 s, the kernel search
included). A hand-run copy of check.py's type/axiom check confirms `proof : Claim` (not `¬ Claim`)
with axioms `[propext, Classical.choice, Quot.sound]`, and the proof files pass the checker's
forbidden-command/import/BOM scan. `check.py` itself stops at the lock step until another family
locks the statement. Proof outline:
1. `F D` (the A088116 sum for a digit list) satisfies `F (d :: M) = d (val M + sum M) + 10 F M`.
2. `G S P D` (bottom-up `∑ d_j 10^j (10 - P_j - 10 Q_j)`) satisfies
   `G S P D = (10 - P - 10 (S - P - sum D)) val D - 10 F D`, so a fixed point has
   `G (sum D) 0 D = 0`.
3. `G_nonpos` + `G_append`: the top digit `e` contributes `e 10^n (10 - sum M)` and the rest is
   `≤ 0`, so `sum D ≤ 19`.
4. `x + G S P D = 0` is acceptance by the carry automaton. `search` (fuel 10) enumerates accepted
   words; an interior state with carry 0 must accept nothing (zero digits loop there, handled by
   stripping them in `search_complete`). `rootSearch_eq` (`decide +kernel`, a few seconds):
   for every S < 20 the accepted words with nonzero lowest digit are `[4,1,3,1]`, `[6,3]` (S = 9)
   or none.
5. `a088116 (n * 10^j) = a088116 n * 10^j` strips trailing zeros; the converse direction uses
   a(36) = 36 and a(1314) = 1314.

Timing note: the statement's examples take < 1 min on their own (the k < 2000 one is 7 s of kernel
time); the 15-minute first build in this worktree was a cold lake start.

**For the reviewer:** the points to check are the literal reading of "the number obtained by
removing that digit" (`Nat.ofDigits 10 ((Nat.digits 10 n).eraseIdx i)`, so a leading zero left
behind is dropped: 102 minus its 1 is 2) and the restriction to `0 < k` (OEIS offset 1, first term
36; `a088116 0 = 0`). The `↔` also includes the already-known direction that all `36*10^j`,
`1314*10^j` are terms.

**Next step:** after a different family locks the statement, run `python tools/check.py
oeis-A391636`; it should PASS with the existing proof.

## 2026-12-26, deep session (claude-opus-5-5), informed

**Freshness.** https://oeis.org/A391636 (%I #22, Jul 29 2026, keywords `nonn,base`) still asks
the question; the last comment is Alekseyev's search to 10^25. A web search ("A391636 OR A088116
fixed points 36 1314 proof") found nothing new. Read openai.md: gpt-6.2-sol locked the statement
unchanged (hash 727fd33c...).

**Round 1: verified.** `python tools/check.py oeis-A391636` printed `PASS: Lean verified ->
solved` with the existing `Proof.lean` / `ClaudeSearch.lean` (no changes needed). Wrote
`results/oeis-A391636.md`.
