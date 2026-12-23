---
name: second-opinion
description: Send a finished spec change (a pending change, or a new thing's spec) to Codex for a read-only second opinion, then triage what it raises into Gap, Error, New, Follow-up and Dismissed items, asking only about the gaps and filing the rest.
disable-model-invocation: true
argument-hint: "<spec-path> [change name]"
---
<!-- Spec: second-opinion. Behaviour changes go through it. -->

Arguments: `$ARGUMENTS`. This is a spec path, optionally followed by the name of one of its
pending changes. With no path, use the spec this conversation has been working on; ask if
that's ambiguous. Below, **the change** is the named pending change; with no name, the spec's
only pending change, or the spec itself while it isn't built. Ask if it has several.

**Read `${CLAUDE_SKILL_DIR}/../spec/workflow.md` at the start, before any other file:** the
rules every nfx session follows.

Codex reviews the change against the code. Its view is input, not a decision: you triage each
point, the user decides every gap, and any other item stands unless the user vetoes it. Edit no
document before the gaps' questions are answered (step 6).

1. **Gather.** Read the spec's header and the change's heading: note the change's status, the
   technical doc link (if any), the feature index (if any) and the design doc that header or
   that index links (if any). If it isn't `ready`, say so
   and ask whether to run anyway: Codex can still review its structure. If the spec is
   old-format (no `Template` line, or one below the current version at the top of
   `${CLAUDE_SKILL_DIR}/../spec/template.md`), suggest `/nfx:spec` to convert it first. Note any extra context Codex needs, from the spec (a `Repo:` line, the specs and
   changes its *Blocked by* names) or from this conversation: other repos, and specs whose
   interfaces must agree with this one. Give each as an absolute path.
2. **Build the prompt.** Name the run after the spec's file name, plus the change's name in
   lower case with spaces as hyphens; every file below carries it, so parallel runs don't
   overwrite each other. Write `second-opinion-<run>-prompt.md` in the
   scratchpad: the text of [brief.md](brief.md) with its placeholders filled in, followed by
   each of these files whole, copied in full, from `${CLAUDE_SKILL_DIR}/../spec/`:
   `template.md` (the body rules), `terms.md`, `lifecycle.md`, `folders.md`, `later-work.md` and
   `feedback.md`.
3. **Run Codex** from the project root, read-only, in the background (it can take several
   minutes), with its progress log sent to a file you don't read unless it fails:
   - Windows (PowerShell): `Get-Content <prompt> -Raw | codex exec -s read-only --skip-git-repo-check -o <scratchpad>\second-opinion-<run>.md - *> <scratchpad>\second-opinion-<run>.log`
   - macOS: `codex exec -s read-only --skip-git-repo-check -o <scratchpad>/second-opinion-<run>.md - < <prompt> &> <scratchpad>/second-opinion-<run>.log`

   If it fails (not installed, not logged in, usage limit), show the last lines of the log
   and stop.
4. **Triage.** Before you triage, read `feedback.md` and `later-work.md` in
   `${CLAUDE_SKILL_DIR}/../spec/`. Read Codex's output. Check each point against the spec, the
   spec rules (template and lifecycle, read as needed), the design doc, the technical doc and the
   code it cites. Read only what you need to settle the point. Put each in one of:
   - **Gap:** a real ambiguity or risk, or a conflict with the design, that needs the user's
     decision.
   - **Error:** a spec claim the code contradicts. The code is the authority over the spec,
     never over the design; give the factual fix.
   - **New:** a missing acceptance criterion, check or edge case whose correct behaviour
     the spec or the design doc already makes clear, so adding it needs no decision. Give the
     exact addition.
   - **Follow-up:** a real problem outside this change, never an addition to this change. It is
     recorded as `L-findings` says.
   - **Dismissed:** wrong, already settled (the spec or technical doc covers it), within the
     change's *Free* latitude, or style. One-line reason.

   4a. **Sort** a point that calls for an edit by what the edit does, whatever kind Codex gave
   it. The first that applies decides:
   1. The point, or its fix, goes against the design doc, or the spec or code it concerns does:
      a **conflict**, which is a **G** item whose text opens with *Conflict:* and says what the
      design says, what the spec or code says, and which later decision set them apart when the
      documents or git history show one.
   2. The fix changes behaviour, an interface or data that neither the spec nor the design doc
      settles: a **G** item, though the point is a wrong claim or a missing criterion.
   3. Anything else is an **E** or an **N** item: it improves the spec and leaves the behaviour
      and the design as they are.

   When it is unclear which applies, it is a **G** item. A point outside this change is an **F**
   item whatever it does, and with no design doc the first case never applies.

   4b. **Report:** one line with the counts and Codex's confidence line, then Gaps, Errors,
   New items, Follow-ups, and Dismissed (one short line each). Each item starts with a bold ID,
   its section's letter and its number within it (**G1**, **E2**, **N1**, **F1**, **X3** for
   dismissed; the letters are defined in *Terms*' *Report item letters* table in
   `../spec/terms.md`), and each Gap gives your recommended answer. Give the absolute path of
   Codex's full output.
5. **Walk the user through the gaps.** Straight after the report, ask about the **G** items and
   no others, as AskUserQuestion questions, up to 4 per call, the conflicts first. Each
   question's header is its ID, and its text stands on its own, since the user answers it without
   the report in view: what Codex found and where (spec section, file:line), what the spec or
   code says now (of a conflict, its *Conflict:* text from 4a) and why it matters, then what is
   asked (of a conflict, which is wrong). Build it from Codex's full output, not the report's
   one line. Its first option is your recommendation,
   labelled "(Recommended)" and described "Decision: <what it does>", then why you recommend it;
   every other option's description says what it does and what it costs. The others are the rest
   of its set below. `preview` holds the spec text or code it concerns when that is clearer than
   prose. Items that share one cause are one question.

   | Item | Options |
   |---|---|
   | **G** | your answer · one alternative (name any others in the text) · for later |
   | **G**, a conflict | the design stands · the design is out of date (the recommended one of these two first) · for later |

   *Other* is the user's own answer, recorded word for word. *For later* leaves the question
   unanswered. *Other* saying "discuss" stops the walk-through once that call's answers are
   in; when it is talked through, it carries on with the rest. Answering by ID in a reply works
   too. With no **G** item there is no question, and step 6 follows the report.
   The questions stop as `L-wrong-question` says when the user finds one wrong, and step 6 files
   nothing until they are finished.
6. **File, once the gaps are answered.** With no further question and following the spec rules,
   file each item by its section's name, every one of them:
   - **Gap:** one the user leaves for later goes to the change's *Unanswered questions*, which
     moves a `ready` change back to `draft` (its heading, or for a new thing the spec's header).
     An answered one is folded into the change.
   - **New:** each one is folded into the change.
   - **Error:** each one is corrected wherever the claim was made.
   - **Follow-up:** record each as `L-findings` says, and list where each one went.
   - **Dismissed:** changes nothing.

   An item whose fix rests on a gap left for later is written under that gap's question and not
   applied. On a conflict where the design stands, correct the spec to match it; code that goes
   against it outside this change is a follow-up, with the next **F** number. Where the design is
   out of date, correct the design doc, as `L-ambiguity` says, in the same edit as the spec.

   6a. **List what was filed** without asking, one line per item under its section's name: its
   ID, what changed and where, and, for a dismissed one, the reason. Items that share one cause
   share a line, which gives each ID. Say that a reply vetoes any item by its ID. The list comes
   before you ask to commit; leave committing to `L-commit-ask`. If there are several questions,
   suggest `/nfx:interrogate`.

   6b. **A veto** (`n2 veto`, `e1 veto`) takes that item's edit back out. A follow-up's reply may
   be `f1 drop` or `f1 plan` instead, and `x3 reconsider` triages a dismissed item again: file it
   in its new section, or ask it when it is now a gap. A veto after the commit is an edit of its
   own, committed as `L-commit-ask` says.
