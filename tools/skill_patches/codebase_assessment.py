"""Sanitising patches for the public codebase-assessment skill."""

PATCHES = {
    'codebase-assessment/SKILL.md': [
        ('RE', r'\n\nFor \.NET async/sync migrations specifically, read\s+`references/dotnet-async-migration-traps\.md` before forming findings[^\n]*\n[^\n]*\n', '\n', 1),
        ('RE', r' The mechanism-level recipes for the recurring async-migration defects are in\s+`references/dotnet-async-migration-traps\.md`\.', '', 1),
        ('RE', r'- `references/dotnet-modernity-checklist\.md`[^\n]*\n', '', 1),
        ('RE', r'- `references/dotnet-async-migration-traps\.md`[^\n]*\n', '', 1),
        ('    related_skills: [codebase-inspection, requesting-code-review, systematic-debugging]\n', ''),
        ('SPAN', 'Not covered here: verifying', 'of the config file.',
         'When configuration is in audit scope, verify each relevant key with an authorized runtime probe; reading configuration alone is not evidence.'),
        ('SPAN', 'Command recipes, the classification table', '`references/external-source-adapter-inventory.md`.',
         'Classify adapters by their migration status and test both implementations before cutover.'),
        ('RE', r'- `references/external-source-adapter-inventory\.md`[^\n]*\n', '', 1),
        ('- `search_files`, `read_file`, `terminal` tools available', '- `search_files`, `read_file`, `terminal` tools available\n- Shell recipes use POSIX syntax; on Windows use a compatible shell or adapt commands to the native shell.'),
        ('search_files pattern="*.csproj|*.sln|*.slnx|package.json|pyproject.toml|Cargo.toml|go.mod" target=files', 'search_files pattern="(\\.(csproj|sln|slnx)$|(^|/)(package\\.json|pyproject\\.toml|Cargo\\.toml|go\\.mod)$)" target=files'),
        ('SPAN', '| .NET TFMs | Current even release', '| Rust | Latest stable | >6 months old |', '| Runtime | Support check |\n|---------|---------------|\n| .NET, Node.js, Python, Go, Rust | Consult each project’s official support and release tables at audit time; compare installed versions and consumer requirements. |'),
        ('SPAN', '**Pitfall:** Package versions pinned', 'each TFM needs its correct version.', '**Pitfall:** Check whether a fictional package pin such as `ExamplePackageVersion=1.0.0` is compatible with every target; do not assume all packages need matching runtime versions.'),
        ('SPAN', '- Base classes / abstractions (`IModule`', '- Hosting model (`IHost`, `WebApplication`, generic host vs custom)', '- Identify abstraction and extension roles, entry points, dependency registration, configuration ownership, and hosting boundaries.'),
        ('**Output format (user preference):** Four categorized tables:', '**Default output format:** Four categorized tables:'),
        ('SPAN', '**1. Establish the real baseline before reading anything.**', 'the tree untouched.', '**1. Establish a baseline.** Save the complete status, staged and unstaged diffs, and untracked-file inventory before the review; compare the full receipt afterward. Run write-requiring probes in a disposable checkout.'),
        ('see pitfall 35', 'see pitfall 34'),
        ('Executing a suite does not modify tracked files', 'Run tests only when authorized; use an isolated copy if they can write generated, tracked, or other protected files'),
        ('User prefers structured tables', 'Use structured tables by default when appropriate'),
        ('head -30', 'sort'),
        ('SPAN', 'When a phase plan and a progress log (`Phase-Plan.md`', 'are about to write in.', 'Treat the project’s plan and status log as hypotheses. Verify each claimed gate against current evidence.'),
        ('SPAN', '2. **A gate row that says "tests shown failing against reverted logic"', 'A test that fails to fail is itself the finding.', '2. **Validate regression claims in a disposable checkout.** Revert the fix only there, run the focused tests, and verify regression tests fail while controls pass. Use cleanup that runs on interruption; never alter the user’s working tree.'),
        ('SPAN', '5. **Count the artifacts the doc counts.**', 'actually matches what the tool emitted.', '5. **Count the artifacts the document claims.** For example, if it claims six packages but the build produces seven, report the discrepancy and verify the declared symbol format.'),
        ('SPAN', '7. **A plan that deletes its own pending-ledger folder', 'blast radius, not a separate discovery.', '7. **Check deleted tracking documents.** Review unresolved entries in their prior revision and search for live pointers before accepting their removal.'),
        ('SPAN', '**1. Re-derive the state before reading their summary.**', 'after you revert things to test them.', '**1. Capture the full baseline before reading the summary.** Record status, staged and unstaged diffs, and untracked-file inventory; compare the complete receipt after review. Use a disposable checkout for deliberate reverts.'),
        ('Do not soften it: "they stated they corrected line 38; line 38 is unchanged" is the finding.', 'State the claimed edit and identify the unchanged location directly.'),
        ('7. **Commit one unit per report**, so a reviewer can take or drop a pass independently.', '7. **Commit only when authorized.** If requested, group changes so a reviewer can take or drop each report independently.'),
        ('A stale report\'s headline ("16 failing tests")', 'A stale report’s failing-test list'),
    ],
    'codebase-assessment/references/architecture-patterns.md': [
        ('keep the mutex as the documented Windows-only fallback.', 'use a mutex only on Windows if that is the chosen policy, not because the API is unsupported elsewhere.'),
        ('Key it per instance (`-i/--instance`)', 'Key it by the application’s documented instance identifier'),
        ('A flat\n  `Dependencies/` folder has none — probe the folder explicitly or ship a `.deps.json` per module.', 'In a fictional flat plugin folder without one, probe the folder explicitly or ship a `.deps.json` with the entry assembly.'),
        ('SPAN', '- **Changing who owns the web server', 'differently, so each needs its own test.', '- **Endpoint ownership determines DI scope.** In a hypothetical host-owned server, endpoints resolve from the host provider; in a plugin-owned server, they resolve from its provider. Choose deliberately and test service visibility and ownership.'),
        ('SPAN', '- **Module/plugin `ConfigureServices` runs', 'dependencies — and keep constructor injection out of the metadata interface.', '- **Validate metadata across provider boundaries.** In a fictional plugin, register a metadata instance implementing `IExampleMetadata` before scanning descriptors. Type and factory descriptors may not expose an instance before provider construction; resolve them at the appropriate stage or reject them explicitly. Validate each resolved value for null before use, and decide which provider owns it.'),
        ('SPAN', '- **Validate and repair per section, not per file.**', 'manager, or a module flush clobbers host-owned sections.', '- **Repair configuration per section.** In a fictional multi-tenant file, preserve valid tenants when one section is invalid; distinguish absent sections from corrupt ones. Back up before repair, validate the merged document, and serialize atomic writes.'),
        ('AddComponentConfig<TSettings>', 'RegisterExampleSettings<TSettings>'),
        ('SPAN', 'A target-state plan routinely mixes initialization moments', 'and say which model the test covers.', 'Identify the actual lifecycle stages and dependencies in the target application. For example, a fictional host might register services, construct routes, then start workers. Verify when each input becomes available, how route conflicts are handled, whether disabled endpoints remain mapped, and who owns and disposes resources. Test readiness and deadlock risks for the chosen ownership model.'),
    ],
    'codebase-assessment/references/change-validation-by-probe.md': [
        ('SPAN', '1. **State the claim as an assertion.**', 'assertion, you do not yet understand the defect well enough to report it.', '1. **Record the baseline**, including full status, staged and unstaged diffs, and untracked files. State each claim as an assertion; for example, a filtered export omits a fixture record.'),
        ('SPAN', '- **Prove the cleanup.**', 'report, not after.', '- **Prove the cleanup.** Compare the complete before-and-after receipt, including status, diffs, and untracked files, before reporting.'),
        ('SPAN', '- **A probe that passes when you expected failure', 'variants hoping for a failure.', '- **An unexpectedly passing probe needs investigation.** Verify it exercised the target path and its fixture and assertions are valid before ruling the claim out.'),
    ],
    'codebase-assessment/references/in-flight-implementation-inspection.md': [
        ('SPAN', 'Record the count. A read-only inspection', '`git status --short` being byte-identical before and after.', 'Save complete status, staged and unstaged diffs, and the untracked-file inventory. Compare the full receipt after inspection.'),
        ('SPAN', 'The branch name is a *claim about intent*', 'named after is still an empty `.gitkeep`.', 'A branch name is a claim about intent, not the tree: a fictional `feature/export-csv` branch might contain only a `.gitkeep` in its implementation folder.'),
        ('SPAN', '```bash\nfor d in scripts/rules', '```', 'Discover relevant source and test roots in the target repository and inspect their contents, including empty tracked folders.'),
        ('SPAN', 'The common shape: a counter initialised', "changes the user's next action.**", 'In a fictional N-worker rotation, assert the actual assigned worker against an independently computed expectation, not merely a status flag.'),
        ('SPAN', 'The second and third asks are usually', 'not a re-derivation. Take the receipt again, then:', 'For a follow-up, compare the present tree with the previous snapshot. Take the receipt again, then:'),
        ('SPAN', '- **A governing-document citation that does not exist.**', 'the metadata, not the code.', '- **A missing decision citation.** Look up a fictional key such as `ADR-0420` in the target project’s decision index.\n- **A generated setting contradicts a source comment.** For example, check whether a fictional `enable_cache` default agrees with the documented behavior.'),
        ('- Executing the test suite is allowed and expected; it does not modify tracked files.', '- Run tests only within the authorized write scope; use an isolated copy if they can generate files.'),
    ],
}

# Third-round bounded safety and privacy corrections.
PATCHES['codebase-assessment/SKILL.md'].extend([
    ('**6. Check the guardrails actually bite.** Configuration that *claims* enforcement is not\nenforcement. Delete one `ConfigureAwait` (or break one lint rule) and confirm the build\nfails, then restore. A suppression whose justification comment is factually wrong is a\nfinding in its own right.', '**6. Check the guardrails actually bite.** Deliberately violate an analyzer rule only in an authorized disposable checkout. Confirm the expected failure and verify the tracked tree remains untouched. Check suppression justifications separately.'),
    ('1. **Re-run the gate on current HEAD, from a fully clean tree.** Confirm the commits the log names\n   exist (`git log --oneline`) and the tree is clean first. Delete all `obj`/`bin` before the\n   rebuild: a stale `obj/` carries cached restore results and hides package/CPM regressions.', '1. **Re-run the gate on current HEAD in a disposable checkout.** Confirm the named commits exist and remove only confirmed generated outputs from the reviewed build graph before rebuilding.'),
    ('   intent; `obj/project.assets.json` under `targets.<tfm>` states the outcome. Delete `obj/` first\n   so the read reflects the current props.', '   intent; `obj/project.assets.json` under `targets.<tfm>` states the outcome. Inspect freshly generated assets in the disposable checkout.'),
    ('5. **Count the artifacts the document claims.** For example, if it claims six packages but the build produces seven, report the discrepancy and verify the declared symbol format.', '5. **Count the artifacts the document claims.** Compare actual package counts and symbol formats against the declared inventory.'),
])

EXCLUDE = {
    'codebase-assessment/references/dotnet-async-migration-traps.md': 'Standalone .NET reference; technology-specific (owner decision 2026-12-13: keep inline examples, drop standalone technology references).',
    'codebase-assessment/references/dotnet-modernity-checklist.md': 'Standalone .NET reference; technology-specific (owner decision 2026-12-13: keep inline examples, drop standalone technology references).',
}
