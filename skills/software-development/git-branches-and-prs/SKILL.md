---
classification: [ATTN-PUBLIC]
name: git-branches-and-prs
description: "Use when branching, checking merge to main, or opening PRs."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [git, branches, merge, pull-request, bitbucket]
---

# Branches, merges and pull requests

## When to use

- "Is X merged to main?", "make me a branch from main", deleting a branch.
- Asked whether a branch is ready to merge, or to open, check or merge a PR.

## Hard rules

- Prove a branch is merged before deleting it, and read the ref you were asked about, not the checkout ("merged to main" is a ref comparison).

## Pitfalls index

- Verify the deliverable itself is in the target ref: read `references/branch-verification-and-pr-workflow.md` when this case comes up.
- Preserve in-flight work before checkout: read `references/branch-verification-and-pr-workflow.md` when this case comes up.
- Branch creation is not scope or implementation approval: read `references/branch-verification-and-pr-workflow.md` when this case comes up.
- A local `main` can be behind `origin/main`, and a merge that exists only on the remote then looks: read `references/branch-verification-and-pr-workflow.md` when this case comes up.
- Remote branch lists come from `git ls-remote --heads origin`, not from a clone's remote-tracking: read `references/branch-verification-and-pr-workflow.md` when this case comes up.
- Prove a branch is merged before deleting it: read `references/branch-verification-and-pr-workflow.md` when this case comes up.
- Check that recorded patches are present in a ref: read `references/branch-verification-and-pr-workflow.md` when this case comes up.
- Read the ref you were asked about, not the checkout: read `references/branch-verification-and-pr-workflow.md` when this case comes up.
- Fast-forward before you branch: read `references/branch-verification-and-pr-workflow.md` when this case comes up.
- A docs-only branch off main in a large (LFS/game) repo, while your own worktree sits on another: read `references/branch-verification-and-pr-workflow.md` when this case comes up.
- `git checkout -b <branch> origin/<default>` sets the new branch's upstream to that remote branch: read `references/branch-verification-and-pr-workflow.md` when this case comes up.
- A literal "branch from origin/<base> HEAD" instruction can still be the wrong base if the work it: read `references/branch-verification-and-pr-workflow.md` when this case comes up.
- `git checkout <other-branch>` alone only resets tracked files that differ from the target — it: read `references/branch-verification-and-pr-workflow.md` when this case comes up.
- A commit on a branch you then deleted is not lost: read `references/branch-verification-and-pr-workflow.md` when this case comes up.
- Pushing a detached HEAD to a new remote branch needs the full ref: read `references/branch-verification-and-pr-workflow.md` when this case comes up.
- Re-verify every line number cited in a planning/progress document after moving it to a different: read `references/branch-verification-and-pr-workflow.md` when this case comes up.
- Map a ledger of "pending" items onto shipped commits one commit at a time with: read `references/branch-verification-and-pr-workflow.md` when this case comes up.
- Landing two dependent pieces of work as separate PRs (e.g: read `references/branch-verification-and-pr-workflow.md` when this case comes up.
- Choosing the merge method for a PR (based on branch dependencies): read `references/branch-verification-and-pr-workflow.md` when this case comes up.
- A stacked PR's base is the branch it was cut from, not the default branch: read `references/branch-verification-and-pr-workflow.md` when this case comes up.
- Merge readiness (ahead/behind, merge-tree, target ref exists), publish-only requests, explicit PR creation: read `references/pr-and-merge-readiness.md` before reporting readiness or creating a PR.

## References

- `references/branch-verification-and-pr-workflow.md`: verifying a branch is on main, branching from a current base, merge and PR handling. Read before answering a merged-or-not question and before branching.
- `references/pr-and-merge-readiness.md`: ahead/behind and merge-tree checks, publish-only requests, creating a PR. Read before saying a branch is ready or opening a PR.
- `references/bitbucket-pr-api.md`: Bitbucket PR create, mergeability check, merge, recreating a dependent branch. Read before creating or merging a Bitbucket PR via API.

For committing and pushing, load skill `git-push-and-verify`.
