# Staged Implementation Workflow with Pending Tracking

classification: [ATTN-PUBLIC]

A concrete workflow for phased implementation where each stage is a commit, progress is tracked
in a `<pending-dir>/` source, and documentation is updated at each gate.

---

## Core Pattern

```text
agent-docs/
├── Implementation-Plan.md    # Living plan: stages with checkboxes, marked COMPLETED as work lands
├── Progress.md               # Verification log, completed items, known issues, next actions
└── <pending-dir>/               # Source of truth — entries deleted WHEN WORK LANDS
    ├── README.md
    ├── 0001-pending-code-implementation.md
    ├── 0002-pending-data-and-content-migration.md
    └── 0003-pending-documentation-chores.md
```

## The Rules

1. **Each stage = one commit (or small atomic commits)** — Implementation-Plan.md lists stages with dependency order
2. **An entry in <pending-dir> is deleted the moment its work lands** — not before, not after
3. **Docs updated at each gate** — <pending-dir> checkboxes, Implementation-Plan.md stage status, Progress.md verification log
4. **Branch per feature** — `feature/<topic>` from `main`, staged, committed, pushed
5. **No commit until the stage's checkboxes are all done** — partial stages don't land

## File Conventions

### <pending-dir>/

- One folder per topic area (code, data migration, doc chores)
- Numbered files `0001-`, `0002-` by dependency order
- Each file: checkboxes with file/test references
- **Status prefix in markdown**: `[ ]` pending → `[x]` done with commit reference
- **Delete the file** when all its checkboxes are done (folder empty = delete)

### Implementation-Plan.md

- Dependency graph at top (ASCII)
- Stage details with checkboxes
- Commit message template per stage
- What <pending-dir> entries each stage deletes
- Verification checklist per stage
- Rollback rule

### Progress.md

- Phase overview with status
- Completed items table (item | evidence)
- Known issues table (# | issue | severity | location)
- Verification log (date | check | result | notes)
- Next actions list (numbered, specific)

## Workflow Per Stage

```bash
# 1. Read <pending-dir> for this stage's checkboxes
# 2. Implement code + tests
# 3. Run the project’s lint, tests, and migration checks.

# 4. Stage changes (no commit yet) — explicit paths, never `git add -A`:
#    it sweeps build/lint caches into the commit, and on a tree shared with another
#    implementer or agent it lands their half-finished work too.
git add <path> <path> <dir>          # `git add <dir>` also stages deletions inside that directory
git diff --cached --name-only        # read back; unstage anything you did not stage (`git reset`, never --hard)

# 5. User reviews, then commit with template message
git commit -m "type: scope — summary (refs)"

# 6. Push
git push origin feature/branch-name

# 7. Update docs (same commit or next):
#    - <pending-dir> checkboxes → [x] with commit ref
#    - Implementation-Plan.md stage → ✅ COMPLETED
#    - Progress.md: add to completed, update verification log, shift next actions

# 8. Next stage
```

## Commit Message Template

```
stage-name: short summary (D-XXX, D-YYY)

Details of what changed:
- Item 1
- Item 2

Files:
- path/to/file1
- path/to/file2

Docs updated:
- docs/<pending-dir>/... §N marked DONE
- agent-docs/Implementation-Plan.md Stage N marked COMPLETED
- agent-docs/Progress.md: completed items, verification log, next actions
```

## Anti-Patterns

- ❌ Updating docs *after* the fact in a separate commit — they drift
- ❌ Leaving <pending-dir> entries checked but not deleted — they rot
- ❌ Committing without all stage checkboxes done — partial work lands
- ❌ Not running verification before commit — breaks the gate
- ❌ Staging with `git add -A` because "the stage is everything" — what is on disk is not what belongs in
  the commit (caches, another author's in-flight edits)
- ❌ Deleting <pending-dir> folder before empty — loses the source of truth

## When to Use

- Multi-stage implementation with clear dependencies
- Work that must be reviewable at each gate
- Parallel agents need to know what's done vs pending
- Audit trail required (what landed when, what deleted what)

## Recording a landed phase in the design set

A built phase changes the status of the documents that proposed it, whether deployed or awaiting commit permission. Four edits, all in the
batch that lands the work:

1. **Keep the written steps; add an as-implemented record beside them.** Do not edit the plan's step list
   to match what was built. Append a dated "as implemented" subsection naming **every deviation with its
   reason** — files moved with the filesystem instead of `git mv`, a filter that needed an extra argument,
   a redirect that had to be relative because the URL helper prepends a configured index page. The
   deviations are what the next reader needs; a silently corrected step list destroys the only record of
   what the plan did not anticipate and makes the verification claim uncheckable.
2. **Put a dated status note on any baseline page the work invalidates.** A page of *measured current
   state* is not rewritten when reality moves: a `> Status, <date>:` blockquote at the top says what
   changed, points at the as-implemented record, and states that the measurements remain the baseline the
   change was verified against. Rewriting it throws away the evidence; leaving it unmarked makes it
   actively wrong.
3. **Record dated instructions** about commit permission and optional design elements, distinguishing instructions from decisions.
4. **Fix the status statements the landing falsifies** — at minimum the topic folder's own index row and
   the tree index's description of that folder. Both tend to still read "a proposal — nothing here is
   decided" long after work has landed there.

**The deploy is not the commit, and the commit is not the deploy.** When a hand-run deploy shipped an
uncommitted tree, say so in the record: the branch's pipeline may run checks only, so nothing the user can
point at published those files, and the server holds content that no commit produced.

---




