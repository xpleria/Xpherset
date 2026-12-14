"""Named patches for the public copy of skill `agent-docs-review-rounds`.

Re-keyed after the shared-library consolidation (2026-12-14): entries follow the text they
anchor on into whichever skill file now holds it. Order within a file is the application order.
"""
PATCHES = {'agent-docs-review-rounds/references/design-set-review-cycles.md': [('SPAN',
                                                                      'Neither route may normalise a file',
                                                                      'the change was re-applied as an exact '
                                                                      'byte replacement.',
                                                                      'Preserve repository line-ending '
                                                                      'rules: unexpected conversion can make '
                                                                      'a small edit appear to rewrite the '
                                                                      'whole file. Restore from the index if '
                                                                      'needed to preserve staged work, then '
                                                                      'apply an exact byte replacement.'),
                                                                     ('**When a whole-file rewrite is '
                                                                      'refused as stale** — a guard that '
                                                                      'fires even after a complete read,\n'
                                                                      'because an earlier partial or '
                                                                      'paginated read is remembered — do not '
                                                                      'keep re-reading; re-reading does\n'
                                                                      'not clear the flag. Two routes do:\n'
                                                                      '\n'
                                                                      '- **Delete, then write** (`rm '
                                                                      '<target>` from the shell, then '
                                                                      '`write_file`). The guard keys on an\n'
                                                                      '  existing path whose current content '
                                                                      'this task has not read, so a path '
                                                                      'that does not exist is written\n'
                                                                      '  without complaint. This is the '
                                                                      'straightforward route for a '
                                                                      'whole-file rewrite, and the only one '
                                                                      'when\n'
                                                                      '  the file is being renamed anyway. '
                                                                      'Two caveats: a delete inside the repo '
                                                                      'needs an approval prompt and\n'
                                                                      '  can come back **blocked** mid-flow, '
                                                                      'and a blocked delete is not consent '
                                                                      'to reach the same outcome a\n'
                                                                      '  third way — at that point go back '
                                                                      'to section `patch`es on the parts you '
                                                                      'are actually changing, which\n'
                                                                      '  is the cheaper route for a file you '
                                                                      'wrote this session in any case; and '
                                                                      'the guard fires on files you\n'
                                                                      '  have fully read in this task too, '
                                                                      'so treat "stale" as a routing '
                                                                      'decision, not as evidence your copy '
                                                                      'is\n'
                                                                      '  wrong.\n'
                                                                      '- **Write to a scratch path and move '
                                                                      'it into place** (`write_file` to '
                                                                      '`$TMPDIR/<name>`, then `cp` over\n'
                                                                      '  the target). Prefer this when the '
                                                                      "destination's line endings or "
                                                                      'encoding are governed by the repo:\n'
                                                                      '  the scratch write happens outside '
                                                                      'those conventions, so it cannot '
                                                                      'disturb them.\n'
                                                                      '\n'
                                                                      'Preserve repository line-ending '
                                                                      'rules: unexpected conversion can make '
                                                                      'a small edit appear to rewrite the '
                                                                      'whole file. Restore from the index if '
                                                                      'needed to preserve staged work, then '
                                                                      'apply an exact byte replacement.',
                                                                      '**When a whole-file write is refused '
                                                                      'as stale**, do not bypass the '
                                                                      'safeguard by deleting, copying over '
                                                                      'or restoring the destination. Re-read '
                                                                      'and reconcile the current file, use a '
                                                                      'targeted patch, or stop for '
                                                                      'clarification. Preserve repository '
                                                                      'line endings and concurrent changes.'),
                                                                     ('SPAN',
                                                                      'Two findings from one cycle',
                                                                      'them the folder still contained the '
                                                                      'losing shape as current.',
                                                                      'Record omitted principles and '
                                                                      'diagrams explicitly, and reconcile '
                                                                      'superseded versions.'),
                                                                     ('SPAN',
                                                                      'When a reviewer says they want the '
                                                                      'concrete artefact',
                                                                      'not another table:',
                                                                      'When a reviewer needs to see the '
                                                                      'model, provide contrasting worked '
                                                                      'examples in the real syntax:'),
                                                                     ('SPAN',
                                                                      "**Verify the format's premise across "
                                                                      'the whole workspace',
                                                                      'ships broken content.',
                                                                      '**Verify format claims across the '
                                                                      'relevant workspace.** Check actual '
                                                                      'usage and prefer formats with '
                                                                      'suitable validation where supported.'),
                                                                     ('SPAN',
                                                                      'When adopting an external model that '
                                                                      'redefines core terms',
                                                                      'vs "spatial partition"), create a '
                                                                      'dedicated mapping document:',
                                                                      'When adopting an external model that '
                                                                      'redefines core terms, create a '
                                                                      'dedicated mapping document:'),
                                                                     ('## Tier layout that survived a full '
                                                                      'review cycle\n'
                                                                      '\n'
                                                                      'A design set under active owner '
                                                                      'review converged on this, and each '
                                                                      'prefix is a status a reader can act\n'
                                                                      'on from the filename alone:',
                                                                      '## Fictional review tier layout\n'
                                                                      '\n'
                                                                      'For example, a design set can use '
                                                                      'these prefixes as navigation hints. '
                                                                      'Explicit status and governing '
                                                                      'decisions override the filename:'),
                                                                     ('The load-bearing move is that **the '
                                                                      'status is in the path, not in '
                                                                      'prose.** A session starting work\n'
                                                                      'reads filenames long before '
                                                                      'preambles, so a file numbered as a '
                                                                      'proposal must be a proposal.',
                                                                      'Use prefixes for navigation, but '
                                                                      'consult the actual status and '
                                                                      'decision authority before treating a '
                                                                      'document as approved.'),
                                                                     ('The single most valuable grep in a '
                                                                      "review cycle is for a field's "
                                                                      '**consumers** rather than its\n'
                                                                      'declaration. Two consumers of '
                                                                      'identical data using entirely '
                                                                      'separate vocabularies with zero '
                                                                      'shared\n'
                                                                      'constants is proof that an '
                                                                      'abstraction is already partly '
                                                                      'implemented.\n'
                                                                      '\n'
                                                                      'That reframes the whole proposal from '
                                                                      '*add this layer* to *this layer '
                                                                      'exists; name it and add the one\n'
                                                                      'dimension it lacks* — which is a much '
                                                                      'smaller, cheaper, more defensible '
                                                                      'ask, and it tells the reader\n'
                                                                      'the new work is bounded.',
                                                                      'Inspect consumers as well as '
                                                                      'declarations. For example, fictional '
                                                                      'CSV and PDF exporters may share input '
                                                                      'while differing in transformations. '
                                                                      'Shared input is evidence to '
                                                                      'investigate, not proof of an existing '
                                                                      'abstraction; describe what the code '
                                                                      'actually shows.'),
                                                                     ('- Identify the one genuine exception '
                                                                      'where the old usage was ambiguous',
                                                                      '- Record every evidenced ambiguity, '
                                                                      'or explicitly state that none was '
                                                                      'found'),
                                                                     ('unwritten ones marked as not yet '
                                                                      'written — not filling them with '
                                                                      'sections you invented. Staged but\n'
                                                                      'uncommitted is the right state: the '
                                                                      'owner asked for the folder and its '
                                                                      'analysis, and committing is\n'
                                                                      'their call.',
                                                                      'unwritten ones marked as not yet '
                                                                      'written — not filling them with '
                                                                      'invented sections. Report actual file '
                                                                      'state; stage or commit only if '
                                                                      'authorized.')],
 'agent-docs-review-rounds/references/multi-round-reviewer-handoff.md': [('When presenting an open decision '
                                                                          'to this owner',
                                                                          'When presenting an open decision'),
                                                                         ('## "Implement per your '
                                                                          'recommendations" turns every '
                                                                          'listed item into a change or a '
                                                                          'decision',
                                                                          '## Approved recommendations '
                                                                          'require a change or a decision '
                                                                          'for every item'),
                                                                         ('SPAN',
                                                                          'When the owner answers a list of '
                                                                          'open items with',
                                                                          'item by item in the report.',
                                                                          'When recommendations are '
                                                                          'approved, implement each item or '
                                                                          'record a reasoned deferral. Walk '
                                                                          'the list item by item in the '
                                                                          'report.'),
                                                                         ('SPAN',
                                                                          '- **Flag the one item that is '
                                                                          'genuinely',
                                                                          'cost lands on someone else.',
                                                                          '- **Escalate decisions reserved '
                                                                          'for the owner.** A general '
                                                                          'deferral authorization does not '
                                                                          'permit deciding consequential '
                                                                          'matters on another party’s '
                                                                          'behalf.'),
                                                                         ('Rounds produce `plan.md` beside '
                                                                          '`plan-v1-`/`plan-r2-`/`plan-r3-superseded.md` '
                                                                          'and more than one\n'
                                                                          '`README.md`, and each superseded '
                                                                          'version is a coherent document '
                                                                          'recommending something later '
                                                                          'rounds\n'
                                                                          'disproved — so opening the wrong '
                                                                          'one misleads the implementer '
                                                                          'rather than merely wasting time. '
                                                                          'Put a\n'
                                                                          'READ FIRST block at the top of '
                                                                          'the current README naming the one '
                                                                          'file to hand over and what each\n'
                                                                          'superseded version wrongly '
                                                                          'recommends, and banner **every** '
                                                                          'superseded file including the '
                                                                          'superseded\n'
                                                                          'READMEs; a stale '
                                                                          '`README-v2-superseded.md` is the '
                                                                          'most dangerous sibling because it '
                                                                          'matches a\n'
                                                                          'reader reaching for "the README". '
                                                                          'Keep the banner off the current '
                                                                          'file so the marker still means\n'
                                                                          'something. Expect that same pass '
                                                                          "to reveal the current README's "
                                                                          'own staleness — round counts, a\n'
                                                                          'description of the plan from '
                                                                          'several revisions back, files '
                                                                          'missing from its index.',
                                                                          'In a fictional folder, '
                                                                          '`review-plan.md` is current and '
                                                                          '`review-plan-old.md` is '
                                                                          'superseded. Identify the current '
                                                                          'handoff in the README and banner '
                                                                          'every superseded file with its '
                                                                          'replacement and reason; check '
                                                                          'that the README’s counts and '
                                                                          'index are current.'),
                                                                         ('- **Recon before implementing an '
                                                                          'item you recommended closing.** A '
                                                                          'recommendation carried over from\n'
                                                                          '  the previous session is a guess '
                                                                          'about code you have not re-read. '
                                                                          'The classic reversal: closing '
                                                                          'one\n'
                                                                          '  of these turns out to require '
                                                                          'inventing a contract (the '
                                                                          '"schema" it would serve is a '
                                                                          'hand-authored\n'
                                                                          '  embedded resource that has no '
                                                                          'equivalent for the new types), so '
                                                                          'the honest outcome is a deferral.',
                                                                          '- **Recheck before '
                                                                          'implementing.** For example, a '
                                                                          'fictional exporter may lack an '
                                                                          'agreed output format; document '
                                                                          'the evidence, affected consumer '
                                                                          'and conditions for resolving any '
                                                                          'deferral.'),
                                                                         ('- **Deferrals must name their '
                                                                          'consumer.** "Wire contract with '
                                                                          'no defined format" is weak; "the\n'
                                                                          "  format's only authoring route "
                                                                          'is a resource that does not exist '
                                                                          'for these types" is a finding '
                                                                          'the\n'
                                                                          '  next session can act on.',
                                                                          '- **Deferrals must name their '
                                                                          'consumer** and explain the '
                                                                          'missing dependency and what would '
                                                                          'unblock it.'),
                                                                         ('SPAN',
                                                                          '4. **Rebuild the artefact after '
                                                                          'the last edit, every round.**',
                                                                          "   round's definition of done, "
                                                                          'not a courtesy.',
                                                                          '4. **Rebuild the artefact after '
                                                                          'the last edit in every round.** '
                                                                          'Verify the reviewer receives the '
                                                                          'current snapshot.'),
                                                                         ('A summary asserting a quantity '
                                                                          '("three traps", "revised five '
                                                                          'times, rounds 2-6")',
                                                                          'A summary asserting a quantity'),
                                                                         ('SPAN',
                                                                          'A five-row table of five failures',
                                                                          '"only 2 of 5" when the probe '
                                                                          'never tested the family at all.',
                                                                          'Derive counts from the enumerated '
                                                                          'cases. Attribute probe details to '
                                                                          'the correct summary and '
                                                                          'distinguish untested cases from '
                                                                          'failures.'),
                                                                         ('is what lets a stale copy be '
                                                                          'reviewed for three rounds.',
                                                                          'can lead to review of a stale '
                                                                          'copy.'),
                                                                         ('1. **Compare timestamps before '
                                                                          'defending anything** — `stat -c '
                                                                          "'%y %n'` on the archive and on "
                                                                          'the\n'
                                                                          '   files it should contain, then '
                                                                          '`unzip -l` (or `tar -tvf`) to '
                                                                          'confirm the newest document is\n'
                                                                          '   actually inside it. The '
                                                                          "archive's mtime later than the "
                                                                          "file's is the cheapest proof that "
                                                                          'the\n'
                                                                          '   reviewer is behind.',
                                                                          '1. **Treat timestamps and archive '
                                                                          'listings as clues, not proof.** '
                                                                          'Inspect the archive and compare '
                                                                          'the actual delivered member with '
                                                                          'the intended source by bytes or '
                                                                          'hash before claiming which copy '
                                                                          'is stale.'),
                                                                         ('Rounds of review produce '
                                                                          'versioned siblings: a current '
                                                                          '`plan.md` beside\n'
                                                                          '`plan-v1-superseded.md`, '
                                                                          '`plan-r2-superseded.md`, '
                                                                          '`plan-r3-superseded.md`, and more '
                                                                          'than one\n'
                                                                          '`README.md`. **A folder that '
                                                                          'requires the owner to know which '
                                                                          'file is current has failed as a\n'
                                                                          'deliverable**, even when every '
                                                                          'file is individually correct — '
                                                                          'they are asking *us* which one '
                                                                          'to\n'
                                                                          'send, and the answer "the one '
                                                                          'whose name has no suffix" is not '
                                                                          'something the folder should '
                                                                          'leave\n'
                                                                          'to a coin flip. Worse, the '
                                                                          'superseded versions are not '
                                                                          'harmless: each is a coherent plan '
                                                                          'that\n'
                                                                          'recommends something the later '
                                                                          'rounds disproved, so opening the '
                                                                          'wrong one actively misleads the\n'
                                                                          'implementer.',
                                                                          'For example, a fictional folder '
                                                                          'may contain current '
                                                                          '`review-plan.md` and prior '
                                                                          '`review-plan-old.md`. Identify '
                                                                          'the current handoff explicitly; '
                                                                          'an older coherent plan can '
                                                                          'otherwise mislead its reader.'),
                                                                         ('- **Banner every superseded file '
                                                                          'at the top, including every '
                                                                          'superseded README.** A stale\n'
                                                                          '  `README-v2-superseded.md` is '
                                                                          'the most dangerous sibling in the '
                                                                          'set, because it is a '
                                                                          'live-looking\n'
                                                                          '  entry point that a reader '
                                                                          'reaches by pattern-matching on '
                                                                          '"README"; without a banner it '
                                                                          'reads as\n'
                                                                          '  current. Say plainly which file '
                                                                          'supersedes it.',
                                                                          '- **Banner every superseded '
                                                                          'file**, including prior READMEs, '
                                                                          'and name its replacement.'),
                                                                         ('Before reporting the deliverable '
                                                                          'as handed over, confirm the '
                                                                          'artefact the reviewer will open '
                                                                          'was\n'
                                                                          'rebuilt after your last edit and '
                                                                          'contains it. A closing "ready for '
                                                                          'hand-over" is a claim about a\n'
                                                                          "specific file's contents at a "
                                                                          'specific moment, and it is '
                                                                          'checkable: list the archive, '
                                                                          'check the\n'
                                                                          'newest document is inside, and '
                                                                          'compare mtimes. Reporting the '
                                                                          "folder's file list without that "
                                                                          'check\n'
                                                                          'can lead to review of a stale '
                                                                          'copy.',
                                                                          'Before reporting handover, verify '
                                                                          'the actual delivered member '
                                                                          'against the intended source by '
                                                                          'content or hash after the last '
                                                                          'edit. Timestamps and archive '
                                                                          'listings are clues, not proof '
                                                                          'that the correct content was '
                                                                          'delivered.')]}
