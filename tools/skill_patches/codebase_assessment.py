"""Named patches for the public copy of skill `codebase-assessment`.

Re-keyed after the shared-library consolidation (2026-12-14): entries follow the text they
anchor on into whichever skill file now holds it. Order within a file is the application order.
"""
PATCHES = {'codebase-assessment/SKILL.md': [('RE', '- `references/dotnet-modernity-checklist\\.md`[^\\n]*\\n', '', 1),
                                  ('RE', '- `references/dotnet-async-migration-traps\\.md`[^\\n]*\\n', '', 1),
                                  ('    related_skills: [codebase-inspection, requesting-code-review, '
                                   'systematic-debugging]\n',
                                   ''),
                                  ('SPAN',
                                   'Not covered here: verifying',
                                   'of the config file.',
                                   'When configuration is in audit scope, verify each relevant key with an '
                                   'authorized runtime probe; reading configuration alone is not evidence.'),
                                  ('- `search_files`, `read_file`, `terminal` tools available',
                                   '- `search_files`, `read_file`, `terminal` tools available\n'
                                   '- Shell recipes use POSIX syntax; on Windows use a compatible shell or '
                                   'adapt commands to the native shell.'),
                                  ('search_files '
                                   'pattern="*.csproj|*.sln|*.slnx|package.json|pyproject.toml|Cargo.toml|go.mod" '
                                   'target=files',
                                   'search_files '
                                   'pattern="(\\.(csproj|sln|slnx)$|(^|/)(package\\.json|pyproject\\.toml|Cargo\\.toml|go\\.mod)$)" '
                                   'target=files'),
                                  ('SPAN',
                                   '| .NET TFMs | Current even release',
                                   '| Rust | Latest stable | >6 months old |',
                                   '| Runtime | Support check |\n'
                                   '|---------|---------------|\n'
                                   '| .NET, Node.js, Python, Go, Rust | Consult each project’s official '
                                   'support and release tables at audit time; compare installed versions and '
                                   'consumer requirements. |'),
                                  ('SPAN',
                                   '**Pitfall:** Package versions pinned',
                                   'each TFM needs its correct version.',
                                   '**Pitfall:** Check whether a fictional package pin such as '
                                   '`ExamplePackageVersion=1.0.0` is compatible with every target; do not '
                                   'assume all packages need matching runtime versions.'),
                                  ('SPAN',
                                   '- Base classes / abstractions (`IModule`',
                                   '- Hosting model (`IHost`, `WebApplication`, generic host vs custom)',
                                   '- Identify abstraction and extension roles, entry points, dependency '
                                   'registration, configuration ownership, and hosting boundaries.'),
                                  ('**Output format (user preference):** Four categorized tables:',
                                   '**Default output format:** Four categorized tables:')],
 'codebase-assessment/references/pitfalls-claims-and-build-hygiene.md': [('User prefers structured tables',
                                                                          'Use structured tables by default '
                                                                          'when appropriate')],
 'codebase-assessment/references/dotnet-modernity-checklist.md': [('head -30', 'sort')],
 'codebase-assessment/references/architecture-patterns.md': [('keep the mutex as the documented Windows-only '
                                                              'fallback.',
                                                              'use a mutex only on Windows if that is the '
                                                              'chosen policy, not because the API is '
                                                              'unsupported elsewhere.'),
                                                             ('Key it per instance (`-i/--instance`)',
                                                              'Key it by the application’s documented '
                                                              'instance identifier'),
                                                             ('A flat\n'
                                                              '  `Dependencies/` folder has none — probe the '
                                                              'folder explicitly or ship a `.deps.json` per '
                                                              'module.',
                                                              'In a fictional flat plugin folder without '
                                                              'one, probe the folder explicitly or ship a '
                                                              '`.deps.json` with the entry assembly.'),
                                                             ('SPAN',
                                                              '- **Changing who owns the web server',
                                                              'differently, so each needs its own test.',
                                                              '- **Endpoint ownership determines DI scope.** '
                                                              'In a hypothetical host-owned server, '
                                                              'endpoints resolve from the host provider; in '
                                                              'a plugin-owned server, they resolve from its '
                                                              'provider. Choose deliberately and test '
                                                              'service visibility and ownership.'),
                                                             ('SPAN',
                                                              '- **Module/plugin `ConfigureServices` runs',
                                                              'dependencies — and keep constructor injection '
                                                              'out of the metadata interface.',
                                                              '- **Validate metadata across provider '
                                                              'boundaries.** In a fictional plugin, register '
                                                              'a metadata instance implementing '
                                                              '`IExampleMetadata` before scanning '
                                                              'descriptors. Type and factory descriptors may '
                                                              'not expose an instance before provider '
                                                              'construction; resolve them at the appropriate '
                                                              'stage or reject them explicitly. Validate '
                                                              'each resolved value for null before use, and '
                                                              'decide which provider owns it.'),
                                                             ('SPAN',
                                                              '- **Validate and repair per section, not per '
                                                              'file.**',
                                                              'manager, or a module flush clobbers '
                                                              'host-owned sections.',
                                                              '- **Repair configuration per section.** In a '
                                                              'fictional multi-tenant file, preserve valid '
                                                              'tenants when one section is invalid; '
                                                              'distinguish absent sections from corrupt '
                                                              'ones. Back up before repair, validate the '
                                                              'merged document, and serialize atomic '
                                                              'writes.'),
                                                             ('AddComponentConfig<TSettings>',
                                                              'RegisterExampleSettings<TSettings>'),
                                                             ('SPAN',
                                                              'A target-state plan routinely mixes '
                                                              'initialization moments',
                                                              'and say which model the test covers.',
                                                              'Identify the actual lifecycle stages and '
                                                              'dependencies in the target application. For '
                                                              'example, a fictional host might register '
                                                              'services, construct routes, then start '
                                                              'workers. Verify when each input becomes '
                                                              'available, how route conflicts are handled, '
                                                              'whether disabled endpoints remain mapped, and '
                                                              'who owns and disposes resources. Test '
                                                              'readiness and deadlock risks for the chosen '
                                                              'ownership model.')],
 'codebase-assessment/references/report-template.md': [("Copy and fill. The user's preferred shape: four "
                                                        'categorised tables, then a roadmap.',
                                                        'Default template: four categorised tables, then a '
                                                        'roadmap; adapt to the request.')],
 'codebase-assessment/references/subsystem-assessment-and-doc-set.md': [('SPAN',
                                                                         'A mode of `codebase-assessment` '
                                                                         'with its own verb:',
                                                                         'left exactly as found.',
                                                                         'Document how a subsystem works and '
                                                                         'which improvements are justified. '
                                                                         'Write notes only in the authorized '
                                                                         'folder; leave source and unrelated '
                                                                         'files unchanged.'),
                                                                        ('The tree must be identical at the '
                                                                         'end — a probe you forgot to delete '
                                                                         'is a failed receipt.',
                                                                         'Source and unrelated files must '
                                                                         'remain unchanged; requested notes '
                                                                         'are the explicit write exception.'),
                                                                        ('SPAN',
                                                                         'Probes are `SceneTree` scripts',
                                                                         'writes nowhere.',
                                                                         'Write probes in authorized scratch '
                                                                         'space. Use fresh reads or targeted '
                                                                         'patches for edits. Resolve Godot '
                                                                         'from PATH or ask for its location; '
                                                                         'repository helpers are optional. '
                                                                         'Pass an explicit native absolute '
                                                                         'path to the probe.'),
                                                                        ('SPAN',
                                                                         'What to measure, in priority '
                                                                         'order:',
                                                                         'the per-frame cost of the queries '
                                                                         'a renderer makes.',
                                                                         'Choose measures from the subsystem '
                                                                         'invariants. For example, compare '
                                                                         'aggregate job counts and verify '
                                                                         'conservation across several '
                                                                         'inputs.'),
                                                                        ('SPAN',
                                                                         '- **Ship a "what is *not* wrong, '
                                                                         'measured" section.**',
                                                                         'separate things that invent '
                                                                         'gameplay (surface as a design '
                                                                         'question) from things that do not.',
                                                                         '- Report measured costs against '
                                                                         'their actual budget. Name '
                                                                         'unnecessary frameworks and '
                                                                         'separate new design decisions from '
                                                                         'implementation improvements.'),
                                                                        ('SPAN',
                                                                         'If the project already has an '
                                                                         'adjacent notes folder',
                                                                         'question beat one folder that owns '
                                                                         'both and gets read by neither.',
                                                                         'Add reciprocal pointers to related '
                                                                         'notes only when both documents are '
                                                                         'within the authorized write '
                                                                         'scope.'),
                                                                        ('See pitfall 59.',
                                                                         'See pitfall 59 in [the main '
                                                                         'skill](../SKILL.md).'),
                                                                        ('SPAN',
                                                                         "Numbered notes in the project's "
                                                                         'agent-docs folder, each readable '
                                                                         'on its own:',
                                                                         '| `070-method.md` | Every command, '
                                                                         'every probe, and what is measured '
                                                                         'vs read vs inferred |',
                                                                         'Fictional layout for an authorized '
                                                                         'notes folder, with each document '
                                                                         'readable on its own:\n'
                                                                         '\n'
                                                                         '| File | Contents |\n'
                                                                         '| --- | --- |\n'
                                                                         '| `README.md` | Scope, contents '
                                                                         'and headline findings |\n'
                                                                         '| `01-inventory.md` | Files, roles '
                                                                         'and data flow |\n'
                                                                         '| `02-operation.md` | Execution '
                                                                         'walkthrough and properties to '
                                                                         'preserve |\n'
                                                                         '| `03-findings.md` | Defects by '
                                                                         'severity and evidence type |\n'
                                                                         '| `04-recommendations.md` | '
                                                                         'Improvements, costs and design '
                                                                         'decisions |\n'
                                                                         '| `05-method.md` | Commands, '
                                                                         'probes and evidence boundaries |'),
                                                                        ('Three things make this deliverable '
                                                                         'work, and they are the whole '
                                                                         'difference from a prose review:',
                                                                         'Two practices make the deliverable '
                                                                         'actionable:')],
 'codebase-assessment/references/version-and-lifecycle-verification.md': [('SPAN',
                                                                           '```bash\n'
                                                                           'curl -s '
                                                                           '"https://api.nuget.org/v3-flatcontainer/scrutor/index.json"',
                                                                           '```',
                                                                           'Use a script that checks the '
                                                                           'HTTP response and JSON shape, '
                                                                           'filters prereleases, and '
                                                                           'explicitly reports when no '
                                                                           'stable versions exist. Treat '
                                                                           'transport and HTTP failures as '
                                                                           'errors rather than an empty '
                                                                           'result.'),
                                                                          ('SPAN',
                                                                           '- **Platform-support claims**',
                                                                           'This is how you avoid shipping '
                                                                           'the mirror-image error in either '
                                                                           'direction — calling a portable '
                                                                           'primitive Windows-only, *and* '
                                                                           'calling a Windows-only one '
                                                                           'portable. Do the check before a '
                                                                           'platform claim goes into a doc, '
                                                                           'a code comment, or a '
                                                                           'recommended-package note.',
                                                                           '- **Platform-support claims:** '
                                                                           'check official documentation and '
                                                                           'platform-specific implementation '
                                                                           'at the release tag or commit '
                                                                           'matching the tested runtime. Do '
                                                                           'not infer platform support from '
                                                                           'the current `main` branch.'),
                                                                          ('LSTS/STSI', 'LTS/STS'),
                                                                          ('SPAN',
                                                                           'Do not write a family-wide '
                                                                           'version for a TFM.',
                                                                           'A snippet with an unconditional '
                                                                           'group while the prose says '
                                                                           '"condition per TFM" is a real '
                                                                           'defect, and reviewers catch it.',
                                                                           'Do not assume every package in a '
                                                                           'family has the same version. In '
                                                                           'a fictional example, '
                                                                           '`Example.Core` may have a stable '
                                                                           'release `2.0.1` while '
                                                                           '`Example.Logging` has `2.0.3`. '
                                                                           'Requery each real package and '
                                                                           'verify its supported target '
                                                                           'frameworks. Package versions are '
                                                                           'not runtime servicing numbers. '
                                                                           'For multi-targeted projects, use '
                                                                           'conditional pins when the '
                                                                           'verified compatibility '
                                                                           'requirements differ by target '
                                                                           'framework.'),
                                                                          ('TFM → `Microsoft.Extensions.*` '
                                                                           'version pinning is a silent '
                                                                           'correctness trap: net9/net10 '
                                                                           'targeting with `8.0.0` compiles '
                                                                           'but ships stale behavior. '
                                                                           'Cross-reference every TFM '
                                                                           'against its package version.',
                                                                           'A package version may compile '
                                                                           'for a target yet fail the '
                                                                           'project’s support or '
                                                                           'compatibility requirements. '
                                                                           'Verify each pin against each '
                                                                           'target framework and its '
                                                                           'documented support policy.'),
                                                                          ('A family-wide version for a TFM '
                                                                           '("net8 → 8.0.31") is almost '
                                                                           'always wrong: patch numbers '
                                                                           'differ per package, and a '
                                                                           'package version is not the '
                                                                           'runtime servicing number.',
                                                                           'Family-wide version assumptions '
                                                                           'can be wrong: patch numbers '
                                                                           'differ per package, and package '
                                                                           'versions are not runtime '
                                                                           'servicing numbers.')]}
EXCLUDE = {'codebase-assessment/references/dotnet-async-migration-traps.md': 'Standalone .NET reference; '
                                                                   'technology-specific (owner decision '
                                                                   '2026-12-13: keep inline examples, drop '
                                                                   'standalone technology references).',
 'codebase-assessment/references/dotnet-modernity-checklist.md': 'Standalone .NET reference; '
                                                                 'technology-specific (owner decision '
                                                                 '2026-12-13: keep inline examples, drop '
                                                                 'standalone technology references).'}

# Standalone .NET references do not ship (re-anchored after the consolidation).
PATCHES.setdefault('codebase-assessment/SKILL.md', []).append(
    ('RE', r'- Tools & Commands Reference: see references/dotnet-modernity-checklist\.md(?:#[\w-]+)?\n', '', 1))
