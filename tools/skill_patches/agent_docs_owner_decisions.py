"""Named patches for the public copy of skill `agent-docs-owner-decisions`.

Re-keyed after the shared-library consolidation (2026-12-14): entries follow the text they
anchor on into whichever skill file now holds it. Order within a file is the application order.
"""
PATCHES = {'agent-docs-owner-decisions/references/decisions-and-open-items.md': [('SPAN',
                                                                        'The "if approved becomes D-0xx" '
                                                                        'line goes stale',
                                                                        "the authority file's numbering "
                                                                        'becomes\n'
                                                                        'unciteable.',
                                                                        'A proposed decision number can be '
                                                                        'taken before promotion, causing a '
                                                                        'collision.'),
                                                                       ('SPAN',
                                                                        'Record the correction where the '
                                                                        'stale claim lives',
                                                                        'renumbering — a reader holding the '
                                                                        'older proposal needs to see why its '
                                                                        'number moved.',
                                                                        'Record that the proposed ID was '
                                                                        'taken, assign the next free ID, and '
                                                                        'update affected references.'),
                                                                       ('SPAN',
                                                                        'An owner correcting a proposal will '
                                                                        'often re-use',
                                                                        'into the layer table, the field '
                                                                        'annotations, the omissions list, '
                                                                        'and the criteria.',
                                                                        'When a ruling clarifies a boundary, '
                                                                        'distinguish the layer that '
                                                                        'describes an asset from the layer '
                                                                        'that renders it. Propagate the '
                                                                        'clarified boundary into affected '
                                                                        'tables, annotations, omissions and '
                                                                        'criteria.'),
                                                                       ('- **A marker list is a claim about '
                                                                        'every entry.** Closing three of '
                                                                        'four and leaving the prose saying\n'
                                                                        '  "four items are closed" produces '
                                                                        'a document that contradicts itself '
                                                                        'one paragraph later.\n'
                                                                        '- **Check the summary sentence, not '
                                                                        'just the items.** The count and the '
                                                                        'framing ("two scope questions\n'
                                                                        '  remain") each need re-deriving; '
                                                                        'both were stale here while every '
                                                                        'individual entry was correct.',
                                                                        '- **Recompute summary counts and '
                                                                        'labels** from the current state of '
                                                                        'every item; check both the marker '
                                                                        'list and the framing.'),
                                                                       ('A decisions file usually carries '
                                                                        'its own rule — *"a decision is only '
                                                                        'a decision once the owner says\n'
                                                                        'so."* That rule becomes binding the '
                                                                        'moment you are asked to record '
                                                                        'items the owner has **ratified as\n'
                                                                        'proposals but not ruled on**. '
                                                                        'Putting them in the authority file '
                                                                        'breaks it and lets a later session\n'
                                                                        'cite them as settled.',
                                                                        'Only decisions accepted through the '
                                                                        'repository’s documented approval '
                                                                        'process belong in the permanent '
                                                                        'decision record. Keep unapproved '
                                                                        'proposals separate so they cannot '
                                                                        'be cited as settled.'),
                                                                       ('**A proposed decision number can be '
                                                                        'taken before promotion, causing a '
                                                                        'collision. Check the free number '
                                                                        'against the decisions file at '
                                                                        'promotion time, not against the\n'
                                                                        'proposal, and **verify uniqueness '
                                                                        'afterwards** — duplicates are the '
                                                                        'tell:\n'
                                                                        '\n'
                                                                        '```bash\n'
                                                                        'grep -o "^## D-[0-9][0-9]" '
                                                                        '200-decisions.md | sort | uniq -d   '
                                                                        '# any output = collision\n'
                                                                        "grep -c '^## D-' 200-decisions.md; "
                                                                        "grep -o '^## D-[0-9][0-9]' "
                                                                        '200-decisions.md | sort -u | wc -l',
                                                                        '**A proposed decision number can be '
                                                                        'taken before promotion, causing a '
                                                                        'collision.** Check the next free '
                                                                        'number at promotion and verify '
                                                                        'uniqueness afterwards. Extract '
                                                                        'complete IDs according to the '
                                                                        'target ledger’s actual format '
                                                                        'before comparing duplicates; do not '
                                                                        'truncate IDs.'),
                                                                       ('When a ruling clarifies a boundary, '
                                                                        'distinguish the layer that '
                                                                        'describes an asset from the layer '
                                                                        'that renders it. Propagate the '
                                                                        'clarified boundary into affected '
                                                                        'tables, annotations, omissions and '
                                                                        'criteria.\n'
                                                                        '\n'
                                                                        'The generalisable form: **prefer '
                                                                        'descriptors over final values '
                                                                        'wherever the data must later be\n'
                                                                        'reinterpreted by conditions** '
                                                                        '(season, weather, time of day). A '
                                                                        'descriptor ("hue band", "tone") can '
                                                                        'be\n'
                                                                        'adjusted; a final value can only be '
                                                                        'overwritten, and per-condition '
                                                                        'overwriting is how a deferred '
                                                                        'feature\n'
                                                                        'turns into an unbounded '
                                                                        'special-case pile. The same '
                                                                        'reasoning argues for keeping a '
                                                                        'proposed schema\n'
                                                                        '**non-computable** — no expressions '
                                                                        'or formulas — so a future modifier '
                                                                        'can read a field and adjust it\n'
                                                                        'without evaluating arbitrary logic.',
                                                                        'When a ruling clarifies a boundary, '
                                                                        'propagate it into affected '
                                                                        'documents. For a fictional '
                                                                        'notification, priority is a '
                                                                        'descriptor; color and emphasis are '
                                                                        'display treatments. Keep the '
                                                                        'descriptor distinct from its '
                                                                        'rendered value when consumers may '
                                                                        'interpret it differently.'),
                                                                       ('do not truncate IDs.\n'
                                                                        '```\n'
                                                                        '\n'
                                                                        'Record that',
                                                                        'do not truncate IDs.\n'
                                                                        '\n'
                                                                        'Record that')],
 'agent-docs-owner-decisions/references/owner-backlog-intake.md': [('SPAN',
                                                                    'Use this when the owner hands over',
                                                                    'down in horizon", or later rules on '
                                                                    'items already parked there.',
                                                                    'Use this when the owner supplies future '
                                                                    'work for the horizon or rules on items '
                                                                    'already parked there.'),
                                                                   ('create a new topic only for a cluster '
                                                                    'with no home (e.g. table presentation '
                                                                    'and animation).',
                                                                    'create a new topic only for a related '
                                                                    'cluster with no existing home.'),
                                                                   ('SPAN',
                                                                    '   Before calling something a rules '
                                                                    'conflict',
                                                                    '   *state ownership* from *display '
                                                                    'placement* when the item mixes them.',
                                                                    '   Distinguish presentation from '
                                                                    'underlying state before calling '
                                                                    'something a rules conflict.'),
                                                                   ('SPAN',
                                                                    '   - where each item went (topic + ID)',
                                                                    '     plain terms, with lettered answer '
                                                                    'options and a recommendation;',
                                                                    '   - where each item went (topic + ID), '
                                                                    'with a plain-language gloss, answer '
                                                                    'options and recommendation;'),
                                                                   ('SPAN',
                                                                    '- A ruling that reverses the item',
                                                                    '  into a verbatim quote), and re-run '
                                                                    'the link checks.',
                                                                    '- If a ruling corrects, defers, or '
                                                                    'removes a concept, update the item and '
                                                                    'all dependent wording and links. '
                                                                    'Preserve approval and implementation as '
                                                                    'separate states. Re-read scripted edits '
                                                                    'and rerun link checks.'),
                                                                   ('6. When the owner asks to "see what '
                                                                    'else can be combined", grep the horizon '
                                                                    'tree for the\n'
                                                                    "   item's keywords (the actions, phases "
                                                                    'and widgets it touches) and read each '
                                                                    "hit's header.\n"
                                                                    '   Put the matches in a "fits with '
                                                                    'this" table — item link plus one clause '
                                                                    'on *why* it\n'
                                                                    '   combines (same window, same '
                                                                    'constraint, named as a candidate cause) '
                                                                    '— and say which part\n'
                                                                    '   changes no rule and could ship alone '
                                                                    'first, offering it as a separate '
                                                                    'decision.',
                                                                    '6. When asked to consolidate backlog '
                                                                    'entries, compare dependencies and '
                                                                    'related work, explain the proposed '
                                                                    'grouping, and note which changes can '
                                                                    'ship independently.'),
                                                                   ('6. Delete the folder with `git rm -r -q '
                                                                    '<path>`. Never use `rm -rf`, which the '
                                                                    'subagent\n'
                                                                    '   approval gate auto-denies.',
                                                                    '6. For tracked files, prefer '
                                                                    'path-scoped `git rm` when removal is '
                                                                    'authorized; follow the current '
                                                                    'environment’s approval rules for '
                                                                    'destructive operations.')]}
