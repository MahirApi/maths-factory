# Scout: scout by claude-opus-5-5

Outcome: scouted. Status: untried.

## Rounds

- Round 1: I added one problem, oeis-A403965, at priority 4 (obscurity 2, small 2, speed 1, penalty 1). Luschny conjectures that a(n) = n# * sum over k<n of k# * B_k (B_1 = -1/2) is squarefree for every n >= 1. Its sister sequence A403966 (B_1 = +1/2) was already refuted by Kapre (Zenodo 10.5281/zenodo.25661838: 1709^2 divides A403966(1589)), but that record does not mention A403965. Freshness checks found nothing that settles it: the OEIS entry and its history, two OpenAlex searches, three web searches, formal-conjectures (open issue #12682 and an unmerged PR #12683, no proof), aiXiv (no hit), Left to Solve (404), and 3 GitHub hits that are unrelated A305884 files where 403965 appears only inside hex data. The probe (experiments/oeis-A403965/claude/probe.py) reproduces Kapre's counterexample for A403966. It finds no square p^2 with p <= 20000 dividing A403965(n) for 1 <= n <= 4000. By a heuristic estimate, a counterexample is unlikely in reachable range, so the priority is low. No Statement.lean was written. I dropped A402360: my probe found no counterexample for r <= 12, but martinezmarcos/open-conjectures already reports checks for r <= 20 with partial proofs. Its probe script stays in experiments/oeis-A402360/claude/ even though that problem was not added. I also dropped A397265 (trivial), A400416 (needs Legendre-type prime-gap results) and A393868/A395842 (no computational way to settle them).

## Automatic checks

none

Lean decides about the proof. The statement is checked by the factory's reviewer from another model family.

## Next

Screen oeis-A403965. Push the square-factor search past n = 4000 with a modular method: for each prime p, compute B_k mod p^2 for k < p and the partial sums mod p^2. Write Statement.lean from the OEIS definition, with example checks a(3) = 5 and a(7) = 283. If a hit appears, study Kapre's A403966 Lean certificate for how to verify it without native_decide.
