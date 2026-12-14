"""Named patches for the public copy of skill `git-remote-setup-migration`.

Re-keyed after the shared-library consolidation (2026-12-14): entries follow the text they
anchor on into whichever skill file now holds it. Order within a file is the application order.
"""
PATCHES = {'git-remote-setup-migration/SKILL.md': [('Order matters; steps that modify local or remote state require '
                                          'appropriate authorization.',
                                          'Separate read-only inspection from authorized migration actions: '
                                          'changing remotes, fetching refs, merging and updating CI all '
                                          'mutate local state.'),
                                         ('Join a host initial commit as in the section below.',
                                          'Join a host initial commit as described in “Joining a remote that '
                                          'already has commits” above, only when authorized.'),
                                         ('SPAN',
                                          '8. Push `master`, tags and live branches',
                                          'a placeholder branch only once its commit is merged — report '
                                          'both.',
                                          '8. Verify the source default branch and publish only explicitly '
                                          'approved branch and tag refs by name. Read back each ref. Change '
                                          'the host default or delete a placeholder only if separately '
                                          'authorized.')]}
