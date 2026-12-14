"""Named patches for the public copy of skill `plan-and-fix-verification`.

Re-keyed after the shared-library consolidation (2026-12-14): entries follow the text they
anchor on into whichever skill file now holds it. Order within a file is the application order.
"""
PATCHES = {'plan-and-fix-verification/references/change-validation-by-probe.md': [('RE',
                                                                         '\\n\\nFor \\.NET async/sync '
                                                                         'migrations specifically, '
                                                                         'read\\s+`references/dotnet-async-migration-traps\\.md` '
                                                                         'before forming '
                                                                         'findings[^\\n]*\\n[^\\n]*\\n',
                                                                         '\n',
                                                                         1),
                                                                        ('SPAN',
                                                                         '**1. Establish the real baseline '
                                                                         'before reading anything.**',
                                                                         'the tree untouched.',
                                                                         '**1. Establish a baseline.** Save '
                                                                         'the complete status, staged and '
                                                                         'unstaged diffs, and untracked-file '
                                                                         'inventory before the review; '
                                                                         'compare the full receipt '
                                                                         'afterward. Run write-requiring '
                                                                         'probes in a disposable checkout.'),
                                                                        ('**6. Check the guardrails actually '
                                                                         'bite.** Configuration that '
                                                                         '*claims* enforcement is not\n'
                                                                         'enforcement. Delete one '
                                                                         '`ConfigureAwait` (or break one '
                                                                         'lint rule) and confirm the build\n'
                                                                         'fails, then restore. A suppression '
                                                                         'whose justification comment is '
                                                                         'factually wrong is a\n'
                                                                         'finding in its own right.',
                                                                         '**6. Check the guardrails actually '
                                                                         'bite.** Deliberately violate an '
                                                                         'analyzer rule only in an '
                                                                         'authorized disposable checkout. '
                                                                         'Confirm the expected failure and '
                                                                         'verify the tracked tree remains '
                                                                         'untouched. Check suppression '
                                                                         'justifications separately.'),
                                                                        ('SPAN',
                                                                         '1. **State the claim as an '
                                                                         'assertion.**',
                                                                         'assertion, you do not yet '
                                                                         'understand the defect well enough '
                                                                         'to report it.',
                                                                         '1. **Record the baseline**, '
                                                                         'including full status, staged and '
                                                                         'unstaged diffs, and untracked '
                                                                         'files. State each claim as an '
                                                                         'assertion; for example, a filtered '
                                                                         'export omits a fixture record.'),
                                                                        ('SPAN',
                                                                         '- **Prove the cleanup.**',
                                                                         'report, not after.',
                                                                         '- **Prove the cleanup.** Compare '
                                                                         'the complete before-and-after '
                                                                         'receipt, including status, diffs, '
                                                                         'and untracked files, before '
                                                                         'reporting.'),
                                                                        ('SPAN',
                                                                         '- **A probe that passes when you '
                                                                         'expected failure',
                                                                         'variants hoping for a failure.',
                                                                         '- **An unexpectedly passing probe '
                                                                         'needs investigation.** Verify it '
                                                                         'exercised the target path and its '
                                                                         'fixture and assertions are valid '
                                                                         'before ruling the claim out.')],
 'plan-and-fix-verification/references/reviewer-feedback-and-fix-verification.md': [('RE',
                                                                                     ' The mechanism-level '
                                                                                     'recipes for the '
                                                                                     'recurring '
                                                                                     'async-migration '
                                                                                     'defects are '
                                                                                     'in\\s+`references/dotnet-async-migration-traps\\.md`\\.',
                                                                                     '',
                                                                                     1),
                                                                                    ('SPAN',
                                                                                     '**1. Re-derive the '
                                                                                     'state before reading '
                                                                                     'their summary.**',
                                                                                     'after you revert '
                                                                                     'things to test them.',
                                                                                     '**1. Capture the full '
                                                                                     'baseline before '
                                                                                     'reading the summary.** '
                                                                                     'Record status, staged '
                                                                                     'and unstaged diffs, '
                                                                                     'and untracked-file '
                                                                                     'inventory; compare the '
                                                                                     'complete receipt after '
                                                                                     'review. Use a '
                                                                                     'disposable checkout '
                                                                                     'for deliberate '
                                                                                     'reverts.'),
                                                                                    ('Do not soften it: '
                                                                                     '"they stated they '
                                                                                     'corrected line 38; '
                                                                                     'line 38 is unchanged" '
                                                                                     'is the finding.',
                                                                                     'State the claimed edit '
                                                                                     'and identify the '
                                                                                     'unchanged location '
                                                                                     'directly.'),
                                                                                    ('7. **Commit one unit '
                                                                                     'per report**, so a '
                                                                                     'reviewer can take or '
                                                                                     'drop a pass '
                                                                                     'independently.',
                                                                                     '7. **Commit only when '
                                                                                     'authorized.** If '
                                                                                     'requested, group '
                                                                                     'changes so a reviewer '
                                                                                     'can take or drop each '
                                                                                     'report independently.'),
                                                                                    ("A stale report's "
                                                                                     'headline ("16 failing '
                                                                                     'tests")',
                                                                                     'A stale report’s '
                                                                                     'failing-test list')],
 'plan-and-fix-verification/references/pitfalls-probes-and-fixes.md': [('Executing a suite does not modify '
                                                                        'tracked files',
                                                                        'Run tests only when authorized; use '
                                                                        'an isolated copy if they can write '
                                                                        'generated, tracked, or other '
                                                                        'protected files')],
 'plan-and-fix-verification/references/plan-claim-validation.md': [('SPAN',
                                                                    'When a phase plan and a progress log '
                                                                    '(`Phase-Plan.md`',
                                                                    'are about to write in.',
                                                                    'Treat the project’s plan and status log '
                                                                    'as hypotheses. Verify each claimed gate '
                                                                    'against current evidence.'),
                                                                   ('SPAN',
                                                                    '2. **A gate row that says "tests shown '
                                                                    'failing against reverted logic"',
                                                                    'A test that fails to fail is itself the '
                                                                    'finding.',
                                                                    '2. **Validate regression claims in a '
                                                                    'disposable checkout.** Revert the fix '
                                                                    'only there, run the focused tests, and '
                                                                    'verify regression tests fail while '
                                                                    'controls pass. Use cleanup that runs on '
                                                                    'interruption; never alter the user’s '
                                                                    'working tree.'),
                                                                   ('SPAN',
                                                                    '5. **Count the artifacts the doc '
                                                                    'counts.**',
                                                                    'actually matches what the tool emitted.',
                                                                    '5. **Count the artifacts the document '
                                                                    'claims.** For example, if it claims six '
                                                                    'packages but the build produces seven, '
                                                                    'report the discrepancy and verify the '
                                                                    'declared symbol format.'),
                                                                   ('SPAN',
                                                                    '7. **A plan that deletes its own '
                                                                    'pending-ledger folder',
                                                                    'blast radius, not a separate discovery.',
                                                                    '7. **Check deleted tracking '
                                                                    'documents.** Review unresolved entries '
                                                                    'in their prior revision and search for '
                                                                    'live pointers before accepting their '
                                                                    'removal.'),
                                                                   ('1. **Re-run the gate on current HEAD, '
                                                                    'from a fully clean tree.** Confirm the '
                                                                    'commits the log names\n'
                                                                    '   exist (`git log --oneline`) and the '
                                                                    'tree is clean first. Delete all '
                                                                    '`obj`/`bin` before the\n'
                                                                    '   rebuild: a stale `obj/` carries '
                                                                    'cached restore results and hides '
                                                                    'package/CPM regressions.',
                                                                    '1. **Re-run the gate on current HEAD in '
                                                                    'a disposable checkout.** Confirm the '
                                                                    'named commits exist and remove only '
                                                                    'confirmed generated outputs from the '
                                                                    'reviewed build graph before '
                                                                    'rebuilding.'),
                                                                   ('   intent; `obj/project.assets.json` '
                                                                    'under `targets.<tfm>` states the '
                                                                    'outcome. Delete `obj/` first\n'
                                                                    '   so the read reflects the current '
                                                                    'props.',
                                                                    '   intent; `obj/project.assets.json` '
                                                                    'under `targets.<tfm>` states the '
                                                                    'outcome. Inspect freshly generated '
                                                                    'assets in the disposable checkout.'),
                                                                   ('5. **Count the artifacts the document '
                                                                    'claims.** For example, if it claims six '
                                                                    'packages but the build produces seven, '
                                                                    'report the discrepancy and verify the '
                                                                    'declared symbol format.',
                                                                    '5. **Count the artifacts the document '
                                                                    'claims.** Compare actual package counts '
                                                                    'and symbol formats against the declared '
                                                                    'inventory.'),
                                                                   ('SPAN',
                                                                    'For a plan/progress-doc pair',
                                                                    'without any grepping.',
                                                                    'For a plan/progress-doc pair that '
                                                                    'claims a phase is complete, record the '
                                                                    'complete current status and staged and '
                                                                    'unstaged diffs. Compare claims with the '
                                                                    'relevant commit range and inspect '
                                                                    'changed files; an absent path alone '
                                                                    'does not prove a behavior or '
                                                                    'constructor is unchanged. Use a '
                                                                    'disposable checkout for write-requiring '
                                                                    'probes.'),
                                                                   ('SPAN',
                                                                    '## 1. Clean tree',
                                                                    '## 3. Revert-to-prove',
                                                                    '## 1. Prepare safely\n'
                                                                    '\n'
                                                                    'Use a disposable checkout for probes '
                                                                    'that write. Discover and preview '
                                                                    'build-output directories; remove only '
                                                                    'verified output paths with approval. '
                                                                    'Never bypass a deletion guard.\n'
                                                                    '\n'
                                                                    '## 2. Build / test / pack rows\n'
                                                                    '\n'
                                                                    "Run the project's documented build, "
                                                                    'test and pack commands in the '
                                                                    'appropriate configuration. Derive '
                                                                    'example target frameworks and package '
                                                                    'locations from the actual build. After '
                                                                    'packing, count the declared artifacts, '
                                                                    'including `.snupkg` when applicable, '
                                                                    'and check formats against the declared '
                                                                    'configuration.\n'
                                                                    '\n'
                                                                    '## 3. Revert-to-prove'),
                                                                   ('SPAN',
                                                                    '```bash\ncp <SourceFile>',
                                                                    '## 4. Resolved versions',
                                                                    'Use a disposable checkout and retain a '
                                                                    'quoted scratch backup variable pointing '
                                                                    'to a file in an existing scratch '
                                                                    'directory. Restore reliably even if a '
                                                                    'test is interrupted, and compare the '
                                                                    'full before-and-after diff. Verify that '
                                                                    'regression tests fail on old logic '
                                                                    'while unrelated control tests still '
                                                                    'pass.\n'
                                                                    '\n'
                                                                    '## 4. Resolved versions'),
                                                                   ('SPAN',
                                                                    '```python\nimport json, glob, os',
                                                                    '## 5. Import casing',
                                                                    'Discover `project.assets.json` files '
                                                                    'from the actual project graph after '
                                                                    "restore. Read each target's resolved "
                                                                    'dependencies and compare them with the '
                                                                    'declared per-target pins.\n'
                                                                    '\n'
                                                                    '## 5. Import casing'),
                                                                   ('SPAN',
                                                                    '**Prove which file MSBuild actually '
                                                                    'found**',
                                                                    '`CS0246`). Rename it back immediately.',
                                                                    'Check MSBuild import traces for the '
                                                                    'actual imported file, or reproduce in a '
                                                                    'case-sensitive disposable checkout.')]}

PATCHES.setdefault('plan-and-fix-verification/SKILL.md', []).append(
    ('(`architecture-patterns.md`, `dotnet-async-migration-traps.md`, `version-and-lifecycle-verification.md`)',
     '(`architecture-patterns.md`, `version-and-lifecycle-verification.md`)'))
