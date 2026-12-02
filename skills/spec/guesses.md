<!-- Spec: process-rules. Behaviour changes go through it. -->
# The trail of guesses

How a fold commit records the guesses it folds, and how a later commit settles one
(`L-assumed`). Read by a fold (`fold.md`), by a milestone run's M9, by auto build's finish session
at its fold, and by any session that confirms or overturns a guess. Versioned with
[template.md](template.md); this file states no version of its own. A **guess** is defined in
[terms.md](terms.md).

## Guesses in git `L-assumed`

- **A fold commit ends with one `Assumed:` trailer for each guess it folds:** each assumption
  (`L-accepted`), and each deviation that changes behaviour. A deviation the reviewer
  auto-accepted under `L-deviations`' exception changes no behaviour and gets no trailer.
- **The line** is written `Assumed: <spec id> <item ID>: <gist> (<who>: <reason>)`, on one line:
  - `<spec id>` is a spec whose body the statement is folded into; a decision folded into two
    specs' bodies gets one line per spec, each with the same item ID.
  - `<item ID>` is the item's ID in the run's report (**A1**, **D2**, **2.A1**), as the report
    gave it, never renumbered by a later session.
  - `<gist>` names the statement in one clause; the statement itself is in the body.
  - `<who>` is `reviewer` for a guess the reviewer auto-accepted; `answerer` for one the
    answerer decided, with the statement folded; `user` for one the user decided, the commit's
    author naming them; and `as built` for one folded with no decision recorded (an unattended
    run's guess not yet decided, `L-unattended`, or one whose decision the fold could not find).
  - `<reason>` is the reviewer's or answerer's one-line reason, or the user's when they gave
    one; with none, the colon goes too.
  - The gist and the reason hold no `(` or `)`; the writer replaces each with a space.
- **Where they go:** the trailers follow the `Spec:` lines, each change's `Assumed:` lines
  directly after its `Spec-Change:` line (`L-trailers`). They are in the commit message alone:
  the spec body and its index gain no marker, date or list of guesses (`T-now`).
- **A guess's handle** is the short hash of the commit holding its `Assumed:` lines and its item
  ID (`e403f44 2.A1`); one handle covers each spec's line of one decision.
- **A guess is settled** by a later commit ending with `Confirmed: <handle>` (the user says the
  statement is right) or `Overturned: <handle>` (it is wrong). A commit that only settles
  guesses is made with `git commit --allow-empty`.
- **Standing:** a guess the user decided is confirmed by its own commit; any other guess with no
  later settling trailer is standing.
- **Merging:** a squash-merge, or a rebase that rewrites a commit's hash, loses or orphans these
  trailers, so a project that wants the trail merges without squashing.
