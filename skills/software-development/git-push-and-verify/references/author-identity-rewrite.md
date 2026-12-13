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
