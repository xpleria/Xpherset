#!/usr/bin/env python3
"""Verify a docs/ tree: every backticked path resolves, every folder has a README.md.

Usage:
    python check-doc-paths.py <repo-root> [<repo-root> ...]

The convention the checker enforces (state it in the tree's root README.md): a backticked path is
written from the repository root, unless it begins with '../', in which case it is file-relative
(the form used to reference a sibling repository). Other paths resolve only from the repository root.

Exit code 1 when a supported path does not resolve. Bare filenames and planned entries are not exempt; templates and unsupported patterns are skipped. Check ordinary Markdown links separately.
Run it after every move, split or rename; it catches the reference you forgot in the other repo.
"""

import os
import re
import sys

CODE_RE = re.compile(r"`([^`\n]+)`")
PATHISH = re.compile(
    r"^[A-Za-z0-9_.@/-]+/?[A-Za-z0-9_.-]*\.(md|php|yml|yaml|json|sql|js|scss|py|sh)$"
    r"|^[A-Za-z0-9_.@-]+(/[A-Za-z0-9_.@-]+)+/$"
)
SKIP_CHARS = ("<", ">", "{", "}", "*", ":")


def check(repo_root):
    docs = os.path.join(repo_root, "docs")
    if not os.path.isdir(docs):
        print("%s: no docs/ directory" % repo_root)
        return 0, 0, []

    resolved = files = 0
    problems = []
    for dirpath, _dirs, names in os.walk(docs):
        if "README.md" not in names:
            problems.append((os.path.relpath(dirpath, docs), "folder has no README.md"))
        for name in names:
            if not name.endswith(".md"):
                continue
            files += 1
            page = os.path.join(dirpath, name)
            with open(page, encoding="utf8", errors="replace") as fh:
                text = fh.read()
            for token in CODE_RE.findall(text):
                token = token.strip()
                if not PATHISH.match(token) or any(c in token for c in SKIP_CHARS):
                    continue
                base = dirpath if token.startswith("../") else repo_root
                if os.path.exists(os.path.normpath(os.path.join(base, token))):
                    resolved += 1
                else:
                    problems.append((os.path.relpath(page, repo_root), token))
    return files, resolved, problems


def main(argv):
    roots = argv[1:] or [os.getcwd()]
    bad = 0
    for root in roots:
        files, resolved, problems = check(root)
        print("%s: %d md files, %d paths resolved, %d problems" % (root, files, resolved, len(problems)))
        for where, what in problems:
            print("   %-60s -> %s" % (where, what))
        bad += len(problems)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
