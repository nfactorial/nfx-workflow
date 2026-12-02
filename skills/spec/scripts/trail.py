#!/usr/bin/env python3
# Spec: assumption-trail. Behaviour changes go through it.
"""Reads the guesses behind specs from git: each `Assumed:` trailer, its state and who accepted it.

Usage: trail.py [--cwd <dir>] [--standing] [--change <name>] [--json] [<spec id> ...]

Reads the history reachable from HEAD with one `git log`, through git's own trailer parsing
(`L-assumed`). A guess is standing, confirmed or overturned. One block per spec ID (every spec,
sorted, when none is given). A line that is not in `L-assumed`'s form is skipped and counted.
Exits 0; a git failure prints {"error", "command"} and exits 1.
Python 3 standard library and the plugin's own `speclint` only.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path

from git_helper import GitError, Repo, error_report

KEYS = ("Spec-Change", "Assumed", "Confirmed", "Overturned")
RECORD = "\x1e"
FIELD = "\x1f"
LOG_FORMAT = (
    f"{RECORD}%H{FIELD}%h{FIELD}%as{FIELD}%s{FIELD}"
    f"%(trailers:{','.join('key=' + k for k in KEYS)},unfold)"
)
ASSUMED = re.compile(
    r"^(?P<spec>\S+) (?P<item>\S+): (?P<gist>[^()]+?) "
    r"\((?P<who>reviewer|answerer|user|as built)(?:: (?P<reason>[^()]*))?\)$"
)


@dataclass
class Guess:
    spec: str
    handle: str
    commit: str
    item: str
    date: str
    subject: str
    change: str | None
    gist: str
    who: str
    reason: str | None
    state: str
    settled_by: str | None


@dataclass(frozen=True)
class Unmatched:
    commit: str
    key: str
    handle: str


@dataclass(frozen=True)
class Found:
    """A guess with what settling needs: its commit's full hash and its place in the log (0 is
    the newest commit)."""

    guess: Guess
    full: str
    position: int


@dataclass(frozen=True)
class Settling:
    """A `Confirmed:` or `Overturned:` trailer and where its commit sits in the log."""

    position: int
    short: str
    key: str
    handle: str


@dataclass(frozen=True)
class Trail:
    guesses: list[Guess]
    unmatched: list[Unmatched]
    skipped: int


def read_trail(repo: Repo) -> Trail:
    log = repo.git("log", "--format=" + LOG_FORMAT, "HEAD").decode("utf-8", "replace")
    found: list[Found] = []
    settlings: list[Settling] = []
    skipped = 0
    for position, record in enumerate(r for r in log.split(RECORD) if r.strip()):
        full, short, day, subject, trailers = record.split(FIELD, 4)
        change: str | None = None
        for line in trailers.splitlines():
            key, _, value = line.partition(": ")
            value = value.strip()
            if key == "Spec-Change":
                change = value
            elif key in ("Confirmed", "Overturned"):
                settlings.append(Settling(position, short, key, value))
            elif key == "Assumed":
                match = ASSUMED.match(value)
                if match is None:
                    skipped += 1
                    continue
                by_user = match["who"] == "user"
                guess = Guess(
                    spec=match["spec"],
                    handle=f"{short} {match['item']}",
                    commit=short,
                    item=match["item"],
                    date=day,
                    subject=subject,
                    change=change,
                    gist=match["gist"],
                    who=match["who"],
                    reason=match["reason"] or None,
                    state="confirmed" if by_user else "standing",
                    settled_by=short if by_user else None,
                )
                found.append(Found(guess, full, position))
    unmatched: list[Unmatched] = []
    for settling in settlings:  # newest first, so the first later commit to match decides
        prefix, _, item = settling.handle.partition(" ")
        matches = [f for f in found if prefix and item == f.guess.item and f.full.startswith(prefix)]
        if not matches:
            unmatched.append(Unmatched(settling.short, settling.key, settling.handle))
        for f in matches:
            if f.guess.who == "user" or f.guess.settled_by or settling.position >= f.position:
                continue
            f.guess.state = "confirmed" if settling.key == "Confirmed" else "overturned"
            f.guess.settled_by = settling.short
    return Trail([f.guess for f in found], unmatched, skipped)


def select(trail: Trail, specs: list[str], standing: bool, change: str | None) -> list[Guess]:
    return [
        g
        for g in trail.guesses
        if (not specs or g.spec in specs)
        and (not standing or g.state == "standing")
        and (change is None or g.change == change)
    ]


def line_of(guess: Guess) -> str:
    who = guess.who if guess.reason is None else f"{guess.who}: {guess.reason}"
    change = guess.change or "-"
    return f"{guess.state:<10} {guess.handle}  {guess.date}  {change}  {guess.gist} ({who})"


def render_text(trail: Trail, guesses: list[Guess], specs: list[str]) -> str:
    lines: list[str] = []
    for spec in specs or sorted({g.spec for g in guesses}):
        lines.append(f"{spec}:")
        mine = [g for g in guesses if g.spec == spec]
        lines.extend(f"  {line_of(g)}" for g in mine)
        if not mine:
            lines.append("  no guesses")
    if trail.unmatched:
        lines.append(f"{len(trail.unmatched)} settling trailer(s) matched no guess")
    if trail.skipped:
        lines.append(f"{trail.skipped} malformed Assumed: line(s) skipped")
    return "\n".join(lines)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="trail.py", description=__doc__.split("\n\n")[0])
    parser.add_argument("--cwd", type=Path, default=None, help="run in this repo's directory")
    parser.add_argument("--standing", action="store_true", help="only standing guesses")
    parser.add_argument("--change", default=None, help="only guesses of this change")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("specs", nargs="*", metavar="spec id")
    return parser


def main(argv: list[str]) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    args = build_parser().parse_args(argv)
    try:
        trail = read_trail(Repo(args.cwd or Path.cwd()))
    except GitError as error:
        print(json.dumps(error_report(error.message, error.command)))
        return 1
    guesses = select(trail, args.specs, args.standing, args.change)
    if args.json:
        print(
            json.dumps(
                {
                    "guesses": [asdict(g) for g in guesses],
                    "unmatched": [asdict(u) for u in trail.unmatched],
                    "skipped": trail.skipped,
                }
            )
        )
    else:
        print(render_text(trail, guesses, args.specs))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
