# Bitbucket pull requests via API

classification: [ATTN-PUBLIC]

Create, check, and merge a PR using the Bitbucket REST API authentication instructions for the chosen token type; Git HTTPS authentication may differ.

## Create

Search first, so a second PR is not opened for a branch that already has one:

```
GET /2.0/repositories/{workspace}/{repo_slug}/pullrequests?q=source.branch.name%3D%22<branch>%22%20AND%20state%3D%22OPEN%22
```

An empty `values` list means none exists. URL-encode the `q` value; branch names containing `/` can still be rejected by Bitbucket's filter parser even when URL-encoded. For those names, list open PRs with `state=OPEN` (paginate all pages if needed) and filter `source.branch.name` locally before creating anything.

```
POST https://api.bitbucket.org/2.0/repositories/{workspace}/{repo_slug}/pullrequests
Auth: Basic <email>:<token>
Body: {
  "title": "...",
  "description": "...",
  "source": {"branch": {"name": "<source-branch>"}},
  "destination": {"branch": {"name": "<target-branch>"}},
  "close_source_branch": false
}
```

Keep the description to what the PR contains and how it was checked. If the branch carries more than
the headline change (docs, evidence files, tooling), say so there, so reviewers see the full scope.

Read the response back: confirm `source.branch.name`, `destination.branch.name`, `state` (`OPEN`),
and capture the returned `id`. Do not assume success from a 2xx alone — a PR created against the
wrong destination is easy to construct by accident when a local branch's tracked upstream differs
from the intended target.

## Check mergeability before merging

```
GET /2.0/repositories/{workspace}/{repo_slug}/pullrequests/{id}/diffstat
GET /2.0/repositories/{workspace}/{repo_slug}/pullrequests/{id}
```

Use read-only PR status and required-check results to inspect conflicts, builds and approvals. A merge request changes the target and is not a preflight probe.

## Merge

```
POST /2.0/repositories/{workspace}/{repo_slug}/pullrequests/{id}/merge
Body: {"merge_strategy": "merge_commit"}
```

Other strategies: `squash`, `fast_forward`. Use `merge_commit` when the user wants an explicit
merge commit (traceable PR boundary in history) rather than a linear rewrite. Send the full parameter object to specify the merge strategy, source-branch closing policy and message. Verify the source branch on the PR itself:

```
Body: {"type": "pullrequest_merge_parameters", "merge_strategy": "merge_commit",
       "close_source_branch": false, "message": "Merge pull request #<id>: <title>"}
```

Merge only when the user has explicitly asked for it; an open PR is not authorization.

After merging, read the response's `merge_commit.hash` and compare it against
`git rev-parse origin/<target>` after a fetch — that is the proof the merge landed, not the
2xx response code.

## Recreating a dependent branch after the first PR merges

When a second branch's docs/content depend on commits that only existed on the first (now-merged)
branch, don't just re-target the old branch's PR at the new base — recreate it: branch fresh off
the post-merge target, `git cherry-pick` only the specific commits that are this piece of work, and
diff the resulting tree against the old branch to confirm the content is unchanged before pushing.
See the main skill's "Landing two dependent pieces of work" note.
