"""Named patches for the public copy of skill `agent-docs-progress-notes`.

Re-keyed after the shared-library consolidation (2026-12-14): entries follow the text they
anchor on into whichever skill file now holds it. Order within a file is the application order.
"""
PATCHES = {'agent-docs-progress-notes/SKILL.md': [('related_skills: [godot-game-engine, codebase-assessment, '
                                         'architecture-decision-records]',
                                         'related_skills: [codebase-assessment]'),
                                        ('SPAN',
                                         'The owner requires an **active-lore file',
                                         'does not list it yet.',
                                         'Where the lifecycle is adopted, keep an active-lore file per '
                                         'topic. Record lessons as they arise and weave durable lessons into '
                                         'the relevant subject at checkpoints or on request. Mark woven '
                                         'items, and reconcile the remainder at closeout.'),
                                        ('SPAN',
                                         'The owner writes short requests',
                                         'simple version they already had in mind.',
                                         'Treat short requests as complete instructions. For example, a '
                                         'boundary indicator or a requested aspect ratio does not authorize '
                                         'unrelated features.'),
                                        ('SPAN',
                                         'Say the feature back in one sentence',
                                         'sentence, not to add another layer.',
                                         'State the feature in one sentence before coding; if feedback '
                                         'indicates a mismatch, revisit that instruction rather than adding '
                                         'another layer.'),
                                        ('SPAN',
                                         'The trigger for this is almost always',
                                         'before it ends.',
                                         'A request for documentation status may reveal an existing '
                                         'expectation. Treat a substantive implementation session as '
                                         'producing notes before it ends.'),
                                        ('SPAN',
                                         'When the owner explicitly defers a defect investigation',
                                         'This preserves the evidence chain without promoting the deferral '
                                         'to a resolution.',
                                         'If the owner defers an unresolved defect, record the reason, the '
                                         'deployed build fingerprint, and the condition for reopening. Keep '
                                         'the defect open and distinguish deferral from resolution.'),
                                        ('## Every forge topic keeps an active lore\n'
                                         '\n'
                                         'Where the lifecycle is adopted, keep an active-lore file per '
                                         'topic. Record lessons as they arise and weave durable lessons into '
                                         'the relevant subject at checkpoints or on request. Mark woven '
                                         'items, and reconcile the remainder at closeout.',
                                         '## Active lore for adopted forge workflows\n'
                                         '\n'
                                         'Where the lifecycle is adopted, keep an active-lore file for each '
                                         'active forge topic. Record lessons as they arise and weave durable '
                                         'lessons into the relevant subject at checkpoints or on request. '
                                         'Mark woven items, and reconcile the remainder at closeout.'),
                                        ('Treat short requests as complete instructions. For example, a '
                                         'boundary indicator or a requested aspect ratio does not authorize '
                                         'unrelated features.',
                                         'Treat short requests as complete instructions. For example, adding '
                                         'a CSV export does not authorize changing the report layout.'),
                                        ("Before proposing an abstraction, grep for the field's "
                                         '**consumers**, not just its declaration. Two\n'
                                         'renderers using entirely disjoint palettes while drawing identical '
                                         'data turns a proposal from "add\n'
                                         'this layer" into "this layer exists; here is the one dimension it '
                                         'is missing" — a far stronger and\n'
                                         'cheaper case. State that evidence explicitly; a reader cannot tell '
                                         'which kind of proposal it is unless\n'
                                         'you say.',
                                         'Before proposing an abstraction, inspect its consumers. Fictional '
                                         'CSV and PDF exporters may share input but implement different '
                                         'transformations; common input is a reason to investigate, not '
                                         'proof that a shared abstraction already exists. State the evidence '
                                         'and any remaining gap.')],
 'agent-docs-progress-notes/references/commits-and-tracking.md': [('SPAN',
                                                                   '### "Commit what\'s necessary',
                                                                   '**is**, not who wrote it:',
                                                                   '### Handling an authorized clean-tree '
                                                                   'request\n'
                                                                   '\n'
                                                                   'Classify each file before acting, '
                                                                   'preserve concurrent work, and obtain '
                                                                   'authorization before committing or '
                                                                   'removing another author’s work:'),
                                                                  ('| The file is | Goes to | Because |\n'
                                                                   '| --- | --- | --- |\n'
                                                                   '| reasoning, measurements, a plan, a log '
                                                                   '| **committed as found** | It is record, '
                                                                   "not output. Deleting a colleague's "
                                                                   'in-flight notes destroys the reasoning, '
                                                                   'and the correction inside them is '
                                                                   'usually the highest-value sentence in '
                                                                   'the folder |\n'
                                                                   '| regenerable output — screenshots, '
                                                                   'captures, dumps | **`.gitignore`d** | '
                                                                   'Nothing is lost; the tool that made it '
                                                                   'is committed and cited |\n'
                                                                   '| a scratch script | **committed if '
                                                                   'cited by name in a doc that is being '
                                                                   'committed; otherwise kept** | Deleting '
                                                                   'it breaks a documented command |\n'
                                                                   '\n'
                                                                   'Read each file before deciding. A file '
                                                                   'named `throwaway_*.gd` and '
                                                                   'self-described\n'
                                                                   'as "safe to delete" may still be the '
                                                                   'only place a finding exists.\n'
                                                                   '\n'
                                                                   '**Commit their files as found — never '
                                                                   'rewrite, tidy, or "fix" them into your\n'
                                                                   'commit.** Their docs often state their '
                                                                   'own standing ("do not edit this file", '
                                                                   'or\n'
                                                                   '"Points 2–6: not started"), and '
                                                                   'normalising them inside your commit '
                                                                   'destroys the\n'
                                                                   'before-state that makes them useful. Use '
                                                                   'your own notes to explain and '
                                                                   'contextualise\n'
                                                                   'them instead, in a file of your own, and '
                                                                   'say in the commit message that the work '
                                                                   'is\n'
                                                                   '**mid-flight** so nobody reads a green '
                                                                   'commit as finished work. Surface the '
                                                                   'one\n'
                                                                   'finding that would be lost with a '
                                                                   'deleted scratch file — that is the '
                                                                   'highest-value\n'
                                                                   'sentence available at that moment.\n'
                                                                   '\n'
                                                                   '**Grep for who cites what before '
                                                                   'deleting anything.** A plan that names a '
                                                                   'script on\n'
                                                                   'line 51 makes that script a dependency '
                                                                   'of an instruction, not scratch. Same '
                                                                   'rule\n'
                                                                   'for credentials: confirm the secret file '
                                                                   'is ignored (`git check-ignore -v '
                                                                   '<path>`)\n'
                                                                   'and unreachable by `git add` before '
                                                                   'staging anything near it.',
                                                                   'Classify notes, generated output and '
                                                                   'scratch scripts before acting. Preserve '
                                                                   'a collaborator’s draft as found and '
                                                                   'request authorization before staging, '
                                                                   'committing, changing or deleting it. For '
                                                                   'example, a fictional draft may depend on '
                                                                   'a scratch script: check references '
                                                                   'before proposing its removal. Ensure '
                                                                   'secrets are ignored and excluded from '
                                                                   'staging.'),
                                                                  ('## If the notes are the deliverable, '
                                                                   'they must be tracked\n'
                                                                   '\n'
                                                                   'An untracked `agent-docs/` folder is '
                                                                   'invisible to a clone: the next reader '
                                                                   'gets the code\n'
                                                                   'and none of the reasoning, which is the '
                                                                   'entire reason the folder exists. When '
                                                                   'the user\n'
                                                                   'asked for the folder *as the working '
                                                                   'surface* — a place to discuss with '
                                                                   'agents, iterate,\n'
                                                                   'and decide — it is part of the product, '
                                                                   'so commit it.\n'
                                                                   '\n'
                                                                   'Two things to settle before staging it:\n'
                                                                   '\n'
                                                                   "- **Godot's `.import` sidecars are "
                                                                   'editor cache, not source.** Images '
                                                                   'referenced from a\n'
                                                                   '  notes folder generate them; tracking '
                                                                   'them commits an import cache that will '
                                                                   'not match\n'
                                                                   '  another machine. Ignore '
                                                                   '`agent-docs/**/*.import` and keep the '
                                                                   'images.\n'
                                                                   "- **A concurrent author's note can "
                                                                   'belong in the same commit if it is '
                                                                   'compatible.** If it\n'
                                                                   '  records *unresolved disagreement* '
                                                                   'rather than overwriting your '
                                                                   'conclusions, it is\n'
                                                                   '  additive evidence and staging it is '
                                                                   'fine. If it silently supersedes your '
                                                                   'analysis, keep\n'
                                                                   '  it untracked and say so in your report '
                                                                   '— the author decides when it lands.',
                                                                   '## Propose tracking deliverable notes\n'
                                                                   '\n'
                                                                   'Untracked deliverable notes are '
                                                                   'invisible to a clone. Propose tracking '
                                                                   'the relevant notes and excluding '
                                                                   'regenerable cache, but do not stage or '
                                                                   'commit deliverables or a collaborator’s '
                                                                   'notes without authorization. Preserve '
                                                                   'concurrent work and report unresolved '
                                                                   'disagreements.'),
                                                                  ('report unresolved disagreements.\n'
                                                                   '- **Know whose branch',
                                                                   'report unresolved disagreements.\n'
                                                                   '\n'
                                                                   '- **Know whose branch')],
 'agent-docs-progress-notes/references/ci4-staged-development.md': [('SPAN',
                                                                     'Write the confirmations as a numbered '
                                                                     'list',
                                                                     'acceptance. This distinction keeps a '
                                                                     'polished placeholder from being '
                                                                     'mistaken\n'
                                                                     'for working functionality.',
                                                                     'Write acceptance checks as observable '
                                                                     'actions and responses. For interactive '
                                                                     'features, change an input and verify '
                                                                     'the corresponding output. Label '
                                                                     'missing capabilities as non-functional '
                                                                     'shells and disable unavailable '
                                                                     'controls.'),
                                                                    ('SPAN',
                                                                     'The owner issues staging as its own '
                                                                     'instruction',
                                                                     'reviewing a plan that is not yet in '
                                                                     'the record.',
                                                                     'Staging and committing are separate '
                                                                     'actions; follow explicit instructions '
                                                                     'for each. Where repository policy '
                                                                     'requires documentation to be staged '
                                                                     'before implementation, treat that as a '
                                                                     'gate.\n'
                                                                     '\n'
                                                                     'Two rules follow:\n'
                                                                     '\n'
                                                                     '- **Follow the repository’s staging '
                                                                     'policy.**'),
                                                                    ('**An explicit "stage all changes" is '
                                                                     'the same override as "I need a clean '
                                                                     'tree".**',
                                                                     '**An explicit request to stage all '
                                                                     'changes covers the whole tree.**'),
                                                                    ('## "Tests for all staged code" is an '
                                                                     'audit of the index, not of the suite',
                                                                     '## Audit coverage against the index, '
                                                                     'not just the suite'),
                                                                    ('## Ship a build you have not tested, '
                                                                     'and say so in the deploy note',
                                                                     '## Report verification gaps in an '
                                                                     'authorized preview deployment'),
                                                                    ("**Deploying a named revision's files "
                                                                     'is a mirror, and a mirror of a broken '
                                                                     'revision is worse than\n'
                                                                     'a stale target.** When the ask is '
                                                                     '"upload the files that changed on '
                                                                     '`<branch>`", settle two things\n'
                                                                     'separately: *which set* (the '
                                                                     'deployable paths, not every changed '
                                                                     'path) and *whose content* (the\n'
                                                                     'working tree, or `git show '
                                                                     '<ref>:<path>` for that revision). '
                                                                     'Check that the revision you are about\n'
                                                                     'to mirror can actually run — the '
                                                                     'container/service wiring, the render '
                                                                     'path — instead of assuming a\n'
                                                                     'merged branch is a working one; if it '
                                                                     'is provably broken, ship the tip of '
                                                                     'the working branch\n'
                                                                     'instead and say which content landed '
                                                                     'and why.',
                                                                     '**Deploy the requested revision, not '
                                                                     'an unapproved substitute.** Identify '
                                                                     'deployable paths and verify the '
                                                                     'requested revision can run. If its '
                                                                     'smoke check fails, report the failure '
                                                                     'and obtain approval before deploying a '
                                                                     'different revision.'),
                                                                    ('Then verify by **reading the artefact '
                                                                     'back** — a hash comparison of the '
                                                                     'remote copy, a remote\n'
                                                                     'directory listing, the live URL — '
                                                                     "never the transfer's own success code. "
                                                                     'Two rules come with the\n'
                                                                     'target: a framework whose classes are '
                                                                     'PSR-4-mapped resolves new files '
                                                                     'without an autoloader\n'
                                                                     'rebuild, so do not ship a dependency '
                                                                     'tree generated for development '
                                                                     '(test-runner references in an\n'
                                                                     'autoload classmap make the target '
                                                                     'fatal on every request), and never '
                                                                     "ship the target's own\n"
                                                                     'environment file.',
                                                                     'Verify the deployed artefact by '
                                                                     'reading it back, such as with a remote '
                                                                     'hash and live check. Follow the '
                                                                     'target’s production dependency build '
                                                                     'and exclude local secrets and '
                                                                     'environment files.'),
                                                                    ('keeping it as "explicit intent" — a '
                                                                     'duplicate registration carrying a '
                                                                     'comment that asserts\n'
                                                                     'ownership misleads the next reader '
                                                                     "worse than the line's absence would, "
                                                                     'and it violates the\n'
                                                                     'one-writer rule the project already '
                                                                     'holds. The usual cause is a framework '
                                                                     'default you did not\n'
                                                                     'know about: the host builder, the '
                                                                     'container, the ORM already doing '
                                                                     'exactly what you just wrote\n'
                                                                     'a line for, where the real change was '
                                                                     'removing whatever overrode it. The '
                                                                     'probe costs one build\n'
                                                                     'and is the only thing that tells the '
                                                                     'two cases apart.',
                                                                     'keeping it as explicit intent. Cite a '
                                                                     'single-writer rule only if the project '
                                                                     'actually has one. Framework defaults '
                                                                     'can be the real mechanism; report the '
                                                                     'verification effort actually '
                                                                     'performed.')],
 'agent-docs-progress-notes/templates/lifecycle-migration-worker-brief.md': [('`<repo>/.ref/docs-lifecycle-structure-prompt.md` '
                                                                              '(all of it)',
                                                                              '`<convention-path>` (all of '
                                                                              'it)'),
                                                                             ('`<repo>/.ref/docs-migration-proposal.md` '
                                                                              '§0–§5',
                                                                              '`<approved-proposal-path>`'),
                                                                             ('- the convention: '
                                                                              '`<convention-path>` (all of '
                                                                              'it);\n'
                                                                              '- the approved proposal: '
                                                                              '`<approved-proposal-path>`;\n'
                                                                              '- `path-map.md` in this '
                                                                              'folder (old path at '
                                                                              '`<baseline-sha>` → new path).',
                                                                              '- the bundled convention: '
                                                                              '`../references/docs-lifecycle-convention.md`;\n'
                                                                              '- the approved proposal '
                                                                              'supplied by the lead: '
                                                                              '`<approved-proposal-path>`;\n'
                                                                              '- the generated path map '
                                                                              'supplied by the lead: '
                                                                              '`<path-map-path>`.'),
                                                                             ('- Exact `Status` literals: '
                                                                              'docs/ `current` (decision '
                                                                              'records add their own '
                                                                              'decision-status field);\n'
                                                                              '  agent-docs `lore` | `forge: '
                                                                              'active` | `forge: paused` | '
                                                                              '`horizon: deferred` | '
                                                                              '`horizon: idea`.',
                                                                              '- Exact `Status` literals: '
                                                                              'docs/ `current` (decision '
                                                                              'records add their own '
                                                                              'decision-status field);\n'
                                                                              '  agent-docs `lore` | `forge: '
                                                                              'active` | `forge: paused` | '
                                                                              '`forge: blocked` | `horizon: '
                                                                              'deferred` | `horizon: idea`.\n'
                                                                              '- Tier indexes omit Sign-off; '
                                                                              'omit Status where no '
                                                                              'lifecycle state applies. '
                                                                              'Consult the bundled '
                                                                              'convention for details.'),
                                                                             ('the bundled convention: '
                                                                              '`../references/docs-lifecycle-convention.md`;',
                                                                              'the convention at the exact '
                                                                              'installed path supplied by '
                                                                              'the lead: '
                                                                              '`<convention-path>`, or the '
                                                                              'attached convention;'),
                                                                             ('- Mechanical renames and '
                                                                              'decision splits are already '
                                                                              'done (see path map). Old '
                                                                              '`agent-docs/*`\n'
                                                                              '  source folders still exist; '
                                                                              'treat them as read-only.',
                                                                              '- Mechanical renames and '
                                                                              'decision splits may already '
                                                                              'have moved old sources. Use '
                                                                              'the recorded baseline and '
                                                                              'path map to read originals; '
                                                                              'treat remaining sources as '
                                                                              'read-only.'),
                                                                             ('- Run your own link check '
                                                                              'early and again before your '
                                                                              'final answer; a run cut off '
                                                                              'by the\n'
                                                                              '  iteration cap leaves '
                                                                              'unverified last edits.',
                                                                              '- Run the lead-supplied '
                                                                              'checker using its supplied '
                                                                              'path and invocation early and '
                                                                              'after the last edit; '
                                                                              'separately verify links '
                                                                              'outside its documented '
                                                                              'coverage.')],
 'agent-docs-progress-notes/scripts/lint_docs_lifecycle.py': [('"""Lint docs/ and agent-docs/ against the '
                                                               'docs-lifecycle convention, and resolve every '
                                                               'link.',
                                                               '"""Lint docs/ and agent-docs/ against the '
                                                               'docs-lifecycle convention.'),
                                                              ('relative links and heading anchors resolve, '
                                                               'no link from docs/ into agent-docs/.',
                                                               'inline text links and heading anchors '
                                                               'resolve; no link from docs/ into '
                                                               'agent-docs/. Reference-style links and image '
                                                               'paths are not checked.')],
 'agent-docs-progress-notes/references/staged-implementation-workflow.md': [('05-pending',
                                                                             '<pending-dir>',
                                                                             12),
                                                                            ('feature/<pending-dir>-implementation',
                                                                             'feature/<topic>'),
                                                                            ('SPAN',
                                                                             '# 3. Run verification:',
                                                                             '# 4. Stage changes',
                                                                             '# 3. Run the project’s lint, '
                                                                             'tests, and migration checks.\n'
                                                                             '\n'
                                                                             '# 4. Stage changes'),
                                                                            ('SPAN',
                                                                             'A phase that has actually been '
                                                                             'built',
                                                                             'changes the status of the '
                                                                             'documents that proposed it.',
                                                                             'A built phase changes the '
                                                                             'status of the documents that '
                                                                             'proposed it, whether deployed '
                                                                             'or awaiting commit '
                                                                             'permission.'),
                                                                            ('SPAN',
                                                                             "3. **Record the owner's spoken "
                                                                             'directions',
                                                                             '   record.',
                                                                             '3. **Record dated '
                                                                             'instructions** about commit '
                                                                             'permission and optional design '
                                                                             'elements, distinguishing '
                                                                             'instructions from decisions.'),
                                                                            ('SPAN',
                                                                             '## Origin',
                                                                             '25 passing tests and clean '
                                                                             'phplint at each gate.',
                                                                             '')]}
EXCLUDE = {'agent-docs-progress-notes/references/ci4-staged-development.md': "one rewrite's legacy API, database, "
                                                                   'content model and FTP deployment'}

# The project-specific theme example (moved here from design-before-implementation) stays out.
PATCHES.setdefault('agent-docs-progress-notes/references/staged-implementation-workflow.md', []).append(
    ('SPAN', '## Successful ', 'there when drafting a design doc.', ''))

# Pointers to files that do not ship (consolidation 2026-12-14): the CI4 rewrite reference and the
# project-specific theme example.
PATCHES.setdefault('agent-docs-progress-notes/SKILL.md', []).extend([
    ('RE', r'- [^\n]*: see references/ci4-staged-development\.md(?:#[\w-]+)?\n', '', 15),
    ('RE', r'- `references/ci4-staged-development\.md`[^\n]*\n', '', 1),
    ('RE', r'- Successful Explorer\'s Craft theme implementation \(Phase 4 final\): see references/staged-implementation-workflow\.md(?:#[\w-]+)?\n', '', 1),
])
