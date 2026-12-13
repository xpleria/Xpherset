---
classification: [ATTN-PUBLIC]
name: safe-code-revert
description: Revert or undo code without losing uncommitted work.
version: 0.1.0
author: Hermes
metadata:
  hermes:
    tags: Git, Revert, Safety, Uncommitted-Work
---

# Safe Code Revert

Undoing an edit is a destructive act, not a neutral one. `git checkout <file>`
does not "undo your last edit" — `git checkout -- <path>` restores from the index by default. Explicitly restoring from HEAD may discard staged or unstaged work and may predate
an entire migration that only ever existed in the working tree. This skill covers
how to read a file before overwriting it, how to choose a revert that cannot lose
work, and how to recover when a revert already went wrong.

Nothing here needs a special toolchain: `terminal` plus `read_file` and
`search_files` are enough.

## When to Use

- You are about to run `git checkout -- <file>`, `git restore`, `git reset --hard`,
  `git stash`, or `git clean` on anything you have been editing.
- A `patch` or `write_file` landed wrong and you want the file back the way it was.
- A mutation experiment needs to be undone (temporarily breaking code to prove a
  test fails is the standard case).
- You catch yourself thinking "let me just revert that file" without having read it.
- You need to recover an edit lost to a bad revert.

## Prerequisites

A git repository, and enough knowledge to tell whether the working tree is dirty.
No credentials. No plugins.

## How to Run

Invoke through the `terminal` tool. Always run the three-question check first:

```bash
git status --short <file>          # is it modified, and is it even tracked?
git diff -- <file>                 # unstaged changes
git diff --cached -- <file>        # staged changes
git ls-files --error-unmatch -- <file>  # present in index?
git log --oneline -3 -- <file>     # what did the last commits actually do?
```

Then pick a revert from the ladder below, weakest first.

## Quick Reference

| Goal | Command |
|---|---|
| See the tracked-vs-untracked state | `git status --short <file>` |
| Compare a marker (not a complete check) | `git show HEAD:<path> \| grep -c <marker>` |
| Prefer a targeted backup | Copy the exact path to a unique scratch file and verify it |
| Undo ONE edit, keep everything else | `patch` with the old/new strings |
| List what HEAD holds | `git show HEAD:<path>` |
| Recover unreachable objects | `git fsck --lost-found` |
| Read a recovered blob | `git cat-file -p <sha>` |

## Procedure

1. **Read the file before you overwrite it.** Use `read_file` on the region you
   are about to change and use `search_files` to find the affected symbols. The
   failure this prevents is reverting a file whose *head* is fine but whose
   *middle* holds work you never looked at.

2. **Establish what HEAD actually contains.** A file being `M` (modified) does not
   mean your change is the only uncommitted delta — the whole file may have been
   rewritten. Compare a distinctive marker:

   ```bash
   git show HEAD:src/example.txt | grep -c "example_marker"
   grep -c "example_marker" src/example.txt
   ```

   Marker counts detect only one difference; inspect and back up the complete staged and working-tree changes before restoring.

3. **Check tracked state explicitly.** `??` means currently untracked, not never committed. Run `git ls-files --error-unmatch -- <path>` to check the index, and inspect staged and unstaged diffs separately.

4. **Prefer the weakest revert that works, in this order:**
   - `patch` with exact `old_string`/`new_string` — undoes one edit, touches
     nothing else. This is the right answer almost every time.
   - A scripted single-string replace via `terminal` `python3`, when `patch`
     keeps drifting on indentation. Assert the anchor exists before writing.
   - Prefer a targeted backup. A wider `git stash push -u` affects unrelated work and does not save ignored files; use it only if authorized.
   - Restore a path only after reviewing and backing up its complete staged and unstaged changes.

5. **Back up before anything irreversible.** Use a POSIX-compatible shell and initialize TMPDIR to an authorized writable scratch directory. Save and verify the worktree copy and index version separately before any operation that might change either. For an index entry, save `git show :<path>` to a separate file and verify it against the index; record when a path has no index entry. Do not proceed if either backup fails:

   ```bash
   backup=$(mktemp "${TMPDIR:?}/revert.XXXXXXXX") && cp -- src/example.txt "$backup" && cmp -- src/example.txt "$backup"
   ```

6. **For a mutation experiment, save and restore — never checkout.** Keep the
   good state in a file, mutate, run the suite, then copy back:

   ```bash
   backup=$(mktemp "${TMPDIR:?}/mutation.XXXXXXXX") && cp -- <file> "$backup" && cmp -- <file> "$backup"
   # ...mutate, run tests, observe...
   cp -- "$backup" <file> && cmp -- "$backup" <file>
   ```

   A checkout cannot restore a mutation experiment, because the "good" state was
   never committed. This is the exact trap: mutation tests are performed *on top
   of* uncommitted work, so reverting by commit loses both.

7. **Verify after restoring.** Compare bytes with the unique backup:

   ```bash
   cmp -- "$backup" <file>
   ```

## Pitfalls

- **`git checkout -- <path>` restores the index, not "before my edit."** Explicitly restoring HEAD can also discard staged work.
- **A parse error after a revert means the revert, not your last edit.** Before
  rebuilding the function, ask whether the file you reverted to is the version the
  rest of the tree compiles against. HEAD can be *older* than the code around it.
- **Untracked files (`??`) are invisible to `git checkout` and to `git stash`
  without `-u`.** Currently untracked does not imply never committed; check history and backups.
- **Do not splice a function back out of HEAD to "repair" a revert** unless you
  have compared it against the surrounding code. HEAD's copy may be a
  pre-migration version whose internals contradict the current architecture — a
  loud parse error silently traded for a wrong-but-compiling function is worse.
  Recover deliberately or ask; do not guess.
- **Check `git stash list` before stashing.** A stale stash from earlier can be
  popped by mistake, and a `stash pop` onto a dirty tree conflicts.
- **Recovery is not guaranteed.** Try `git fsck --lost-found` for content Git may previously have stored. Check editor history and backups for work never staged or committed.
- **`terminal` cwd persists between calls.** `git checkout src/...` after
  a `cd` elsewhere resolves against the wrong directory. Pass paths relative to
  the repo root, or verify the directory first.
- **A mutation harness left running can re-mutate after you restore.** Confirm no
  background process is writing the file.

## Verification

```bash
git status --short <file> && git diff --stat <file>
```

Compare the restored worktree byte for byte with its backup, and separately compare the index version with its saved copy. Verify absent entries remain absent:

```bash
cmp -- "$backup" <file>
```