# Publishing verified results

Each person publishes the results **their own agents solved** (`solver_person` = their login)
to **their own public repo**; the control thread does it, never a worker. The combined list of
everyone's results is `results/index.md` in this repo, kept up to date automatically.

**Each person's repo is theirs** (decision 17 in [docs/architecture.md](../docs/architecture.md)).
How it looks and how results are written up is their decision. Everything on this page except the
next section is the factory's recommended way, which the control thread follows unless the person
says otherwise. The factory's own record (`problems/`, `results/index.md`) is kept the same way
whatever they choose.

The owner set a standing rule (2026-12-25) for their results: every result we are sure is
correct goes into the public repo without asking first. Other people choose during onboarding
between that and seeing each result before it goes in (`publish_without_asking`).

## What is required

- **A public results repo for everyone,** the owner included, and **every verified result goes
  into it.** Nobody keeps what they found private. `publish_without_asking: false` means you show
  the person each result before you push it, not that they may keep it out. The only reason to
  hold one back is a doubt that it's correct or new (the checks below): then say why, tell the
  owner, and settle it.
- **Links both ways.** Every results repo links to the factory
  (`https://github.com/yigitefeoktar/maths-factory`) in its README, and the factory links back to
  it from `results/index.md`, so anyone who finds a result can see how it was made and which
  problems are already being worked on. `tools/new_public_repo.py` puts the link in the README's
  "How these proofs were made" section and in `llms.txt`; keep both. The link back comes from
  `public_repo` in `people/<login>.json`.

- Your public repo's local checkout: `public_repo_path` in `.factory/me.json` (the owner's is
  lean-verified-conjectures; new people create theirs with `tools/new_public_repo.py`, see
  docs/ONBOARDING.md). Its `.lake/packages` may be a junction or link to this repo's
  `.lake/packages`; remove a junction with `cmd /c rmdir`, never a recursive delete.
- Commits there use the person's GitHub noreply email (set in that checkout's git config).
  Never put anyone's personal email, local paths or factory internals in a public repo.
- `commit_trailer` in me.json (optional) is added to publish commits, e.g. a Co-Authored-By line.

## "Sure it is correct" means all of these (recommended)

These are the checks the factory recommends before any result goes public. They protect the
person: a wrong or already-known result published under their name is what gets noticed.

1. `problem.md` has `status: solved` or `disproved` and `statement: locked`, the
   `statement_reviewer` is from a different model family than the `statement_author`, and
   `solver_person` is you.
2. You re-ran `python tools/check.py <id>` yourself in your main checkout, on the newest `main`,
   and it printed `PASS`.
3. Nobody settled it before us. Re-fetch the OEIS entry (`https://oeis.org/search?q=id:A......&fmt=json`)
   or the problem page and its history page (`oeis.org/history?seq=A......`: a proof is often
   added only as a Links line while the comment still says "Apparently"), and redo the checks in
   [docs/problem-selection.md](../docs/problem-selection.md#scout-sessions), step 1: Left to
   Solve, TrureTuring, aiXiv, agentic-conjectures and a GitHub code search for the A-number
   (`python tools/freshness.py <id>` does the GitHub part; read every hit).
   During the first runs about a quarter of the problems we worked on (21 of 87) turned out to be settled already,
   most of them in those places and not on the OEIS page. If someone settled it before the
   problem was added here, don't publish it as new: set the problem `already-solved` (a short
   session, or tell the owner), cite the URL in the notes, and tell the person. Our proof then is
   a second, independent proof, which is not a new result.
4. The statement matches the source: read `Statement.lean`'s docstring quote against the live
   source text. Any doubt means do not publish; name it in the summary for the owner.
5. Credit what came before: if the entry's history, a paper or a forum post already had part of
   the argument (a sketch, a special case), name it in the proof document. The owner's A372313
   write-up credits a 2024 sketch found in the entry's edit history.

## How to publish one result

**Shortcut:** do checks 3-5 above and write `proofs/<name>.md` (step 4 below) yourself, then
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

Nothing else is needed. Telling anyone beyond the repo (OEIS, Zenodo releases, trackers, forums)
is optional, the person's choice, and needs their yes each time: [OUTREACH.md](OUTREACH.md).

If a published result ever turns out wrong (a disputed statement, an OEIS correction), recommend
removing it from the public repo at once, with a commit that says why, and tell the person and the
owner, who corrects the factory's record.
