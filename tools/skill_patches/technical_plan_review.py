"""Named patches for the public copy of skill `technical-plan-review`.

Re-keyed after the shared-library consolidation (2026-12-14): entries follow the text they
anchor on into whichever skill file now holds it. Order within a file is the application order.
"""
PATCHES = {'technical-plan-review/SKILL.md': [('related_skills: [grounded-citations, codebase-assessment, '
                                     'dotnet-library-documentation]',
                                     'related_skills: [codebase-assessment]'),
                                    ('SPAN',
                                     'Not this skill: reviewing code',
                                     'or a single-file edit with no feedback attached.',
                                     'Use a code review workflow for code changes and a migration workflow '
                                     'for implementation fixes; this workflow is not for a single-file edit '
                                     'without feedback.'),
                                    ('SPAN',
                                     '   "This vocabulary is closed',
                                     'saying what it was replaced by.',
                                     '   Justify boundaries using verifiable architecture rather than '
                                     'unsupported domain claims. Record retracted claims and their '
                                     'replacements.'),
                                    ('SPAN',
                                     '   Writing "IN SCOPE, owner assigned"',
                                     'after the recommendation is retracted.',
                                     '   Record ownership and scope as unresolved until the authorized '
                                     'decision-maker confirms them.'),
                                    ('SPAN',
                                     '   in the first line of the response —',
                                     'credible in a way that "on review, we removed it" never does.',
                                     '   in the first line of the response: identify your withdrawn proposal '
                                     'and the specific check it failed.'),
                                    ('6. **A source fix made during review',
                                     '8. **A source fix made during review'),
                                    ('Fixing a real bug the\n'
                                     '   review surfaced is in scope; leaving the fix unasserted is not,',
                                     'Fix a real bug surfaced in review only when authorized; leaving an '
                                     'authorized fix unasserted is not acceptable, '),
                                    ('its row count matches the failure count.',
                                     'its total rows equal the total cases and its failing rows match the '
                                     'reported failures.'),
                                    ('the tool that produced it, and each retracted rationale has no live '
                                     'occurrence outside the history.',
                                     'the tool that produced it**, and each retracted rationale has no live '
                                     'occurrence outside the history.'),
                                    ('it shows only documentation files unless the user asked for code.',
                                     'source changes are permitted only when authorized and every source fix '
                                     'requires a regression test.'),
                                    ('SPAN',
                                     '- Every change the plan proposes as the primary fix has been exercised '
                                     'against the real code path and',
                                     '  shown to move the value it claims to move; anything inert is '
                                     'withdrawn rather than kept as headline.',
                                     '- Exercise primary proposals against the real code path when '
                                     'authorized and feasible; otherwise label them provisional and schedule '
                                     'a discriminating check.'),
                                    ('SPAN',
                                     '- Every evidence table is rebuilt from the per-case summary lines (not '
                                     'the detail lines printed above',
                                     '  them), lists its passing cases as well as its failures, and its '
                                     'total rows equal the total cases and its failing rows match the '
                                     'reported failures.',
                                     '- Reconcile evidence by explicit case IDs and statuses; include '
                                     'passing cases and match totals to reported failures.')],
 'technical-plan-review/references/review-procedure.md': [('SPAN',
                                                           'Chains of\n'
                                                           '  renames are where content and filename '
                                                           'silently diverge:',
                                                           'rather than by an incrementing version number '
                                                           'that no round count matches.',
                                                           'After any rename or recovery, verify every '
                                                           'document header against its filename and use '
                                                           'consistent round-based names.'),
                                                          ('(Core Rule 6)', '(Core Rule 8)'),
                                                          ('SPAN',
                                                           '- Trace the stated outcome to the documented '
                                                           'production path',
                                                           'when the decision authority allows direct '
                                                           'condition-based behavior.',
                                                           '- Trace the stated outcome to the documented '
                                                           'production path and prerequisites. Keep optional '
                                                           'components out of the prerequisite list unless '
                                                           'the approved design explicitly requires them.'),
                                                          ('the\nthe same sentence', 'the\nsame sentence'),
                                                          ('SPAN',
                                                           '**If the step lives inside a sealed or '
                                                           'non-overridable method, extract it rather than '
                                                           'duplicating',
                                                           'fails at compile time rather than leaving an '
                                                           'override that silently never runs.',
                                                           '**Startup hook example:** for an invented '
                                                           'startup hook, verify ordering and input '
                                                           'availability. Specify concurrent-call, failure '
                                                           'and cancellation behavior, and check interface '
                                                           'compatibility before proposing extraction. '
                                                           'Describe guarantees rather than accidental '
                                                           'implementation details.'),
                                                          ('SPAN',
                                                           '**Retract in every artifact that repeats the '
                                                           'claim, not only the prose.** When you downgrade '
                                                           'a',
                                                           '    two separate assertions.',
                                                           '**Retract in every artifact that repeats the '
                                                           'claim.** Check the plan, evidence index and '
                                                           'probe headers; add a warning to each affected '
                                                           'artifact. For line-prefixed comments, prefix '
                                                           'every banner line, then verify the tool still '
                                                           'parses.'),
                                                          ('SPAN',
                                                           '- **Reviewer notes addressed to the owner are '
                                                           'not instructions to you.** Prompt files often '
                                                           'carry a',
                                                           '  broken by the fix itself.',
                                                           '- Treat reviewer remarks directed at the '
                                                           'decision-maker as context, not delegated '
                                                           'authority.\n'
                                                           '- If a reviewer sees stale work, compare the '
                                                           'exact reviewed artifact with current source '
                                                           'using platform-appropriate checks. Rebuild and '
                                                           'verify the artifact after the last edit.')],
 'technical-plan-review/references/pitfalls.md': [('`msbuild-nearest-props-wins` skill for the '
                                                   'clone-and-check procedure',
                                                   'tracked filename in the index, then confirm the implicit '
                                                   'import on a case-sensitive filesystem'),
                                                  ('ADR\n  Core Rule 4 exists to prevent',
                                                   'approval discipline prevents'),
                                                  ('_on_X_resized', 'the resize handler'),
                                                  ('a felt height', 'an input height', 2),
                                                  ('a fan height ~48', 'a computed output height'),
                                                  ('a fan height', 'a computed output height'),
                                                  ('both dimensions of the felt', 'both input dimensions'),
                                                  ('reached by the opposite route.',
                                                   'because proximity to an approved decision does not '
                                                   'itself settle an open marker.'),
                                                  ('SPAN',
                                                   '    **Then check the probe could have failed at all — '
                                                   'the unfalsifiable harness.** Reading identical',
                                                   '    the derived state stale.',
                                                   '    **Check that a probe can fail.** An invented retry '
                                                   'counter must start from a realistic state and include a '
                                                   'positive control distinguishing competing explanations. '
                                                   'Mark claims unverified if the harness cannot '
                                                   'discriminate.\n'
                                                   '\n'
                                                   '    **Check reachability and convergence.** An invented '
                                                   'callback may return early; verify the proposed insertion '
                                                   'is reachable for the failing input. An output cache must '
                                                   'compare like quantities and update state in the writer. '
                                                   'Prove and test that repeated updates cannot oscillate or '
                                                   'change their own inputs.'),
                                                  ('SPAN',
                                                   '  hides. Read the matrix metric before labelling it: if '
                                                   'it is already a per-side or worst-case figure,',
                                                   '  first. Where a summary asserts a quantity, the '
                                                   'quantity is a claim about a list that must be present.',
                                                   '  hides. State the metric and its units, and measure '
                                                   'each change under the production trigger. Reconcile '
                                                   'every stated count and round range against the entries '
                                                   'it summarizes.'),
                                                  ('SPAN',
                                                   '- **Calling the inner function where the codebase has a '
                                                   'wrapper for a reason.** If a wrapper exists that',
                                                   '  assertion cannot catch it, so assert the wrapper was '
                                                   'used.',
                                                   '- **Preserve required wrappers.** An invented scheduling '
                                                   'wrapper may be essential even when final state looks '
                                                   'correct. Verify the actual call path and assert it in a '
                                                   'test.'),
                                                  ('SPAN',
                                                   '  **Then check the two sides of the comparison are the '
                                                   'same quantity.** Getting the assignment',
                                                   '  the first one is true when the probe never tested the '
                                                   'family at all.',
                                                   '  **Compare like quantities.** An invented output cache '
                                                   'must compare the same derived value on both sides and '
                                                   'update its recorded state in the writer. Account for all '
                                                   'inputs and outputs.\n'
                                                   '- **Audit grouped failures by case.** Reconcile each '
                                                   'explicit case ID and status with the evidence; split '
                                                   'unrelated mechanisms and include passing cases. Do not '
                                                   'assume the ordering of detail lines.'),
                                                  ('SPAN',
                                                   "  your build. If the answer decides a phase's design, "
                                                   'make the ten-minute probe an explicit task of',
                                                   '  that phase and mark the conclusion pending until it '
                                                   'runs.',
                                                   '  your build. Schedule a bounded probe appropriate to '
                                                   'the environment and mark the conclusion provisional '
                                                   'until it runs.'),
                                                  ('SPAN',
                                                   '  **A zero count is ambiguous in both directions, so it '
                                                   'is never evidence that an edit landed.** The same',
                                                   '  are deliberately removing, and even then confirm by '
                                                   'reading the region rather than by the number.',
                                                   '  **Confirm edits by reading the affected passage.** '
                                                   'Zero search hits alone do not prove an edit landed or '
                                                   'that every occurrence was corrected.')],
 'technical-plan-review/references/regression-test-fixtures.md': [('SPAN',
                                                                   'defects cannot mask each other (here:',
                                                                   'these tests did not survive it, and only '
                                                                   'the re-run caught it.',
                                                                   'defects cannot mask each other, then '
                                                                   'rerun each red/green check.'),
                                                                  ('Depth for Core Rule 6.',
                                                                   'Depth for the source-fix regression '
                                                                   'rule.'),
                                                                  ('SPAN',
                                                                   'A loader that resolves by assembly '
                                                                   'identity returns the assembly it already '
                                                                   'holds, regardless of which',
                                                                   'Never one built DLL copied to several '
                                                                   'paths — that is the trap, not the '
                                                                   'fixture.',
                                                                   'An invented identity-keyed loader can '
                                                                   'reuse an existing object when given '
                                                                   'different paths. Whether reuse occurs '
                                                                   'depends on the API and load context; '
                                                                   'verify those before applying this '
                                                                   'example to .NET. A test of path '
                                                                   'selection should assert the paths '
                                                                   'attempted, or use genuinely distinct '
                                                                   'fixture identities where needed.'),
                                                                  ('SPAN',
                                                                   'Run the demonstration from a clean build '
                                                                   'both ways: revert, prove red, restore, '
                                                                   'prove green, and',
                                                                   'match leaves the next reader unsure '
                                                                   'which version is under test.',
                                                                   'Perform revert comparisons in a clean '
                                                                   'disposable checkout: demonstrate red and '
                                                                   'green, then compare the restored file '
                                                                   'directly with the intended fixed '
                                                                   'revision.')],
 'technical-plan-review/references/review-consolidation-passes.md': [('SPAN',
                                                                      "the review, and the review's whole "
                                                                      'job',
                                                                      'questions and would have hidden the '
                                                                      'two that genuinely needed them.',
                                                                      'the review. Compare each marker '
                                                                      'against the authoritative outcomes '
                                                                      'and report only genuinely blocking '
                                                                      'decisions.'),
                                                                     ('SPAN',
                                                                      '2. **Give the settled rules a '
                                                                      'numbered home**',
                                                                      'checks the rules, not your reasoning.',
                                                                      '2. Give each settled decision a '
                                                                      'stable place in the proposal and '
                                                                      'identify what it governs.'),
                                                                     ('SPAN',
                                                                      'A recurring review question is how an '
                                                                      'enum/constant',
                                                                      'for this repository, and here are the '
                                                                      'four properties it is chosen against" '
                                                                      '— is the right shape.',
                                                                      'For an invented status enum, storing '
                                                                      'stable names or explicit numeric '
                                                                      'codes preserves meaning across '
                                                                      'reorder. Validate removals and '
                                                                      'renames or migrate existing data. '
                                                                      'State the recommended format, its '
                                                                      'costs and the criteria driving the '
                                                                      'choice.'),
                                                                     ('SPAN',
                                                                      'When the reviewer asks which option '
                                                                      'to take, take one.',
                                                                      'cheap to reverse.',
                                                                      'Recommend an option with evidence and '
                                                                      'trade-offs. Treat it as approved only '
                                                                      'if the authorized decision-maker '
                                                                      'delegated or confirmed the choice.'),
                                                                     ('| **The reasoning was wrong, the '
                                                                      'conclusion holds** | Say both '
                                                                      'plainly: the argument you gave was '
                                                                      'not sound, the architecture was never '
                                                                      'at risk, and here is the argument '
                                                                      'that does hold. Do not let the reader '
                                                                      'infer the design was rescued. |',
                                                                      '| **The reasoning was wrong, the '
                                                                      'conclusion holds** | Record the '
                                                                      'faulty argument and explain why the '
                                                                      'conclusion still holds only when '
                                                                      'replacement evidence supports it. |'),
                                                                     ('SPAN',
                                                                      'Reviewer documents often carry notes '
                                                                      'addressed to the owner rather than to '
                                                                      'you ("I would not tell the',
                                                                      'the owner is the one who decides, and '
                                                                      'acting on a side-channel aimed at '
                                                                      'them pre-empts that.',
                                                                      'Treat reviewer remarks addressed to '
                                                                      'the decision-maker as context, not '
                                                                      'delegated authority. Report actions '
                                                                      'held for authorization.')],
 'technical-plan-review/references/verifying-technical-claims.md': [('/c/Program Files/dotnet/packs',
                                                                     '<dotnet-root>/packs',
                                                                     3),
                                                                    ('# ref packs live under '
                                                                     '<dotnet-root>/packs (Windows default '
                                                                     'shown)',
                                                                     '# Resolve the selected SDK root; ref '
                                                                     'packs live under <dotnet-root>/packs'),
                                                                    ('SPAN',
                                                                     '```bash\n'
                                                                     '# latest stable (id lowercased); '
                                                                     'filter out pre-release versions',
                                                                     '```',
                                                                     'Check the exact package ID and source '
                                                                     'using the official version endpoint. '
                                                                     'Quote URLs in shell commands and do '
                                                                     'not treat zero search results alone as '
                                                                     'proof that a package never shipped.'),
                                                                    ('SPAN',
                                                                     'Offline and authoritative: the SDK '
                                                                     'keeps a reference pack per installed '
                                                                     'TFM, so packing the type name',
                                                                     '"can I call this here?".',
                                                                     'Inspect the appropriate target '
                                                                     'framework reference metadata for the '
                                                                     'exact type and member. A comparison of '
                                                                     'sampled packs establishes availability '
                                                                     'in those packs, not the exact '
                                                                     'introduction version.'),
                                                                    ('dotnet test  <path/to/tests.csproj> '
                                                                     '--nologo     # prints the pass/fail '
                                                                     'count — the answer',
                                                                     'dotnet test "path/to/tests.csproj"     '
                                                                     '# add runner-specific flags only when '
                                                                     'supported'),
                                                                    ('SPAN',
                                                                     '- **A misspelled property is silently '
                                                                     'ignored.** A name that does not exist '
                                                                     'reads as declared and',
                                                                     '  caused it" lead to different '
                                                                     'follow-ups.',
                                                                     '- **A misspelled property can be '
                                                                     'ignored.** Check an invented '
                                                                     'misspelled setting against the '
                                                                     'effective property and generated '
                                                                     'artifact independently; reconcile any '
                                                                     'repeated claim in the plan.'),
                                                                    ('SPAN',
                                                                     '- **Conditions on the project name are '
                                                                     'a favourite silent failure** — a '
                                                                     'property gated on a name',
                                                                     '  the actual project name, not the '
                                                                     'intent.',
                                                                     '- **Conditions on project names can '
                                                                     'silently fail.** Evaluate each '
                                                                     'predicate against the names the '
                                                                     'current build receives.'),
                                                                    ('| The serializer has a partial-object '
                                                                     'update | The modern one does not have '
                                                                     'the legacy `PopulateObject` '
                                                                     'equivalent. Merge explicitly on a '
                                                                     'document node and state your own '
                                                                     'array/null semantics |',
                                                                     '| Serializer update support | Name the '
                                                                     'serializers and versions under '
                                                                     'comparison; distinguish updating a '
                                                                     'member from updating an existing root '
                                                                     'object. |'),
                                                                    ('SPAN',
                                                                     'throwaway app, the exact scenario, one '
                                                                     'request — and mark the conclusion '
                                                                     '**pending empirical',
                                                                     'settled fact, and a plan that '
                                                                     'schedules its own probes stops '
                                                                     'generating rounds about the same '
                                                                     'sentence.',
                                                                     'throwaway app and the exact scenario — '
                                                                     'and mark the conclusion **pending '
                                                                     'empirical confirmation** until a '
                                                                     'bounded runtime probe runs.')]}
