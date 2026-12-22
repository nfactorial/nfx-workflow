<!-- Spec: milestone-run. Behaviour changes go through it. -->
# A milestone run after a compaction

Read only after a compaction, by a session of a milestone run or an answers session, before
anything else: `SKILL.md` sends it here. This file is for a session that is still running;
`milestone-resume.md` is for one that ended and was started again, and is read here only to go on
with a resume already begun. The run's rules are in `milestone-run.md`, which defines **the work
in hand**. "Step N" means a step of `build-loop.md`.

- **Read again** `milestone-run.md`, `runs.md`, `feedback.md`, `terms.md`, the report file when
  there is one, `build-loop.md` when your step uses it, and the file of the step you are at:
  `milestone-start.md` for M0 to M4, `milestone-build.md` for M5, `milestone-end.md` for M6 to
  M9, `milestone-report.md` for M10, `milestone-answers.md` for M11. Read again the procedure
  file you are partway through (the work in hand names it, or the summary until you have written
  your own), and go on with it from the sub-step you were at. Read any other file again when a
  step next names it.
- **Which session this is** comes from the summary, never from M2: the session is still running,
  and its report looks like a cut-short one's. Don't run M0 to M3 again once past them, save no
  patch, restore nothing and ask nothing on account of the compaction.
- **Go on from the work in hand** while the report's work in hand is your own: where the summary
  and the report then differ, the report wins. Otherwise (as in a first run up to M4, or a new
  session that has not yet written to an existing report) the summary says where you were, the
  report's work in hand is another session's and is not used, and a question the summary shows
  answered isn't asked again.
- **Look before you start one.** Before you spawn an agent or start the end session, look among
  your own running and finished tasks for one already doing that work. Record and use the one you
  find; start it only when there is none.
- **An agent** that hasn't reported and still runs is waited for, as step 3 says. A **shell check**
  that still runs is waited for by its completion notice, not run again, and its result is read
  from its log.
- **A report that is missing.** When an agent has finished, and its report is in neither the
  summary nor the report file, the work in hand or the agent's transcript says whether it reported
  on what it was last sent. When it did, send that agent, by its ID, a request to give that report
  again and do nothing else. When it didn't, it finished without a report: apply step 3's rule for
  that (M5's, for a change that has nothing changed).
- **After the hand-off.** A build session that has recorded its end starts the end session when no
  task of its own is or was that command (`milestone-build.md`, M5's hand-off). While that command
  runs, whatever step the report shows, the step is the end session's: run no step from M6 on and
  write nothing to the report. Once it has exited, go on as M5's hand-off says, or from *At M11*
  when the answers have begun here.
- **At M11** (an answers session, or the run's own session once it has reached M11), go on with
  what was under way:
  - In a walk-through, ask the next item not yet asked in it, in the walk-through's order. An item
    answered *for later* or *not tested yet* has been asked.
  - A discussion, a fix batch, the lines and follow-ups being written, or a completion (a merge
    waiting on the user included) is carried on from where it was, and no walk-through is started
    for it. Once *Complete it* has deleted the report, the summary says where you were.
