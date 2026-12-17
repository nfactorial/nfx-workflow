<!-- Spec: milestone-answers. Behaviour changes go through it. -->
# A milestone run: completing the milestone (M11's *Complete it*)

Read when the user asks M11 (`milestone-answers.md`) to complete the milestone, in the answers
session or in the run's own session, and only then. "Step N" means a step of `build-loop.md`.

- **Complete it**, when the user says so. Completing is the user's confirmation of the milestone check.
  Before anything else:
  - The milestone must be done (`L-milestone-built`): else say which line, change or spec
    is left, and wait. A change left unfolded (M9) needs a send-back, which only folds it.
  - No **M** or **D** item may be open: else list them and wait, unless the user overrides each
    one by its ID (`m2 ship anyway`). Record each override in the report file.
  - If the user's answers changed the code since M8, run the full verification once; a failure is
    a must-fix for an implementer, then a fix check (step 8). A failure still left after
    that stops the completion, as an open **M** item.

  Then:
  1. Record the follow-ups still unrecorded, the ones the user left unanswered, which are kept,
     as `L-findings` says, under *Later* or a later milestone (`L-milestone-found`), and
     commit them on the branch.
  2. Switch to the base branch the report names and `git merge --no-ff` the milestone
     branch. On a conflict, tell the user that the base branch is checked out mid-merge,
     list the conflicted files, and say the milestone branch and its report are intact.
     Offer two ways on: resolve the files and commit the merge, then say so; or abort.
     Once the user says the merge is committed, carry on from step 3. Never resolve,
     commit or abort the merge on your own. On abort, run
     `git merge --abort` and end, saying the base is back where it was and the milestone
     branch and report are intact, and giving
     `/nfx:implement <feature> Milestone <name> answers` (written whole, with the
     feature and milestone filled in) to complete it later. This holds in the same session
     only; a later session starts the answers command afresh.
  3. Once the merge is done, whether this session's merge made the commit, the user committed
     a resolved conflict, or the merge found the branch already merged, check that the
     base's `HEAD` is a merge commit whose second parent is the milestone branch's tip and
     that no merge is in progress. A check that fails says what it found and waits again
     after a conflict, and otherwise stops the completion; the heading, the milestone
     branch and the report are kept. Then, before the heading is deleted, compare the merge
     commit with what was verified: when its first parent is the base commit the report file
     records and its tree is the milestone tip's tree, go on to step 4. Otherwise run the
     full verification on the merged result, as the check before the merge runs it, with the
     checks the report file records when M1 recorded some. When that passes, go on. When it
     fails, push nothing, leave the milestone branch and report as they are, list the
     failures, and offer two ways on:
     - **Undo the merge:** offered only while the base's `HEAD` is still that merge commit.
       Only when the user chooses it, run `git reset --keep` to the merge commit's first
       parent, and end as an aborted merge does (the base is back where it was, the
       milestone branch and report are intact, and
       `/nfx:implement <feature> Milestone <name> answers`, written whole). When `HEAD` has
       moved, or the reset refuses, say what you found and do nothing more.
     - **Fix it on the base:** the user commits a fix on the base and says so. Check that
       `HEAD` descends from the merge commit and that nothing is uncommitted outside the
       paths M1 recorded as the user's; a check that fails says what it found and waits
       again. Then run the full verification again, and on a failure offer only this way
       on, since undo would drop the fix's commits.

     Never edit the code on the base yourself.
  4. Delete the milestone's heading and `Check:` line from the index (`L-milestone-built`) and
     commit that.
  5. Push the base branch, as `L-commit-ask` says.
  6. Delete the report, its patch files and the milestone branch. List its side branches
     and delete each one the user doesn't keep.
  7. Report what was merged, committed, pushed and deleted, and end with the next step, as a
     command written whole (`workflow.md`'s rule on suggested commands): the index's next
     milestone, if it has one, ready to run (`/nfx:implement documents/specs/engine Milestone
     One schema`), in a new session after `/clear`; else the next `ready` change or spec the
     index orders, as its own `/nfx:implement` command; else `/nfx:spec status <the index's
     folder>`, saying no work is ready. Never end on a milestone's or change's name alone.
