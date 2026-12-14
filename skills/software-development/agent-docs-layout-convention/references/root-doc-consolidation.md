# Consolidating stray root-level markdown into agent-docs

classification: [ATTN-PUBLIC]

Trigger: a request to consolidate root planning notes into agent-docs and classify their current status.

## 1. Scope the candidate set before touching anything

- Leave standard root documents and any paths the user explicitly marks out of scope in place.
- Everything else in the root is a candidate: ad hoc playbooks, overhaul brainstorms, refactor
  plans, audit transcripts a previous session pasted into a file.

## 2. Classify each candidate by grepping the CURRENT source, not by trusting the doc

A planning document's own "done"/"status" section is frequently stale — either superseded by a
later release that didn't update it, or optimistic about future work. For every concrete claim
the doc makes ("X is converted", "Y overload is removed", "Z dependency is gone"), grep the
actual tree and re-derive the verdict:

```bash
grep -rln "<symbol-the-doc-claims-is-gone>" --include=*.cs src/ | grep -v '/obj/'
grep -rn "<method-the-doc-claims-is-collapsed>" --include=*.cs <dir>
```

Two outcomes per file:
- **Done / superseded** — source or acceptance evidence supports every claim. Use changelog claims only as leads to verify. Destination: `agent-docs/lore/`.
- **Current and not done** — at least one concrete claim is still open in the tree. Destination:
  a new topic folder under `agent-docs/`, named for the work (`dependency-cleanup/`, not
  `misc-cleanup/`).

When two docs disagree (an older audit says "3 gaps remain", a newer CHANGELOG says "shipped"),
trust neither prose — re-run the grep and let the source decide which one was right.

## 3. Move with `git mv`; archive verbatim only outside the lifecycle convention

`git mv <file> agent-docs/<lore-or-topic>/<file>` preserves history and renders as a rename in
`git status`/`git diff --cached --name-status`, which is the evidence a reader needs that nothing
was silently edited. Commit pure renames separately from content edits so `git log --follow`
keeps working.

**Lifecycle-convention projects (`01-lore/`, `02-forge/`, `03-horizon/`): do not archive a
finished doc verbatim.** Lore is living memory — weave its lessons into the matching subject
topic, replace obsolete statements, and shed the rest (git keeps it). See
`docs-lifecycle-convention.md`. The banner/byte-identical rules below apply only to projects
using a plain `lore/` archive.

For a file going to a plain `lore/` archive, add a short status banner as the first lines of the file (via
`patch`, not a full rewrite) stating what superseded it and pointing at the doc/release that did.
Leave the rest byte-identical; see the analysis baseline section in `../SKILL.md`.

For a file going to an active topic folder, add the same kind of banner but phrased as "status:
not done / partially done", listing the exact files/lines still open — and say explicitly that the
doc is the live plan, to be updated in place as items close, not a historical record.

**Revisiting an already-archived `lore/` doc a second time (its audit gets independently
re-verified later, or more gaps close): append a dated "Progress update" section at the end,
never rewrite the body.** Other documents may cite original `file:line` locations; inserting or removing lines shifts those citations. Put the new status as a table at the very
end — original claim, current status, where it was reverified — and leave everything above it,
including the first banner, untouched.

## 4. Write the folder's own README and the root agent-file section

- `agent-docs/README.md`: one line per candidate file, its destination, and the grep-derived
  verdict — this is the status table a future session checks before trusting any claim in the
  moved docs. Say explicitly that it is a snapshot and name the re-verification commands.
- Conventions go in the tree READMEs, plus a short `## Documentation and work tracking` section
  in the **root** `AGENTS.md`/`CLAUDE.md` (an agent always loads the root file but may never open
  the READMEs). Do not create a nested `agent-docs/AGENTS.md`. Section contents:
  `docs-lifecycle-convention.md`.

## 5. Check the sibling project before inventing a layout

If another project in the same workspace already has an `agent-docs/` folder, read its structure
first (`ls`, and its own README if present) and match it — flat-with-topic-folders for phase-based
library migrations, numbered-tier subfolders for open-ended design/analysis work. Do not default to
a numeric-prefix scheme for a project whose sibling uses a flat one.

A third layout, when the user explicitly asks for history/current/future separation: three
numbered top-level tiers (e.g. `01-lore/`, `02-forge/`, `03-horizon/` — pick names that read as a
history→present→future progression, matching whatever tone the existing `lore/` folder already
set), each of which **always** contains topic subfolders, never a flat file directly inside the
tier. A topic promotes from the future tier to the active tier when the owner authorises
commencement, and from the active tier to the history tier (woven into a matching or new subject
subfolder, never dropped in as a flat file) when the owner accepts it as complete. Full rules:
`docs-lifecycle-convention.md`.

## 6. Every doc file needs its own topic slug — the folder name is not enough

A topic folder holding generically-named files (`plan.md`, `progress.md`, `playbook.md`,
`overview.md`) still violates a `xxxx-topic-slug.md` numbering convention, even though the folder
name makes the topic obvious to a human skimming a listing — the point of the slug is that the
*filename alone* identifies the topic, which matters for grep output, for a flattened search
index, and for anyone who copies a path out of context. Name every content file with its topic
baked in: `20-dependency-cleanup-plan.md`, not `20-plan.md`, even one folder deep inside
`02-forge/10-dependency-cleanup/`. Apply this to every file created under a numbered convention, not
just the one the user happens to point at — if one generic filename slipped through, grep the
whole tree for the same generic pattern (`find agent-docs -regex '.*/[0-9]*-\(plan\|progress\|playbook\|overview\|index\)\.md'`) and fix all of them in the
same pass, updating every cross-reference to the renamed files.

## 7. A docs-only branch based on an unmerged feature branch is not PR-ready by itself

When the consolidation branch was created from (or rebased onto) a feature branch rather than from
`main`/`master` directly, a clean working tree and a passing doc review do **not** mean the branch
is ready to PR into the mainline. Check whether the feature branch's own commits are already on
the target before saying so:

```bash
git merge-base --is-ancestor <feature-branch-tip-sha> origin/<target-branch> && echo "already merged" || echo "not yet merged"
```

If not yet merged, a PR from the docs branch would bundle the entire feature (potentially
hundreds of lines of source change) into what the user may expect to be a docs-only review.
Surface the choice explicitly — merge the feature branch first and rebase docs on top, or accept
a combined PR — rather than declaring the docs branch "done" without mentioning what else rides
along.

## Consolidating stray root-level markdown files into agent-docs

When asked to sweep loose root-level `.md` planning docs into `agent-docs/`, splitting
"done" from "still open": classify every claim by grepping the CURRENT tree, never by
trusting the doc's own status section — an older audit and a newer CHANGELOG can
disagree, and only the source decides which one is right. Full procedure, the
lore-vs-topic-folder split, and the status-banner convention for archived docs:
`references/root-doc-consolidation.md`.

## Organising a private collaboration drop zone

Use the repository’s configured handoff path and published tracking rules. For example, a fictional `.handoff/` directory can hold private exchanges. Inventory and preserve concurrent work; confirm copied files byte-for-byte, check inbound references before moves, document the purpose and retention rules, and verify tracking and ignore behavior. A handoff is not authorization to execute its contents.

