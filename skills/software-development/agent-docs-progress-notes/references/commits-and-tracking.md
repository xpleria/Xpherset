# Commits and tracking

classification: [ATTN-PUBLIC]

## When the baseline moves under you, re-verify before you commit

An analysis names a commit. If another author is working in the same tree, that
commit is superseded while you are still writing — so the baseline line goes
stale before you have done anything wrong, and every number you measured was
true of a commit that is no longer HEAD. Check for this the moment you are asked
whether your changes are the only ones, and again immediately before committing.

**"Only my paths are in the tree" and "my measurements still hold" are different
questions.** Answering the first does not answer the second, and the second is
the one a reader of the document depends on. Before committing an analysis of a
concurrently-changed tree:

- **Compare the recorded baseline against current HEAD** —
  `git log --oneline <baseline>..HEAD` and `git diff --stat <baseline>..HEAD`.
- **Diff every file you cite, not the ones you remember touching.**
  `git diff --name-only <baseline>..HEAD -- <each cited path>`. A file you never
  opened can still have moved, and "I didn't touch it" is not evidence.
- **Re-run the probe and diff its output against the recorded evidence.**
  Byte-identical means the numbers stand and you can say so. Anything else means a
  finding must be re-derived or withdrawn — never carried forward on the strength
  of having been true earlier.
- **Re-check every line number you quoted in a file that did move.** A cited
  `file:line` is a promise that the line still holds the claim. Re-grep each
  anchor and confirm it still names the same function or constant; a stale anchor
  is indistinguishable from a wrong one to the reader, and they will trust it.
- **Update the baseline line in your own document before committing.** Naming a
  superseded commit puts the error in the first screen a reader sees, which is the
  one place they are least likely to check it.

Then report which of the two you actually verified. "The tree is clean apart from
my paths" is a hygiene claim; "every cited file is unchanged and the probe
reproduces the evidence byte for byte" is a validity claim. Only the second means
the document can be relied on, and saying the first when you mean the second is
how a stale analysis gets treated as a current one.

## Commit only your own paths, and re-read the diff before pushing

Another agent may be working in the same tree. `git add -A` sweeps their
untracked work into your commit and makes it yours to unpick.

- **Stage explicit paths.** Then read the staged file list back and confirm every
  path is one you edited.
- **Splitting a mixed tree into per-phase commits: derive the shared-file set from the
  ORIGINAL `git status`, never from your own change list.** Your own list names only what *you*
  edited, so a file the earlier phase touched and you touched afterwards — a `.csproj` that
  gained `FrameworkReference`/`ProjectReference` entries for their new tests, a props file — gets
  attributed entirely to one side and the other commit ships without it. Walk every path in the
  original status and grep it for your own markers before assigning it a side.
- **Verify a split commit by building the COMMIT in a fresh worktree, not the working tree.**
  `git worktree add --detach <tmp> <sha>`, then build and test there. A green suite in the working
  tree proves nothing about the commit, because that tree still carries the other phase's changes;
  the failure mode is a commit that does not compile at all, usually surfacing as
  `CS0234 ... does not exist in the namespace` from a test project whose references went to the
  wrong commit. Amend before pushing, then re-run the check on the amended SHA — that re-run is
  what proves the amend fixed it. Remove the worktree afterwards, and keep byte backups of every
  split file until the second commit lands.
- **Untracked is not yours by default.** A directory you did not create stays
  untracked; mention it in the report so its author can land it deliberately.
- **A throwaway probe is either deleted or promoted — decide which, and say
  which.** If you keep a measurement tool as a standing gate, document in the notes
  *which* spec items it covers and which it does not, or it will be read
  as a finished gate. Its generated `.uid` sidecar goes with it.
- **Run a secrets check on the staged diff** before committing, not after pushing
  to a shared remote.
- **Confirm the push landed** by comparing the local and remote refs afterwards
  (`git rev-list --left-right --count`), and check the branch is a fast-forward
  with no divergence before you push at all.

### Handling an authorized clean-tree request

Classify each file before acting, preserve concurrent work, and obtain authorization before committing or removing another author’s work:

Classify notes, generated output and scratch scripts before acting. Preserve a collaborator’s draft as found and request authorization before staging, committing, changing or deleting it. For example, a fictional draft may depend on a scratch script: check references before proposing its removal. Ensure secrets are ignored and excluded from staging.

Verify at the end and say so: `git status --porcelain` empty, plus the ignored list
showing only build output, credentials, and capture artefacts. A tree that is clean
because you deleted a colleague's notes is not clean, and it reads as clean.

Temporary debug `print`s, throwaway probes, and generated `.uid` sidecars do not
survive into the delivered tree — remove them as part of the work, and mention
that you did. Leaving a debug print behind is the kind of thing a reviewer finds
before anything else.

Check for stale artefacts the same way: a scene whose `ext_resource` points at a script
that no longer exists survives as an untracked leftover and is committed by an
over-broad `git add`. Search `scenes/` and `project.godot` for the removed script's
path before deciding such a file is untracked.

## Propose tracking deliverable notes

Untracked deliverable notes are invisible to a clone. Propose tracking the relevant notes and excluding regenerable cache, but do not stage or commit deliverables or a collaborator’s notes without authorization. Preserve concurrent work and report unresolved disagreements.

- **Know whose branch you are pushing to, and say so plainly.** When you are asked to
  commit and push, check the branch's upstream and who owns its recent history first. A
  push onto a branch another implementer is working in lands your commit *on top of*
  theirs, which changes the shape of the shared history without changing either party's
  files. Report what the resulting history now looks like, and offer to relocate the
  commit to its own branch — that is the owner's call to make, not yours to assume
  either way.

