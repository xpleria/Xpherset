"""Lint docs/ and agent-docs/ against the docs-lifecycle convention.

Usage: python3 lint_docs_lifecycle.py <repo root>

Checks: lowercase NN-topic-slug names (decision records exempt: 0001-x.md, d-001-x.md),
00-<folder-slug>-index.md in every subfolder, no bare role names (20-plan.md), names unique
(minus number) across both trees, header fields in the first lines, Sign-off on agent-docs
topic indexes, folder size (<2 / >12 children; decision folders exempt), no non-.md files,
inline text links and heading anchors resolve; no link from docs/ into agent-docs/. Reference-style links and image paths are not checked.
Known acceptable hits: horizon topic folders that hold only an index; evidence-folder indexes
without Sign-off.
"""
import os, re, sys, collections, unicodedata

ROOT = sys.argv[1]
TREES = ["docs", "agent-docs"]
ALLOWED_UPPER = {"README.md"}
NAME_RE = re.compile(r"^(\d{2})-[a-z0-9]+(?:-[a-z0-9]+)*(?:\.md)?$")
DECISION_RE = re.compile(r"^(?:\d{4}-[a-z0-9-]+|d-\d{3}-[a-z0-9-]+)\.md$")
ROLE_WORDS = {"index", "plan", "progress", "playbook", "notes", "decisions", "open-questions",
              "defects", "evidence", "readme", "summary"}
HEADER = ["Scope", "Keywords", "Status", "Updated", "Sources"]
problems = collections.defaultdict(list)


def slug_anchor(h):
    h = re.sub(r"[`*_]", "", h.strip().lower())
    out = [ch for ch in h if ch.isalnum() or ch in "-_ " or unicodedata.category(ch).startswith("L")]
    return "".join(out).replace(" ", "-")


anchors = {}
def get_anchors(path):
    if path not in anchors:
        a, seen, fence = set(), collections.Counter(), False
        for line in open(path, encoding="utf-8"):
            if line.startswith("```"):
                fence = not fence
            if fence:
                continue
            m = re.match(r"^#{1,6} (.+?)\s*#*\s*$", line)
            if m:
                s = slug_anchor(m.group(1)); n = seen[s]; seen[s] += 1
                a.add(s if n == 0 else f"{s}-{n}")
            for m in re.finditer(r'<a (?:name|id)="([^"]+)"', line):
                a.add(m.group(1))
        anchors[path] = a
    return anchors[path]


names = collections.defaultdict(list)
md_files = []
for tree in TREES:
    for dp, dns, fns in os.walk(os.path.join(ROOT, tree)):
        rel = os.path.relpath(dp, ROOT).replace("\\", "/")
        for d in dns:
            if not NAME_RE.match(d):
                problems["bad-folder-name"].append(f"{rel}/{d}")
        if rel not in TREES:
            folder = os.path.basename(dp)
            idx = f"00-{folder[3:]}-index.md"
            if idx not in fns:
                problems["missing-index"].append(f"{rel}/ (want {idx})")
            content = [f for f in fns if not f.startswith("00-")] + list(dns)
            if len(content) < 2 and "decisions" not in folder:
                problems["folder-<2-children"].append(f"{rel}/ {content}")
            numbered = [x for x in content if not x.startswith("99-")]
            if len(numbered) > 12 and "decisions" not in folder:
                problems["folder->12"].append(f"{rel}/ ({len(numbered)})")
        for f in fns:
            p = f"{rel}/{f}"
            if f == ".gdignore" or (f in ALLOWED_UPPER and rel in TREES):
                if f.endswith(".md"):
                    md_files.append(p)
                continue
            if not f.endswith(".md"):
                problems["non-md-file"].append(p); continue
            if not (NAME_RE.match(f) or ("decisions" in rel and DECISION_RE.match(f))):
                problems["bad-file-name"].append(p)
            else:
                bare = re.sub(r"^\d{2}-", "", f[:-3])
                if bare in ROLE_WORDS:
                    problems["bare-role-name"].append(p)
                names[bare].append(p)
            md_files.append(p)

for bare, ps in names.items():
    if len(ps) > 1:
        problems["duplicate-name"].append(f"{bare}: {ps}")

LINK_RE = re.compile(r"(?<!\!)\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
for p in md_files:
    full = os.path.join(ROOT, p)
    text = open(full, encoding="utf-8").read()
    base = os.path.basename(p)
    if base != "README.md":
        block = "\n".join(text.splitlines()[:14])
        for h in HEADER:
            if f"- **{h}:**" not in block:
                problems[f"missing-header-{h}"].append(p)
        if p.startswith("agent-docs/") and base.startswith("00-") and p.count("/") >= 3 \
                and "- **Sign-off:**" not in block:
            problems["missing-signoff"].append(p)
        if not text.startswith("# "):
            problems["no-h1-first"].append(p)
    stripped = re.sub(r"```.*?```", "", text, flags=re.S)
    stripped = re.sub(r"`[^`\n]*`", "", stripped)
    for m in LINK_RE.finditer(stripped):
        target = m.group(1)
        if re.match(r"^[a-z]+:", target):
            continue
        path_part, _, anchor = target.partition("#")
        dest = full if path_part == "" else os.path.normpath(os.path.join(os.path.dirname(full), path_part))
        relt = os.path.relpath(dest, ROOT).replace("\\", "/")
        if p.startswith("docs/") and relt.startswith("agent-docs"):
            problems["docs->agent-docs-link"].append(f"{p}: {target}")
        if not os.path.exists(dest):
            problems["broken-link"].append(f"{p}: {target}"); continue
        if anchor and os.path.isfile(dest) and dest.endswith(".md") and anchor not in get_anchors(dest):
            problems["broken-anchor"].append(f"{p}: {target}")
    if p.startswith("docs/") and "agent-docs/" in stripped:
        problems["docs-mentions-agent-docs-path"].append(p)

total = 0
for k, v in sorted(problems.items()):
    total += len(v)
    print(f"== {k} ({len(v)})")
    for x in v[:60]:
        print("   ", x)
print("md files:", len(md_files), "problems:", total)
