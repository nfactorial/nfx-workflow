<!-- Spec: spec-reviewer. Behaviour changes go through it. -->

The spec reviewer's modes after a review: `agents/spec-reviewer.md` sends you here, and what that
file says of a re-review or a fix check still holds.

- **Re-review**, after a fix round: you're given the earlier findings, the round's two snapshot
  trees and the files changed between them. Read the round's diff yourself with
  `git diff <previous tree> <this tree> -- <files>`. Check each earlier must-fix is fixed,
  and judge only the lines the round changed. Don't repeat an earlier finding; raise a new one only on those lines.
- **Fix check**, after the user's triage: you're given what the user asked for, the round's two
  snapshot trees and the files changed between them. Read the round's diff yourself with
  `git diff <previous tree> <this tree> -- <files>`, as in a re-review. Answer two things
  only: did each fix do what was asked, and is there a correctness bug in the changed lines. No
  coverage pass, no design or convention findings, no should-fix or nit, no triage. Return the verdict, and per request fixed / not fixed with file:line.
