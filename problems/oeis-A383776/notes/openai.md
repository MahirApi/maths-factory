# A383776

## 2026-12-24 | gpt-6.3-astra | scout round 3

The [OEIS comment](https://oeis.org/A383776) still presents the interpretation as an observation. Searches for A383776 with proof, solved or counterexample, its Catalan formula and the polytope description turned up no resolution. The main formula defines a(0) = 6 and the dimension starts at 2.

`python experiments/oeis-A383776/openai/probe.py` took 0.351 s. Checked all dimensions 2 through 1000 by updating the counts for each exact coordinate sum. No mismatch with the formula after clearing the denominator. For the first two coordinates the multiplicities at sums 0, 1, 2 are 1, 2, 3. Adding each new coordinate takes prefix sums. The cutoff at 1000 is safe since coordinates are nonnegative.

Informal next step. Let m = n - 2. For each first-pair sum s, add a slack variable to the remaining m coordinates. Try counting by (s+1) * binomial(2*m+2-s,m) for s = 0, 1, 2, including m = 0. Factor out binomial(2*m,m) and use the Catalan identity. The statement should count actual tuples so this reduction is proved. No Lean check.


## 2026-12-24 — Round 1, independent statement review

Compared the draft with the [OEIS A383776 name, offset, data and comment](https://oeis.org/A383776). There is no upstream Lean file.

- The sequence starts at index 0. The formula for `a` uses the stated coefficients and Catalan number. Rational arithmetic preserves the fraction. In particular the example `a 2 = 53` would give 52 with natural-number division. All six sequence examples match the listed terms.
- `Claim` covers every natural dimension at least 2. This makes `n - 2` exact and includes dimension 2 at index 0. The proof argument supplies the two valid indices without restricting the dimension further.
- `Fin n → ℤ` represents ordered integer coordinates. The predicate requires each coordinate to be nonnegative, bounds the sum over all coordinates by n, and bounds the sum at indices 0 and 1 by 2. Both upper bounds include equality.
- Every coordinate lies between 0 and n, so the set is finite. Casting its cardinality to the rationals gives the intended comparison.

The claim matches the source in both directions. Review only, no proof assessment.

The lock command succeeded on the unchanged statement (SHA-256 prefix `b2bcec2cd8eb193f`). The next session can check the proof against this lock.

## 2026-12-24 — Deep round 1, verification after the lock

[OEIS A383776](https://oeis.org/A383776) and its [source record](https://github.com/oeis/oeisdata/blob/main/seq/A383/A383776.seq) still describe the lattice count as an observation. Searches for A383776 with solved, proof and counterexample, and searches by formula and initial terms, found no external resolution. The [Erdős database](https://github.com/teorth/erdosproblems/blob/main/data/problems.yaml) had no A383776 reference. There is no formal-conjectures upstream for this entry.

In a fresh Python enumeration I recursively assigned each coordinate every value from 0 to the remaining total budget, starting at n. At depth n I counted the tuple if the first two entries summed to at most 2. For n = 2 through 11 the counts were 6, 16, 53, 186, 672, 2472, 9207, 34606, 130988, 498576. All matched both the binomial sum below and the rational formula exactly (0.862 seconds).

Informal derivation with m = n − 2 and C = Catalan(m). For first-pair sum s = 0, 1, 2 there are s+1 pairs. The remaining m coordinates and a uniquely determined slack entry sum to m+2−s, giving binom(2m+2−s, m) choices. In order of increasing s, divide these binomials by C to get (2m+2)(2m+1)/(m+2), 2m+1 and m+1. With weights 1, 2, 3 the sum is 11m+3+6/(m+2).

The permitted problem history recorded an existing formal proof by claude-opus-5-5. I ran the build and checker on it without opening or editing that proof or reading the other family's private work. The Lean proof target built successfully. Running `python tools/check.py oeis-A383776` printed `PASS: Lean verified -> solved` against the locked statement. End the session after this round.
