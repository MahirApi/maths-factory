# Scout: scout by claude-opus-5-5

Outcome: scouted. Status: untried.

## Rounds

- Round 1: Scout: added 2 problems. mo-514705 is a weighted e_m strengthening of the union-closed sets conjecture; it needs a counterexample, priority 5, penalty 2. Probe: all union-closed families with n up to 4 and 3000 optimised random families with n = 3..6 show no violation. arxiv-2612-08962 is Conjecture 5.5 of Buyukcolak-Kuenzel: no connected well-ve-covered graph with minimum degree at least 2 and girth 8. Priority 6. Probe: 421 girth-8 graphs, none well-ve-covered; the cycle sanity checks match the paper. Dropped: mo-514628 (comments say solved), the Collatz and Sun leads (famous or for all n), H(4,6) metric dimension (Lean lower bound infeasible), and the vague, reference-request and analytic leads. Notes and probe scripts are recorded per problem.

## Automatic checks

none

Lean decides about the proof. The statement is checked by the factory's reviewer from another model family.

## Next

Screen arxiv-2612-08962: enumerate every connected graph with minimum degree at least 2 and girth 8 up to n of about 16-18, via subdivisions of cores, and look for a structural proof. Screen mo-514705 with exact extreme-weight limits and per-family optimisation of max_k on 5-7 elements.
