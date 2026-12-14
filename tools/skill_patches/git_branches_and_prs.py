"""Named patches for the public copy of skill `git-branches-and-prs`.

Re-keyed after the shared-library consolidation (2026-12-14): entries follow the text they
anchor on into whichever skill file now holds it. Order within a file is the application order.
"""
PATCHES = {'git-branches-and-prs/references/branch-verification-and-pr-workflow.md': [('SPAN',
                                                                             '- **`git checkout -b <branch> '
                                                                             'origin/<default>` sets the new '
                                                                             "branch's upstream",
                                                                             '  `git push -u origin '
                                                                             '<branch>` naming the real '
                                                                             'destination.',
                                                                             '- **A branch created from a '
                                                                             'remote base may track that '
                                                                             'base.** A bare push in '
                                                                             'upstream-tracking modes can '
                                                                             'target the base branch; the '
                                                                             'default `simple` mode rejects '
                                                                             'mismatched branch names. '
                                                                             'Always name the destination '
                                                                             'explicitly, such as `git push '
                                                                             '-u origin <branch>`.'),
                                                                            ('  remote branch does not exist '
                                                                             'yet. Chain the next steps with '
                                                                             '`&&` so a failed push stops '
                                                                             'the merge.',
                                                                             '  remote branch does not exist '
                                                                             'yet. Read back the remote ref '
                                                                             'after pushing; merge only with '
                                                                             'separate authorization.'),
                                                                            ('SPAN',
                                                                             '- **Prove a branch is merged '
                                                                             'before deleting it.**',
                                                                             '  `git push origin --delete '
                                                                             '<b>` only after the check, '
                                                                             'then re-read `git ls-remote '
                                                                             '--heads origin`.',
                                                                             '- **Branch deletion requires '
                                                                             'explicit authorization.** '
                                                                             'Verify merge evidence and the '
                                                                             'exact remote tip; preserve the '
                                                                             'ref if evidence is '
                                                                             'inconclusive. Reject deletion '
                                                                             'if the tip changed since '
                                                                             'review, and read back the ref '
                                                                             'after an authorized deletion.'),
                                                                            ('SPAN',
                                                                             '- **Fast-forward before you '
                                                                             'branch.**',
                                                                             '  or `git branch -r` for the '
                                                                             '`origin/HEAD ->` line), never '
                                                                             'assume `main` vs `master`.',
                                                                             '- **Branch from a verified '
                                                                             'base.** Inspect divergence and '
                                                                             'confirm the checked-out base '
                                                                             'before an authorized '
                                                                             'fast-forward; use `git merge '
                                                                             '--ff-only` rather than '
                                                                             'inferring safety from one '
                                                                             'count. Prefer an isolated '
                                                                             'worktree when appropriate.'),
                                                                            ('SPAN',
                                                                             '- **A literal "branch from '
                                                                             'origin/<base> HEAD"',
                                                                             '  worktree you removed; avoid '
                                                                             'it by committing on a named '
                                                                             'branch (`git worktree add -b '
                                                                             '<branch>`).',
                                                                             '- **Preserve existing work '
                                                                             'when changing bases.** Commits '
                                                                             'remain on their old branch '
                                                                             'even if absent from the new '
                                                                             'base. Prefer a separate '
                                                                             'worktree and never reset a '
                                                                             'dirty checkout for '
                                                                             'convenience. A deleted '
                                                                             'branch’s commits may be '
                                                                             'recoverable from a retained '
                                                                             'reflog or object before '
                                                                             'expiration and garbage '
                                                                             'collection; recovery is not '
                                                                             'guaranteed.')],
 'git-branches-and-prs/references/bitbucket-pr-api.md': [('Create, check, and merge a PR without the web UI, '
                                                          'using the Atlassian-registered email + API\n'
                                                          'token (same credential form the git-endpoint '
                                                          'probe in the main skill validates).',
                                                          'Create, check, and merge a PR using the Bitbucket '
                                                          'REST API authentication instructions for the '
                                                          'chosen token type; Git HTTPS authentication may '
                                                          'differ.'),
                                                         ("Read the PR's own `state`, and check for merge "
                                                          'conflicts and any configured merge checks\n'
                                                          '(required builds, required approvals) before '
                                                          'calling merge — a merge call against a PR that\n'
                                                          'fails its checks returns a 4xx naming the failing '
                                                          'check, which is the cheapest way to confirm\n'
                                                          'there is nothing blocking it.',
                                                          'Use read-only PR status and required-check '
                                                          'results to inspect conflicts, builds and '
                                                          'approvals. A merge request changes the target and '
                                                          'is not a preflight probe.'),
                                                         ('Send the full parameter\n'
                                                          'object so the merge is explicit about the source '
                                                          'branch and the message:',
                                                          'Send the full parameter object to specify the '
                                                          'merge strategy, source-branch closing policy and '
                                                          'message. Verify the source branch on the PR '
                                                          'itself:')]}

# Re-anchored: the lesson is indexed in SKILL.md and told in full in the reference.
PATCHES.setdefault('git-branches-and-prs/SKILL.md', []).append(('the owner may ask "squash?"', 'based on branch dependencies'))
PATCHES.setdefault('git-branches-and-prs/references/branch-verification-and-pr-workflow.md', []).append(('the owner may ask "squash?"', 'based on branch dependencies'))
