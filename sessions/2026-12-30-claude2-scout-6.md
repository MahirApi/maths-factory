# Scout: scout by claude-opus-5-5

Outcome: scouted. Status: untried.

## Rounds

- Round 1: Scout round 1 added no problem. MathOverflow and the StackExchange API are still blocked from this machine, so I could not read any MO lead in full with its comments, as the rules require. Web searches found no paper on mo-519804 (γ ≤ ν − δ + 2 for triangle-free graphs) or mo-519876 (path collision probability). For mo-519804, hand checks of K_{a,a}, C5, the Wagner, Andrásfai and Clebsch graphs found no counterexample. I read arXiv 2612.40025 (wild-matching Ramsey numbers). LLT's earlier table (arXiv 2505.01034) already settles r_M(3,t) < r(3,t) for t = 5..9, and general t is a hard Ramsey problem. A counting argument (experiments/scout/claude/wild_matching_probe.py, runs instantly) would close the paper's r_M(C4;k) gap at k²−k+2 for k = 3..6, but only through computer-derived exact values of ex(n,C4) (OEIS A006855) that Lean can't check, so I did not add it. The other arXiv leads are fully answered, already verified as far as is practical, famous, or analytic. Four OEIS searches (oeis_scout.py, keyword:new) gave only hard prime or sparse-set claims, q-series sign patterns or imprecise claims. Notes: experiments/scout/claude/2026-12-30-claude2-scout-6-notes.md. No Lean was written. M-001 needs the person: marking A270392 and A371787 as already solved in MahirApi/lean-verified-results is in their own repo, which this worker can't reach (no git or gh).

## Automatic checks

none

Lean decides about the proof. The statement is checked by the factory's reviewer from another model family.

## Next

The person should do M-001 item 1 (mark A270392 and A371787 as already solved in MahirApi/lean-verified-results), then reply with the commit link and close M-001. If MathOverflow becomes fetchable, read mo-519804 and mo-519876 in full first. Otherwise scout older OEIS entries that the Left to Solve exclusion list doesn't cover.
