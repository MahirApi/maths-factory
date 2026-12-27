# oeis-A401680: claude notes

## 2026-12-26, scout session (claude-opus-5-5)

**Claim** (Sajid Khan Hussain's entry A401680, created 2026-11-16, 1 reference). The entry is
"a(1) = 1; for n > 1, a(n) is the number of k < n such that a(k) < n - k <= 3*a(k)." The
problem is this comment on it, quoted exactly:

> Replacing the condition a(k) < n-k <= 3*a(k) by 0 < n-k <= 2*a(k) gives A006949(n) for
> n >= 1 (checked for n <= 10^6; A006949 has offset 0 with a(0) = 1).

Precisely: b(1) = 1 and b(n) = #{k : 1 <= k < n, 0 < n - k <= 2 b(k)} for n > 1. A006949 is
"a(n) = a(n - 1 - a(n-1)) + a(n - 2 - a(n-2)) for n > 2 with a(0) = a(1) = a(2) = 1", data
1, 1, 1, 2, 2, 2, 3, 4, 4, 4, 4, 5, 6, ... (offset 0). The claim is b(n) = A006949(n) for
every n >= 1. Statement writers: the initial value b(1) = 1 is imposed (the rule would give 0),
exactly as for A401680 itself ("The initial value a(1) = 1 is part of the definition").

**Freshness.** Left to Solve: no page (HTTP 404 on `lefttosolve.com/p/oeis-a401680`).
GitHub code search (`A401680`): only the joeis program, no proof repositories. A web search
found nothing. The entry still says "checked for n <= 10^6" (revision 17).

**Probe** (`python experiments/oeis-A401680/claude/probe.py`, about 1 s for N = 10^6):
recomputes A401680 against the OEIS data, then checks b(n) = A006949(n) for 1 <= n <= 10^6
(true), and that b has steps 0 or 1 only.

**Reduction (informal, checked numerically).** Write c = A006949. Suppose c(n) - c(n-1) is 0 or
1 for all n >= 1 (A006949's formula section states "a(n) = a(n-1) + 0 or 1 for n > 0", and the
probe confirms it to 10^6). Then f(k) = k + 2 c(k) is strictly increasing, so for n >= 2 the set
{k : 1 <= k < n, k + 2 c(k) >= n} is a final segment {s, ..., n - 1}, and its size is c(n)
exactly when s = n - c(n), that is, when

    2 c(n - 1 - c(n)) <= c(n) <= 2 c(n - c(n))     (the left inequality only when n - 1 - c(n) >= 1).

If these hold for every n >= 2, then c satisfies the defining rule of b, and b = c follows by
strong induction (b(1) = c(1) = 1). Numerically, for 2 <= n <= 10^6, 2 c(n - c(n)) - c(n) takes
only the values 0, 1, 2 and c(n) - 2 c(n - 1 - c(n)) only 0, 1, 2. So the problem reduces to two
inequalities about A006949 alone. They should follow from the known structure of A006949
(Conolly-type meta-Fibonacci sequence: value m occurs 1 + v2(m) times, one extra time when m is
a power of 2, cf. Higham and Tanny 1993, Ruskey and Deugau), by induction over the dyadic
blocks. Not yet proved.

**Lean outlook.** Both sequences are computable: b by strong recursion with a `Finset.filter`
count, A006949 by well-founded recursion (n - 1 - c(n-1) < n). A first-terms `decide` check is
cheap. The proof is an induction on n; the main work is the frequency/step structure of A006949.

**Scores:** obscurity 3, small 2, speed 2, penalty 0 (priority 7).

## 2026-12-26, screen session (claude-opus-5-5), blind

### Round 1: freshness, statement draft, informal proof

**Freshness** (2026-12-26): https://oeis.org/A401680 is at revision 17 (Nov 16 2026, approved),
with no pending edits (history and /internal checked). The comment still says "checked for
n <= 10^6", not proved. https://oeis.org/A006949 does not mention A401680. A web search for
the claim found nothing relevant. Still open.

**Statement** drafted in `MathsFactory/OeisA401680/Statement.lean` (`statement: draft`).
Design: `IsB b` = "b(1) = 1 and for n > 1, b(n) = #{k in [1, n) : 0 < n - k <= 2 b(k)}";
`A006949` by its literal recurrence (well-founded recursion); `Claim` = (some b with `IsB b`
exists) and (every b with `IsB b` has b(n) = A006949(n) for n >= 1). Data checks: the first 25
terms of A006949, and `IsB b -> b 2 = 1 /\ b 3 = 2`. Compiles.

**Informal proof (complete, not yet in Lean).** Let b satisfy the rule, f(k) = k + 2 b(k),
D(m) = b(m+1) - b(m), s(m) = m - b(m), and put b(0) := 1 (A006949's a(0)).

1. *Step identity.* For n >= 2 with b(n) >= 1: b(n+1) + E(n) = b(n) + 1, where
   E(n) = #{k in [1, n) : f(k) = n}. (Pointwise, [n <= f(k)] = [n+1 <= f(k)] + [f(k) = n], and
   the new index k = n is counted in b(n+1) because 2 b(n) >= 1.)
2. *Unit steps* by strong induction: b(1) = b(2) = 1; if b is nondecreasing on [1, n] then f is
   injective on [1, n), so E(n) <= 1 and D(n) is 0 or 1. Hence b is nondecreasing with steps
   0/1 and f is strictly increasing.
3. *Flats are the image of f:* for m >= 2, D(m) = 0 iff m = f(k) for some k >= 1.
4. *Doubling:* b(f(k)) = 2 b(k) for k >= 1, because the counted set for n = f(k) is exactly
   [k, f(k)) (f strictly increasing). So s(f(k)) = k.
5. *A006949 recurrence for b.* Show b(n) = b(s(n-1)) + b(s(n-2)) for n >= 3 (note
   n - 1 - b(n-1) = s(n-1)). Base n = 3: b(1) + b(0) = 2 = b(3). Step: it suffices that
   b(s(n)) - b(s(n-2)) = D(n) for n >= 3. With p = n - 2 >= 1, split on (D(p), D(p+1)):
   * (1,1): s(n) = s(n-1) = s(n-2), so LHS = 0. Three consecutive non-flats p, p+1, p+2 are
     impossible because f(k+1) - f(k) = 1 + 2 D(k) <= 3 (the gaps of im f have length <= 2),
     so D(n) = 0.
   * (1,0): p+1 = f(k), s(p+1) = k = s(p), s(n) = k+1, LHS = D(k). If D(k) = 0 then
     f(k+1) = p+2 is in im f, so D(n) = 0; if D(k) = 1 then f(k+1) = p+4, so p+2 is not in
     im f and D(n) = 1.
   * (0,1): p = 1 is a direct check (D(3) = 0, LHS = b(1) - b(0) = 0). For p >= 2, p = f(k),
     s(p) = k, LHS = D(k); D(k) = 0 would make p+1 = f(k+1) a flat, so D(k) = 1, f(k+1) = p+3,
     and p+2 is not in im f: D(n) = 1.
   * (0,0): p = f(k), p+1 = f(k+1) (so D(k) = 0), s(n) = k+2, LHS = D(k+1), and as in case
     (1,0), D(n) = D(k+1).
6. Since b (with b(0) = 1) satisfies A006949's recurrence and initial values, b = A006949 by
   strong induction. Existence of b: define it by well-founded recursion.

Next: formalize (round 2).

### Round 2: full Lean proof against the draft statement

`MathsFactory/OeisA401680/ClaudeLemmas.lean` formalizes the round 1 proof step by step
(`step_eq`, `steps`/`step`/`mono`, `flat_iff`, `double`, `locate`, `delta`, `rec`,
`eq_A006949`), plus the existence witness `bseq` (well-founded recursion, a sum over `Fin n`)
with `bseq_isB : IsB bseq`. `MathsFactory/OeisA401680/Proof.lean` proves `theorem proof : Claim`.
`lake build MathsFactory.OeisA401680.Proof` succeeds with no warnings, and
`#print axioms MathsFactory.OeisA401680.proof` shows only propext, Classical.choice and Quot.sound.
`python tools/check.py oeis-A401680` stops only at "statement is `draft`, must be `locked`"
(the forbidden-command and import checks pass). Once a non-claude reviewer locks the
statement unchanged, the check should pass as is.

One Lean detail worth keeping: `omega` treats `b (p + 1 + 1)` and `b (p + 2)` as different
atoms, so every `step`/`flat_iff` fact is restated with a type ascription in normalized form.

Status: verified in Lean against the draft; not yet a result (needs a cross-family lock).

## 2026-12-26, deep session (claude-opus-5-5), informed

### Round 1: freshness, recheck, checker

**Freshness** (2026-12-26): https://oeis.org/A401680 is still at revision 17 (Nov 16 2026,
approved, no later or pending edits in the public history); the comment still says "checked
for n <= 10^6", with no proof claimed. https://oeis.org/A006949 does not mention A401680. A web
search ("A401680 A006949 proof ...") found nothing relevant. Still open.

**Recheck:** `python experiments/oeis-A401680/claude/probe.py` (about 1 s) again confirms
b(n) = A006949(n) for 1 <= n <= 10^6.

**Checker:** the statement was locked unchanged by gpt-6.2-sol. `python tools/check.py
oeis-A401680` prints `PASS: Lean verified -> solved` (hash matches the lock, forbidden-command
and import checks pass, `proof : Claim` type-checks, standard axioms only). No Lean files were
changed in this session. Wrote `results/oeis-A401680.md`.

Status: **verified in Lean** (solved).
