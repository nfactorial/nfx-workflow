<!-- Spec: milestone-run. Behaviour changes go through it. -->
# A milestone run on its own branch (M1)

Read at M1 by a milestone run that finds its milestone branch checked out (`milestone-start.md`),
before step 0's busy check. The run's rules are in `milestone-run.md` and M0 to M4 in `milestone-start.md`, which
the run has read. Read the branch's report file first: what follows acts on what it shows.

- **Every run of this milestone** (its end session, a re-run after a send-back, a build session
  resumed): this milestone's branch checked out doesn't make the checkout busy. The branch is the
  one this run names (`run-names`'s `branch`), compared whole; another milestone's branch still
  makes it busy, as step 0 says.
  - The exemption sets aside only step 0's condition that a `milestone/…` branch is checked out.
    Step 0's other conditions (other uncommitted or untracked changes, a live record naming this
    checkout) and M1's live single-change record stop still hold. A run on its own branch with
    other uncommitted changes stops as M1 says: it asks the user to commit or stash them, or to
    confirm carrying on, and never goes on to `worktree.md`'s stops. For an end session's other changes, the parts
    below decide first.
- **The end session.** When the report shows its last run ended its build session (M5) but not
  M10, this is that run's end session (M2), which no one is there to answer:
  - The paths the report records as the user's are not asked about: add them to the run's exclude
    file, so they stay the user's, out of every commit and restore.
  - Any other change still makes it busy, as step 0 says, but for those the next part takes.
- **A run stopped during M7–M9.** When the report shows the last run stopped during M7–M9, save
  the uncommitted changes outside the foreign and transient files as
  `<git dir>/nfx/milestone-<feature>-<slug>--unfinished-<run>.patch` (`save-patch`), restore the
  tree (`restore`), and say so, rather than ask. They are most likely that run's unfinished
  work; the patch keeps anything of the user's among them.
