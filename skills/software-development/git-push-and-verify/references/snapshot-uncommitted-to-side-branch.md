# Snapshot an uncommitted tree to a side branch (safety copy)

classification: [ATTN-PUBLIC]

Use when a passing tree must be safe from a crash or stray checkout but the topic branch's commit order must not change.

1. Copy the REAL index first: `cp "$(git rev-parse --git-path index)" <scratch>/wip.index` (worktrees: `.git` is a file, so `cp .git/index` fails silently and you get an EMPTY index).
2. `GIT_INDEX_FILE=<scratch>/wip.index git add -A <paths>`; `T=$(GIT_INDEX_FILE=... git write-tree)`; `C=$(git commit-tree $T -p HEAD -m "WIP ...")`.
3. Verify BEFORE pushing: `git diff --stat HEAD $C` must show only the intended files. An empty-index snapshot shows the whole repo deleted.
4. `git push origin $C:refs/heads/wip/<name>`; confirm with `git ls-remote`. The working tree, the real index and HEAD are untouched.
5. Later snapshots: parent on the previous wip commit (`-p <prev>`) for a fast-forward push.
