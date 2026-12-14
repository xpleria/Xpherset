"""Named patches for the public copy of skill `docs-new-project-bootstrap`.

Re-keyed after the shared-library consolidation (2026-12-14): entries follow the text they
anchor on into whichever skill file now holds it. Order within a file is the application order.
"""
PATCHES = {'docs-new-project-bootstrap/references/new-project-bootstrap.md': [('SPAN',
                                                                     '# Bootstrapping docs for a new project',
                                                                     'that lack `- **Scope:**`. Write it '
                                                                     'with `write_file`; a bash\n'
                                                                     'heredoc to `/tmp` is not visible to '
                                                                     'the native Windows python.',
                                                                     '# Bootstrapping docs for a new '
                                                                     'project\n'
                                                                     '\n'
                                                                     "Read the public hub's "
                                                                     '`project-setup/40-bootstrap-checklist.md`, '
                                                                     'related setup pages,\n'
                                                                     '`project-setup/templates/` and '
                                                                     'applicable `practices/`. Adapt the '
                                                                     'templates to the actual project;\n'
                                                                     'an existing hub-aligned repo can '
                                                                     'illustrate conventions but is not '
                                                                     'authority.\n'
                                                                     '\n'
                                                                     '- Write only verified facts; mark '
                                                                     'unbuilt tiers as planned instead of '
                                                                     'creating empty\n'
                                                                     '  folders or presenting plans as '
                                                                     'facts. State the actual verification '
                                                                     'performed.\n'
                                                                     '- Initialize the lifecycle tree and '
                                                                     'indexes from the hub templates. Do not '
                                                                     'invent\n'
                                                                     '  owner decisions, sign-offs or work '
                                                                     'items. Preserve source attribution and '
                                                                     'quotations.\n'
                                                                     '- The orchestrator handles protected '
                                                                     'instruction files with the required '
                                                                     'approval.\n'
                                                                     '  Leave unrelated owner files and '
                                                                     'untracked input untouched; ask before '
                                                                     'changing them.\n'
                                                                     '- For a public repository, establish a '
                                                                     'sanitiser, public-content gate, '
                                                                     'placeholder\n'
                                                                     '  rules and history review before '
                                                                     'publication. Keep private maps and '
                                                                     'secrets local;\n'
                                                                     '  verify gates with safe test '
                                                                     'fixtures, and do not bypass failures.\n'
                                                                     '- Verify links, indexes, headers, '
                                                                     'one-way link rules and the relevant '
                                                                     'project tests.\n'
                                                                     '  Commit and publish only when '
                                                                     'authorized.')]}

PATCHES.setdefault('docs-new-project-bootstrap/SKILL.md', []).append(
    ("an existing hub-aligned repo (e.g. <PROJECT_A>'s `docs/README.md`) is a good", "an existing hub-aligned repo's `docs/README.md` is a good"))

# public-repo-hygiene is not part of this repository's skill set.
PATCHES['docs-new-project-bootstrap/SKILL.md'].extend([
    ('agent-docs-layout-convention, public-repo-hygiene]', 'agent-docs-layout-convention]'),
    ('RE', r'- For making a repo public \(gate, history scan, provenance\), load skill `public-repo-hygiene`\.\r?\n', '', 1),
])
