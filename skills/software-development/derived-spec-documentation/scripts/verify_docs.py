#!/usr/bin/env python3
"""Integrity checker for a documentation tree derived from an authoritative source.

Checks, in order of how often they find real defects:
  1. empty files left as placeholders
  2. broken relative markdown links
  3. source-section citations that do not resolve to a real heading
  4. requirement-ID gaps, duplicates, and dangling references
  5. duplicated headings within a file

Usage:
    python verify_docs.py <docs_dir> [more...]

    # designate the authoritative source and the ID pattern to enable checks 3-4
    python verify_docs.py docs/ \\
        --source docs/source.md \\
        --id-pattern 'FR-\\d+'

Exit code is 1 when any check finds a problem, so it can gate a commit.
"""

from __future__ import annotations

import argparse
import glob
import os
import re
import sys
from collections import Counter, defaultdict


def load(path: str) -> str:
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def md_files(roots: list[str]) -> list[str]:
    out: list[str] = []
    for root in roots:
        if os.path.isfile(root):
            out.append(root)
        else:
            out.extend(glob.glob(os.path.join(root, "**", "*.md"), recursive=True))
    return sorted(set(out))


def rel(path: str, base: str) -> str:
    try:
        return os.path.relpath(path, base)
    except ValueError:
        return path


def check_empty(files: list[str], base: str) -> list[str]:
    return [rel(f, base) for f in files if not load(f).strip()]


def check_links(files: list[str], base: str) -> list[tuple[str, str]]:
    bad = []
    for f in files:
        for m in re.finditer(r"\]\((?!https?:|mailto:)([^)#]+)", load(f)):
            target = m.group(1).strip()
            if not target:
                continue
            resolved = os.path.normpath(os.path.join(os.path.dirname(f), target))
            if not os.path.exists(resolved):
                bad.append((rel(f, base), target))
    return bad


def source_sections(source_path: str | None) -> set[str]:
    """Valid citation targets: every heading number, plus bare top-level numbers."""
    if not source_path:
        return set()
    text = load(source_path)
    sections = {
        m.group(1).rstrip(".")
        for m in re.finditer(r"^#{1,6} (\d+(?:\.\d+)*)", text, re.M)
    }
    sections |= {m.group(1) for m in re.finditer(r"^# (\d+)[.\s]", text, re.M)}
    return sections


def check_citations(
    files: list[str], base: str, source_path: str | None
) -> list[tuple[str, str]]:
    """Flag '§N.M' citations naming no real heading in the source.

    Local-citation detection assumes four-digit-prefixed filenames.
    A citation may legitimately belong to a *local* document instead of the
    source — "(`0001-architecture.md` §2.6)" refers to that file's own section.
    Drop the whole "filename + section" pair, not just the filename: stripping
    only the name orphans the §ref and reports it against the wrong document.
    No head-number fallback is applied either: a ref like '§2.9' under a real
    '§2' is precisely the invented-subsection error this check exists to catch.
    """
    valid = source_sections(source_path)
    if not valid:
        return []
    local_ref = re.compile(
        r"`?\d{4}-[a-z0-9-]+\.md`?\s*(?:§\s*[\d.]+)?", re.IGNORECASE
    )
    bad = []
    for f in files:
        if source_path and os.path.samefile(f, source_path):
            continue
        text = local_ref.sub(" ", load(f))
        for m in re.finditer(r"§+\s*(\d+(?:\.\d+)+)", text):
            ref = m.group(1).rstrip(".")
            if ref in valid:
                continue
            bad.append((rel(f, base), ref))
    return sorted(set(bad))


def check_ids(
    files: list[str], base: str, pattern: str | None
) -> tuple[list[tuple[str, str]], list[str], list[tuple[str, str]]]:
    """Return (dangling refs, all defined ids, duplicate definitions)."""
    if not pattern:
        return [], [], []
    rx_def = re.compile(r"\*\*(" + pattern + r")\*\*")
    rx_any = re.compile(r"\b(" + pattern + r")\b")

    defined: set[str] = set()
    defs_per_file: dict[str, list[str]] = {}
    all_refs: dict[str, set[str]] = {}

    for f in files:
        text = load(f)
        found = rx_def.findall(text)
        defs_per_file[f] = found
        # A bolded ID inside a "Definition | ID" table is a real definition, so
        # it belongs in `defined`; every other mention is a reference only.
        defined |= set(found)
        all_refs[f] = set(rx_any.findall(text))

    dupes = sorted(
        {(rel(f, base), i) for f, found in defs_per_file.items() for i in set(found) if found.count(i) > 1}
    )
    dangling = sorted(
        {(rel(f, base), i) for f, ids in all_refs.items() for i in ids if i not in defined}
    )
    return dangling, sorted(defined), dupes


def report_gaps(defined: list[str]) -> list[str]:
    """Report IDs missing from an otherwise contiguous numbered run."""
    nums = {}
    for ident in defined:
        m = re.match(r"([A-Za-z-]+)(\d+)$", ident)
        if m:
            nums.setdefault((m.group(1), len(m.group(2))), set()).add(int(m.group(2)))
    gaps = []
    for (prefix, width), vals in sorted(nums.items()):
        if len(vals) < 3:
            continue
        for n in range(min(vals), max(vals) + 1):
            if n not in vals:
                gaps.append(f"{prefix}{n:0{width}d}")
    return gaps


def check_duplicate_headings(files: list[str], base: str) -> list[tuple[str, str]]:
    """Flag a heading text repeated at the SAME level in one file.

    Level matters: an index that has both a `### Requirements` summary and a
    `## Requirements` detail section is legitimate, so keying on text alone
    reports every well-structured index as broken.
    """
    out = []
    for f in files:
        heads = re.findall(r"^(#{2,6}) (.+)$", load(f), re.M)
        counts = Counter((len(hashes), text.strip()) for hashes, text in heads)
        for (level, head), n in sorted(counts.items()):
            if n > 1:
                out.append((rel(f, base), f"'{'#' * level} {head}' x{n}"))
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("roots", nargs="+")
    ap.add_argument("--source", help="authoritative .md that citations must resolve into")
    ap.add_argument("--id-pattern", help=r"regex body for requirement IDs, e.g. 'FR-\d+'")
    args = ap.parse_args()

    files = md_files(args.roots)
    if not files:
        print("no markdown files found", file=sys.stderr)
        return 1
    base = args.roots[0].rstrip(os.sep) or "."

    failures = 0

    empty = check_empty(files, base)
    print(f"[1/5] empty placeholder files: {len(empty)}")
    for f in empty:
        print(f"    EMPTY   {f}")
    failures += bool(empty)

    links = check_links(files, base)
    print(f"[2/5] broken relative links: {len(links)}")
    for f, t in links:
        print(f"    BROKEN  {f} -> {t}")
    failures += bool(links)

    cites = check_citations(files, base, args.source)
    print(f"[3/5] unresolvable source citations: {len(cites)}")
    for f, c in cites:
        print(f"    NOSEC   {f} cites §{c}")
    if not args.source:
        print("      (skipped: pass --source to enable)")
    failures += bool(cites)

    dangling, defined, dupes = check_ids(files, base, args.id_pattern)
    gaps = report_gaps(defined) if args.id_pattern else []
    print(
        f"[4/5] requirement IDs: {len(defined)} defined, "
        f"{len(dangling)} dangling, {len(dupes)} duplicated, {len(gaps)} gaps"
    )
    for f, i in dangling:
        print(f"    DANGLING {f} references undefined {i}")
    for f, i in dupes:
        print(f"    DUPE     {f} defines {i} more than once")
    for g in gaps:
        print(f"    GAP      {g} is not defined")
    failures += bool(dangling or dupes or gaps)
    if not args.id_pattern:
        print("      (skipped: pass --id-pattern to enable)")

    dup_heads = check_duplicate_headings(files, base)
    print(f"[5/5] duplicated headings within a file: {len(dup_heads)}")
    for f, h in dup_heads:
        print(f"    DUPHEAD  {f}: {h}")
    failures += bool(dup_heads)

    print()
    print("FAIL" if failures else "OK")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
