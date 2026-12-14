# Snapshot an uncommitted tree to a side branch (safety copy)

classification: [ATTN-PUBLIC]

Use when a passing tree must be safe from a crash or stray checkout but the topic branch's commit order must not change.

1. Copy the REAL index first: `cp "$(git rev-parse --git-path index)" <scratch>/wip.index` (worktrees: `.git` is a file, so `cp .git/index` fails silently and you get an EMPTY index).
2. `GIT_INDEX_FILE=<scratch>/wip.index git add -A <paths>`; `T=$(GIT_INDEX_FILE=... git write-tree)`; `C=$(git commit-tree $T -p HEAD -m "WIP ...")`.
3. Verify BEFORE pushing: `git diff --stat HEAD $C` must show only the intended files. An empty-index snapshot shows the whole repo deleted.
4. `git push origin $C:refs/heads/wip/<name>`; confirm with `git ls-remote`. The working tree, the real index and HEAD are untouched.
5. Later snapshots: parent on the previous wip commit (`-p <prev>`) for a fast-forward push.

## Safety snapshot of uncommitted work to a side branch

When the topic branch's commit order must stay as planned (red before green) but uncommitted work must
not be lost, push a snapshot without touching the index, worktree or branch:

```bash
IDX=<scratch>/wip.index; rm -f $IDX
cp "$(git rev-parse --git-path index)" $IDX        # never .git/index: in a worktree .git is a file
GIT_INDEX_FILE=$IDX git add -A <paths>
T=$(GIT_INDEX_FILE=$IDX git write-tree); C=$(git commit-tree $T -p HEAD -m "WIP ... not for merge")
git diff --stat HEAD $C | tail -3                   # must show only your changes
git push origin $C:refs/heads/wip/<name>; git ls-remote origin wip/<name>
```

Check the diff stat before pushing: a temp index that started empty yields a tree missing almost the
whole repo, and its commit looks fine in the push output. Keep the temp index in a native-path scratch
dir (`/tmp` paths are not translated for native git on Windows). For later snapshots of the same work,
pass `-p <previous snapshot sha>` instead of `-p HEAD`: the side branch then fast-forwards (no force
push) and `git diff --stat <previous> <new>` shows exactly what changed since the last safety copy.

See `references/snapshot-uncommitted-to-side-branch.md`. Snapshot publication requires authorization.
