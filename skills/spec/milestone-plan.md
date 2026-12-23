<!-- Spec: spec-skill. Behaviour changes go through it. -->
# Milestone planning

The milestone parts of `/nfx:spec`'s shaping and report: how a milestone's lines are shaped
as a set, and how the report shows milestones. "Step *n*" means a numbered step of `SKILL.md`.

## Step 2: shaping

- **A milestone's set** (`Milestone <name>` in the target, `L-just-in-time`): shape every line
  under it, each as its own change or spec as step 2 says, and decide and report the order and
  the *Blocked by* edges between them. A line that turns out to be more than one change becomes
  several, all in the milestone. A line blocked by planned work that is in no milestone or a
  later one is a scope question: whether to add that work to this milestone (its **Milestone:**
  part), rather than waiting for it to be built (`L-milestone`). When the user declines, the line
  moves to the milestone that holds the work, or under *Later* when none does, with any line of
  the set blocked by it, and the rest is planned. Ask the set's questions together, before any of
  it is written.
- **A split** in a feature with milestones: its *Not yet planned* lines go under the milestone
  they belong to.

## Step 3: writing

- A pending change, or a new spec's *Build*, planned from a milestone's line names that
  milestone in a **Milestone:** part (`T-milestone`).
- After writing a milestone's set, run `audit.md`'s interfaces review over the specs the set
  touches, and fix what it finds in them before reporting.

## Step 4: the report

Add the milestone each row belongs to, and say when a milestone is done (`L-milestone-built`),
with its milestone check for the user to run; once they confirm it, delete its heading and
`Check:` line, and commit that edit on its own. A milestone whose run is waiting on its report
is not reported done (`L-milestone-run`): name the report file in `<git dir>/nfx/` (the dir from
`git rev-parse --git-dir`).
