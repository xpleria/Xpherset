"""Named patches for the public copy of skill `git-push-and-verify`.

Re-keyed after the shared-library consolidation (2026-12-14): entries follow the text they
anchor on into whichever skill file now holds it. Order within a file is the application order.
"""
PATCHES = {'git-push-and-verify/SKILL.md': [('related_skills: [safe-code-revert, requesting-code-review, github]',
                                   'related_skills: [safe-code-revert]'),
                                  ('SPAN',
                                   '   - **`git commit` commits the whole index',
                                   'only be explained in the next message, not undone quietly.',
                                   '   - **Inspect the index before a narrow commit.** Unstage unrelated '
                                   'paths and review the cached diff. A pathspec commit can take unstaged '
                                   'content from the worktree, so do not use it to bypass index review.'),
                                  ('then confirm `git diff --stat` is empty so no work was left unstaged.',
                                   'then compare remaining tracked and untracked changes with the authorized '
                                   'scope; unrelated work may legitimately remain.'),
                                  ('SPAN',
                                   '   - Read the staged list back with `git diff --cached --name-only`.',
                                   '   - Confirm what must *not* ship is absent',
                                   '   - Inspect the complete staged diff, preserving other contributors’ '
                                   'staged hunks. Ignore rules do not untrack files; use authorized '
                                   'path-scoped changes or an isolated index. Restore a deleted file only '
                                   'when authorized and after checking that no replacement or unrelated '
                                   'changes will be overwritten.\n'
                                   '   - Confirm what must *not* ship is absent'),
                                  ('SPAN',
                                   '   - **Committing your work is not committing everything on disk.**',
                                   '     refactor into history cannot be undone quietly, so report them as '
                                   'deliberately unpublished.',
                                   '   - Inspect the staged path list including renames and deletions, and '
                                   'identify unrelated staged and unstaged work separately. Preserve it and '
                                   'do not commit an index whose scope is not authorized.'),
                                  ('SPAN',
                                   '3. **Resolve the destination ref before pushing.**',
                                   '   published it; say which of the two happened.',
                                   '3. **Resolve the destination before an authorized push.** Resolve every '
                                   'actual push URL and use an explicit source and destination ref.\n'
                                   '4. **Read back the exact destination ref from the same push URL.** '
                                   'Compare it with the intended source commit and report the result; a '
                                   'fetch URL or status cache is not proof.')],
 'git-push-and-verify/references/baseline-commit.md': [('owner says "it\'s his work, commit\n  it"',
                                                        'the user authorizes committing it as-is'),
                                                       ('SPAN',
                                                        "- **Committing another session's uncommitted work "
                                                        'as a baseline**',
                                                        '  unless a push was asked for.',
                                                        '- **Authorized baseline commits:** preserve any '
                                                        'backup in protected storage and inventory untracked '
                                                        'files. Review the full staged content with a '
                                                        'redacting secret scanner before committing; push '
                                                        'only when authorized.')],
 'git-push-and-verify/references/push-instructions-and-checkouts.md': [('SPAN',
                                                                        '- Honour the last instruction about '
                                                                        'committing:',
                                                                        '  staged total (`git diff --cached '
                                                                        '--shortstat`) after each round so '
                                                                        'the pending set stays visible.',
                                                                        '- Follow the latest explicit '
                                                                        'authorization for staging and '
                                                                        'committing. Stage later revisions '
                                                                        'only when they remain within the '
                                                                        'authorized batch; report the staged '
                                                                        'total.'),
                                                                       ('clones of the same remote on '
                                                                        'different branches (a legacy branch '
                                                                        "and the rewrite's `main`) each "
                                                                        'need\n'
                                                                        '  their own '
                                                                        'stage/commit/push/read-back, and '
                                                                        'only one of them may be '
                                                                        'pipeline-wired.',
                                                                        'clones of the same remote on '
                                                                        'different branches (for example '
                                                                        '`feature-a` and `feature-b`) each '
                                                                        'need\n'
                                                                        '  their own authorized '
                                                                        'stage/commit/push/read-back. Verify '
                                                                        'each destination ref and CI '
                                                                        'configuration separately.')]}

# commit-hygiene.md is one game project's commit protocol (engine files, FTP variables, owner rules): not shipped.
EXCLUDE = globals().get('EXCLUDE', {})
EXCLUDE['git-push-and-verify/references/commit-hygiene.md'] = "one game project's commit protocol, deploy variables and owner rules"
PATCHES.setdefault('git-push-and-verify/SKILL.md', []).append(
    ('- Read `references/commit-hygiene.md` before staging files for a commit.\n', ''))
