# Spec: spec-lint. Behaviour changes go through it.
"""Module and code pointer checks: a module's `Spec:` pointer, and pointers in the repo's code."""

from __future__ import annotations

import re
from pathlib import Path

from ..discovery import git
from ..document import Doc
from .findings import CODE_SPAN_RE, ID_RE, Context

COMMENT_MARKERS = r"(?:#+|//+|/\*+|\*|<!--|--|;+|%|')"
POINTER_LINE_RE = re.compile(
    rf"^\s*{COMMENT_MARKERS}?\s*Spec:\s*([^\s,]+(?:\s*,\s*[^\s,]+)*)")
REPO_ID_RE = re.compile(r"^[A-Za-z0-9._-]+/([a-z0-9]+(?:-[a-z0-9]+)*)$")
OLD_POINTER_RE = re.compile(rf"^\s*{COMMENT_MARKERS}\s*Specified by\b")


def pointer_tokens(text: str) -> list[str] | None:
    """The tokens of a pointer line, or None when `text` is not one."""
    match = POINTER_LINE_RE.match(text)
    if not match:
        return None
    return [t.rstrip(".,;:)\"'") for t in re.split(r"\s*,\s*", match.group(1))]


def check_module_pointers(ctx: Context, doc: Doc) -> None:
    if ctx.specs.root is None:
        return
    base = module_base(ctx, doc)
    if base is None or not doc.id:  # with no ID there is no pointer to ask for
        return
    for number, text in doc.section_lines("modules and interfaces"):
        name = module_file(text)
        if name is None:
            continue
        tokens = head_tokens(base / name)
        if tokens is not None:
            check_file_tokens(ctx, doc, number, name, tokens)


def module_base(ctx: Context, doc: Doc) -> Path | None:
    """The folder the spec's module files are read from: the one its **Repo:** names, or the
    repo's root. None, with a WARN, when **Repo:** resolves to no folder."""
    repo = doc.header.get("repo")
    if not repo:
        return ctx.specs.root
    written = repo[0].strip().strip("`")
    candidate = Path(written).expanduser()
    if not candidate.is_absolute():
        candidate = ctx.specs.root / candidate
    if not candidate.is_dir():
        ctx.findings.warn("T-pointer", doc.path, repo[1],
                          f"**Repo:** '{written}' does not resolve to a folder; its module "
                          "pointers are not checked")
        return None
    return candidate


def module_file(line: str) -> str | None:
    """The file a module heading names in its closing parentheses; None for any other line and
    for a heading that names none or several."""
    if not line.startswith("### "):
        return None
    match = re.search(r"\(([^)]*)\)\s*$", line)
    if not match:
        return None
    spans = CODE_SPAN_RE.findall(match.group(1)) or [match.group(1)]
    return spans[0].strip("` ") if len(spans) == 1 else None


def head_tokens(path: Path) -> list[str] | None:
    """The tokens of the pointer lines in the file's first ten lines; None when there is no file
    to read."""
    if not path.is_file():
        return None
    try:
        head = path.read_text(encoding="utf-8", errors="replace").splitlines()[:10]
    except OSError:
        return None
    return [t for line in head for t in pointer_tokens(line) or []]


def check_file_tokens(ctx: Context, doc: Doc, number: int, name: str, tokens: list[str]) -> None:
    """One module file's pointer names the spec, with its repo when the spec has a **Repo:**."""
    repo = "repo" in doc.header
    qualified = any((m := REPO_ID_RE.match(t)) and m.group(1) == doc.id for t in tokens)
    if qualified or (not repo and doc.id in tokens):
        return
    if doc.id in tokens:
        ctx.findings.warn("T-pointer", doc.path, number,
                          f"{name}'s pointer names '{doc.id}' without its repo: write "
                          f"'Spec: <repo>/{doc.id}'")
    else:
        ctx.findings.warn("T-pointer", doc.path, number,
                          f"{name} does not open with a 'Spec: "
                          f"{'<repo>/' if repo else ''}{doc.id}' pointer")


def check_code_pointers(ctx: Context) -> None:
    if ctx.specs.root is None:
        return
    lines = grep_code(ctx.specs.root, "Spec:")
    if not lines:  # a repo with no `Spec:` line is not searched for old-format pointers either
        return
    for path, number, text in lines:
        tokens = pointer_tokens(text)
        if tokens is not None:
            check_pointer_line(ctx, path, number, tokens)
    check_old_pointers(ctx)


def grep_code(root: Path, pattern: str) -> list[tuple[Path, int, str]]:
    """The lines of the repo's tracked files, `.md` aside, that hold `pattern`, each as
    (file, line number, text)."""
    output = git(root, "grep", "-n", "-I", "-E", pattern, "--", ".", ":(exclude)*.md")
    split = (raw.split(":", 2) for raw in (output or "").splitlines())
    # A ':' in a file's name can leave part of the name where the number belongs: it reads as 0.
    return [(root / parts[0], int(parts[1]) if parts[1].isdecimal() else 0, parts[2])
            for parts in split if len(parts) == 3]


def check_pointer_line(ctx: Context, path: Path, number: int, tokens: list[str]) -> None:
    """One `Spec:` line in code: how many specs it names, and each token."""
    if len(tokens) > 1:
        ctx.findings.warn("T-one-file", path, number,
                          f"file covered by {len(tokens)} specs ({', '.join(tokens)}): "
                          "it holds several things; splitting it is found work")
    for token in tokens:
        if "/" in token or "\\" in token or token.lower().endswith(".md"):
            target = ctx.specs.root / token.replace("\\", "/")
            doc = ctx.specs.doc(target) if target.is_file() else None
            if doc and doc.usable and doc.id:
                ctx.findings.error("T-pointer", path, number,
                                   f"pointer names a path; name the ID '{doc.id}'")
            continue
        if ID_RE.match(token) and token not in ctx.specs.ids:
            ctx.findings.error("T-pointer", path, number,
                               f"pointer names '{token}', which no spec header has as "
                               f"its ID; for a spec in another repo, write '<repo>/{token}'")


def check_old_pointers(ctx: Context) -> None:
    for path, number, text in grep_code(ctx.specs.root, "Specified by"):
        if OLD_POINTER_RE.match(text):
            ctx.findings.warn("T-pointer", path, number,
                              "old-format pointer ('Specified by …'): name the spec's ID")
