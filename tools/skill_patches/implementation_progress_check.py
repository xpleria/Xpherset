"""Named patches for the public copy of skill `implementation-progress-check`.

Re-keyed after the shared-library consolidation (2026-12-14): entries follow the text they
anchor on into whichever skill file now holds it. Order within a file is the application order.
"""
PATCHES = {'implementation-progress-check/references/in-flight-implementation-inspection.md': [('SPAN',
                                                                                      'Record the count. A '
                                                                                      'read-only inspection',
                                                                                      '`git status --short` '
                                                                                      'being byte-identical '
                                                                                      'before and after.',
                                                                                      'Save complete status, '
                                                                                      'staged and unstaged '
                                                                                      'diffs, and the '
                                                                                      'untracked-file '
                                                                                      'inventory. Compare '
                                                                                      'the full receipt '
                                                                                      'after inspection.'),
                                                                                     ('SPAN',
                                                                                      'The branch name is a '
                                                                                      '*claim about intent*',
                                                                                      'named after is still '
                                                                                      'an empty `.gitkeep`.',
                                                                                      'A branch name is a '
                                                                                      'claim about intent, '
                                                                                      'not the tree: a '
                                                                                      'fictional '
                                                                                      '`feature/export-csv` '
                                                                                      'branch might contain '
                                                                                      'only a `.gitkeep` in '
                                                                                      'its implementation '
                                                                                      'folder.'),
                                                                                     ('SPAN',
                                                                                      '```bash\n'
                                                                                      'for d in '
                                                                                      'scripts/rules',
                                                                                      '```',
                                                                                      'Discover relevant '
                                                                                      'source and test roots '
                                                                                      'in the target '
                                                                                      'repository and '
                                                                                      'inspect their '
                                                                                      'contents, including '
                                                                                      'empty tracked '
                                                                                      'folders.'),
                                                                                     ('SPAN',
                                                                                      'The common shape: a '
                                                                                      'counter initialised',
                                                                                      "changes the user's "
                                                                                      'next action.**',
                                                                                      'In a fictional '
                                                                                      'N-worker rotation, '
                                                                                      'assert the actual '
                                                                                      'assigned worker '
                                                                                      'against an '
                                                                                      'independently '
                                                                                      'computed expectation, '
                                                                                      'not merely a status '
                                                                                      'flag.'),
                                                                                     ('SPAN',
                                                                                      'The second and third '
                                                                                      'asks are usually',
                                                                                      'not a re-derivation. '
                                                                                      'Take the receipt '
                                                                                      'again, then:',
                                                                                      'For a follow-up, '
                                                                                      'compare the present '
                                                                                      'tree with the '
                                                                                      'previous snapshot. '
                                                                                      'Take the receipt '
                                                                                      'again, then:'),
                                                                                     ('SPAN',
                                                                                      '- **A '
                                                                                      'governing-document '
                                                                                      'citation that does '
                                                                                      'not exist.**',
                                                                                      'the metadata, not the '
                                                                                      'code.',
                                                                                      '- **A missing '
                                                                                      'decision citation.** '
                                                                                      'Look up a fictional '
                                                                                      'key such as '
                                                                                      '`ADR-0420` in the '
                                                                                      'target project’s '
                                                                                      'decision index.\n'
                                                                                      '- **A generated '
                                                                                      'setting contradicts a '
                                                                                      'source comment.** For '
                                                                                      'example, check '
                                                                                      'whether a fictional '
                                                                                      '`enable_cache` '
                                                                                      'default agrees with '
                                                                                      'the documented '
                                                                                      'behavior.'),
                                                                                     ('- Executing the test '
                                                                                      'suite is allowed and '
                                                                                      'expected; it does not '
                                                                                      'modify tracked files.',
                                                                                      '- Run tests only '
                                                                                      'within the authorized '
                                                                                      'write scope; use an '
                                                                                      'isolated copy if they '
                                                                                      'can generate files.')],
 'implementation-progress-check/references/weighted-progress-measurement.md': [('SPAN',
                                                                                'Cite the requirement IDs in '
                                                                                'the output.',
                                                                                '"when the bots work" is '
                                                                                'not.',
                                                                                'Cite requirement IDs; for '
                                                                                'example, `REQ-042` might '
                                                                                'require exporting a '
                                                                                'complete report.'),
                                                                               ('SPAN',
                                                                                'Worked example for a '
                                                                                'feature with a hard '
                                                                                'architectural constraint:',
                                                                                'layout work already '
                                                                                'de-risked orientation |',
                                                                                'Fictional example:\n'
                                                                                '\n'
                                                                                '| Component | Weight | '
                                                                                'Reason |\n'
                                                                                '|---|---:|---|\n'
                                                                                '| Domain | 30% | Shared '
                                                                                'foundation |\n'
                                                                                '| Processing | 35% | '
                                                                                'Critical behavior |\n'
                                                                                '| Integration | 15% | '
                                                                                'External boundary |\n'
                                                                                '| Interface | 20% | User '
                                                                                'access |'),
                                                                               ('4. **Freshness: snapshot, '
                                                                                'then diff**',
                                                                                '## 4. Freshness: snapshot, '
                                                                                'then diff'),
                                                                               ('SPAN',
                                                                                'Render an HTML widget and '
                                                                                'show it with a `::preview` '
                                                                                'directive.',
                                                                                'flush-left with no centring '
                                                                                'wrapper so the frame '
                                                                                'measures its content '
                                                                                'correctly.',
                                                                                'Use a portable Markdown '
                                                                                'table by default, or '
                                                                                'standalone HTML when '
                                                                                'appropriate. Use '
                                                                                '`::preview` and '
                                                                                'host-specific CSS variables '
                                                                                'only when supported by the '
                                                                                'host. Include the headline, '
                                                                                'weights and rationale, one '
                                                                                'tile or row per actual '
                                                                                'scored component, progress '
                                                                                'since the prior snapshot, '
                                                                                'and open work.'),
                                                                               ('Ask where to write, or take '
                                                                                'the default and say so. The '
                                                                                'shape that works:',
                                                                                'Ask for an authorized '
                                                                                'folder if none is '
                                                                                'specified. A possible '
                                                                                'artifact layout:'),
                                                                               ('SPAN',
                                                                                '- **Pick a folder the user '
                                                                                'is comfortable with you '
                                                                                'writing in, and stay inside '
                                                                                'it.**',
                                                                                'later reader does not '
                                                                                'mistake it for project '
                                                                                'documentation.',
                                                                                '- **Stay inside the folder '
                                                                                'authorized by the current '
                                                                                'user.**'),
                                                                               ('SPAN',
                                                                                'Distinguish sub-components '
                                                                                'that are not independently '
                                                                                'deliverable.',
                                                                                'a UI that renders but '
                                                                                'cannot be clicked is two '
                                                                                'components, not one.',
                                                                                'An adapter that cannot be '
                                                                                'delivered separately may be '
                                                                                'scored within its parent; '
                                                                                'separately score UI display '
                                                                                'and controls when their '
                                                                                'progress diverges.'),
                                                                               ('SPAN',
                                                                                '**Always check whether '
                                                                                'existing tests would '
                                                                                'discriminate the fix.**',
                                                                                'rather than trusting the '
                                                                                'green.',
                                                                                'Check whether tests '
                                                                                'discriminate the fix: '
                                                                                'compare a derived '
                                                                                '`current_assignee()` '
                                                                                'against an independently '
                                                                                'computed expectation rather '
                                                                                'than itself.'),
                                                                               ('SPAN',
                                                                                '**Check whether the '
                                                                                'accompanying test is a '
                                                                                'discriminator.**',
                                                                                'is what tells the user '
                                                                                'whether the rest of the '
                                                                                'defects can be trusted.',
                                                                                'Check that the accompanying '
                                                                                'test fails on the old '
                                                                                'algorithm and passes on the '
                                                                                'corrected one; a derived '
                                                                                'accessor alone can reanchor '
                                                                                'silently.'),
                                                                               ('SPAN',
                                                                                '**Latent defects have a '
                                                                                'recognisable shape.**',
                                                                                '"this was fixed".',
                                                                                'A batch iterator may skip a '
                                                                                'record only for particular '
                                                                                'input orders. Exercise '
                                                                                'varied orderings and report '
                                                                                'evidence that the defect '
                                                                                'was reachable and removed.'),
                                                                               ('SPAN',
                                                                                '**Persistent open items '
                                                                                'need a deliberate pass.**',
                                                                                'The user decides whether to '
                                                                                'schedule a pass.',
                                                                                'Use issue history to '
                                                                                'identify persistent '
                                                                                'patterns and propose a '
                                                                                'focused pass; the user '
                                                                                'decides whether to schedule '
                                                                                'it.')]}

# Re-anchored: the pitfalls list in this file now repeats the lead sentence, so the start names the paragraph.
PATCHES.setdefault('implementation-progress-check/references/weighted-progress-measurement.md', []).append(
    ('SPAN', '**A held finding can escalate because of what got fixed around it.** The trap: the', 'say what the code should be. Report the change in *character* explicitly, and say whose\nreasoning was right, since "the docs were the sloppy ones" is itself the useful finding.', 'A documentation correction does not close an implementation finding. Reassess the code and keep the finding open until evidence shows it is fixed.'))
