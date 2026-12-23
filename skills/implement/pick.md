<!-- Spec: implement-pick. Behaviour changes go through it. -->
# Picking from a folder

"Step *n*" means `build-loop.md`'s numbered step. This file cites its own steps as "the pick's
step *n*", and a step of any other file with that file's name. The rules folder is the one
`/nfx:implement`'s SKILL.md names (`spec`, beside this skill's folder).

`/nfx:implement <folder> [deep]` picks the item to build, with or without a `README.md` in
the folder, passing over what can't run beside a live run.
`/nfx:implement <folder or one-file spec> [deep] auto` is the pick in auto mode, for
`/nfx:auto`'s driver; given a one-file feature's spec, it picks from that spec alone (*In auto
mode*, below). A folder or one-file spec names no change, so text after it other than a final
`deep`, or `deep auto` or `auto`, stops the run: ask what was meant. The pick reads no index:
status mode gives the walk order, and its groups are the readiness (`L-ready`, `L-built`), so
nothing here works readiness out again, and reading a spec for the side-by-side check doesn't
either.

1. **Run status mode** (`spec_lint.py --status`). Run `python3 <rules folder>/scripts/spec_lint.py
   --status <folder> --json` (`L-python`). When it exits 2, stop with its message. Name each
   `skipped` line on stderr, with the note that its items were not considered.
2. **Take the pick.** Try, in the order listed, each item of `ready` whose `delegation` does
   not say "main session only" (work done by feel or in the editor is not delegated), and take
   the first that can run beside the live runs. An item is its `spec` and, when `change` is not
   null, that change. For each one tried:
   - Read the spec's header and the change's *Blocked by*, `Repo:`, *Changes* and
     *Touchpoints* (for a new spec, the header and its *Build*), which status mode's output
     doesn't hold.
   - An item with a `Repo:` line (a change's own, or an unbuilt spec's header's) is taken
     without the check.
   - For any other, follow `run-check.md` for it against every run record step 0 left as live
     (`run-records.md`), and ask nothing until you have made every comparison: where
     `run-check.md` would ask, note that run as unclear and make the next comparison. A run
     that refuses the item is not unclear, though one of the two has no *Touchpoints*.
   - Pass the item over when any run refuses it, with no question, and try the next. When none
     refuses and one or more are unclear, ask the user once whether to run the item anyway,
     naming each of those runs and which of the two has no *Touchpoints*: "run anyway" takes
     the item, and an answer not to run it passes it over.

   The question, and the line of an item passed over, name a run by its change (its spec path,
   when it is building a new spec) and checkout. The check is made once: step 1's checks on the
   pick don't repeat it.
3. **Tell the user.** First name each item passed over, one line each: the item, with every
   live run that refuses it and its reason: that the run is building this item, or what the two
   share. For an item the user answered not to run, the line names instead each run the
   question named, which of the two has no *Touchpoints*, and that the user chose not to. Then
   name the pick (its spec, and its change when it is one), then every other `ready` item not
   passed over, one line each with its command `/nfx:implement <spec> [<change>]`, marking
   those whose `delegation` says "main session only".
4. **Carry on.** The pick goes through step 1's checks and the steps after, as for a spec path
   naming that item (the `deep` given still applies). Status mode does not lint, so a `[ready]`
   change may still hold *Unanswered questions*, and the spec may be an old-format one the
   change edits: step 1 stops the run on either, as it does there, and passes over nothing.

**No pick.** When there is no item to take (`ready` holds none that is not main session only,
or each such one was passed over), stop. Name each item passed over, as the pick's step 3
does, give the counts of `ready` items that are main session only, of `blocked`, `draft` and
`convert` items, and suggest `/nfx:spec status <folder>`, or, when any was passed over, the
same `/nfx:implement` command again once those runs have ended.

## In auto mode

With `auto` last, the pick follows `../spec/auto.md` and never asks. It runs as above, with
these differences:

- **No side-by-side check** is made, because a live run record has already stopped the session
  (`../spec/auto.md`, *The checkout*).
- **Before the pick's step 2, drop the waiting work** (`L-auto-waiting`). The run's report is
  `<git dir>/nfx/auto-<date>.md` for the run branch checked out (`L-auto-report`);
  with no run branch checked out there is none, and nothing is dropped. Drop from `ready`
  each item that waits itself (one the report records as waiting, a change or new spec
  committed but not folded and the other work of its spec among them: `auto-build.md`,
  *Committed, not folded*), and every item that
  `python3 <rules folder>/scripts/spec_lint.py --status <folder> --waiting <change> [<change> …]`
  (`L-python`) lists. The command is given those items and each change the report records with
  an item that makes the work blocked by it wait. A change is given as its spec path, ` › ` and
  its name, quoted as one argument; a new spec, or a change already folded, as its spec path
  alone. With none to give, don't run it. When it exits 2, the session stops with its message.
  Then the pick's step 2 takes the first item left that step 1's checks and `auto-build.md`'s
  `Repo:` refusal accept; each one they refuse is waiting work, recorded with its **M** item
  (`L-auto-waiting`), and the next is tried.
- **A one-file feature's spec** given in place of the folder: first of all, before any pick or
  branch, check that no folder holds a `README.md` from the spec's own folder up to and
  including the specs root. When one does, the spec belongs to an indexed feature: stop, naming
  that folder to give in its place. Otherwise run
  `python3 <rules folder>/scripts/spec_lint.py --status <spec> --json` (`L-python`) in the pick's
  step 1 in place of the folder's, and everything else is as for a folder, the spec standing
  for `<folder>`.
- **The pick's step 3** names the pick in one line, and lists no other item.
- **The pick's step 4** carries the pick, which step 1's checks accepted, to auto build, from
  `auto-build.md`'s step 4 (the branch) and the build: its sweep and checkout check ran before
  the pick.
- **No pick:** the session ends, suggesting nothing, and records that it found no work, with the
  **M** items it found (`L-auto-waiting`); that and every other stop above (status
  mode's exit 2, text after the folder other than `deep`, a spec path inside an indexed feature) are said and recorded as
  `L-auto-report` gives them.
