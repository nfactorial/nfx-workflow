<!-- Spec: spec-skill. Behaviour changes go through it. -->
# The assumption trail

Read by `/nfx:spec` for `trail <target>`, in place of SKILL.md's steps 1 to 4. It lists the
guesses behind a spec, a feature folder or a code file, from git, so a trace goes from the code
to the guess it came from. It reads `guesses.md` (`L-assumed`) and no other rule file (not
`template.md`, `lifecycle.md` or `milestones.md`), and it edits no spec, index or other
document. It reports what git holds and never infers a guess from a spec's text.

## 1. Resolve the target to spec IDs

- **A spec path or a spec ID:** that spec's ID (the `**ID:**` line of its header, for a path).
- **A feature folder:** the ID of every spec under it.
- **A code file:** the IDs its code pointer names (`T-pointer`, the file's `Spec: <id>` comment).
  With no pointer, the IDs in the `Spec:` trailers of the file's own history: the lines
  starting `Spec: ` in `git log --grep='^Spec: ' --format=%B -- <file>`, which finds them above
  an attribution paragraph too; a value that is an existing spec's path becomes its ID, as in
  the first bullet, and any other value that is no spec's ID is ignored. When it has neither,
  stop and say so, naming the file.

## 2. Run the script

Run `python3 <rules folder>/scripts/trail.py --json <ids>` (`L-python`; the rules folder is the
one this file is in). Its JSON holds `guesses`, `unmatched` and `skipped`; an `error` key is the
report: stop there.

## 3. Show the trail

One table per spec, its standing guesses first, then the rest:

| State | Handle | Gist | Who and why | Date | Commit |
|---|---|---|---|---|---|
| *state* | *handle* | *gist* | *who, then the reason when there is one* | *date* | *the commit's subject* |

A spec with no guess says "no guesses". Then:
- how to look closer: `git show <hash>` for a guess's commit (its handle's hash);
- when a guess is standing: the user may confirm or overturn it in this session, which records a
  `Confirmed: <handle>` or `Overturned: <handle>` trailer on an empty commit of its own
  (`git commit --allow-empty`, `L-assumed`), asked as `L-commit-ask` says;
- the count of `unmatched` settling trailers, when it is not 0;
- that a squash-merge loses the trail (`L-assumed`).
