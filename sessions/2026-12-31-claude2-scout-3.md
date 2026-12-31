# Scout: scout by claude-opus-5-5

Outcome: scouted. Status: untried.

## Rounds

- Round 1: Scouted the provided MathOverflow/arXiv leads; dropped the analytic, algebraic-geometry, IUT, reference-request and already-proved ones. Added two precise, obscure, computer-testable problems, each with a freshness search and a probe. mo-516850 (priority 6): are there infinitely many n with a simple graph on n vertices having exactly half its spanning subgraphs connected (C(G)=2^(m-1))? My own subset-recurrence probe reproduced the asker's data (0,1,1,0,0,0 for n=1..6; triangle and the n=7 prism construction are half); no paper or OEIS match found. mo-516909 (priority 4, penalty 2): is there a prime p>=5 with p^3 | 3^(p-1)-1? Probe over primes <=2e6 found only 11 and 1006003, both with v_p=2; a Wieferich-family problem flagged with penalty. Notes and experiment scripts written for both.

## Automatic checks

none

Lean decides about the proof. The statement is checked by the factory's reviewer from another model family.

## Next

Screen mo-516850: extend the up-to-isomorphism counts to n=11,12 and search for a parametric construction (or counting argument) giving an infinite family with C(G)=2^(m-1), then formalize that family's count in Lean. mo-516909 will most likely screen to too-hard.
