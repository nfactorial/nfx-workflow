<!-- Spec: auto-build. Behaviour changes go through it. -->
# Auto build: the finish session

It follows `../spec/auto.md` (read it first, with `runs.md`, `feedback.md` and `terms.md`) and
states its steps in order, "step *n*" a numbered step of `build-loop.md`, read when starting: they
run as written there, but for the differences this file gives. It never reads the milestone run's
files, `milestone-answers.md` among them: M11 never runs.

`/nfx:implement <feature> [deep] finish auto` finishes the change the build session committed
(`auto-build.md`), as `/nfx:auto`'s driver runs it next, with no user present. It never asks: what a step would ask or wait on goes in the run's report. Every item ID is
prefixed with this session's number (**4.R1**, `L-auto-report`). Each implementer and reviewer it spawns is told this is a milestone run, and briefed with
every change committed but not folded, this one among them (`L-unattended`). Its commits name the run's own
files by path, as `python3 <rules folder>/scripts/git_helper.py --exclude-file <exclude file>
own-files` lists them (`L-python`), and it restores the tree with the helper's `restore`, never
with `git reset --hard`, `git clean` or a stash.

In this order:

- **Starting.** Sweep the run reports and folders, as `auto.md` says. Check the checkout
  (`auto.md`'s) with step 0's `git status`, its exclude file and `run-records.md`, the main
  checkout's live run record counting (no one is there to say whether it still runs):
  one `auto.md` refuses stops the session, with its reason. It never takes a worktree and writes
  no run record.
- **Its change** is the one the run's last section records as committed and not folded, when
  that is a build session's section that records its end (`auto-build.md`, *End*). With no run
  branch checked out, no such section, or the change folded already, the session finds no
  work: it says and records so as `L-auto-report` gives it, and ends. Otherwise it starts its section (`## Session <n>: <command>`, `<n>` the last
  section's number plus one) with the commit it starts at, and works from the build's section:
  its change, items, contexts, assumptions, deviations, leftovers and starting commit. A stop
  is said and recorded as `L-auto-report` gives it.
- **End reviews.** Run the reviews the project's CLAUDE.md requires before a commit, once, over
  the branch from the commit the build session started at (`/code-review` at the level step 2
  reads from the change's *Delegation* line). Their findings are **R** items, each with your
  recommendation (fix, leave or follow-up) and whether `L-triage` would refer it; one that
  repeats an item is merged into it.
- **Answers.** Gather the build's items and the **R** items that `L-milestone-run` gives the
  answerer. With none, skip this. Otherwise spawn one `nfx:answerer`, briefed as its *Your
  brief* says: the rules folder and the repo root as absolute paths, the branch's HEAD commit
  as the commit it reads, the change's spec and the specs its *Changes* edit, the feature's
  design doc, and each item as a question, its ID as `id`, not multi-select, with its options,
  its recommendation and its context. A **D** item's options are every choice it names; a **T**
  or **R** item's fix, leave and follow-up; an **F** item's keep and drop. Give each option
  with what it does and costs. The run's own decisions are never the user's
  answers. Write each verdict under its item. `decide` answers the item with that option,
  marked as the answerer's, and acted on as the user's answer would be: a fix joins the tidy
  round, and an answer that sends work to planning (a **D** choice that changes what a spec
  says) is only recorded, with the decision and the item's ID, for the fold's *Not yet planned*
  line. `park` and `send_back` leave it open, the condition or misreading added to its context,
  as does no verdict (agent failed, left it out, or gave an option not offered).
- **Waiting.** Where a milestone run makes changes wait (`L-milestone-run`), the session
  records the cause in the report (`L-auto-waiting`), and skips nothing itself: later
  sessions' picks drop the waiting work. The **M** and **D** items of this list that say so make
  the work blocked by the change wait too. Under each item that makes work wait, the session
  names the work it can see waiting on it (for a **D** item of the fold, the work it names): what
  `python3 <rules folder>/scripts/spec_lint.py --status <feature> --waiting <change>`
  (`L-python`) lists, `<change>` being `'<spec> › <name>'`, or `<spec>` for a new spec or folded
  change. When it exits 2, record its message in place of the list and carry on.
- **Tidy round, once.** Gather every item recommended as a fix and not referred: the **T**
  items and leftovers the reviewer recommended fixing, the **R** items you did, and the items
  the answerer decided as a fix. Give them in one batch to a fresh implementer with their specs, then a quick verification (lint, the type check, and the tests of the files the
  batch touched), then a fix check (step 8). A failed verification goes back to the
  implementer once, and an item the fix check finds not fixed goes back once, then a quick
  verification again; when either still fails, restore the tree and every item stays open,
  saying so. Commit the batch with the `Spec:` trailers of the specs its items concern, and
  mark each item it closed as done; one not fixed stays open, saying why. An item the
  answerer decided as a fix that the run could not make is **reopened**: no longer the
  answerer's, and treated as an open item it didn't decide.
- **End verification, once.** Run the full verification (step 4, every verification step). If
  it fails, give the failure and the branch's diff from the build session's starting commit to
  a fresh implementer as one end-fix batch (below). A failure left is an **M** item, and the
  session goes on to the pre-check.
- **End-fix batches** are the end verification's and a failed pre-check's; the tidy round keeps
  its own checks. Snapshot the tree a batch starts from (`verify.md`'s *Snapshot*): each of its
  fix checks, retries included, compares with it (after a restore, the restored tree). After the
  implementer, run the full verification and a fix check (step 8). The batch is **good** when
  the verification passes and the fix check's verdict is PASS with every item fixed. A failed
  verification, an item not fixed, or a new bug the fix check finds in the changed lines goes
  back to the implementer once in all, then both run again. For the pre-check's batch, the
  verification counts as passed with the one failure the end verification's **M** item names,
  when the run finished every check and shows no other.
  - A good batch is committed whole, with the `Spec:` trailer of the change's spec, and recorded
    as a fix since the change's commit. A hook that refuses the commit has its output sent to
    the implementer once; the full verification and the fix check then run again, and the commit
    is tried again only when the batch is still good.
  - A batch that is not good after its return or after the hook's repair, whose commit the
    hook still refuses, or whose fix the implementer leaves unmade because it needs more than
    the code to change (a new requirement, an interface another thing relies on) is **kept as a
    patch**: nothing of it is committed.
- **Keeping a batch as a patch**, in this order, `save-patch` and `restore` both given the
  session's exclude file:
  1. `save-patch` writes `<git dir>/nfx/auto-<date>/end-fix-<session>.patch` for the end
     verification's batch, `<git dir>/nfx/auto-<date>/precheck-fix-<session>.patch` for the
     pre-check's. When it lists no files, restore nothing; the item says no patch was saved.
  2. Write the **M** item, with the patch's path, to the session's section and to *Your turn*
     (`L-auto-report`). It names the failure on the branch's own code; a failure only the
     attempt caused is given beside the patch, as the patch's.
  3. `restore`, then update the item with how it went.
- **A failed `save-patch` or `restore`** of an end-fix batch ends the session early, the change
  committed and not folded: no pre-check, second pre-check or fold follows. The **M** item gives
  the failure, the patch's path when it was saved, the files left in the tree, and what the user
  does first: after a failed `save-patch`, which leaves the whole attempt in the tree, fix the
  cause and keep or clear those files; after a failed `restore`, clear the files left, since the
  patch holds the whole attempt; then `/nfx:auto answer`. Record the change as waiting on it
  (`auto-build.md`, *Committed, not folded*). Commit the *Not yet planned* lines the fold would
  have carried on their own, by path, as when a fold fails; when that commit fails too, the **M**
  item lists them. Then go to *Report*.
- **The pre-check**, when the change's *Done when* has a *Human check* (a new spec's, in its
  *Build*). Spawn one `nfx:prechecker` with the repo root, at the branch's HEAD with the run's
  files all committed; the spec path; the change name (none for a new spec); and the session's
  evidence folder (`L-auto-report`: `<git dir>/nfx/auto-<date>/<session>/`), absolute. Its verdict:
  - `pass`: recorded.
  - `cannot run`: recorded, with its reasons. Nothing waits on it. A pre-checker ending with no
    reply in its definition's shape is recorded the same way, as giving no verdict.
  - `fail`: the failed parts, each with what the pre-checker observed, go to a fresh
    implementer briefed with the change, as one end-fix batch. Once it is committed, a second
    pre-check, the same, runs in the `<session>-2/` folder. A part the second pre-check fails, a
    failed part it doesn't try, or a batch that was not committed (no second pre-check runs) is
    an **M** item, and the work blocked by the change waits on it (`L-auto-waiting`).

  The change's **H** item records each pre-check's verdict, parts not tried with their
  reasons, and evidence folders. A change whose *Done when* has no *Human check* gets no
  pre-check, and its **H** item says it has none.
- **The fold.** Spawn one `nfx:spec-folder`, briefed with the rules folder as an absolute
  path, the change (spec path and change name), its Assumptions and Deviations with the
  reviewer's triage, and the fixes since its commit. It returns the lint result, the
  follow-ups, its consistency edits, and what its reference check found. A false claim in a
  spec the run didn't touch, or a stale change or unbuilt spec, is a **D** item with a
  proposed fix; a ready change or unbuilt spec relying on changed behaviour is a **D** item,
  and that work waits on it (`L-auto-waiting`). Commit the fold as one commit with a `Spec:`
  trailer per spec edited and the change's `Spec-Change:` trailer and `Assumed:` trailers
  (`L-trailers`, `L-assumed`: read `guesses.md` at the fold) from the report's triage and the
  answerer's verdicts, each keeping its report item ID. Just before it, write the
  *Not yet planned* lines (`T-not-yet`) for answers that send work to planning, each with what
  it does, its spec, the decision and its item ID, under the milestone the change's
  **Milestone:** part names, or under *Later* when it names none. The follow-ups the answerer
  decided (a **T** or **R** item decided *follow-up*, an **F** item decided *keep*) are
  recorded as `L-findings` says, under *Later*. All are committed with the fold, or on their
  own when the fold fails. A fold or lint that fails restores the specs and leaves the change
  committed, not folded: record its **M** item and the change as waiting on it
  (`auto-build.md`, *Committed, not folded*), so no later session builds it again.
- **Report.** Read `auto-finish-report.md` and follow it.
