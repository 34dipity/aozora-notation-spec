# Copyright (c) 2026 aozora-notation-spec contributors
"""Offline cross-reference check for the mdBook sources.

- Every `](path)` in `src/SUMMARY.md` points to a file that exists.
- Every relative Markdown link in `src/**.md` stays under `src/` and resolves.
- Every in-book anchor (`file.md#anchor` or bare `#anchor`) resolves to a
  heading in the target file (GitHub/mdBook-style slug).

External links (`http(s)://`, `mailto:`) are not fetched (offline). Exit
non-zero on any dangling internal reference.
"""

from __future__ import annotations

import re
import sys
import unicodedata
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SRC = REPO / "src"
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
HEADING_RE = re.compile(r"^#{1,6}\s+(.*?)\s*#*\s*$")


def slugify(text: str) -> str:
    """Approximate mdBook's heading-id algorithm."""
    text = re.sub(r"`([^`]*)`", r"\1", text)  # drop inline-code backticks
    text = text.strip().lower()
    out = []
    for ch in text:
        if ch.isalnum() or ch == "-":
            out.append(ch)
        elif ch in " \t":
            out.append("-")
        # else drop
    slug = "".join(out)
    slug = re.sub(r"-+", "-", slug).strip("-")
    return unicodedata.normalize("NFC", slug)


def headings(path: Path) -> set[str]:
    """Collect heading identifiers, including repeated headings."""
    slugs: set[str] = set()
    if not path.exists():
        return slugs
    counts: dict[str, int] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        m = HEADING_RE.match(line)
        if not m:
            continue
        base = slugify(m.group(1))
        n = counts.get(base, 0)
        counts[base] = n + 1
        slugs.add(base if n == 0 else f"{base}-{n}")
    return slugs


def _problem(md: Path, target: str) -> str | None:
    if target.startswith(("http://", "https://", "mailto:")):
        return None
    path, _, anchor = target.partition("#")
    dest = (md.parent / path).resolve() if path else md
    if not dest.is_relative_to(SRC.resolve()):
        return f"outside the published book {path}"
    if not dest.exists():
        return f"missing file {path}"
    if anchor and dest.suffix == ".md" and anchor not in headings(dest):
        return f"dead anchor #{anchor} in {dest.name}"
    return None


def main() -> int:
    """Check local links and return a nonzero exit code on errors."""
    problems: list[str] = []
    md_files = sorted(SRC.rglob("*.md"))
    if not md_files:
        sys.stderr.write("no markdown under src/\n")
        return 1

    for md in md_files:
        problems.extend(
            f"{md.relative_to(REPO)} -> {problem}"
            for raw in LINK_RE.findall(md.read_text(encoding="utf-8"))
            if (problem := _problem(md, raw.strip()))
        )

    if problems:
        for problem in problems:
            sys.stderr.write(f"FAIL link: {problem}\n")
        sys.stderr.write(f"\n{len(problems)} dangling reference(s)\n")
        return 1
    sys.stdout.write(f"ok: cross-references resolve ({len(md_files)} files)\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
