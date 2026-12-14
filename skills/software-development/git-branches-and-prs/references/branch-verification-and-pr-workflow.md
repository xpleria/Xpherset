# Verifying a branch is on main, branching from a current one, PR workflow

classification: [ATTN-PUBLIC]

## Verifying a branch is on `main`, and branching from a current one

"Is X merged to main?" and "make me a branch from main" are **ref comparisons, not working-tree
reads**. A stale local checkout answers both questions wrongly; a dirty worktree can also make a
merge appear to carry files that were never committed.

- **Verify the deliverable itself is in the target ref.** Run `git status --short`,
  `git diff --name-only`, `git diff --cached --name-only`, and `git ls-files --others
  --exclude-standard` before switching. For tracked paths, compare with `git diff <target> -- <path>`;
  for untracked paths, check `git cat-file -e <target>:<path>` and compare the target content from
  `git show <target>:<path>`. A merged branch includes only committed tree content—never assume an
  uncommitted package, draft, or navigation edit was included because related commits were merged.
  Report any requested deliverable that is still absent from the target ref.
- **Preserve in-flight work before checkout.** Dirty changes may block a switch or follow it onto the
  new branch and contaminate its scope. If they must be carried across, use a named stash that includes
  untracked files (`git stash push --include-untracked -m "<purpose>"`); inspect
  `git stash show --include-untracked --stat stash@{0}` and confirm the worktree is clean. Use
  `git stash apply`, not `pop`, when restoring; verify the restored paths/content, and keep the stash
  until the resulting commit is verified. Apply only the changes intended for the destination branch;
  do not automatically move planning documents onto an implementation branch. Never clear dirty work
  with a checkout/reset just to make switching convenient.
- **Branch creation is not scope or implementation approval.** Keep the project's authorization gate
  separate from the act of creating a branch, and do not start code merely because a feature branch
  exists.
- **A local `main` can be behind `origin/main`, and a merge that exists only on the remote then looks
  unmerged.** A feature branch merged by pull request on the host lands the merge commit on
  `origin/main` and leaves the local `main` exactly where it was. Fetch first (`git fetch --all`),
  then `git rev-list --left-right --count main...origin/main`: `0 8` means local main is 8 commits
  *behind* and contains none of them. `0 0` is the only "in sync"; a non-zero right-hand number is the
  proof the work is on the remote and the local branch is incomplete.
- **Remote branch lists come from `git ls-remote --heads origin`, not from a clone's remote-tracking
  refs.** A clone keeps `origin/*` refs for branches already deleted on the server until
  `git fetch --prune`, so a stale clone lists branches that no longer exist.
- **Branch deletion requires explicit authorization.** Verify merge evidence and the exact remote tip; preserve the ref if evidence is inconclusive. Reject deletion if the tip changed since review, and read back the ref after an authorized deletion.
- **Check that recorded patches are present in a ref.** Reverse-apply each patch against that ref in a
  temporary worktree: `git apply -R --check <patch>`. A pass means the change is in. When neither
  direction applies, a later commit probably rewrote the same lines; inspect that commit before calling
  the change missing.
- **Read the ref you were asked about, not the checkout.** The tree on disk may belong to an older
  feature branch that predates the merged work, so `git log`, a directory listing, and every file read
  describe the wrong commit. Ask git for the named ref: `git log --oneline origin/main`, `git ls-tree -r
  --name-only origin/main -- <dir>`, `git show origin/main:<path>`. A directory present on local `main`
  and absent from `origin/main` is then a stale-discovery artefact — not a deletion you should report.
- **Branch from a verified base.** Inspect divergence and confirm the checked-out base before an authorized fast-forward; use `git merge --ff-only` rather than inferring safety from one count. Prefer an isolated worktree when appropriate.
- **A docs-only branch off main in a large (LFS/game) repo, while your own worktree sits on another
  branch:** don't switch the busy tree. Add a sparse worktree that checks out only the docs:
  `git worktree add --no-checkout -b <branch> <path> origin/main`, then in it
  `git sparse-checkout set --no-cone /agent-docs/ /AGENTS.md` and `git checkout`. It takes seconds
  and pulls no LFS content. Publish with an explicit `git push -u origin <branch>`. After the merge,
  `git worktree remove <path>` and `git branch -d <branch>` (local only; ask before deleting the remote).
- **A branch created from a remote base may track that base.** A bare push in upstream-tracking modes can target the base branch; the default `simple` mode rejects mismatched branch names. Always name the destination explicitly, such as `git push -u origin <branch>`.
  The same happens with `git worktree add <dir> <branch>` for a branch another agent created:
  its local config may track `origin/main`. Run `git status -sb` in the new worktree first; if the
  upstream is not `origin/<branch>`, push with `git push -u origin <branch>` to reset it. (Git's
  default `push.default=simple` refuses the mismatched push, so nothing lands on main, but the
  refusal is easy to miss in a quiet `-q` push.)
- **Preserve existing work when changing bases.** Commits remain on their old branch even if absent from the new base. Prefer a separate worktree and never reset a dirty checkout for convenience. A deleted branch’s commits may be recoverable from a retained reflog or object before expiration and garbage collection; recovery is not guaranteed.
- **Pushing a detached HEAD to a new remote branch needs the full ref:**
  `git push origin HEAD:refs/heads/<branch>`; `HEAD:<branch>` fails with "not a full refname" when the
  remote branch does not exist yet. Read back the remote ref after pushing; merge only with separate authorization.
- **Re-verify every line number cited in a planning/progress document after moving it to a different
  base commit.** A file's content on the new base is not guaranteed to match what was read on the old
  one — the same file can carry a different diff history (more parameters, more comments) between
  branches, shifting every citation. Re-grep and re-cite rather than carrying forward numbers gathered
  on a different commit.
- **Map a ledger of "pending" items onto shipped commits one commit at a time** with
  `git show --stat --oneline <sha>` per commit — on a single commit `--stat` names every file it
  touched, which is what turns "stage 3 completed" from a claim into a check.
- **Landing two dependent pieces of work as separate PRs (e.g. code first, then docs that
  reference that code): merge the dependency first, then recreate — don't rebase — the second
  branch from the now-updated target.** Create the second branch fresh off `origin/<target>`
  after the first PR merges, `git cherry-pick` only the commits that are actually the second
  piece of work (not the whole old branch, which still carries the first piece), and diff the
  recreated branch's tree against the old branch's tree (`git diff <old-branch> <new-branch>`)
  to prove the content is identical before pushing and opening the second PR. This avoids a
  combined, unreviewable PR and avoids a docs PR whose base silently reintroduces code the first
  PR already shipped.

- **Choosing the merge method for a PR (based on branch dependencies): default to a merge commit when
  the branch is stacked under another or its history is meant to be read.** Squashing the base branch
  leaves the stacked branch carrying the original commits, so retargeting it to the default branch
  conflicts or duplicates changes (the recreate-and-cherry-pick recipe above is the repair); a merge
  commit lets the stacked PR retarget cleanly. Squash also folds pure-rename commits into content
  edits, which weakens `git log --follow`/blame, and drops per-change messages a project may rely on.
  Squash only a small single-purpose branch. Recommend, do not merge until asked.
- **A stacked PR's base is the branch it was cut from, not the default branch.** Open it against that
  branch so the diff shows only its own commits, and say in the body that it is stacked. With no `gh`
  CLI, create it through the host API with a script file that reads the token via
  `git credential fill` (never printed) and prints the returned URL, base and head; that read-back is
  the proof it exists.

Bitbucket PR creation, mergeability checks, and merge-via-API: `references/bitbucket-pr-api.md`.
