# Following commit instructions, several checkouts, and the report

classification: [ATTN-PUBLIC]

## Instructions, checkouts and report

- Follow the latest explicit authorization for staging and committing. Stage later revisions only when they remain within the authorized batch; report the staged total.
- **Several checkouts of one repository are separate pushes with separate evidence.** Worktrees or
  clones of the same remote on different branches (for example `feature-a` and `feature-b`) each need
  their own authorized stage/commit/push/read-back. Verify each destination ref and CI configuration separately. Report a hash per
  branch, not one hash for "the push", and never assume the first branch's success covers the second.
- Report: the commit hash, the remote ref read back, what you deliberately did not publish (docs,
  `.env`, `vendor/`), and any stale claim you noticed but did not rewrite.
