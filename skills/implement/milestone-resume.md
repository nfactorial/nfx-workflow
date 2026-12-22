<!-- Spec: milestone-run. Behaviour changes go through it. -->
# A milestone run on its own branch, or resumed (M1)

Read at M1 (`milestone-start.md`), before step 0's busy check, by a milestone run that finds its
milestone branch checked out, and by a build session resumed (M2) whichever branch is checked
out. The run's rules are in `milestone-run.md` and M0 to M4 in `milestone-start.md`, which
the run has read. Read the branch's report file first: what follows acts on what it shows.
This file is for a session that ended and was started again. A compacted session reads
`milestone-compacted.md` in its place, and reads this file again only to go on with a resume it
had already begun.

- **Every run of this milestone** (its end session, a re-run after a send-back, a build session
  resumed): this milestone's branch checked out doesn't make the checkout busy. The branch is the
  one this run names (`run-names`'s `branch`), compared whole; another milestone's branch still
  makes it busy, as step 0 says.
  - The exemption sets aside only step 0's condition that a `milestone/…` branch is checked out.
    Step 0's other conditions (other uncommitted or untracked changes, a live record naming this
    checkout) and M1's live single-change record stop still hold. A run on its own branch with
    other uncommitted changes, unless it is a build session resumed, stops as M1 says: it asks the
    user to commit or stash them, or to confirm carrying on, and never goes on to `worktree.md`'s
    stops. For an end session's other changes, the parts below decide first.
- **The end session.** When the report shows its last run ended its build session (M5) but not
  M10, this is that run's end session (M2), which no one is there to answer:
  - The paths the report records as the user's are not asked about: add them to the run's exclude
    file, so they stay the user's, out of every commit and restore.
  - Any other change still makes it busy, as step 0 says, but for those the next part takes.
- **A run stopped during M7–M9.** When the report shows the last run stopped during M7–M9
  (with no M10 recorded, an entry that names M9 shows it too), save the uncommitted changes
  outside the foreign and transient files as
  `<git dir>/nfx/milestone-<feature>-<slug>--unfinished-<run>.patch`
  (`save-patch`), restore the tree (`restore`), and say so, rather than ask. They are most likely
  that run's unfinished work; the patch keeps anything of the user's among them.

## A build session resumed

M2 says when a run is one. The recorded side branch below is the one the report names for a
change it shows being set aside.

- **It asks once,** before step 0's busy check and before it changes the tree, the branch or the
  report file. M1's live single-change record stop comes first. The question names the run, the
  change under way (M5), and the uncommitted files it would set aside: those neither foreign,
  transient nor recorded as the user's (none, from another branch). It asks the user to confirm
  that the earlier session has stopped, which nothing on disk shows. When the user says it still
  runs, stop, having changed nothing. Once M2 has settled the branch, the run never waits on the
  user. The end session is never asked this.
- **The exclude file.** Once the user has confirmed, write the run's exclude file from step 0's
  foreign and transient files and the paths the report records as the user's. Every command of
  the resumed run uses it.
- **On the milestone branch or the recorded side branch,** which, compared whole with the name
  the report records, is exempt as the milestone branch is:
  1. Finish a change the report shows being set aside, and never rebuild it, as *Set it aside*
     (`milestone-build.md`) says, reading that file now. When its side branch holds the change's
     commit (one the milestone branch doesn't have), switch back to the milestone branch; when it
     doesn't, keep the change as a patch.
  2. Save any other uncommitted changes of the run's as
     `<git dir>/nfx/milestone-<feature>-<slug>--unfinished-build-<run>.patch` (`save-patch`),
     numbered `-2`, `-3` when one exists, restore the tree (`restore`), and say so. Restore only
     after a `save-patch` that succeeds and lists files.
- **On any other branch,** step 0 judges the checkout as it does for any run, after the question.
  The paths the user then confirms go into the report file and the exclude file. A change the
  report shows being set aside is finished as above once M2 has switched to the milestone branch.
- **A save or restore that fails.** Write the failure to the report file and stop before anything
  more is built (a resumed run, before M5), naming any patch saved and the user's first step:
  after a failed `save-patch` the tree is untouched, and the user fixes the cause; after a failed
  `restore` the patch holds what was there, and the user checks the files left. Then
  `/nfx:implement <feature> Milestone <name>`, written whole, resumes the run. A retry saves under
  the next unused number and leaves the earlier patch unchanged.
- **The order comes from the entry** (M3's *Order*), and so does `deep`:
  - A change that has joined the milestone since takes the next place after the last, which
    numbers its items, and is added to the entry. The changes not yet built are then ordered again
    by their blockers marked `in_milestone`, ties by place, every place staying as it was.
  - A change that has left the milestone and is neither committed nor set aside is dropped from
    the entry. When it was the one under way, its files are in the run's unfinished patch.
- **Settle what is committed.** M5 starts here, taking in order each change of the entry that is
  started and neither set aside nor waiting, before it builds the next one:
  - **Its commit.** With no commit recorded, look on the branch since the base for one carrying
    both its spec's `Spec:` trailer and its own `Spec-Change:` trailer. When there is one, record
    it and go on from the items there. When there is none, the commit was never made: delete the
    items recorded for the change, which no one has seen, and build it again in its turn.
  - **Its answers.** When it is committed and not marked answered, give its items without a
    verdict to a new answerer, as M5's *Answer* says.
  - **Its fixes.** When an item decided as a fix has neither a fix commit recorded nor been
    reopened, look for its ID on a `Fixes` line in the commits after the change's commit. When a
    commit has it, record that commit; otherwise make the whole batch again, as M5's *Answer* says.

  M5 then goes on from the first change in the order that is neither committed, set aside nor
  waiting, and with none left hands off to the end session. Items keep the IDs the report gives
  them.
