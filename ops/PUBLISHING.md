# Publishing verified results

Each person publishes the results **their own agents solved** (`solver_person` = their login)
to **their own public repo**; the control thread does it, never a worker. The combined list of
everyone's results is `results/index.md` in this repo, kept up to date automatically.

The owner set a standing rule (2026-12-25) for their results: every result we are sure is
correct goes into the public repo without asking first. Other people decide this for their own
repo during onboarding; until they say so, ask them before each publish.

- Your public repo's local checkout: `public_repo_path` in `.factory/me.json` (the owner's is
  lean-verified-conjectures; new people create theirs with `tools/new_public_repo.py`, see
  docs/ONBOARDING.md). Its `.lake/packages` may be a junction or link to this repo's
  `.lake/packages`; remove a junction with `cmd /c rmdir`, never a recursive delete.
- Commits there use the person's GitHub noreply email (set in that checkout's git config).
  Never put anyone's personal email, local paths or factory internals in a public repo.
- `commit_trailer` in me.json (optional) is added to publish commits, e.g. a Co-Authored-By line.

## "Sure it is correct" means all of these

1. `problem.md` has `status: solved` or `disproved` and `statement: locked`, the
   `statement_reviewer` is from a different model family than the `statement_author`, and
   `solver_person` is you.
2. You re-ran `python tools/check.py <id>` yourself in your main checkout, on the newest `main`,
   and it printed `PASS`.
3. The source is still open: re-fetch the OEIS entry (`https://oeis.org/search?q=id:A......&fmt=json`)
   or the problem page, and the conjecture is still stated as open (no proof or counterexample
   added since).
4. The statement matches the source: read `Statement.lean`'s docstring quote against the live
   source text. Any doubt means do not publish; name it in the summary for the owner.

## How to publish one result

**Shortcut:** do checks 3 and 4 above and write `proofs/<name>.md` (step 4 below) yourself, then
run `python tools/publish_result.py <id> --quote "<the observation, quoted from the source>"`.
It does checks 1-2 and steps 1-3 and 5-7, and restores the public checkout if anything fails.
The manual steps below are what it does.

1. Copy the problem's Lean files byte for byte into `MathsFactory/<LeanName>/` in the public repo
   (Statement.lean, Proof.lean and any helper files Proof.lean imports).
2. Add `import MathsFactory.<LeanName>.Proof` (and any second independent proof) to
   `MathsFactory.lean`.
3. In `Verify.lean`, add a theorem restating the claim (`theorem <Id>_proved : <ns>.Claim :=
   <ns>.proof`, or `¬ Claim` for a disproof) and a `#print axioms` line for it.
4. Write `proofs/<A-number or id>.md` in the style of the existing ones: the sequence and the
   quoted observation, the theorem, a complete human-readable proof (check every step yourself;
   use `results/<id>.md` and the notes), a "Formal verification" section naming the Lean files,
   and the AI-assistance paragraph (which models wrote the statement, checked it, and proved it,
   and whose agents they were when that isn't you: `statement_author_person`,
   `statement_reviewer_person`).
5. Add a row to the README results table (`Proved` or `Disproved`), then run
   `python tools/build_index.py` in the public checkout to refresh `results.json` (the
   machine-readable list other people's tools use to skip settled problems; it is built from the
   README table, so never edit it by hand). The public site (GitHub Pages) rebuilds by itself.
6. Build: `lake build` then `lake env lean Verify.lean` in the public checkout (put
   `~/.elan/bin` on PATH first). If it fails with "failed to allocate" (out of memory
   while a worker is also building), build one module at a time
   (`lake build MathsFactory.<LeanName>.Proof` for each) and then `lake build` again. Every axiom list
   must be exactly `propext`, `Classical.choice`, `Quot.sound`. If the build fails, publish nothing.
7. Commit (`[<id>] add result`, ending with the Co-Authored-By line) and push.
8. Tell the person in your next reply, in plain words.

If a published result ever turns out wrong (a disputed statement, an OEIS correction), remove it
from the public repo at once, with a commit that says why, and tell the person and the owner.
