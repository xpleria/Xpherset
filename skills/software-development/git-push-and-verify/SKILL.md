---
classification: [ATTN-PUBLIC]
name: git-push-and-verify
description: "Use when committing and pushing; verify the remote ref."
version: 1.1.1
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [git, push, commit, remote, authentication, verification]
    related_skills: [safe-code-revert]
---

# Commit, Push, Verify

Publishing is not finished when `git push` prints success. It is finished when the remote ref read
back equals local `HEAD`. A push into a mirror, a branch the user did not expect, and a credential
helper that silently used another account all look identical in the push output.

## When to Use

- "commit and push", "stage these changes", "push it up"
- After any write to a remote — a push, tag or branch the user will rely on

## Procedure

1. **Stage deliberately, never with a blind `git add -A`.** Run `git status --short` first.
   - For a stage-only request, stop after verifying the index; do not commit or push. Review the complete tracked diff and read each untracked file (ordinary `git diff` omits untracked files). Run `git diff --check` before staging; use `git add -A` only when every current change has been reviewed and belongs to the authorized batch. After staging, verify the cached path list and `git diff --cached --check`, then compare remaining tracked and untracked changes with the authorized scope; unrelated work may legitimately remain. Refresh verification-status documentation before staging when tests or visual checks changed its truth.
   - **Generated outputs from superseded iterations are not deliverables.** Overlays, scratch masks,
     JSON and reports from an earlier method stay on disk after you replace them, and `git add <dir>`
     sweeps them in. Stage the paths the current deliverable names, then compare
     `git diff --cached --name-only` with that list before committing. Once committed, removing them
     costs a second commit.
   - Any tool that ran during the session may have left a cache/build directory — a linter's
     `.phplint.cache/`, `build/`, `.phpunit.cache/`, `coverage/`. `git add -A` stages it. Unstage
     (`git rm -r --cached <dir>`) and add a `.gitignore` line so it cannot recur. Running the repo's
     own Python scripts leaves `__pycache__/` beside them the same way.
   - **Ignore rules are per branch.** Generated data ignored by a line committed only on a spike
     branch becomes plain untracked files the moment the worktree switches to a branch cut from
     `main`, and `git add -A` stages all of it (hundreds of MB of maps, silently). After every branch
     switch, re-read `git status --short` before staging, and stage explicit paths. A scripted commit
     helper (`subprocess` running `git add -A`) is the same blind add: give it the path list.
   - **Read `git show --stat HEAD` before every push** — including inside a scripted commit helper,
     which should print the stat and stop rather than chain `commit && push`. If a wrong file already
     went out on a branch nobody else has fetched, `git rm --cached` it, `git commit --amend`, and push
     with a lease pinned to the bad commit (`--force-with-lease=<branch>:<bad sha>`); a force push needs
     the owner's approval, and the report must say the bad commit was briefly public.
   - **In an LFS repo a wrong push cannot be fully undone from git.** Files matching `.gitattributes`
     LFS patterns (`*.png` and the like) are uploaded to the host's LFS store on push; a force push
     removes the commit but the LFS objects stay on the storage quota until deleted in the host's
     repository settings (owner action). Say that in the report with the size uploaded
     (`git lfs ls-files -s <sha>` before the amend), and never rely on `.gitattributes` to keep
     generated binaries out — only an ignore line does.
   - If an intended path is `MM` (staged and also modified in the worktree), inspect both
     `git diff -- <path>` and `git diff --cached -- <path>` before staging it. `git add <path>`
     stages the full worktree version and can silently include unrelated or concurrent edits;
     leave unreviewed changes unstaged.
   - Inspect the complete staged diff, preserving other contributors’ staged hunks. Ignore rules do not untrack files; use authorized path-scoped changes or an isolated index. Restore a deleted file only when authorized and after checking that no replacement or unrelated changes will be overwritten.
   - Confirm what must *not* ship is absent — e.g. a dev-inclusive `vendor/` when the server runs a
     `--no-dev` build.
   - Inspect the staged path list including renames and deletions, and identify unrelated staged and unstaged work separately. Preserve it and do not commit an index whose scope is not authorized.
   - **Honor an explicit commit order across mixed changes one batch at a time.** Map each path and
     hunk to its requested commit, stage and inspect only the earliest batch, commit it, then stage
     and inspect the next batch against the new `HEAD`. If one tracked file mixes batches, use
     `git add -p` or an index-only snapshot—never `git add <path>` for the whole file. For an exact
     snapshot, pass its bytes through `git hash-object -w --path=<path> --stdin` so path-specific
     clean filters (including line-ending normalization) apply, then update only that index entry
     with `git update-index --cacheinfo <mode>,<oid>,<path>`. Keep the worktree version untouched;
     inspect the cached diff and run `git diff --cached --check` before committing. This prevents
     later-phase changes from leaking into an earlier commit while preserving them for the next one.
2. **Commit with the why in the body** — one subject line, then the mechanism per file group.
   Prefer `git commit -F <file>` for multi-line messages so shell quoting cannot mangle them.
3. **Resolve the destination before an authorized push.** Resolve every actual push URL and use an explicit source and destination ref.
4. **Read back the exact destination ref from the same push URL.** Compare it with the intended source commit and report the result; a fetch URL or status cache is not proof.
5. **When asked to commit and push after each step, make the read-back a gate.** Prefer editing only the current batch, especially when successive steps append to the same file. Finish its checks, commit, push, and record the verified remote SHA before starting the next batch; a series of local commits pushed at the end does not protect against interruption. Report checkpoint SHAs in order.
## Hard rules

- Never stage with a blind `git add -A`: run `git status --short` first (a stage-only request stops after verifying the index).
- Publishing is finished only when the remote ref read back equals local `HEAD` (push output cannot tell a mirror, a wrong branch or another account's credentials apart).

## Pitfalls index

- Safety snapshot of uncommitted work to a side branch: read `references/snapshot-uncommitted-to-side-branch.md` before touching a dirty tree you might lose.
- Committing another session's uncommitted work as a baseline: read `references/baseline-commit.md` when the owner says "it's his work, commit it".
- Honouring "do not commit"/"stage" instructions, several checkouts of one repository, and what the report must say: read `references/push-instructions-and-checkouts.md` before reporting a push or when worktrees of one remote are involved.
- For a rejected push or an auth/identity failure, load skill `git-push-rejected-auth`.
- For verifying CI after a push (Bitbucket/GitHub), load skill `git-ci-verification`.
- For branching, checking that a branch is merged to main, deleting branches or opening PRs, load skill `git-branches-and-prs`.
- For joining a remote that already has commits or migrating a repository to another host, load skill `git-remote-setup-migration`.

## Files

- `references/snapshot-uncommitted-to-side-branch.md`: safety snapshot of uncommitted work to a side branch. Read before a risky checkout, reset or cleanup of a dirty tree.
- `references/baseline-commit.md`: baseline-commit recipe for another session's work. Read when asked to commit work you did not write.
- `references/push-instructions-and-checkouts.md`: instruction order, multiple checkouts, report content. Read before the final report of a push.
