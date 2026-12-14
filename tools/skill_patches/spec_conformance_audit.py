"""Named patches for the public copy of skill `spec-conformance-audit`.

Re-keyed after the shared-library consolidation (2026-12-14): entries follow the text they
anchor on into whichever skill file now holds it. Order within a file is the application order.
"""
PATCHES = {'spec-conformance-audit/references/external-source-adapter-inventory.md': [('SPAN',
                                                                             'Command recipes, the '
                                                                             'classification table',
                                                                             '`references/external-source-adapter-inventory.md`.',
                                                                             'Classify adapters by their '
                                                                             'migration status and test both '
                                                                             'implementations before '
                                                                             'cutover.')],
 'spec-conformance-audit/SKILL.md': [('RE',
                                      '- `references/external-source-adapter-inventory\\.md`[^\\n]*\\n',
                                      '',
                                      1)],
 'spec-conformance-audit/references/spec-diff-impact-analysis.md': [('see pitfall 35', 'see pitfall 34'),
                                                                    ('and whether observable data '
                                                                     '(shuffle/deal/rendering) changes at '
                                                                     'all>',
                                                                     'and whether observable output '
                                                                     'changes>'),
                                                                    ('| File | Why |\n',
                                                                     '| File | Why |\n|---|---|\n'),
                                                                    ('| File | Why |   (parameterised on the '
                                                                     'value rather than its derivation)',
                                                                     '| File | Why |\n'
                                                                     '|---|---|\n'
                                                                     'Explain why the consumer is '
                                                                     'unaffected.'),
                                                                    ('| File | Impact |   (enumerate call '
                                                                     'sites; "correct by construction" is '
                                                                     'the finding)',
                                                                     '| File | Impact |\n'
                                                                     '|---|---|\n'
                                                                     'Enumerate call sites; explain why a '
                                                                     'consumer needs no edit.'),
                                                                    ('| File | Impact |   (line numbers; '
                                                                     'state that the green is not evidence)',
                                                                     '| File | Impact |\n'
                                                                     '|---|---|\n'
                                                                     'Give line numbers; a green test alone '
                                                                     'is not evidence.'),
                                                                    ('SPAN',
                                                                     '## Worked example (direction/ordering '
                                                                     'derivation)',
                                                                     '\n',
                                                                     '## Worked example: cyclic job '
                                                                     'router\n'),
                                                                    ('RE',
                                                                     '(?s)## Worked example: cyclic job '
                                                                     'router\\n.*\\Z',
                                                                     '## Worked example: cyclic job router\n'
                                                                     '\n'
                                                                     'A router should assign the previous '
                                                                     'worker in a cycle but selects the '
                                                                     'next. Fix the role derivation; a '
                                                                     'consumer reading it changes behavior '
                                                                     'without needing an edit. A test that '
                                                                     'obtains its expected value from the '
                                                                     'same accessor silently reanchors, so '
                                                                     'assert an independently calculated '
                                                                     'worker. A consumer passed an explicit '
                                                                     'worker is unaffected. Separately '
                                                                     'report a UI label that repeats the '
                                                                     'incorrect ordering.\n',
                                                                     1),
                                                                    ('<one line: N edits, N test files, 1 '
                                                                     'new test, 1 unrelated bug; the spec '
                                                                     'was correct all along>',
                                                                     '<summarize the observed impact counts '
                                                                     'and the evidence-based verdict on the '
                                                                     'specification>')],
 'spec-conformance-audit/references/spec-conformance-audit.md': [('SPAN',
                                                                  '- **Close with a repair order**',
                                                                  'catch any of the listed defects, and '
                                                                  'saying so is part of the handoff.',
                                                                  '- **Close with a repair order** and apply '
                                                                  'the audited project’s documented '
                                                                  'regression-test policy.'),
                                                                 ('SPAN',
                                                                  'When an acceptance criterion connects '
                                                                  'world-space behavior',
                                                                  'state when no live visual review '
                                                                  'occurred.',
                                                                  'For a fictional narrow mask, map '
                                                                  'requested coordinates through production '
                                                                  'rounding and clamping to texel centers. '
                                                                  'Check samples inside and on both sides, '
                                                                  'then connect source, semantic value and '
                                                                  'rendered output at the same effective '
                                                                  'coordinate. Verify vector geometry '
                                                                  'separately and state when visual review '
                                                                  'was not performed.'),
                                                                 ('SPAN',
                                                                  '- **A sentinel value that is a real '
                                                                  'domain value',
                                                                  'wrong fix.',
                                                                  '- Reject out-of-range indices rather than '
                                                                  'returning a valid domain value. Check '
                                                                  'actual call-site arguments: a fictional '
                                                                  '`quota(ownerId)` must not receive an '
                                                                  'invalid identifier.\n'
                                                                  '- Distinguish total job limits from '
                                                                  'per-event limits; they are separate '
                                                                  'predicates.\n'
                                                                  '- Verify a workflow yields at every '
                                                                  'required approval state, and does not '
                                                                  'auto-select a user decision.\n'
                                                                  '- Separate ambiguity from a confirmed '
                                                                  'spec violation. In delegation, check '
                                                                  'whether the acting reviewer rather than '
                                                                  'the assigned reviewer owns the decision; '
                                                                  'flag repair traps.'),
                                                                 ('SPAN',
                                                                  '```gdscript\nextends SceneTree',
                                                                  '```',
                                                                  'A fictional minimal probe, adapted to the '
                                                                  "repository's actual fixture and imports:\n"
                                                                  '\n'
                                                                  '```gdscript\n'
                                                                  'extends SceneTree\n'
                                                                  '\n'
                                                                  'func _initialize() -> void:\n'
                                                                  '    var fixture := {"status": "pending"}\n'
                                                                  '    print("status=", fixture["status"])\n'
                                                                  '    quit()\n'
                                                                  '```'),
                                                                 ('SPAN',
                                                                  '```bash\n'
                                                                  '"/c/Program Files/Godot/Godot.exe"',
                                                                  '```',
                                                                  'Resolve Godot on PATH or configure its '
                                                                  'executable path. Pass an absolute native '
                                                                  'probe path, converting it only as needed '
                                                                  'for the host shell.'),
                                                                 ('SPAN',
                                                                  '- **Type inference fails on untyped array '
                                                                  'access.**',
                                                                  'otherwise unreachable because the loop '
                                                                  'drains past it.',
                                                                  '- Untyped array access can require an '
                                                                  'explicit type annotation. A fictional '
                                                                  'transition probe should exercise the '
                                                                  'target state directly and verify fixture '
                                                                  'preconditions.'),
                                                                 ('SPAN',
                                                                  "- Run the repo's own suite runner",
                                                                  'test file that a green summary would '
                                                                  'hide.',
                                                                  '- Inspect the repository runner to verify '
                                                                  'whether it includes a parse sweep; do not '
                                                                  'assume it does.'),
                                                                 ('SPAN',
                                                                  'The most common false positive in this '
                                                                  'mode',
                                                                  'needs to know which areas were checked '
                                                                  'and cleared.',
                                                                  'Probe fixtures can produce false '
                                                                  'positives: invalid input may trigger a '
                                                                  'guard before the target path, and setup '
                                                                  'may reset a counter before observation. '
                                                                  'Verify fixture preconditions and counter '
                                                                  'timing, rerun, and record ruled-out '
                                                                  'claims.'),
                                                                 ('SPAN',
                                                                  'Throwaway probe outside the repo;',
                                                                  'written into the tree, which keeps the '
                                                                  '"do not modify files" instruction intact.',
                                                                  'Use an isolated project checkout and an '
                                                                  'authorized scratch probe; Godot may write '
                                                                  'imports or sidecars into the project.'),
                                                                 ('Resolve Godot on PATH or configure its '
                                                                  'executable path. Pass an absolute native '
                                                                  'probe path, converting it only as needed '
                                                                  'for the host shell.',
                                                                  'Resolve Godot on PATH or configure its '
                                                                  'executable path. For example, run `godot '
                                                                  '--headless --path "<isolated-project>" '
                                                                  '--script "<absolute-scratch-probe.gd>"`, '
                                                                  'using native paths appropriate to the '
                                                                  'host.'),
                                                                 ('rename to `OFF`, `ENG`.',
                                                                  'rename the constant to a neutral name '
                                                                  'such as `ExampleProbeScript`.')],
 'spec-conformance-audit/references/test-suite-rules-verification.md': [('SPAN',
                                                                         'The mode where the authoritative '
                                                                         'document',
                                                                         'with no edits to existing files.',
                                                                         'Audit tests against a governing '
                                                                         'specification; write only to an '
                                                                         'authorized folder.'),
                                                                        ('SPAN',
                                                                         'The tell in the ask:',
                                                                         'be based on the rules doc".',
                                                                         'Treat the governing specification '
                                                                         'as normative, rather than assuming '
                                                                         'the implementation or test '
                                                                         'assertions are authoritative.'),
                                                                        ('SPAN',
                                                                         '- **A shared helper encodes one '
                                                                         'wrong assumption.**',
                                                                         'faster than any amount of reading.',
                                                                         '- A fictional shared fixture may '
                                                                         'set the wrong status for several '
                                                                         'tests; check and isolate that '
                                                                         'assumption. Independently, a stock '
                                                                         'transfer may lose one unit: verify '
                                                                         'conservation before and after the '
                                                                         'operation.'),
                                                                        ('SPAN',
                                                                         '- **A test can pass for the wrong '
                                                                         'reason.**',
                                                                         'see the property does hold.',
                                                                         '- A fictional validator may reject '
                                                                         'malformed input before reaching '
                                                                         'the intended business rule. Assert '
                                                                         'the distinct reason code and '
                                                                         'verify the fixture reaches the '
                                                                         'intended rule.'),
                                                                        ('SPAN',
                                                                         'A follow-up round —',
                                                                         'Four traps, all of which produce a '
                                                                         'confident wrong answer:',
                                                                         'For follow-up validation, rerun '
                                                                         'probes and re-anchor citations '
                                                                         'against the current snapshot.'),
                                                                        ('SPAN',
                                                                         '1. **Identical totals are not '
                                                                         'identical results.**',
                                                                         'pre-existing, so the user does not '
                                                                         'read it as a response to your '
                                                                         'findings.',
                                                                         '1. Equal failure counts can hide '
                                                                         'different tests. Compare names and '
                                                                         'list newly failing, newly passing '
                                                                         'and still failing tests.\n'
                                                                         '2. Compare the present tree with a '
                                                                         'saved snapshot, not merely HEAD. '
                                                                         'Timestamps are hints, not proof.'),
                                                                        ('SPAN',
                                                                         '- **GDScript `:=` cannot infer '
                                                                         'from an untyped expression.**',
                                                                         'logic error in the output.',
                                                                         '- GDScript inference from an '
                                                                         'untyped list element may fail; '
                                                                         'annotate the result explicitly.'),
                                                                        ('The two recurring shapes:\n'
                                                                         '\n'
                                                                         '- A fictional shared fixture may '
                                                                         'set the wrong status for several '
                                                                         'tests; check and isolate that '
                                                                         'assumption. Independently, a stock '
                                                                         'transfer may lose one unit: verify '
                                                                         'conservation before and after the '
                                                                         'operation.',
                                                                         'These failure shapes can occur '
                                                                         'independently:\n'
                                                                         '\n'
                                                                         '- A fictional shared fixture may '
                                                                         'set the wrong status for several '
                                                                         'tests; check and isolate that '
                                                                         'assumption.\n'
                                                                         '- A stock transfer may lose one '
                                                                         'unit: verify conservation before '
                                                                         'and after the operation.'),
                                                                        ('SPAN',
                                                                         '- **Probes written inside the repo '
                                                                         'generate `.uid` siblings.**',
                                                                         'with `git status` that nothing '
                                                                         'landed outside it.',
                                                                         '- **Godot probes can generate '
                                                                         '`.uid` siblings.** Use an approved '
                                                                         'scratch checkout for probes and '
                                                                         'generated sidecars unless the user '
                                                                         'specifically authorizes those '
                                                                         'artifacts in the deliverable. '
                                                                         'Verify the review tree remains '
                                                                         'unchanged.')]}
EXCLUDE = {'spec-conformance-audit/references/external-source-adapter-inventory.md': 'private migration details recur '
                                                                           'throughout'}
