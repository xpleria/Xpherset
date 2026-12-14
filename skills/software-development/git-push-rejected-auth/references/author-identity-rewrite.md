# Rewriting commit authorship before a push

classification: [ATTN-PUBLIC]

Use only for commits that are not yet on the remote, and only after the owner chose it (it is the one step
that changes history; naming the commit range and the target address in the question is enough). Every
rewritten commit gets a new hash.

Obtain the intended account’s verified address from the host account settings; another author may own the latest remote commit.

## Recipe A: history-aware rewrite

Back up the affected refs. Use a history-aware tool such as git-filter-repo with an exact-address mailmap and a carefully scoped unpublished range. Verify the tool’s documented range and ref behavior first. Do not edit fast-export streams with sed: length-framed messages and file data may contain matching lines. Preserve messages, tree contents, merge structure and dates; verify them against the backup before publishing.

## Verify the rewrite

For each approved ref compare with its recorded backup: verify exact intended identity mappings, each commit tree, parent topology, messages and required dates. Do not reset every author or timestamp in a mixed-author range. Update authorized hash references and retain the backup until accepted.

## Pitfalls

- `git filter-branch` may fail on MSYS paths. Use a verified native repository path or the documented history-aware fallback.
- Compute identity comparisons locally and report only counts or exact-match verdicts; do not emit private addresses or domains.

## Author identity is checked on push, not just credentials

Hosts can reject a push on commit metadata alone (GitHub `GH007: push would publish a private email
address`). A local repo's commits carry whatever `user.email` was set when they were made, so check
before the first push of any branch:

- Compare author and committer emails with the approved publishing identity locally for all intended commits and tags. Report only a redacted verdict.
- The standard identity rewrite recipe applies only to unpublished commits, and requires approval. A public-history rewrite is a separate migration requiring explicit authorization and impact assessment. See `references/author-identity-rewrite.md`.
- A force-push does not remove old commits from GitHub: they stay reachable by SHA, via `refs/pull/*`
  and via Actions runs. Only deleting and recreating the repository removes them, so never promise
  that a rewrite hides an address that was already published.
- Only rewrite authorship on commits that are not yet published, and only after the owner agrees —
  rewriting changes every hash in the range. Recipe and pitfalls (including the fast-export caution:
  the sed is line-oriented and does not parse data blocks): `references/author-identity-rewrite.md`.
- **New repo on GitHub: set the identity before the first commit**, so no rewrite is needed. Read the
  numeric id from `GET https://api.github.com/user` (`.id`) and run
  `git config user.email "<id>+<login>@users.noreply.github.com"` in that repo (repo-local, not global:
  other hosts' repos keep their address). If a commit already went in with the private address and
  is unpushed, `git commit --amend --reset-author --no-edit` fixes a single commit.
